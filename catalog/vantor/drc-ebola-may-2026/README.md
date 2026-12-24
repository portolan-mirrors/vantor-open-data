# DRC Ebola May 2026, Vantor Open Data

A new epidemic of Ebola was reported in the Ituri Province of the Democratic Republic of the Congo (DRC) in May 2026. By the end of the month over 200 people had died from the disease.

This collection holds 27 STAC items from 27 satellite acquisitions, captured between 2025-06-25 and 2026-11-04 by WV03 (8), LG01 (4), WV02 (4), LG02 (3), LG04 (3), LG03 (2), LG06 (2), LG05 (1). The publisher labels 9 as `post`-event and 18 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10400100A9296B00` | 2025-06-25 | WV03 | 0.34 | pre |
| `B140001101EE6600` | 2025-11-19 | LG04 | 0.36 | pre |
| `B110001102C59B00` | 2025-11-23 | LG01 | 0.37 | pre |
| `B16000110143CE00` | 2025-11-27 | LG06 | 0.37 | pre |
| `10400100B24B2600` | 2026-01-26 | WV03 | 0.32 | pre |
| `10400100B3851600` | 2026-01-26 | WV03 | 0.32 | pre |
| `10400100B394EB00` | 2026-01-26 | WV03 | 0.31 | pre |
| `B120001103163E00` | 2026-01-29 | LG02 | 0.35 | pre |
| `10400100B28D7200` | 2026-02-27 | WV03 | 0.37 | post |
| `10400100B5961400` | 2026-02-27 | WV03 | 0.32 | post |
| `B12000110021E310` | 2026-02-27 | LG02 | 0.37 | post |
| `B1100011002E4A10` | 2026-03-09 | LG01 | 0.37 | post |
| `10400100B4483A00` | 2026-03-29 | WV03 | 0.34 | pre |
| `10400100B7045B00` | 2026-03-29 | WV03 | 0.37 | pre |
| `10300101253EF900` | 2026-04-13 | WV02 | 0.50 | pre |
| `B130001100551B10` | 2026-04-13 | LG03 | 0.35 | pre |
| `B1500011013FC910` | 2026-05-06 | LG05 | 0.37 | pre |
| `B1400011008A0910` | 2026-05-22 | LG04 | 0.36 | pre |
| `B1100011008C4C10` | 2026-05-25 | LG01 | 0.35 | pre |
| `1030010129740200` | 2026-05-26 | WV02 | 0.51 | pre |
| `1030010129A7DF00` | 2026-05-26 | WV02 | 0.57 | pre |
| `1030010129B21800` | 2026-05-26 | WV02 | 0.54 | pre |
| `B120001100A11810` | 2026-06-08 | LG02 | 0.37 | post |
| `B140001100FEB610` | 2026-08-25 | LG04 | 0.35 | post |
| `B1100011011C1410` | 2026-09-01 | LG01 | 0.34 | post |

2 more acquisitions are in `items.parquet` (group by `catalog_id`).

The publisher dates the event 2026-04-24; 16 of the 27 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/drc-ebola-may-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `DRC-Ebola-May-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
