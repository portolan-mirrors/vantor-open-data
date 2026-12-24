#!/usr/bin/env python3
"""Sync the published directory to object storage, 1:1.

``catalog/`` *is* the published catalog: everything under it is published, and
nothing outside it ever is. That boundary is the whole publish contract, and it
is enforced structurally — this script walks ``publish_dir`` and has no flag,
argument, or config key that widens the walk. Config lives in
``catalog.publish.yaml``.

    python3 tools/publish.py            # dry run: what would change
    python3 tools/publish.py --confirm  # upload; needs AWS credentials
    python3 tools/publish.py --confirm --force   # re-upload everything
    python3 tools/publish.py --config catalog.publish.gateway.yaml --confirm

The default config writes to the real bucket behind Source Cooperative with
the org-wide OIDC role, as CI does. ``--config`` picks another file of the
same shape, such as the gateway config for a local publish with
``source-coop creds``. It changes where objects go, never what is walked.

Uploads go in order: archived versions (``versions/``) first, then data and
item files, then the catalog, collection and guide documents from the
deepest directory up. publish.py stops after the first group with a
failure, so a run that dies halfway leaves no parent linking a child that
never landed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "catalog.publish.yaml"

# Values the template ships with. Publishing while any of these survives would
# upload to a bucket that is not yours, so it is refused before any AWS call.
SENTINELS = ("EXAMPLE-BUCKET", "EXAMPLE-PREFIX", "example.invalid")

CONTENT_TYPES = {
    ".json": "application/json",
    ".geojson": "application/geo+json",
    ".parquet": "application/vnd.apache.parquet",
    ".pmtiles": "application/vnd.pmtiles",
    ".md": "text/markdown; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
    ".tif": "image/tiff; application=geotiff",
    ".tiff": "image/tiff; application=geotiff",
    ".laz": "application/vnd.laszip",
    ".xml": "application/xml",
    ".yaml": "application/yaml",
}
DEFAULT_TYPE = "application/octet-stream"

# MapLibre style documents are .json but carry a more specific type, which is
# what lets a browser dispatch on them.
STYLE_TYPE = "application/vnd.mapbox.style+json"

# A catalog is thousands of small JSON objects, and one round trip to
# us-west-2 costs about 238 ms. A serial loop leaves the link idle for that
# whole time. Measured on a real catalog: 4,035 objects took 23 minutes in
# serial, and 16 workers moved the remaining 1,786 objects in 46 seconds.
MAX_UPLOAD_WORKERS = 16

# Progress is printed every this many objects, not once per object, so a
# publish of thousands of files stays readable.
PROGRESS_EVERY = 100


@dataclass(frozen=True)
class Upload:
    """One local file and the object key it publishes to."""

    local: Path
    key: str
    content_type: str


def load_config(path: Path = CONFIG) -> dict[str, str]:
    """Read the flat scalar map in catalog.publish.yaml.

    Deliberately not a YAML parser. The file is a flat map of strings by
    design, so the template publishes with no dependencies at all. Do not add
    nesting to it.

    ``write_prefix``, ``public_base`` and ``publish_dir`` are required.
    ``region``, ``profile`` and ``endpoint_url`` are optional scalars and may
    be absent or empty. ``endpoint_url`` targets an S3-compatible host such
    as Source Cooperative, which does not serve from AWS S3.
    """
    config: dict[str, str] = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        config[key.strip()] = value.strip().strip("'\"")
    missing = {"write_prefix", "public_base", "publish_dir"} - config.keys()
    if missing:
        sys.exit(f"{path.name} is missing: {', '.join(sorted(missing))}")
    return config


def split_s3_uri(uri: str) -> tuple[str, str]:
    """Split s3://bucket/some/prefix into ("bucket", "some/prefix")."""
    if not uri.startswith("s3://"):
        sys.exit(f"write_prefix must start with s3:// — got {uri!r}")
    rest = uri[len("s3://"):].strip("/")
    bucket, _, prefix = rest.partition("/")
    if not bucket:
        sys.exit(f"write_prefix names no bucket — got {uri!r}")
    return bucket, prefix


