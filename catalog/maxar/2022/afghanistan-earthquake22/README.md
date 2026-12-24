# Afghanistan Earthquake 2022, Maxar Open Data

On Wednesday, June 22, 2022, a 5.9 magnitude earthquake struck eastern Afghanistan. It has been estimated that more than 1,000 have been killed and many more wounded. Houses have been reduced to rubble and an unknown number of people remain stuck under debris. In outlaying areas rescue operations were complicated by difficult conditions including heavy rain, landslides and villages being located in inaccessible hillsides areas. Wednesday's earthquake was the deadliest in Afghanistan since 2022. It struck about 27 miles (44 km) from the southeastern city of Khost, near the border with Pakistan.

This collection holds 395 STAC items from 15 satellite acquisitions, captured between 2021-06-09 and 2022-06-27 by WV02 (234), WV03 (119), GE01 (42). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100BFCFAF00` | 2021-06-09 | WV02 | 0.51-0.54 | 40 |
| `10300100C028B900` | 2021-06-09 | WV02 | 0.47 | 50 |
| `10300100C04CC000` | 2021-06-09 | WV02 | 0.56-0.57 | 40 |
| `10300100C0C06900` | 2021-06-09 | WV02 | 0.53-0.54 | 18 |
| `10300100C084CC00` | 2021-06-14 | WV02 | 0.57-0.59 | 50 |
| `105001002998D400` | 2022-01-31 | GE01 | 0.42 | 9 |
| `10400100737B8400` | 2022-02-04 | WV03 | 0.38-0.39 | 16 |
| `1040010077468F00` | 2022-06-23 | WV03 | 0.36-0.38 | 20 |
| `10400100777CAA00` | 2022-06-23 | WV03 | 0.35 | 20 |
| `1040010077B01400` | 2022-06-23 | WV03 | 0.39 | 21 |
| `10400100779DDF00` | 2022-06-24 | WV03 | 0.55-0.57 | 42 |
| `105001002CB61600` | 2022-06-25 | GE01 | 0.56-0.59 | 21 |
| `105001002CB9D600` | 2022-06-26 | GE01 | 0.49-0.50 | 12 |
| `10300100D4928800` | 2022-06-27 | WV02 | 0.51-0.52 | 20 |
| `10300100D5B4AB00` | 2022-06-27 | WV02 | 0.49-0.50 | 16 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/afghanistan-earthquake22/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `afghanistan-earthquake22` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
