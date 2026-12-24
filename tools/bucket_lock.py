"""A writer lock and a pending-upload record, both kept in the bucket.

Every publisher of this catalog, the scheduled sync in CI (OIDC role,
direct S3) and a person publishing by hand (Source Cooperative gateway),
takes the same lock object before its last root check and holds it until
its uploads end. Only conditional writes are used, which both S3 and the
gateway honour: create with If-None-Match: *, replace with If-Match on the
ETag last seen. The gateway ignores If-Match on DELETE, so the lock is never
deleted; releasing it writes a released body, which the next writer
replaces.

    <prefix>/.locks/publish.json   {"owner", "token", "expires", "released"}
    <prefix>/.locks/pending.json   what a sync was uploading when it stopped

A lock whose `expires` has passed may be taken over (If-Match on its ETag,
so two writers cannot both take it). A holder renews it between upload
phases; a failed renewal means another writer took it, and the holder stops.

The pending record is written, under the lock, before a sync's first
upload, and cleared once its root landed. A run that fails in between
leaves it, and the next sync rebuilds those events whatever upstream did
and accepts the index that run uploaded as its own, not another writer's.
"""
from __future__ import annotations

import json
import os
import socket
import time
import uuid
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

LOCK = ".locks/publish.json"
PENDING = ".locks/pending.json"
TTL = timedelta(hours=4)  # a full forced publish takes about an hour


class LockHeld(RuntimeError):
    """Another writer holds the lock, or took it from this one."""


@dataclass
class Handle:
    key: str
    etag: str
    token: str
    owner: str

    def save(self, path: Path) -> None:
        path.write_text(json.dumps(asdict(self)))

    @classmethod
    def load(cls, path: Path) -> "Handle":
        return cls(**json.loads(path.read_text()))


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _stamp(t: datetime) -> str:
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def _code(exc) -> str:
    return str(getattr(exc, "response", {}).get("Error", {}).get("Code", ""))


def _precondition(exc) -> bool:
    status = getattr(exc, "response", {}).get("ResponseMetadata", {}).get("HTTPStatusCode")
    return _code(exc) in ("PreconditionFailed", "ConditionalRequestConflict") or status in (409, 412)


def _missing(exc) -> bool:
    status = getattr(exc, "response", {}).get("ResponseMetadata", {}).get("HTTPStatusCode")
    return _code(exc) in ("NoSuchKey", "404") or status == 404


def key_for(prefix: str, name: str) -> str:
    return f"{prefix.rstrip('/')}/{name}" if prefix else name


def default_owner() -> str:
    run = os.environ.get("GITHUB_RUN_ID")
    return f"github-actions run {run}" if run else f"{os.environ.get('USER', 'someone')}@{socket.gethostname()}"


def _body(owner: str, token: str, expires: datetime, released: bool = False) -> bytes:
    return json.dumps({"owner": owner, "token": token, "expires": _stamp(expires),
                       "released": released}).encode()


def _read(client, bucket: str, key: str) -> tuple[dict, str] | None:
    try:
        obj = client.get_object(Bucket=bucket, Key=key)
    except Exception as exc:  # noqa: BLE001 - a missing lock is no lock
        if _missing(exc):
            return None
        raise
    return json.loads(obj["Body"].read() or b"{}"), obj["ETag"]


def acquire(client, bucket: str, prefix: str, owner: str | None = None, ttl: timedelta = TTL,
            wait: float = 0.0, now=_now) -> Handle:
    """Take the lock, waiting up to `wait` seconds for its holder."""
    owner = owner or default_owner()
    key = key_for(prefix, LOCK)
    deadline = time.monotonic() + wait
    while True:
        token = uuid.uuid4().hex
        body = _body(owner, token, now() + ttl)
        try:
            current = _read(client, bucket, key)
            if current is None:
                resp = client.put_object(Bucket=bucket, Key=key, Body=body, IfNoneMatch="*",
                                         ContentType="application/json")
                return Handle(key, resp["ETag"], token, owner)
            doc, etag = current
            expired = doc.get("expires", "") <= _stamp(now())
            if doc.get("released") or expired:
                resp = client.put_object(Bucket=bucket, Key=key, Body=body, IfMatch=etag,
                                         ContentType="application/json")
                return Handle(key, resp["ETag"], token, owner)
            holder = f"{doc.get('owner')} until {doc.get('expires')}"
        except Exception as exc:  # noqa: BLE001
            if not _precondition(exc):
                raise
            holder = "another writer (it changed while this one read it)"
        if time.monotonic() >= deadline:
            raise LockHeld(f"the publish lock is held by {holder}")
        time.sleep(min(30.0, max(1.0, deadline - time.monotonic())))


def renew(client, bucket: str, handle: Handle, ttl: timedelta = TTL, now=_now) -> Handle:
    """Extend the lock. Raises LockHeld when it is no longer this writer's."""
    try:
        resp = client.put_object(Bucket=bucket, Key=handle.key, Body=_body(handle.owner, handle.token, now() + ttl),
                                 IfMatch=handle.etag, ContentType="application/json")
    except Exception as exc:  # noqa: BLE001
        if _precondition(exc) or _missing(exc):
            raise LockHeld("the publish lock was taken by another writer; stopping") from None
        raise
    handle.etag = resp["ETag"]
    return handle


def release(client, bucket: str, handle: Handle, now=_now) -> bool:
    """Mark the lock released. False when it was no longer this writer's."""
    try:
        client.put_object(Bucket=bucket, Key=handle.key, Body=_body(handle.owner, handle.token, now(), True),
                          IfMatch=handle.etag, ContentType="application/json")
        return True
    except Exception as exc:  # noqa: BLE001
        if _precondition(exc) or _missing(exc):
            return False
        raise


def read_pending(client, bucket: str, prefix: str) -> dict:
    """{"events": {upstream id: {"indexes": [checksum, ...]}}}, empty when none."""
    return read_pending_versioned(client, bucket, prefix)[0]


def read_pending_versioned(client, bucket: str, prefix: str) -> tuple[dict, str | None]:
    """The pending record and its ETag (None when there is no object)."""
    got = _read(client, bucket, key_for(prefix, PENDING))
    if got is None:
        return {"events": {}}, None
    doc, etag = got
    return {"events": doc.get("events") or {}}, etag


def write_pending(client, bucket: str, prefix: str, handle: Handle, pending: dict, save=None,
                  expect: str | None = None) -> tuple[Handle, str]:
    """Write the pending record, after checking the lock is still ours, and
    only over the version `expect` (an ETag; None: there must be no record
    yet). A writer that lost the lock while suspended between the renewal
    and this write cannot replace a newer writer's record: that record has
    another ETag. `save(handle)` is called with the renewed handle first, so
    a failed write cannot leave the caller a stale lock ETag. Returns the
    handle and the record's new ETag."""
    handle = renew(client, bucket, handle)
    if save is not None:
        save(handle)
    cond = {"IfMatch": expect} if expect else {"IfNoneMatch": "*"}
    # A fresh revision makes every write's bytes, and so its ETag, unique:
    # a writer holding an old ETag can never match a newer identical record.
    pending = {**pending, "revision": uuid.uuid4().hex}
    try:
        resp = client.put_object(Bucket=bucket, Key=key_for(prefix, PENDING),
                                 Body=json.dumps(pending, indent=1).encode(),
                                 ContentType="application/json", **cond)
    except Exception as exc:  # noqa: BLE001
        if _precondition(exc):
            raise LockHeld("the pending record changed under this writer; another writer is active") from None
        raise
    return handle, resp["ETag"]
