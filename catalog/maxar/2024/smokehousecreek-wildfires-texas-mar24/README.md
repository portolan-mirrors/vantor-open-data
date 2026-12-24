# Smokehouse Creek Wildfires 2024, Maxar Open Data

The Smokehouse Creek Fire started on February 26, 2024 and has grown to be the largest wildfire in the history of the state of Texas. It has burned more than one million acres of land and is only 37% contained as of March 5, 2024.

This collection holds 782 STAC items from 16 satellite acquisitions, captured between 2021-07-31 and 2024-03-04 by WV02 (518), GE01 (264). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100C33E2200` | 2021-07-31 | WV02 | 0.47 | 64 |
| `10300100C6D49600` | 2021-09-23 | WV02 | 0.53-0.54 | 44 |
| `105001002E402600` | 2022-08-25 | GE01 | 0.41-0.45 | 64 |
| `105001002F299F00` | 2022-10-03 | GE01 | 0.50-0.51 | 21 |
| `10300100DD72CA00` | 2022-12-18 | WV02 | 0.50 | 44 |
| `10300100E8336F00` | 2023-06-16 | WV02 | 0.50-0.51 | 77 |
| `10300100E8599F00` | 2023-06-16 | WV02 | 0.52-0.58 | 70 |
| `10300100EBB7D100` | 2023-08-01 | WV02 | 0.54-0.55 | 96 |
| `10300100EB27F000` | 2023-08-04 | WV02 | 0.54 | 22 |
| `1050010036C23400` | 2023-10-13 | GE01 | 0.45-0.46 | 23 |
| `10300100EE932C00` | 2023-10-17 | WV02 | 0.50-0.51 | 90 |
| `10300100EF6AD700` | 2023-11-08 | WV02 | 0.54 | 5 |
| `10300100F6038B00` | 2024-03-01 | WV02 | 0.50 | 6 |
| `1050010039531300` | 2024-03-01 | GE01 | 0.43-0.48 | 68 |
| `1050010039625500` | 2024-03-04 | GE01 | 0.43-0.47 | 52 |
| `1050010039625600` | 2024-03-04 | GE01 | 0.42 | 36 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/smokehousecreek-wildfires-texas-mar24/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `SmokeHouseCreek-Wildfires-Texas-Mar24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
