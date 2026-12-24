# Mexico Hurricane Simon Oct 2026, Vantor Open Data

On October 10th Hurrican Simon had reached category 4 intensity and was tracking northwest to reach the west coast of Mexico. Damage and flooding are expected with authorities urging affected ares to rush to complete preparations to protect life and property.

This collection holds 31 STAC items from 31 satellite acquisitions, captured between 2026-10-10 and 2026-10-24 by LG03 (8), LG02 (7), LG04 (4), WV02 (4), WV03 (3), LG01 (2), LG05 (2), GE01 (1). The publisher labels 31 as `post`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B1100011014C9310` | 2026-10-10 | LG01 | 0.40 | post |
| `B130001101414210` | 2026-10-10 | LG03 | 0.38 | post |
| `B130001101414710` | 2026-10-10 | LG03 | 0.50 | post |
| `B030001101503B10` | 2026-10-12 | WV02 | 0.52 | post |
| `B030001101503C10` | 2026-10-12 | WV02 | 0.82 | post |
| `B0500011009C4110` | 2026-10-13 | GE01 | 0.74 | post |
| `B120001101505310` | 2026-10-13 | LG02 | 0.40 | post |
| `B120001101505410` | 2026-10-13 | LG02 | 0.62 | post |
| `B120001101505510` | 2026-10-13 | LG02 | 0.50 | post |
| `B120001101505610` | 2026-10-13 | LG02 | 0.60 | post |
| `B120001101516210` | 2026-10-14 | LG02 | 0.45 | post |
| `B120001101516310` | 2026-10-14 | LG02 | 0.38 | post |
| `B130001101475110` | 2026-10-14 | LG03 | 0.34 | post |
| `B130001101475210` | 2026-10-14 | LG03 | 0.34 | post |
| `B130001101475310` | 2026-10-14 | LG03 | 0.34 | post |
| `B130001101475410` | 2026-10-14 | LG03 | 0.34 | post |
| `B030001101583910` | 2026-10-15 | WV02 | 0.73 | post |
| `B040001100DEDE10` | 2026-10-15 | WV03 | 0.32 | post |
| `B13000110148A310` | 2026-10-15 | LG03 | 0.50 | post |
| `B150001102120110` | 2026-10-15 | LG05 | 0.56 | post |
| `B040001100E0ED10` | 2026-10-16 | WV03 | 0.36 | post |
| `B040001100E0F910` | 2026-10-16 | WV03 | 0.54 | post |
| `B150001102133110` | 2026-10-16 | LG05 | 0.39 | post |
| `B12000110156B210` | 2026-10-19 | LG02 | 0.39 | post |
| `B140001101427C10` | 2026-10-19 | LG04 | 0.35 | post |

6 more acquisitions are in `items.parquet` (group by `catalog_id`).

The publisher dates the event 2026-10-11; 3 of the 31 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/mexico-hurricane-simon-oct-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Mexico-Hurricane-Simon-Oct-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
