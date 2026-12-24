# AGENTS.md: Vantor (formerly Maxar) Open Data Program disaster imagery

Guidance for AI agents and automated clients. Every claim here is quoted from
the publisher's STAC or licence notices, or measured from the data when the
catalog was built.

Root: `https://data.source.coop/portolan-mirrors/vantor-open-data/catalog.json`

## Licence first

Everything here is **CC BY-NC 4.0, non-commercial only**. Before you use this
imagery for a user, check that the use is non-commercial, and credit
"Imagery © Vantor" (Vantor events) or "Imagery © Maxar Intelligence (now
Vantor)" (legacy events). Each collection's `attribution` field has the exact
string. Filter on `license == "CC-BY-NC-4.0"`, the keyword
`license:noncommercial`, or `odp:non_commercial == true`.

## Layout

```text
catalog.json
├── vantor/catalog.json                 Vantor events, 2026 onward, s3://vantor-opendata
│   └── <event>/collection.json         items: one full-strip COG per acquisition
└── maxar/catalog.json                  legacy Maxar events, s3://maxar-opendata
    └── <year>/catalog.json             grouped by the year in the event name
        └── <event>/collection.json     items: one Maxar ARD tile per acquisition
            └── groups/<date>/.../catalog.json   browsing catalogs, under 20 entries each
```

- A collection with 20 or more items holds them in browsing catalogs under
  `groups/`: by acquisition date, then acquisition, UTM zone and quadkey
  prefix, as far as needed to keep each catalog under 20 entries. They hold
  the same items as `items.parquet`; query the index, do not walk them.
- A collection with more than one scene has the asset `overview`
  (`overview.tif`): one RGB COG in EPSG:4326, at most 4,096 pixels on its
  long side, mosaicked from the scenes' own COG overviews, newest on top.
  Its description says how many of the items it holds, and its
  `start_datetime` and `end_datetime` span those scenes.
  Use it to see where the event's imagery is; read the scenes for detail.

- One collection per upstream event. `odp:event_id` is the upstream event id,
  verbatim. `odp:program` is `vantor` or `maxar`. Vantor collections also
  carry the publisher's `odp:event_date` where it gives one.
- A collection with more than one scene has items and `items.parquet`. An
  event with one scene (`spain-portugal-flooding-feb-2026` when this was
  written) carries its COG as a collection asset instead, with no item and
  no index, as the Portolan spec requires of a one-COG collection
  (PORTO-CORE-017, PORTO-CORE-072); check for an `items` asset before you
  read the index.
- When a daily sync replaces an `items.parquet`, the old one stays at
  `versions/items-<date>.parquet`, listed as a `version-<date>` asset with
  the role `archive`. `updated` is the last sync; `odp:source_updated` is the
  newest LastModified of the event's STAC JSON in the publisher's bucket.
- Every imagery and mask href is absolute and points at
  `vantor-opendata.s3.amazonaws.com` or `maxar-opendata.s3.amazonaws.com`.
  Both buckets answer range requests and send `Access-Control-Allow-Origin: *`,
  checked on 2026-12-24. The assets this mirror adds (`thumbnail`, `items`,
  `overview`, `version-*`) are relative: resolve them against the
  `collection.json` URL.
- `file:checksum` on an upstream asset is a multihash of its bytes. For an
  object uploaded in one part it is the MD5 S3 gives as its ETag
  (`d50110…`). For one uploaded in parts, whose ETag is no digest, it is a
  SHA-256 (`1220…`) the mirror computed by reading the object once. Either
  holds only while the object keeps the ETag it had when the mirror listed
  it; an asset the mirror has not hashed yet carries `file:size` only.

## Query footprints and dates without fetching item JSON

Use the collection's `items.parquet` (stac-geoparquet, one row per item). The
collection lists it as the asset `items`; a one-scene event has no `items`
asset and no index.

```sql
SELECT id, datetime, platform, phase, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/colombia-earthquake-aug-2026/items.parquet')
WHERE phase = 'post'
ORDER BY datetime
LIMIT 3;
```

To list every event with its program and index URL, walk the catalog:

```python
import json, urllib.request
from urllib.parse import urljoin

def walk(url):
    doc = json.load(urllib.request.urlopen(url))
    if doc["type"] == "Collection":
        index = doc["assets"].get("items")  # absent for a one-scene event
        yield doc["id"], doc["odp:program"], index and urljoin(url, index["href"])
        return  # below a collection are only its browsing groups
    for link in doc["links"]:
        if link["rel"] == "child":
            yield from walk(urljoin(url, link["href"]))

for row in walk("https://data.source.coop/portolan-mirrors/vantor-open-data/catalog.json"):
    print(row)
```

## Two item models

| | Vantor (2026) | Maxar (legacy) |
|---|---|---|
| One item is | one acquisition strip | one ARD tile of one acquisition |
| Item id | upstream id, e.g. `10300101253EF900` | `<catalog_id>-z<utm_zone>-<quadkey>` |
| Primary asset | `visual` (RGB COG, roles `visual`, `data`) | usually `pan_analytic` and `ms_analytic` (`data`) and `visual`; none is guaranteed (some tiles lack `pan_analytic`, some events have no `ms_analytic`), so check an item's asset keys first |
| CRS of the COG | EPSG:4326 | the UTM zone in `proj:code` |
| `phase` (`pre`/`post`) | yes, from the publisher | no |
| Masks | none | usually GeoPackage and COG masks, role `metadata`; some events have no raster masks |

`platform` is the satellite (`WV01`, `WV02`, `WV03`, `GE01` and others). Vantor
items name it in `vehicle_name`. The build copied it to `platform` so one query
works across both programs.

## Quirks that produce silently wrong answers

- A Vantor strip COG can be tens of GB; the `visual` asset's `file:size`
  gives each one's size. Read overviews or windows, never the whole file.
- Legacy events include pre-event imagery from years before the event: the
  `morocco-earthquake-sept-2023` collection has scenes from 2010. Filter on
  `datetime`. Maxar items have no `phase`.
- `nepal-earthquake-apr-2015` holds imagery acquired on 2023-10-25 only,
  although the upstream event name says April 2015. This is the publisher's
  data, mirrored as is.
- Item JSON ids differ from upstream ids for legacy events. The upstream item
  is linked from each item with `rel: derived_from`.
- Some upstream items name assets whose objects the bucket does not hold
  (their hrefs answer HTTP 404). The mirror drops those assets and lists
  their keys in the item property `odp:missing_assets`; each collection's
  AGENTS.md says how many items are affected.
