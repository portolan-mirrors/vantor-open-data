## This Repository

The git-backed Portolan catalog of the Vantor (formerly Maxar) Open Data
Program disaster imagery. It merges the two upstream STAC catalogs,
`s3://vantor-opendata` (events since 2026) and `s3://maxar-opendata` (legacy
events), into one catalog. It publishes to `s3://portolan-mirrors/vantor-open-data`,
served at https://data.source.coop/portolan-mirrors/vantor-open-data.
Contact: nissim@radiant.earth.

Tracking issue: [portolan-data#213](https://github.com/portolan-sdi/portolan-data/issues/213).

### Licence: non-commercial, and say so everywhere

The imagery is CC BY-NC 4.0. Every catalog, collection and item declares
`license: CC-BY-NC-4.0`, the keyword `license:noncommercial` and (catalogs and
collections) `odp:non_commercial: true`. Never drop any of the three. Every
collection carries the producer's `attribution` string.

### The imagery is linked in place

No COG is copied. Asset hrefs point at the publisher's buckets, which serve
range requests and CORS. Do not add a step that stores or republishes
imagery. Three steps read it: `tools/thumbnails.py` and
`tools/overviews.py` read the upstream COGs' internal overview levels only
and keep a small derived image (`thumbnail.jpg`, `overview.tif`), and
`tools/hash_assets.py` streams each object uploaded in parts once through
SHA-256 for its `file:checksum`, keeping only the digest.

### What is tracked and what is generated

| Kind | Files | Made by |
|---|---|---|
| Hand-written, tracked | `catalog/catalog.json`, `catalog/README.md`, `catalog/AGENTS.md`, `tools/events.yaml` | people (the sync appends new events to `events.yaml`) |
| Sync state, tracked | `tools/upstream_state.json`: a hash of the keys and ETags of each event's objects as last published | `tools/sync.py` |
| Checksums, tracked | `tools/asset_checksums/<program>.tsv`: the SHA-256 of every upstream object uploaded in parts (key, ETag, size, digest) | `tools/hash_assets.py`, `tools/sync.py` |
| Generated, tracked | every other `catalog.json`, every `collection.json`, collection and subcatalog `README.md` and `AGENTS.md` | `tools/build_catalog.py` |
| Generated, bucket only (gitignored) | item JSON and `items.parquet` for each collection with more than one scene, the browsing catalogs under `groups/`, `versions/items-<date>.parquet`, `thumbnail.jpg`, `overview.tif` | `tools/build_catalog.py`, `tools/sync.py`, `tools/thumbnails.py`, `tools/overviews.py` |

Edit the generator or `tools/events.yaml`, never generated output. The item
JSON is regenerated from the upstream crawl on every build, so it stays out of
git. A collection with fewer than 20 items links them from `collection.json`;
a larger one links the browsing catalogs under `groups/` (PTL-CAT-001), which
are bucket only too, and records `odp:item_count`.

### Build

The gates need the validators CI installs, and a confirmed upload needs
boto3. In a fresh environment:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt 'rashid>=0.5.2,<0.6.0' boto3 pyflakes
npm install --global stac-node-validator@2.0.0
```

A full build, from scratch (an existing mirror is refreshed with
`tools/sync.py` instead, see Publishing):

```bash
PY=python    # the venv above, or ~/.local/share/uv/tools/portolan-cli/bin/python
$PY tools/crawl_upstream.py --snapshot ../work/upstream     # 3 to 5 min, 16 workers
$PY tools/build_catalog.py --snapshot ../work/upstream      # 3 min
env -u AWS_PROFILE $PY tools/thumbnails.py                  # only for new events; --force redoes all
env -u AWS_PROFILE $PY tools/overviews.py                   # missing mosaics; --force redoes all (10 to 20 min)
$PY tools/build_catalog.py --snapshot ../work/upstream      # again, to record thumbnail and overview checksums
$PY tests/run_all.py
```

The crawl reads both STAC trees and lists both buckets for object sizes,
ETags and LastModified. Its `crawl.json` sets `updated` on the collections it
built; each subcatalog and the root take the newest `updated` below them.
`--events A,B` rebuilds only those events; the subcatalogs are always
regenerated from every `collection.json` on disk.

`tools/overviews.py` mosaics the scenes of a multi-scene event into one
small COG, `overview.tif`, reading only the upstream COGs' internal overview
levels; it never reads full resolution. It retries a failed read once and
fails the mosaic on any failure but a COG missing from the bucket, so the
sync rolls the event back and tries again next run. It records how many
items went in as tags, which the build puts in the asset description.

Upstream objects uploaded in one part carry their MD5 as the S3 ETag, and
the build turns it into `file:checksum` with no download. The rest
are streamed once through SHA-256 by `tools/hash_assets.py`, never written
to disk, each read bound to the listed ETag (If-Match); the digests are in
`tools/asset_checksums/`. A row counts only while the object keeps that
ETag. New rows go to a gitignored cache (`.new-<program>.tsv`) and are
promoted into the tracked tables only when a sync's upload landed, so a dry
run or a failed run leaves the tables as they were. The sync hashes the new
or replaced objects of each event it rebuilds, and its commit job commits
the tables with the metadata. `--promote` merges a cache by hand. To rehash after a fresh crawl (it resumes where
it stopped):

```bash
env -u AWS_PROFILE $PY tools/hash_assets.py --snapshot ../work/upstream \
  --hrefs <file of asset URLs> --progress ../work/hash-progress.txt
```

`tools/thumbnails.py` reads COG overviews over HTTPS and writes a 3:2 crop of
one scene per collection. Review a contact sheet before you publish new ones.

### CI

`ci.yml` runs on every push and pull request. CI cannot see the generated
files, so it rebuilds them: it fetches the published thumbnails and overviews, crawls
upstream, runs the build, prints any diff against the tracked tree beyond
sync times, and runs the gates on the rebuilt tree.

`sync.yml` runs daily and keeps the published catalog current; see
[README](README.md#how-this-mirror-stays-current). It commits as
`github-actions[bot]` with the message `sync: rebuild <events>`. Those
commits hold generated metadata only. Change the generator, not them.

### Publishing

The sync workflow publishes from CI with the org-wide OIDC role
`arn:aws:iam::939788573396:role/source-coop-portolan-mirrors` and
`catalog.publish.yaml`, which writes to the bucket behind Source Cooperative,
`s3://us-west-2.opendata.source.coop/portolan-mirrors/vantor-open-data`. No
repository secret exists or is needed.

To publish by hand (nissim@radiant.earth), use the Source Cooperative CLI
credentials and the gateway config, which writes the same objects. On an
existing mirror, run a sync, not a bare publish: only `tools/sync.py`
archives the outgoing `items.parquet` before replacing it.

```bash
PY=~/.local/share/uv/tools/portolan-cli/bin/python   # or the venv of Build
git pull    # the working tree must be level with main
RUN=../work/sync-$(date -u +%Y%m%dT%H%M%SZ); mkdir -p "$RUN"   # a fresh directory per run
# Source Cooperative credentials, for every manual gateway command below
printf '[default]\ncredential_process = %s creds\n' ~/.cargo/bin/source-coop > ../work/aws-config
SC="env -u AWS_PROFILE -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u AWS_SESSION_TOKEN
    AWS_CONFIG_FILE=$(realpath ../work/aws-config) AWS_SHARED_CREDENTIALS_FILE=/dev/null"
$SC $PY tools/sync.py --publish --config catalog.publish.gateway.yaml \
  --snapshot "$RUN/upstream" --summary "$RUN/summary.json"
```

Prefix every manual `tools/sync.py` and `tools/publish.py` command that
uses `catalog.publish.gateway.yaml`, the first publication included, with
`$SC` (the checkout path must have no spaces). It points boto3 at a
`credential_process` profile alone, so neither a stale export nor a default
profile in `~/.aws` is used. Do not use `source-coop creds --format env`:
those credentials expire after an hour, and a forced sync rebuilds for
about an hour before it takes the lock, so it fails there with
`ExpiredToken` (uploading nothing). boto3 refreshes `credential_process`
credentials as they expire.

That rebuilds what changed upstream. To rebuild everything on purpose, add
`--force`; to rebuild some events, add `--events A,B`. Run one of these, not
several in a row.

If the summary says `"published": true` (some events may still be listed
under `failed`), commit and push what the run changed, as the workflow's
commit job does: `catalog/`, `tools/events.yaml`,
`tools/upstream_state.json` and `tools/asset_checksums/` together. Until that lands on `main`, the
scheduled sync refuses to publish.

If it says `false`, the run put the working tree back as it was, and the
published root did not move: `tools/publish.py` uploads the root
`catalog.json` last and alone. Fix the cause and run the same command
again, with the same `--force` or `--events` if you gave any. It rebuilds
the same events, reuses an archive that already landed (after checking its
bytes) and uploads the rest. The scheduled sync retries the same way on its
own for events that changed upstream; a failed manual dispatch with `force`
or `events` needs dispatching again with the same inputs.

If it lists `publish-unverified`, an upload failed and the published root
could not be read afterwards, so nobody knows whether the root moved. The
run keeps its rebuilt metadata in the working tree (in CI, in the run's
`metadata` artifact), with any checksums it hashed promoted into
`tools/asset_checksums/`, and records no state. Read the published root. If it
equals the tree's, commit `catalog/`, `tools/events.yaml` and
`tools/asset_checksums/`; the next sync
rebuilds those events once more and records them. If it equals `main`'s,
discard the tree's changes and run the same command again.

A change to the hand-written files under `catalog/` goes out with a
narrowed publish, never a bare one: a bare publish walks the gitignored item
JSON and `items.parquet` too, and an old local copy would overwrite a newer
one.

```bash
mkdir -p ../work && printf 'README.md\n' > ../work/only.txt   # list only the files you edited
$SC $PY tools/publish.py --config catalog.publish.gateway.yaml \
  --only-from ../work/only.txt --confirm     # $SC as set above
```

The root `catalog.json` carries the sync time. Before you publish an edit to
it, check that the published root's `updated` equals the one on `main`; if
the published one is newer, a sync published and its commit has not landed.
Commit that first.

An edit to `tools/events.yaml` (a title, a hazard, a year) changes generated
collections: commit it, then rebuild those events with `tools/sync.py
--publish --events <upstream ids>`. That run also takes any other event that
changed upstream.

A bare `$SC $PY tools/publish.py --config catalog.publish.gateway.yaml --confirm`
is for the first publication only.

Every publisher takes the bucket's writer lock, `.locks/publish.json` under
the prefix (`tools/bucket_lock.py`), before it uploads: the sync before its
last root check, `tools/publish.py` on its own when run by hand. The lock is
taken and renewed only with conditional puts, which S3 and the gateway both
honour, and expires after four hours if its holder dies. A writer that finds
it held waits (the sync up to 15 minutes, `--lock-wait`) and then stops with
`locked`, uploading nothing. Never delete the lock object by hand while a
run may be going.

Before its first upload a sync also writes `.locks/pending.json`: the events
it is publishing and the index checksums it may leave live. It clears the
record once its root lands. A run that fails part way leaves the record, and
the next sync rebuilds those events whatever upstream did, and accepts those
indexes as its own rather than stopping with `archive-conflict`.

`tools/publish.py` walks `catalog/` on disk, so the gitignored item JSON,
`items.parquet` and thumbnails publish with the tracked metadata. It uploads
`versions/` first, then data and items, then catalogs, collections and
guides. It never deletes: an event or item that upstream removes stays in
the bucket until you delete it. This catalog does not use `portolan push`.

Never publish a working tree that is behind `main`: the sync job publishes
between your pulls, and an old `collection.json` would overwrite a newer one.
`tools/sync.py` refuses to run when the published root is newer than git.

After the first publication of a full build, record the listing that build
used, so the next sync starts from it. `--record` reads the snapshot's own
listing, refuses if that listing shows an event changed after the crawl, and
needs a build on disk for every event. Commit the state it writes.

```bash
$PY tools/sync.py --record --snapshot ../work/upstream
```

### The conformance allow-list

`ACCEPTED` in `tests/test_conformance.py` ships empty. Never add an entry
without a matching row in `docs/conformance.md` giving the rule, where it
fires, why it is accepted, and the issue tracking its removal.

### Published agent guides

Every claim in a `catalog/**/AGENTS.md` is either quoted from a source or
measured from the data. An invented join key or column name produces a
confident wrong answer that nothing downstream catches.