def unedited_sentinels(config: dict[str, str]) -> list[str]:
    """Sentinel values still present in the config, if any."""
    blob = f"{config['write_prefix']} {config['public_base']}"
    return [s for s in SENTINELS if s in blob]


def content_type_for(path: Path) -> str:
    """The Content-Type an object gets, by suffix and by location."""
    if path.suffix == ".json" and (
        path.name.endswith(".style.json") or "styles" in path.parts
    ):
        return STYLE_TYPE
    return CONTENT_TYPES.get(path.suffix.lower(), DEFAULT_TYPE)


def is_publishable(rel: Path) -> bool:
    """False for paths the publisher skips inside the published directory.

    Dotfiles and dot-directories are skipped, which covers .gitkeep and any
    .portolan tooling state. A template cannot know whether a downstream user's
    .portolan/metadata.yaml holds something they want public, so it publishes
    none of it.
    """
    return not any(part.startswith(".") for part in rel.parts)


def collect_uploads(config: dict[str, str], root: Path = ROOT) -> list[Upload]:
    """Every file that would be uploaded, in sorted order.

    The walk is rooted at publish_dir and nothing else. This is the function
    that makes "nothing outside the published directory is published" true.
    """
    _, prefix = split_s3_uri(config["write_prefix"])
    base = root / config["publish_dir"]
    if not base.is_dir():
        sys.exit(f"publish_dir does not exist: {base}")
    uploads = []
    for path in sorted(base.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(base)
        if not is_publishable(rel):
            continue
        key = f"{prefix}/{rel.as_posix()}" if prefix else rel.as_posix()
        uploads.append(Upload(path, key, content_type_for(path)))
    return uploads


def md5(path: Path) -> str:
    digest = hashlib.md5()  # noqa: S324 - matches S3 ETag, not a security use
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_unchanged(upload: Upload, index: dict[str, tuple[int, str]]) -> bool:
    """True when the object already matches the local bytes.

    A compound (multipart) ETag is not an MD5, so those compare on size alone.
    """
    entry = index.get(upload.key)
    if entry is None:
        return False
    size, etag = entry
    if size != upload.local.stat().st_size:
        return False
    etag = etag.strip('"')
    if "-" in etag:
        return True
    return etag == md5(upload.local)


def env_credentials() -> bool:
    """True when credentials arrive as environment variables, as they do in CI
    (OIDC) and in a `source-coop creds` shell. They win over any profile."""
    import os
    return bool(os.environ.get("AWS_ACCESS_KEY_ID"))


def credential_source(config: dict[str, str]) -> str:
    """What the session will authenticate with, for the summary. No values."""
    if env_credentials():
        return "environment credentials"
    if config.get("profile"):
        return f"profile {config['profile']}"
    return "(default session)"


def aws_session(config: dict[str, str]):
    """The one boto3 session every AWS call in this script is built from.

    ``profile`` and ``region`` are optional. An absent or empty value means
    "let boto3 decide", which is the behavior this script had before profiles
    existed. Raises ImportError when boto3 is missing, and ProfileNotFound
    when the named profile is not in the AWS config.
    """
    import boto3

    profile = None if env_credentials() else (config.get("profile") or None)
    return boto3.Session(
        profile_name=profile,
        region_name=config.get("region") or None,
    )


# Source Cooperative sits behind a CDN that answers 524 when its origin takes
# too long on an UploadPart. botocore's standard retry mode covers 500, 502,
# 503 and 504 but not 524, so a part that times out fails the whole file. Both
# 2022 and 2023 died this way after their data had already been rebuilt.
RETRY_STATUS = {500, 502, 503, 504, 520, 522, 524}
# A dropped connection carries no HTTP status at all, so a status-only rule
# never retries it. A 1.3 GB archive is twenty-odd parts, and losing any one of
# them failed the whole file: "Could not connect to the endpoint URL ...
# partNumber=7". Matched by class name to avoid importing botocore here, which
# the dry-run and test paths deliberately run without.
RETRY_EXCEPTIONS = {
    "EndpointConnectionError", "ConnectionClosedError", "ConnectTimeoutError",
    "ReadTimeoutError", "ConnectionError", "IncompleteReadError",
    "ResponseStreamingError", "RemoteDisconnected", "ProtocolError",
}
UPLOAD_ATTEMPTS = 6


def client_config():
    """botocore retry and timeout settings, or None when botocore is absent.

    Returning None rather than raising keeps the dry-run and test paths, which
    never touch AWS, working without boto3 installed.
    """
    try:
        from botocore.config import Config
    except ImportError:
        return None
    return Config(retries={"max_attempts": 10, "mode": "standard"},
                  read_timeout=180, connect_timeout=30)


def transfer_config():
    """Multipart settings, or None when boto3 is absent.

    Larger parts mean fewer requests and so fewer chances to hit a timeout: a
    460 MB file is 58 parts at the 8 MB default and 8 parts at 64 MB.
    """
    try:
        from boto3.s3.transfer import TransferConfig
    except ImportError:
        return None
    return TransferConfig(multipart_threshold=64 * 1024 * 1024,
                          multipart_chunksize=64 * 1024 * 1024,
                          max_concurrency=4, use_threads=True)


def s3_client(session, config: dict[str, str]):
    """An S3 client honoring ``endpoint_url`` when the config sets one.

    Source Cooperative serves S3 at its own host, so a client built without
    the endpoint silently talks to AWS instead.
    """
    kwargs = {}
    endpoint = config.get("endpoint_url") or None
    if endpoint:
        kwargs["endpoint_url"] = endpoint
    cfg = client_config()
    if cfg is not None:
        kwargs["config"] = cfg
    return session.client("s3", **kwargs)


def status_of(exc) -> int | None:
    meta = getattr(exc, "response", None) or {}
    return (meta.get("ResponseMetadata") or {}).get("HTTPStatusCode")


def is_transient(exc) -> bool:
    """Worth another attempt: a gateway status, or a lost connection.

    boto3's upload_file wraps the ClientError in S3UploadFailedError, so the
    cause and context chain is searched too.
    """
    seen = set()
    while exc is not None and id(exc) not in seen:
        seen.add(id(exc))
        if status_of(exc) in RETRY_STATUS:
            return True
        if any(t.__name__ in RETRY_EXCEPTIONS for t in type(exc).__mro__):
            return True
        exc = exc.__cause__ or exc.__context__
    return False


def remote_index(
    bucket: str, prefix: str, config: dict[str, str]
) -> dict[str, tuple[int, str]]:
    """Size and ETag for every object under the prefix, or {} when unreadable."""
    try:
        client = s3_client(aws_session(config), config)
        index = {}
        paginator = client.get_paginator("list_objects_v2")
        for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
            for obj in page.get("Contents", []):
                index[obj["Key"]] = (obj["Size"], obj["ETag"])
        return index
    except ImportError:
        print("note: boto3 is not installed; treating every file as changed")
        return {}
    except Exception as exc:  # noqa: BLE001 - any failure means "unknown"
        print(f"note: could not list s3://{bucket}/{prefix} ({exc});")
        print("      treating every file as changed")
        return {}


class Stopped(RuntimeError):
    """The run was told to stop (it lost the writer lock)."""


def upload_all(session, bucket: str, uploads: list[Upload], config: dict[str, str] | None = None,
               should_stop=None) -> list[str]:
    """Upload every object on a bounded pool. Returns the keys that failed.

    Every upload is attempted. One failure does not cancel the rest, so the
    caller reports all of them at once.

    A botocore client is safe to *call* from many threads, but the Session is
    not safe to create clients from concurrently. So each worker thread builds
    its own client once, and a lock covers only that creation.
    """
    thread_state = threading.local()
    new_client = threading.Lock()

    def client() -> object:
        existing = getattr(thread_state, "client", None)
        if existing is not None:
            return existing
        with new_client:
            thread_state.client = s3_client(session, config or {})
        return thread_state.client

    xfer = transfer_config()

    def put(upload: Upload) -> None:
        # Retry the whole file on a gateway-class failure. Uploading a part
        # twice is safe: multipart parts are addressed by number, so a repeat
        # replaces rather than appends.
        import time

        extra = {"ExtraArgs": {"ContentType": upload.content_type}}
        if xfer is not None:
            extra["Config"] = xfer
        for attempt in range(1, UPLOAD_ATTEMPTS + 1):
            if should_stop is not None and should_stop():
                raise Stopped("the writer lock was lost; not uploading")
            try:
                client().upload_file(
                    str(upload.local), bucket, upload.key, **extra)
                return
            except Exception as exc:  # noqa: BLE001 - retry decision below
                if not is_transient(exc) or attempt == UPLOAD_ATTEMPTS:
                    raise
                wait = min(60, 2 ** attempt)
                why = status_of(exc) or type(exc).__name__
                print(f"  retry {upload.key} after {why} "
                      f"({attempt}/{UPLOAD_ATTEMPTS - 1}, {wait}s)")
                time.sleep(wait)

    failures: list[str] = []
    done = 0
    total = len(uploads)
    with ThreadPoolExecutor(max_workers=MAX_UPLOAD_WORKERS) as pool:
        futures = {pool.submit(put, u): u for u in uploads}
        for future in as_completed(futures):
            upload = futures[future]
            done += 1
            try:
                future.result()
            except Exception as exc:  # noqa: BLE001 - report, do not abort
                failures.append(upload.key)
                print(f"  FAILED  {upload.key}: {exc}", file=sys.stderr,
                      flush=True)
            if done % PROGRESS_EVERY == 0 or done == total:
                print(f"  {done}/{total} done", flush=True)
    return failures


# The exit code of a run that began uploading and then failed. Any other
# non-zero exit means nothing was uploaded.
UPLOAD_FAILED = 3

METADATA_NAMES = {"catalog.json", "collection.json", "README.md", "AGENTS.md"}


def phase_of(upload: Upload, base: Path | None = None) -> int:
    """0 for archived versions, 1 for data and items, 2 for metadata.

    Classified by the path below the publish directory `base`, so a
    directory named `versions` above the checkout changes nothing.
    """
    parts = upload.local.relative_to(base).parts if base else upload.local.parts
    if "versions" in parts:
        return 0
    if upload.local.name in METADATA_NAMES:
        return 2
    return 1


def phases(uploads: list[Upload], base: Path | None = None) -> list[list[Upload]]:
    """Uploads in the order they must land, empty groups dropped.

    Archives, then data and items, then the metadata documents from the
    deepest directory up: a collection lands before the catalog that links
    it, so a failure stops before any parent points at a missing child. The
    root catalog.json is last and alone.
    """
    archives = [u for u in uploads if phase_of(u, base) == 0]
    data = [u for u in uploads if phase_of(u, base) == 1]
    by_depth: dict[int, list[Upload]] = {}
    for u in uploads:
        if phase_of(u, base) == 2:
            by_depth.setdefault(len(u.local.parts), []).append(u)
    groups = [archives, data] + [by_depth[d] for d in sorted(by_depth, reverse=True)]
    # The root catalog.json goes alone, last: once it has landed, everything
    # else of the run has, so a failed run never leaves a newer root.
    if by_depth:
        top = groups[-1]
        roots = [u for u in top if u.local.name == "catalog.json"]
        groups[-1] = [u for u in top if u.local.name != "catalog.json"]
        groups.append(roots)
    return [g for g in groups if g]


class Heartbeat:
    """Renews the writer lock every RENEW_EVERY seconds while uploads run,
    and before each phase. A failed renewal sets `lost`; uploads not yet
    started then stop."""

    RENEW_EVERY = 600.0

    def __init__(self, client, bucket: str, handle, save_to: Path | None):
        self.client, self.bucket, self.handle, self.save_to = client, bucket, handle, save_to
        self.lost = threading.Event()
        self._stop = threading.Event()
        self._mutex = threading.Lock()
        self._thread = threading.Thread(target=self._run, daemon=True)

    def beat(self) -> None:
        import bucket_lock

        with self._mutex:
            try:
                self.handle = bucket_lock.renew(self.client, self.bucket, self.handle)
            except bucket_lock.LockHeld:
                self.lost.set()
                raise
            if self.save_to is not None:
                self.handle.save(self.save_to)

    def _run(self) -> None:
        while not self._stop.wait(self.RENEW_EVERY):
            try:
                self.beat()
            except Exception:  # noqa: BLE001 - lost, or the bucket unreachable: stop uploading
                self.lost.set()
                return

    def start(self) -> None:
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread.is_alive():
            self._thread.join(timeout=60)


def root_refusal(client, bucket: str, prefix: str, uploads: list[Upload], base: Path) -> str | None:
    """Why the root must not go out by hand, or None. A root whose published
    copy has a newer `updated` came from a sync that has not been committed."""
    root = base / "catalog.json"
    if not any(u.local.resolve() == root.resolve() for u in uploads):
        return None
    try:
        obj = client.get_object(Bucket=bucket, Key=f"{prefix.rstrip('/')}/catalog.json" if prefix else "catalog.json")
    except Exception as exc:  # noqa: BLE001
        code = str(getattr(exc, "response", {}).get("Error", {}).get("Code", ""))
        if code in ("NoSuchKey", "404"):
            return None  # the first publication
        return f"cannot read the published root ({exc})"
    published = json.loads(obj["Body"].read()).get("updated", "")
    local = json.loads(root.read_text()).get("updated", "")
    if published > local:
        return (f"the published root says updated {published}, newer than this tree's {local}: a sync "
                "published and its commit has not landed. Pull, then publish again")
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync the published directory to object storage, 1:1.",
        epilog="Dry run by default. Never deletes.",
    )
    parser.add_argument(
        "--confirm", action="store_true", help="actually upload"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="re-upload everything; skip the remote listing",
    )
    parser.add_argument(
        "--only-from",
        type=Path,
        help="publish only the paths listed in this file, one per line, "
        "relative to publish_dir. It narrows the walk, never widens it",
    )
    parser.add_argument(
        "--lock-file",
        type=Path,
        help="the bucket writer lock a caller (tools/sync.py) already holds; "
        "without it, this run takes the lock itself",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=CONFIG,
        help="publish config file (default: catalog.publish.yaml)",
    )
    args = parser.parse_args()

    config = load_config(args.config)
    if args.config.resolve() != CONFIG.resolve():
        # Another config may change where objects go, never what is walked.
        default_dir = load_config(CONFIG)["publish_dir"]
        if (ROOT / config["publish_dir"]).resolve() != (ROOT / default_dir).resolve():
            sys.exit(f"{args.config.name} sets publish_dir {config['publish_dir']!r}; "
                     f"only {default_dir!r} is published")

    stale = unedited_sentinels(config)
    if stale:
        print("catalog.publish.yaml still carries template values:")
        for value in stale:
            print(f"  {value}")
        print("\nEdit write_prefix and public_base, then see SETUP.md.")
        return 1

    bucket, prefix = split_s3_uri(config["write_prefix"])
    uploads = collect_uploads(config)
    if args.only_from:
        wanted = {line.strip() for line in args.only_from.read_text().splitlines() if line.strip()}
        base = ROOT / config["publish_dir"]
        found = {u.local.relative_to(base).as_posix(): u for u in uploads}
        absent = sorted(wanted - found.keys())
        if absent:
            sys.exit(f"--only-from lists {len(absent)} path(s) not publishable under "
                     f"{config['publish_dir']}/, e.g. {absent[0]}")
        uploads = [found[k] for k in sorted(wanted)]
    if not uploads:
        print(f"nothing under {config['publish_dir']}/ to publish",
              file=sys.stderr)
        return 1

    index = {} if args.force else remote_index(bucket, prefix, config)
    changed = [u for u in uploads if args.force or not is_unchanged(u, index)]

    print(f"publish_dir: {config['publish_dir']}/")
    print(f"target:      s3://{bucket}/{prefix}")
    print(f"credentials: {credential_source(config)}")
    print(f"{len(uploads)} file(s) published, {len(changed)} to upload")
    print("this never deletes; removing a file here does not unpublish it")

    if not args.confirm:
        for upload in changed[:20]:
            print(f"  would upload  {upload.key}")
        if len(changed) > 20:
            print(f"  ... and {len(changed) - 20} more")
        print("\ndry run. re-run with --confirm to upload.")
        return 0

    if not changed:
        print("nothing to upload")
        return 0

    # A dry run tolerates a broken session, but an upload cannot. Report the
    # reason here instead of raising a traceback out of the pool.
    try:
        session = aws_session(config)
    except ImportError:
        sys.exit("boto3 is required to upload. Run: pip install boto3")
    except Exception as exc:  # noqa: BLE001 - stop before any upload
        sys.exit(f"cannot build an AWS session: {exc}")

    # One writer at a time (tools/bucket_lock.py): the caller's lock, or
    # this run's own. It is renewed before each phase, and a lost lock stops
    # the run before its next phase.
    import bucket_lock

    lock_client = s3_client(session, config)
    own = args.lock_file is None
    try:
        handle = (bucket_lock.acquire(lock_client, bucket, prefix) if own
                  else bucket_lock.Handle.load(args.lock_file))
    except bucket_lock.LockHeld as exc:
        print(f"refusing to upload: {exc}", file=sys.stderr)
        return 1
    heart = Heartbeat(lock_client, bucket, handle, None if own else args.lock_file)
    try:
        if own:
            # By hand: the root may only go out if the published one is not
            # newer, checked under the lock so no sync can land in between.
            refusal = root_refusal(lock_client, bucket, prefix, changed, ROOT / config["publish_dir"])
            if refusal:
                print(f"refusing to upload: {refusal}", file=sys.stderr)
                return 1
        heart.start()
        # From here on objects may land. Every failure exits UPLOAD_FAILED, so a
        # caller can tell a partial upload from a refusal before the first one.
        failed = []
        try:
            for phase in phases(changed, ROOT / config["publish_dir"]):
                heart.beat()  # raises LockHeld when another writer took it
                failed += upload_all(session, bucket, phase, config, should_stop=heart.lost.is_set)
                if failed or heart.lost.is_set():
                    break
        except Exception as exc:  # noqa: BLE001 - classify, then report
            print(f"\nupload stopped: {exc}", file=sys.stderr)
            return UPLOAD_FAILED
        if heart.lost.is_set():
            print("\nupload stopped: the writer lock was taken by another writer", file=sys.stderr)
            return UPLOAD_FAILED
    finally:
        heart.stop()
        if own:
            try:
                bucket_lock.release(lock_client, bucket, heart.handle)
            except Exception as exc:  # noqa: BLE001 - it expires on its own
                print(f"note: could not release the publish lock ({exc})", file=sys.stderr)
    if failed:
        print(f"\n{len(failed)} of {len(changed)} file(s) failed:",
              file=sys.stderr)
        for key in sorted(failed):
            print(f"  {key}", file=sys.stderr)
        return UPLOAD_FAILED
    print(f"\nuploaded {len(changed)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
