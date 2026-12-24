# Hurricane Melissa October 2025, Maxar Open Data

Hurricane Melissa, the strongest tropical cyclone of 2025 to date, reached category 5 intensity and caused flooding and wind damage across the Caribbean.

This collection holds 8,469 STAC items from 134 satellite acquisitions, captured between 2022-10-13 and 2025-11-09 by WV02 (4410), WV03 (1887), WV01 (1426), GE01 (746). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001007D5F5100` | 2022-10-13 | WV03 | 0.32 | 100 |
| `104001008238F900` | 2023-02-22 | WV03 | 0.31-0.32 | 18 |
| `10400100825D5400` | 2023-03-06 | WV03 | 0.34 | 24 |
| `104001008A874300` | 2023-08-13 | WV03 | 0.34 | 16 |
| `104001008DAD2900` | 2023-10-15 | WV03 | 0.32-0.33 | 26 |
| `104001008CB62200` | 2023-10-28 | WV03 | 0.36 | 18 |
| `104001008C6E8B00` | 2023-11-03 | WV03 | 0.32 | 24 |
| `104001008FCDEC00` | 2024-01-11 | WV03 | 0.38 | 27 |
| `1040010093CDE200` | 2024-03-21 | WV03 | 0.33 | 16 |
| `10400100972CEF00` | 2024-06-25 | WV03 | 0.32 | 16 |
| `1040010097D85100` | 2024-06-30 | WV03 | 0.38 | 67 |
| `1040010099735300` | 2024-07-20 | WV03 | 0.38-0.39 | 16 |
| `10400100980A4B00` | 2024-07-21 | WV03 | 0.33 | 16 |
| `104001009C1BF800` | 2024-08-09 | WV03 | 0.31 | 16 |
| `104001009D840B00` | 2024-08-15 | WV03 | 0.37 | 16 |
| `104001009C5DE300` | 2024-09-20 | WV03 | 0.36-0.37 | 19 |
| `104001109DBCE400` | 2024-10-14 | WV03 | 0.36 | 18 |
| `104001009EB89B00` | 2024-11-02 | WV03 | 0.36 | 19 |
| `10400100A309BF00` | 2025-02-03 | WV03 | 0.34-0.35 | 19 |
| `10400100A268FD00` | 2025-02-16 | WV03 | 0.35-0.36 | 20 |
| `10400100A2552200` | 2025-03-06 | WV03 | 0.32 | 15 |
| `10400100A3750100` | 2025-04-06 | WV03 | 0.34 | 17 |
| `10400100AEBB2300` | 2025-10-20 | WV03 | 0.33-0.34 | 16 |
| `103001011C343100` | 2025-10-23 | WV02 | 0.57-0.58 | 59 |
| `103001011D441E00` | 2025-10-29 | WV02 | 0.68-0.73 | 80 |

109 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (7,043 of 8,469).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/hurricane-melissa-oct-2025/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Hurricane-Melissa-Oct-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
