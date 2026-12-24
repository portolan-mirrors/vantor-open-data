# Cyclone Chido 2024, Maxar Open Data

As it approached the Mozambique Channel, Cyclone Chido intensified to record strength leaving a path of devastation as it crossed over the island of Mayotte. It also caused flooding and damages as it passed by Madagascar and made landfall on the coast of Mozambique.

This collection holds 118 STAC items from 29 satellite acquisitions, captured between 2024-05-23 and 2025-01-01 by WV02 (57), WV03 (48), GE01 (13). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100FB783900` | 2024-05-23 | WV02 | 0.55 | 1 |
| `10300100FBCF0200` | 2024-05-23 | WV02 | 0.50-0.51 | 4 |
| `10300100FCA98200` | 2024-05-23 | WV02 | 0.49 | 4 |
| `105001003B734D00` | 2024-06-04 | GE01 | 0.49 | 5 |
| `10300100FD45EF00` | 2024-06-06 | WV02 | 0.59 | 5 |
| `104001009713BA00` | 2024-06-11 | WV03 | 0.37 | 4 |
| `1040010096411F00` | 2024-06-16 | WV03 | 0.34 | 8 |
| `10300100FAB49300` | 2024-06-17 | WV02 | 0.47 | 1 |
| `10300100FD270C00` | 2024-06-20 | WV02 | 0.57-0.58 | 3 |
| `1040010099BADE00` | 2024-06-22 | WV03 | 0.36-0.37 | 7 |
| `1040010097231700` | 2024-06-23 | WV03 | 0.37 | 3 |
| `1040010098764700` | 2024-06-29 | WV03 | 0.32 | 5 |
| `10400100987A4A00` | 2024-06-29 | WV03 | 0.35 | 6 |
| `105001003C07F000` | 2024-06-29 | GE01 | 0.41 | 8 |
| `10300100FC931700` | 2024-07-01 | WV02 | 0.54-0.55 | 4 |
| `10300100FD302500` | 2024-07-12 | WV02 | 0.53 | 1 |
| `10300100FEAEBC00` | 2024-07-12 | WV02 | 0.58 | 1 |
| `1040010099B49500` | 2024-07-19 | WV03 | 0.39 | 2 |
| `104001009ABAB800` | 2024-07-19 | WV03 | 0.31 | 4 |
| `104001009BD3C900` | 2024-09-01 | WV03 | 0.35 | 1 |
| `104001009990E600` | 2024-09-13 | WV03 | 0.39 | 2 |
| `104001009B1D0C00` | 2024-09-13 | WV03 | 0.35 | 2 |
| `1030010109005A00` | 2024-11-22 | WV02 | 0.55 | 1 |
| `1030010109A55E00` | 2024-11-22 | WV02 | 0.65 | 1 |
| `103001010A3A8400` | 2024-12-14 | WV02 | 0.57-0.58 | 13 |

4 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. Not every item has `cloud-mask` (100 of 118), `cloud-mask-raster` (100 of 118), `cloud-shadow-mask` (100 of 118).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/cyclone-chido-dec15/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Cyclone-Chido-Dec15` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
