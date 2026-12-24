# South Africa Flooding 2022, Maxar Open Data

Devastating floods on April 13, 2022, in Durban, South Africa and surrounding areas killed 259 people after hillsides were washed away and homes collapsed, and many people are still reported missing. According to government officials, the heaviest rains in 60 years pummeled Durban's municipality in what is described as the deadliest storm on record in South Africa. Mudslides trapped people under buildings and floodwaters swept away homes. Recovery efforts have been stalled due to inaccessibility to the flooded areas.

This collection holds 933 STAC items from 13 satellite acquisitions, captured between 2022-04-12 and 2022-04-21 by WV01 (391), WV02 (305), GE01 (128), WV03 (109). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001002B1CF100` | 2022-04-12 | GE01 | 0.43 | 20 |
| `105001002B1CF200` | 2022-04-12 | GE01 | 0.43 | 20 |
| `10200100C2BD1E00` | 2022-04-14 | WV01 | 0.89-0.95 | 201 |
| `10200100C3078400` | 2022-04-14 | WV01 | 0.88-0.96 | 190 |
| `104001007602E200` | 2022-04-14 | WV03 | 0.33 | 28 |
| `10300100D0751B00` | 2022-04-15 | WV02 | 0.57-0.58 | 128 |
| `10300100D0CF0800` | 2022-04-15 | WV02 | 0.59-0.63 | 123 |
| `105001002B2C3300` | 2022-04-15 | GE01 | 0.74-0.75 | 44 |
| `10300100D17EB700` | 2022-04-20 | WV02 | 0.60-0.61 | 26 |
| `10300100D1983D00` | 2022-04-20 | WV02 | 0.48-0.50 | 28 |
| `10400100770EF000` | 2022-04-20 | WV03 | 0.38-0.39 | 53 |
| `105001002B445D00` | 2022-04-20 | GE01 | 0.54-0.55 | 44 |
| `1040010076566100` | 2022-04-21 | WV03 | 0.35-0.36 | 28 |

Every item has `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `pan_analytic`, `visual`. Not every item has `healthy-vegetation-mask` (542 of 933), `healthy-vegetation-mask-raster` (542 of 933), `ms-saturation-mask` (542 of 933), `ms-saturation-mask-raster` (542 of 933), `ms_analytic` (542 of 933), `pan-flare-mask` (542 of 933), `pan-flare-mask-raster` (542 of 933), `terrain-shadow-mask` (542 of 933), `terrain-shadow-mask-raster` (542 of 933), `water-mask` (542 of 933), `water-mask-raster` (542 of 933).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/southafrica-flooding22/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `southafrica-flooding22` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
