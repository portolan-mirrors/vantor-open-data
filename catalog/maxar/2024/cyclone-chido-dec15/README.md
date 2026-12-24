# Cyclone Chido 2024, Maxar Open Data

As it approached the Mozambique Channel, Cyclone Chido intensified to record strength leaving a path of devastation as it crossed over the island of Mayotte. It also caused flooding and damages as it passed by Madagascar and made landfall on the coast of Mozambique.

This collection holds 118 STAC items from 29 satellite acquisitions, captured between 2024-05-23 and 2025-01-01 by WV02 (57), WV03 (48), GE01 (13). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/cyclone-chido-dec15/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Cyclone-Chido-Dec15` |
| Program | Maxar Open Data Program |
| Items | 118 |
| Acquisitions | 29 |
| Acquired | 2024-05-23 to 2025-01-01 |
| Satellites | WV02 (57), WV03 (48), GE01 (13) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 118 | data-mask, metadata |
| `ms_analytic` | 118 | data |
| `pan_analytic` | 118 | data |
| `visual` | 118 | visual |
| `cloud-mask` | 100 | cloud, metadata |
| `cloud-mask-raster` | 100 | cloud, cloud-shadow, metadata |
| `cloud-shadow-mask` | 100 | cloud-shadow, metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Cyclone-Chido-Dec15`.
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
