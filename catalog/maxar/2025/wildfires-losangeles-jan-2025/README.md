# Los Angeles Wildfires 2025, Maxar Open Data

Driven by strong Santa Ana winds, multiple wildfires are burning in the Los Angeles, California, area. More than 40,000 acres and more than 12,300 structures have burned; at least 19 people have died.

This collection holds 525 STAC items from 40 satellite acquisitions, captured between 2024-12-14 and 2025-01-20 by WV03 (244), WV02 (160), GE01 (121). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/wildfires-losangeles-jan-2025/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `WildFires-LosAngeles-Jan-2025` |
| Program | Maxar Open Data Program |
| Items | 525 |
| Acquisitions | 40 |
| Acquired | 2024-12-14 to 2025-01-20 |
| Satellites | WV03 (244), WV02 (160), GE01 (121) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 525 | data-mask, metadata |
| `ms_analytic` | 525 | data |
| `pan_analytic` | 525 | data |
| `visual` | 525 | visual |
| `cloud-mask` | 32 | cloud, metadata |
| `cloud-mask-raster` | 32 | cloud, cloud-shadow, metadata |
| `cloud-shadow-mask` | 32 | cloud-shadow, metadata |
| `healthy-vegetation-mask` | 32 | metadata |
| `healthy-vegetation-mask-raster` | 32 | metadata |
| `ms-saturation-mask` | 32 | saturation, metadata |
| `ms-saturation-mask-raster` | 32 | saturation, metadata |
| `pan-flare-mask` | 32 | metadata |
| `pan-flare-mask-raster` | 32 | metadata |
| `terrain-shadow-mask` | 32 | terrain-shadow, metadata |
| `terrain-shadow-mask-raster` | 32 | terrain-shadow, metadata |
| `water-mask` | 32 | water-mask, metadata |
| `water-mask-raster` | 32 | water-mask, metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `WildFires-LosAngeles-Jan-2025`.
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
