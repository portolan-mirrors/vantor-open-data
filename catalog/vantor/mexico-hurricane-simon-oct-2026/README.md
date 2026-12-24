# Mexico Hurricane Simon Oct 2026, Vantor Open Data

On October 10th Hurrican Simon had reached category 4 intensity and was tracking northwest to reach the west coast of Mexico. Damage and flooding are expected with authorities urging affected ares to rush to complete preparations to protect life and property.

This collection holds 31 STAC items from 31 satellite acquisitions, captured between 2026-10-10 and 2026-10-24 by LG03 (8), LG02 (7), LG04 (4), WV02 (4), WV03 (3), LG01 (2), LG05 (2), GE01 (1). The publisher labels 31 as `post`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/mexico-hurricane-simon-oct-2026/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Mexico-Hurricane-Simon-Oct-2026` |
| Program | Vantor Open Data Program |
| Items | 31 |
| Acquisitions | 31 |
| Acquired | 2026-10-10 to 2026-10-24 |
| Satellites | LG03 (8), LG02 (7), LG04 (4), WV02 (4), WV03 (3), LG01 (2), LG05 (2), GE01 (1) |

The publisher's `phase` property marks each scene as `pre` or `post` event: 31 `post`.

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `thumbnail` | 31 | thumbnail |
| `visual` | 31 | visual, data |

## Provenance

- Source: the [Vantor Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://vantor-opendata.s3.amazonaws.com/events/catalog.json](https://vantor-opendata.s3.amazonaws.com/events/catalog.json), event collection `Mexico-Hurricane-Simon-Oct-2026`.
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
