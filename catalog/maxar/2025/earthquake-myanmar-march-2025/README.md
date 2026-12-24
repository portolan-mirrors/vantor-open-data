# Myanmar Earthquake 2025, Maxar Open Data

A devastating 7.7-magnitude earthquake struck central Myanmar on March 28, 2025, at 12:50 PM local time, with the epicenter near Mandalay. The disaster resulted in at least 144 fatalities and over 730 injuries in Myanmar, causing extensive damage to buildings, bridges, and roads. The tremors were felt as far as Bangkok, Thailand, where a high-rise building under construction collapsed, leading to additional casualties.

This collection holds 200 STAC items from 29 satellite acquisitions, captured between 2025-02-02 and 2025-04-04 by WV02 (117), WV01 (34), WV03 (25), GE01 (24). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001010CB46500` | 2025-02-02 | WV02 | 0.48 | 2 |
| `103001010E61BB00` | 2025-02-07 | WV02 | 0.56 | 6 |
| `103001010E9B2E00` | 2025-02-13 | WV02 | 0.48 | 1 |
| `10400100A39C6A00` | 2025-02-14 | WV03 | 0.35 | 4 |
| `10400100A4C67F00` | 2025-02-14 | WV03 | 0.38 | 4 |
| `10400100A19FD600` | 2025-02-15 | WV03 | 0.34 | 8 |
| `103001010E654B00` | 2025-03-01 | WV02 | 0.53-0.54 | 3 |
| `103001010E27AD00` | 2025-03-04 | WV02 | 0.49 | 1 |
| `103001010E80EA00` | 2025-03-06 | WV02 | 0.51-0.52 | 6 |
| `103001010F543300` | 2025-03-09 | WV02 | 0.47 | 12 |
| `103001010FC3A800` | 2025-03-09 | WV02 | 0.54 | 3 |
| `10400100A615E200` | 2025-03-12 | WV03 | 0.31 | 1 |
| `10500100412C0A00` | 2025-03-15 | GE01 | 0.47-0.48 | 12 |
| `10400100A3945000` | 2025-03-18 | WV03 | 0.35-0.36 | 4 |
| `103001010F5F2A00` | 2025-03-20 | WV02 | 0.48 | 12 |
| `103001010FCDBB00` | 2025-03-23 | WV02 | 0.53 | 10 |
| `1030010110872E00` | 2025-03-23 | WV02 | 0.54-0.56 | 4 |
| `10500100415E6E00` | 2025-03-26 | GE01 | 0.46-0.47 | 12 |
| `103001011065E700` | 2025-03-28 | WV02 | 0.52 | 12 |
| `10300101109AA200` | 2025-03-29 | WV02 | 0.55 | 1 |
| `10400100A4699C00` | 2025-03-30 | WV03 | 0.37 | 4 |
| `10300101108FC600` | 2025-03-31 | WV02 | 0.49-0.50 | 10 |
| `1030010110C88400` | 2025-03-31 | WV02 | 0.48 | 6 |
| `103001011008D900` | 2025-04-03 | WV02 | 0.49 | 8 |
| `1030010110B24A00` | 2025-04-03 | WV02 | 0.48-0.49 | 14 |

4 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (166 of 200).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/earthquake-myanmar-march-2025/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Earthquake-Myanmar-March-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
