# Vantor (formerly Maxar) Open Data Program disaster imagery: Portolan catalog

A git-backed [Portolan](https://www.portolan-sdi.org/) catalog of the
satellite imagery that Vantor, formerly Maxar Technologies, releases for
sudden-onset disasters through its
[Open Data Program](https://vantor.com/company/open-data-program/).

- **Published catalog:** https://data.source.coop/portolan-mirrors/vantor-open-data/catalog.json
- **Hosting page:** https://source.coop/portolan-mirrors/vantor-open-data
- **Browse:** [Portolan data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/vantor-open-data/catalog.json)
- **Contact:** nissim@radiant.earth
- **Request:** [portolan-data#213](https://github.com/portolan-sdi/portolan-data/issues/213)

It merges the program's two STAC catalogs, the Vantor events since 2026 in
`s3://vantor-opendata` and the legacy Maxar events of 2015 to 2025 in
`s3://maxar-opendata`, into one catalog with a collection per event. Event names are kept,
and `odp:program` records the program of each event. Each event with more than one scene has a
stac-geoparquet item index, `items.parquet`, that DuckDB reads over HTTPS.
The imagery is not copied: every asset links to the publisher's bucket.

## Licence

**CC BY-NC 4.0, non-commercial use only.** Imagery © Vantor (Vantor events) and
© Maxar Intelligence (legacy events). Every catalog, collection and item
declares `license: CC-BY-NC-4.0`; catalogs and collections also carry the
keyword `license:noncommercial` and `odp:non_commercial: true`, so registry
and catalog clients can exclude it. The [catalog README](catalog/README.md)
quotes the publisher's notices.

The code in this repository (`tools/`, `tests/`) is under the [LICENSE](LICENSE)
of the template it came from.

## Layout

| Path | What |
|---|---|
| `catalog/` | the published catalog. See [AGENTS.md](AGENTS.md) for what is generated. |
| `tools/crawl_upstream.py` | crawls both upstream STAC trees and lists both buckets |
| `tools/events.yaml` | the curated event table: collection id, year group, hazard, title |
| `tools/build_catalog.py` | writes collections, item JSON, `items.parquet` and docs |
| `tools/thumbnails.py` | renders one 3:2 thumbnail per collection from COG overviews |
| `tools/overviews.py` | mosaics each multi-scene event into one small overview COG from the scenes' COG overviews |
| `tools/sync.py` | the daily sync: detects upstream changes, rebuilds only those events, publishes |
| `tools/publish.py` | uploads `catalog/` to Source Cooperative |
| `tests/` | tooling unit checks, link, publish, STAC schema and rashid conformance gates |

## How this mirror stays current

[`.github/workflows/sync.yml`](.github/workflows/sync.yml) runs
[`tools/sync.py`](tools/sync.py) every day at 07:41 UTC, with no person or
agent involved:

1. **Detect, cheaply.** It lists both upstream buckets under `events/`
   (about 270 anonymous list calls) and hashes the key and ETag of every
   object of each event: STAC JSON, COGs and the rest, since the build reads
   asset sizes, checksums and presence from that listing. It compares the hashes with
   [`tools/upstream_state.json`](tools/upstream_state.json), the state of
   the last published sync. When nothing changed it stops and publishes
   nothing. It fetches no item JSON to find that out.
2. **Rebuild only what changed.** A changed event is crawled and rebuilt; an
   event new upstream is added to `tools/events.yaml` (marked
   `added_by: tools/sync.py`), crawled, built and given a thumbnail. Every
   rebuilt event with more than one scene gets a fresh overview mosaic
   (`tools/overviews.py`), read from the upstream COGs' own overview
   levels. Its objects uploaded in parts, whose ETag is no digest, are
   streamed through SHA-256 when they are new or replaced
   (`tools/hash_assets.py`, `tools/asset_checksums/`), so every asset keeps
   a `file:checksum`. An event that disappears upstream stays at its last
   build, and the run reports it.
3. **Keep the old version.** Before an event's `items.parquet` is
   replaced, the published copy is downloaded, checked against the
   `file:checksum` in `collection.json`, and kept as
   `versions/items-<date>.parquet`, listed as a `version-<date>` asset.
   Nothing under `versions/` is overwritten.
4. **Gate, publish, commit.** The rebuilt collections pass
   `tests/run_all.py`, then `tools/publish.py` uploads archives first and
   metadata last, through the org-wide OIDC role (no stored secret), under
   a writer lock in the bucket that a person publishing by hand takes too.
   An upload that fails part way leaves a pending record there, and the
   next run rebuilds and republishes those events first. A
   second job commits the tracked metadata and the new state to `main`.
   An event whose crawl or rebuild fails rolls back to its last build; the
   others still publish, and the run opens or comments on a "Sync workflow
   failing" issue. A failure that is not one event's (the bucket listing,
   the gate, the upload) stops the whole run and leaves the state
   unchanged, so the next run tries again. A gate failure stops it before
   any upload.

If a run published and its commit failed, the bucket is ahead of git and
the next run stops. Download the run's `metadata` artifact, extract it at
the repository root, commit, and rerun. Run it by hand from the Actions tab
with `dry_run` (rebuild and gate, upload nothing), `force` (rebuild every
event) or `events` (rebuild the listed events).

## Build, check, publish

See [AGENTS.md](AGENTS.md#build). In short: crawl, build, thumbnails, build
again, `tests/run_all.py`. The first publication is `tools/publish.py --config
catalog.publish.gateway.yaml --confirm` with Source Cooperative credentials, then
`tools/sync.py --record --snapshot ../work/upstream`. Later refreshes go through
`tools/sync.py --publish --config catalog.publish.gateway.yaml`, as
[AGENTS.md](AGENTS.md#publishing) describes in full.
