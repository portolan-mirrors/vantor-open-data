# Colombia Earthquake Aug 2026, Vantor Open Data

A 7.4 magnitude earthquake struck Colombia on August 10, 2026. The epicenter was near San José del Palmar and shaking was felt as far away as Ecuador and Panama. The death toll was in the hundreds a day later with thousands still missing.

This collection holds 23 STAC items from 23 satellite acquisitions, captured between 2026-07-16 and 2026-09-13 by WV02 (7), LG01 (5), GE01 (3), WV03 (3), LG03 (2), LG04 (2), LG05 (1). The publisher labels 19 as `post`-event and 4 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B0300011004DF110` | 2026-07-16 | WV02 | 0.73 | pre |
| `B0300011004DF310` | 2026-07-16 | WV02 | 0.73 | pre |
| `B1500011019C7E10` | 2026-07-21 | LG05 | 0.57 | pre |
| `B0300011007CD410` | 2026-07-31 | WV02 | 0.81 | pre |
| `B050001100497810` | 2026-08-10 | GE01 | 0.72 | post |
| `B0300011009E4B10` | 2026-08-11 | WV02 | 0.56 | post |
| `B0300011009E4D10` | 2026-08-11 | WV02 | 0.66 | post |
| `B0400011006AFC10` | 2026-08-11 | WV03 | 0.38 | post |
| `B0400011006AFD10` | 2026-08-11 | WV03 | 0.35 | post |
| `B030001100A12710` | 2026-08-12 | WV02 | 0.69 | post |
| `B0400011006CDE10` | 2026-08-12 | WV03 | 0.52 | post |
| `B11000110100E710` | 2026-08-12 | LG01 | 0.35 | post |
| `B11000110100E810` | 2026-08-12 | LG01 | 0.45 | post |
| `B0500011004EF210` | 2026-08-13 | GE01 | 0.74 | post |
| `B110001101025510` | 2026-08-13 | LG01 | 0.47 | post |
| `B110001101025710` | 2026-08-13 | LG01 | 0.45 | post |
| `B140001100EE0910` | 2026-08-13 | LG04 | 0.58 | post |
| `B130001100FA3F10` | 2026-08-15 | LG03 | 0.52 | post |
| `B130001100FA4010` | 2026-08-15 | LG03 | 0.54 | post |
| `B050001100598210` | 2026-08-19 | GE01 | 0.48 | post |
| `B1100011010A6410` | 2026-08-19 | LG01 | 0.37 | post |
| `B1400011010F1510` | 2026-09-03 | LG04 | 0.34 | post |
| `B030001100FF9510` | 2026-09-13 | WV02 | 0.50 | post |

The publisher dates the event 2026-08-10; 4 of the 23 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/colombia-earthquake-aug-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Colombia-Earthquake-Aug-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
