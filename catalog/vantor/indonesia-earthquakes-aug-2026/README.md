# Indonesia Earthquakes Aug 2026, Vantor Open Data

A M7.7 earthquake centered north of the island of Flores in Indonesia struck on Aug 15th. It was followed by several powerful aftershocks. The resulting tsunami caused minor flooding. Thousands were displaced due to structural collapse of homes and buildings, and the death toll three days later was nearing 100.

This collection holds 48 STAC items from 48 satellite acquisitions, captured between 2025-08-11 and 2026-08-28 by WV03 (10), LG03 (9), WV02 (9), LG05 (5), LG01 (4), LG02 (4), LG04 (3), GE01 (2), LG06 (2). The publisher labels 42 as `post`-event and 6 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## License

**CC BY-NC 4.0, non-commercial use only.** The s3://vantor-opendata bucket's
[LICENSE.TXT](https://vantor-opendata.s3.amazonaws.com/LICENSE.TXT) says its contents "are copyright
Vantor and are provided under the Creative Commons
Attribution-NonCommercial license 4.0". Credit the imagery as:

> Imagery © Vantor, CC BY-NC 4.0

Commercial use needs separate terms from Vantor. The collection declares
`license: CC-BY-NC-4.0`, the keyword `license:noncommercial` and
`odp:non_commercial: true`, so a client can filter it out.

## Item index

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/indonesia-earthquakes-aug-2026/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Indonesia-Earthquakes-Aug-2026` |
| Program | Vantor Open Data Program |
| Items | 48 |
| Acquisitions | 48 |
| Acquired | 2025-08-11 to 2026-08-28 |
| Satellites | WV03 (10), LG03 (9), WV02 (9), LG05 (5), LG01 (4), LG02 (4), LG04 (3), GE01 (2), LG06 (2) |

The publisher's `phase` property marks each scene as `pre` or `post` event: 42 `post`, 6 `pre`.

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `thumbnail` | 48 | thumbnail |
| `visual` | 48 | visual, data |

## Provenance

- Source: the [Vantor Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://vantor-opendata.s3.amazonaws.com/events/catalog.json](https://vantor-opendata.s3.amazonaws.com/events/catalog.json), event collection `Indonesia-Earthquakes-Aug-2026`.
- Listed on AWS Open Data as [Vantor Open Data Program](https://registry.opendata.aws/vantor-open-data/).
- The STAC metadata is crawled by
  [`tools/crawl_upstream.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/crawl_upstream.py) and rebuilt by
  [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py); `updated` in
  `collection.json` records the last sync. The build makes asset hrefs absolute,
  normalises datetimes to RFC 3339 and gives each scene a data role.
  It writes one item per scene and `items.parquet`.
  It copies no imagery. A daily job adds new scenes and events, see the
  [repository](https://github.com/portolan-mirrors/vantor-open-data#how-this-mirror-stays-current).
- Report a problem in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
