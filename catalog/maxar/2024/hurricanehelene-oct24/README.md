# Hurricane Helene 2024, Maxar Open Data

Hurricane Helene made landfall in the Big Bend area of the Florida Gulf Coast as a Category 4 storm late in the evening of September 26, 2024. Helene caused significant impacts across a large portion of the Southeast U.S., especially around the southern Appalachians.

This collection holds 651 STAC items from 42 satellite acquisitions, captured between 2019-11-09 and 2024-10-06 by WV02 (385), WV03 (222), GE01 (44). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/hurricanehelene-oct24/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `HurricaneHelene-Oct24` |
| Program | Maxar Open Data Program |
| Items | 651 |
| Acquisitions | 42 |
| Acquired | 2019-11-09 to 2024-10-06 |
| Satellites | WV02 (385), WV03 (222), GE01 (44) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `ms_analytic` | 651 | data |
| `pan_analytic` | 651 | data |
| `visual` | 651 | visual |
| `cloud-mask` | 530 | cloud, metadata |
| `cloud-mask-raster` | 530 | cloud, cloud-shadow, metadata |
| `cloud-shadow-mask` | 530 | cloud-shadow, metadata |
| `data-mask` | 445 | data-mask, metadata |
| `water-mask` | 324 | water-mask, metadata |
| `water-mask-raster` | 324 | water-mask, metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `HurricaneHelene-Oct24`.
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
