# Emilia Romagna Italy Flooding 2023, Maxar Open Data

Severe flooding in Italy's Emilia-Romagna region has forced the evacuation of more than 20,000 residents after two days of torrential rain. More than 14 rivers crested their banks forcing people to climb onto the roofs of buildings and homes, awaiting rescue. Dozens of cities and towns have been submerged and thousands of landslides have occurred in what has been called the worst floods to affect Italy in a century. Up to 27,000 people have been left without power according to the Italian distributor of electricity and gas.

This collection holds 245 STAC items from 11 satellite acquisitions, captured between 2015-05-28 and 2023-05-23 by GE01 (154), WV02 (73), WV03 (18). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/emilia-romagna-italy-flooding-may23/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Emilia-Romagna-Italy-flooding-may23` |
| Program | Maxar Open Data Program |
| Items | 245 |
| Acquisitions | 11 |
| Acquired | 2015-05-28 to 2023-05-23 |
| Satellites | GE01 (154), WV02 (73), WV03 (18) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `ms_analytic` | 245 | data |
| `pan_analytic` | 245 | data |
| `visual` | 245 | visual |
| `data-mask` | 244 | data-mask, metadata |
| `cloud-mask` | 1 | cloud, metadata |
| `cloud-mask-raster` | 1 | cloud, cloud-shadow, metadata |
| `cloud-shadow-mask` | 1 | cloud-shadow, metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Emilia-Romagna-Italy-flooding-may23`.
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
