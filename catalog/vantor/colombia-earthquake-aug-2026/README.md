# Colombia Earthquake Aug 2026, Vantor Open Data

A 7.4 magnitude earthquake struck Colombia on August 10, 2026. The epicenter was near San José del Palmar and shaking was felt as far away as Ecuador and Panama. The death toll was in the hundreds a day later with thousands still missing.

This collection holds 23 STAC items from 23 satellite acquisitions, captured between 2026-07-16 and 2026-09-13 by WV02 (7), LG01 (5), GE01 (3), WV03 (3), LG03 (2), LG04 (2), LG05 (1). The publisher labels 19 as `post`-event and 4 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/colombia-earthquake-aug-2026/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Colombia-Earthquake-Aug-2026` |
| Program | Vantor Open Data Program |
| Items | 23 |
| Acquisitions | 23 |
| Acquired | 2026-07-16 to 2026-09-13 |
| Satellites | WV02 (7), LG01 (5), GE01 (3), WV03 (3), LG03 (2), LG04 (2), LG05 (1) |

The publisher's `phase` property marks each scene as `pre` or `post` event: 19 `post`, 4 `pre`.

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `thumbnail` | 23 | thumbnail |
| `visual` | 23 | visual, data |

## Provenance

- Source: the [Vantor Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://vantor-opendata.s3.amazonaws.com/events/catalog.json](https://vantor-opendata.s3.amazonaws.com/events/catalog.json), event collection `Colombia-Earthquake-Aug-2026`.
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
