# Vanuatu Earthquake 2024, Maxar Open Data

A magnitude 7.3 earthquake off the coast of Vanuatu rocked the Pacific island nation, causing landslides and widespread structural damage.

This collection holds 18 STAC items from 6 satellite acquisitions, captured between 2024-09-21 and 2024-12-02 by WV02 (15), WV03 (2), GE01 (1). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/vanuatu-earthquake-dec17/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Vanuatu-Earthquake-Dec17` |
| Program | Maxar Open Data Program |
| Items | 18 |
| Acquisitions | 6 |
| Acquired | 2024-09-21 to 2024-12-02 |
| Satellites | WV02 (15), WV03 (2), GE01 (1) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `cloud-mask` | 18 | cloud, metadata |
| `cloud-mask-raster` | 18 | cloud, cloud-shadow, metadata |
| `cloud-shadow-mask` | 18 | cloud-shadow, metadata |
| `data-mask` | 18 | data-mask, metadata |
| `ms_analytic` | 18 | data |
| `pan_analytic` | 18 | data |
| `visual` | 18 | visual |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Vanuatu-Earthquake-Dec17`.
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
