# Venezuela Earthquake Jun 2026, Vantor Open Data

Two earthquakes struck Venezuela a minute apart, collapsing buildings around the capital city of Caracas. Hundreds were killed with the death toll expected to rise as search parties work through the rubble.

This collection holds 48 STAC items from 48 satellite acquisitions, captured between 2025-11-03 and 2026-06-30 by LG05 (11), WV02 (9), LG06 (8), LG01 (4), LG04 (4), WV03 (4), GE01 (3), LG02 (3), LG03 (2). The publisher labels 38 as `post`-event and 10 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B130001101BE2A00` | 2025-11-03 | LG03 | 0.37 | pre |
| `B130001101BF9600` | 2025-11-04 | LG03 | 0.35 | pre |
| `B110001100029010` | 2026-01-31 | LG01 | 0.37 | pre |
| `B1400011000BDF10` | 2026-02-09 | LG04 | 0.47 | pre |
| `B150001101008110` | 2026-03-19 | LG05 | 0.42 | pre |
| `B150001101015C10` | 2026-03-20 | LG05 | 0.43 | pre |
| `B160001100FD1910` | 2026-03-20 | LG06 | 0.45 | pre |
| `B160001100FF4510` | 2026-03-21 | LG06 | 0.45 | pre |
| `B120001100513B10` | 2026-04-07 | LG02 | 0.48 | pre |
| `10400100B979DD00` | 2026-05-31 | WV03 | 0.33 | pre |
| `B110001100BB2210` | 2026-06-25 | LG01 | 0.35 | post |
| `B110001100BB2310` | 2026-06-25 | LG01 | 0.34 | post |
| `B110001100BB2510` | 2026-06-25 | LG01 | 0.46 | post |
| `B16000110179D310` | 2026-06-25 | LG06 | 0.53 | post |
| `B16000110179D410` | 2026-06-25 | LG06 | 0.49 | post |
| `B040001100074D10` | 2026-06-26 | WV03 | 0.32 | post |
| `B040001100075510` | 2026-06-26 | WV03 | 0.35 | post |
| `B040001100075610` | 2026-06-26 | WV03 | 0.38 | post |
| `B1600011017A8610` | 2026-06-26 | LG06 | 0.38 | post |
| `B0300011000DF210` | 2026-06-27 | WV02 | 0.62 | post |
| `B0300011000DF410` | 2026-06-27 | WV02 | 0.64 | post |
| `B0300011000DF510` | 2026-06-27 | WV02 | 0.67 | post |
| `B0300011000DF610` | 2026-06-27 | WV02 | 0.86 | post |
| `B0300011000DFB10` | 2026-06-27 | WV02 | 0.94 | post |
| `B0300011000DFC10` | 2026-06-27 | WV02 | 0.95 | post |

23 more acquisitions are in `items.parquet` (group by `catalog_id`).

The publisher dates the event 2026-06-24; 10 of the 48 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/venezuela-earthquake-jun-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Venezuela-Earthquake-Jun-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
