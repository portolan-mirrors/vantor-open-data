# South Africa Flooding 2022, Maxar Open Data

Devastating floods on April 13, 2022, in Durban, South Africa and surrounding areas killed 259 people after hillsides were washed away and homes collapsed, and many people are still reported missing. According to government officials, the heaviest rains in 60 years pummeled Durban's municipality in what is described as the deadliest storm on record in South Africa. Mudslides trapped people under buildings and floodwaters swept away homes. Recovery efforts have been stalled due to inaccessibility to the flooded areas.

This collection holds 933 STAC items from 13 satellite acquisitions, captured between 2022-04-12 and 2022-04-21 by WV01 (391), WV02 (305), GE01 (128), WV03 (109). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/southafrica-flooding22/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `southafrica-flooding22` |
| Program | Maxar Open Data Program |
| Items | 933 |
| Acquisitions | 13 |
| Acquired | 2022-04-12 to 2022-04-21 |
| Satellites | WV01 (391), WV02 (305), GE01 (128), WV03 (109) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `cloud-mask` | 933 | metadata |
| `cloud-mask-raster` | 933 | metadata |
| `cloud-shadow-mask` | 933 | metadata |
| `data-mask` | 933 | metadata |
| `pan_analytic` | 933 | data |
| `visual` | 933 | visual |
| `healthy-vegetation-mask` | 542 | metadata |
| `healthy-vegetation-mask-raster` | 542 | metadata |
| `ms-saturation-mask` | 542 | metadata |
| `ms-saturation-mask-raster` | 542 | metadata |
| `ms_analytic` | 542 | data |
| `pan-flare-mask` | 542 | metadata |
| `pan-flare-mask-raster` | 542 | metadata |
| `terrain-shadow-mask` | 542 | metadata |
| `terrain-shadow-mask-raster` | 542 | metadata |
| `water-mask` | 542 | metadata |
| `water-mask-raster` | 542 | metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `southafrica-flooding22`.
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
