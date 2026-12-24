# Kenya Flooding 2024, Maxar Open Data

Heavy rainfall has caused significant flooding across southern Kenya. Multiple dams have burst and sent destructive waves of water, mud, and debris downstream into impacted communities, resulting in hundreds of fatalities.

This collection holds 55 STAC items from 2 satellite acquisitions, captured between 2023-11-30 and 2024-05-11 by GE01 (31), WV03 (24). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## License

**CC BY-NC 4.0, non-commercial use only.** The s3://maxar-opendata bucket's
[LICENSE.TXT](https://maxar-opendata.s3.amazonaws.com/LICENSE.TXT) says its contents "are copyright
Maxar Intelligence and are provided under the Creative Commons
Attribution-NonCommercial license 4.0". Credit the imagery as:

> Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0

Commercial use needs separate terms from Vantor. The collection declares
`license: CC-BY-NC-4.0`, the keyword `license:noncommercial` and
`odp:non_commercial: true`, so a client can filter it out.

## Item index

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/kenya-flooding-may24/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Kenya-Flooding-May24` |
| Program | Maxar Open Data Program |
| Items | 55 |
| Acquisitions | 2 |
| Acquired | 2023-11-30 to 2024-05-11 |
| Satellites | GE01 (31), WV03 (24) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 55 | data-mask, metadata |
| `ms_analytic` | 55 | data |
| `pan_analytic` | 55 | data |
| `visual` | 55 | visual |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Kenya-Flooding-May24`.
- Listed on AWS Open Data as [Maxar Open Data Program](https://registry.opendata.aws/maxar-open-data/).
- The STAC metadata is crawled by
  [`tools/crawl_upstream.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/crawl_upstream.py) and rebuilt by
  [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py); `updated` in
  `collection.json` records the last sync. The build makes asset hrefs absolute,
  normalises datetimes to RFC 3339 and gives each scene a data role.
  It writes one item per scene and `items.parquet`.
  It copies no imagery. A daily job adds new scenes and events, see the
  [repository](https://github.com/portolan-mirrors/vantor-open-data#how-this-mirror-stays-current).
- Report a problem in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
