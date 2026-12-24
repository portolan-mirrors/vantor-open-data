# Vantor (formerly Maxar) Open Data Program disaster imagery

Sub-meter satellite imagery from before and after sudden-onset disasters
worldwide, released by Vantor, formerly Maxar Technologies, through its
[Open Data Program](https://vantor.com/company/open-data-program/). Vantor
says it activates the program when "the event is a sudden onset disaster",
when the event is major "based on geographic scope, humanitarian impact, and
expectation of need", and when a Vantor FirstLook service has been activated.

This catalog merges the program's two STAC catalogs into one:

| Program | Upstream STAC | Events | Imagery |
|---|---|---|---|
| [Vantor Open Data](vantor/README.md) | [vantor-opendata](https://vantor-opendata.s3.amazonaws.com/events/catalog.json) | 2026 onward, still growing | full-strip COGs, one per acquisition |
| [Maxar Open Data](maxar/README.md) | [maxar-opendata](https://maxar-opendata.s3.amazonaws.com/events/catalog.json) | 2015 to 2025, legacy | Maxar ARD tiles, one per tile and acquisition |

The [Vantor](vantor/README.md) and [Maxar](maxar/README.md) pages list every
event with its item count. A daily job adds new events and scenes, so counts
are not repeated here.

Each event is one collection. Its id is a slug of the upstream event name
(lowercase, underscores as hyphens), and the upstream name is kept in
`odp:event_id`. `odp:program`
records which program the event came from (`vantor` or `maxar`). Legacy Maxar
events are grouped by event year.

The imagery is not copied. Every imagery and mask href points at the
publisher's AWS Open Data bucket, which serves HTTP range requests and CORS, so GDAL,
rasterio, QGIS and browsers read the Cloud-Optimized GeoTIFFs in place. This
catalog adds STAC 1.1 item JSON, a stac-geoparquet item index per event with more than one scene
(`items.parquet`), an overview mosaic per multi-scene event, thumbnails and documentation; those assets are relative
hrefs, resolved against each `collection.json`. Browse it in the
[Portolan data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/vantor-open-data/catalog.json).

## License: non-commercial only

**CC BY-NC 4.0.** The two buckets' licence notices say their contents "are
copyright Vantor" ([vantor-opendata LICENSE.TXT](https://vantor-opendata.s3.amazonaws.com/LICENSE.TXT))
and "are copyright Maxar Intelligence" ([maxar-opendata LICENSE.TXT](https://maxar-opendata.s3.amazonaws.com/LICENSE.TXT)),
"provided under the Creative Commons Attribution-NonCommercial license 4.0".
The [AWS Open Data listing](https://registry.opendata.aws/vantor-open-data/)
gives the same licence. Commercial use needs separate terms from Vantor.

Credit the imagery as "Imagery © Vantor, CC BY-NC 4.0" for Vantor events, and
"Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0" for legacy events.
The Vantor notice also says that "features digitized on Vantor Open Data
images and added to OpenStreetMap are granted to the OpenStreetMap
Foundation".

The licence is machine-readable at every level, so a client can exclude this
catalog:

- `license: CC-BY-NC-4.0` (SPDX) on the root, on every subcatalog and
  collection, and in every item's properties;
- the keyword `license:noncommercial` on every catalog and collection;
- `odp:non_commercial: true` on every catalog and collection.

The Portolan registry publishes the licence mix of each catalog as
`portolan_registry:licenses`. This query lists registered catalogs with no
non-commercial collection:

```sql
SELECT "portolan_registry:id"
FROM read_parquet('https://registry.portolan-sdi.org/v0.1/catalogs.parquet')
WHERE NOT list_bool_or(list_transform(
  "portolan_registry:licenses", lambda l: l.id LIKE '%-NC-%'));
```

## Query the imagery index

Each event collection with more than one scene has `items.parquet`, one row
per item, with the footprint in `geometry` (EPSG:4326), `datetime`, the
publisher's properties and the asset hrefs. DuckDB reads it over HTTPS:

```sql
SELECT id, datetime, platform, phase, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/colombia-earthquake-aug-2026/items.parquet')
WHERE phase = 'post'
ORDER BY datetime
LIMIT 3;
```

Output against the published index, run on 2026-12-24 with DuckDB:

```text
id                datetime                   platform  phase  cog
B050001100497810  2026-08-10 15:10:59.885Z   GE01      post   https://vantor-opendata.s3.amazonaws.com/events/Colombia-Earthquake-Aug-2026/B050001100497810.tif
B0400011006AFC10  2026-08-11 15:38:51.378Z   WV03      post   https://vantor-opendata.s3.amazonaws.com/events/Colombia-Earthquake-Aug-2026/B0400011006AFC10.tif
B0400011006AFD10  2026-08-11 15:39:00.377Z   WV03      post   https://vantor-opendata.s3.amazonaws.com/events/Colombia-Earthquake-Aug-2026/B0400011006AFD10.tif
```

Each indexed collection's AGENTS.md gives its `items.parquet` URL, and its
`collection.json` lists it as the asset `items`. The [AGENTS.md](AGENTS.md)
guide has more queries.

## Provenance

- Producer and licensor: Vantor, formerly Maxar Technologies. The legacy
  bucket names Maxar Intelligence as copyright holder.
- Sources: the two STAC catalogs above, on AWS Open Data
  ([Vantor](https://registry.opendata.aws/vantor-open-data/),
  [Maxar](https://registry.opendata.aws/maxar-open-data/)).
- Mirror: [Portolan Mirrors](https://github.com/portolan-mirrors/vantor-open-data),
  contact nissim@radiant.earth. The metadata is built in that repository by
  `tools/crawl_upstream.py` (a crawl of both STAC trees and a bucket listing
  for object sizes) and `tools/build_catalog.py`. A daily job,
  `tools/sync.py`, rebuilds the events whose upstream STAC changed and adds
  new ones. Every collection's `updated` records its last sync, and
  `odp:source_updated` when the publisher last changed it. A replaced
  `items.parquet` stays under the collection's `versions/`.
- Changes from upstream: imagery and mask hrefs made absolute (the
  thumbnail and index assets this mirror adds are relative); datetimes normalised to
  RFC 3339; projection extension upgraded to v2.0 (`proj:code`); ARD
  classification classes moved to the asset and titled; each item given a
  `data` asset; legacy item ids rewritten from `<zone>/<quadkey>/<catalog_id>`
  to `<catalog_id>-z<zone>-<quadkey>`; `file:size` added from the bucket
  listing. No pixel was changed or copied.
- Report a problem in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
