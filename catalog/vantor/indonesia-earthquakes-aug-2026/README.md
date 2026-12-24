# Indonesia Earthquakes Aug 2026, Vantor Open Data

A M7.7 earthquake centered north of the island of Flores in Indonesia struck on Aug 15th. It was followed by several powerful aftershocks. The resulting tsunami caused minor flooding. Thousands were displaced due to structural collapse of homes and buildings, and the death toll three days later was nearing 100.

This collection holds 48 STAC items from 48 satellite acquisitions, captured between 2025-08-11 and 2026-08-28 by WV03 (10), LG03 (9), WV02 (9), LG05 (5), LG01 (4), LG02 (4), LG04 (3), GE01 (2), LG06 (2). The publisher labels 42 as `post`-event and 6 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `103001011748BA00` | 2025-08-11 | WV02 | 0.63 | pre |
| `103001012628F900` | 2026-04-12 | WV02 | 0.49 | pre |
| `10400100B90B7700` | 2026-06-01 | WV03 | 0.37 | pre |
| `10300101297FF100` | 2026-06-05 | WV02 | 0.55 | pre |
| `1030010129CB7B00` | 2026-06-05 | WV02 | 0.50 | pre |
| `B1100011009D1610` | 2026-06-06 | LG01 | 0.37 | pre |
| `B140001100F3E110` | 2026-08-18 | LG04 | 0.59 | post |
| `B1200011010AC310` | 2026-08-19 | LG02 | 0.57 | post |
| `B1100011010C7E10` | 2026-08-21 | LG01 | 0.36 | post |
| `B1100011010C9710` | 2026-08-21 | LG01 | 0.35 | post |
| `B150001101CDA510` | 2026-08-21 | LG05 | 0.36 | post |
| `B150001101CDBF10` | 2026-08-21 | LG05 | 0.34 | post |
| `B030001100BE1D10` | 2026-08-22 | WV02 | 0.51 | post |
| `B030001100BE1F10` | 2026-08-22 | WV02 | 0.54 | post |
| `B030001100BE2210` | 2026-08-22 | WV02 | 0.51 | post |
| `B0400011007EEC10` | 2026-08-22 | WV03 | 0.34 | post |
| `B0400011007EED10` | 2026-08-22 | WV03 | 0.32 | post |
| `B13000110106A510` | 2026-08-22 | LG03 | 0.36 | post |
| `B13000110106DF10` | 2026-08-22 | LG03 | 0.36 | post |
| `B140001100F9B410` | 2026-08-22 | LG04 | 0.35 | post |
| `B04000110080F510` | 2026-08-23 | WV03 | 0.33 | post |
| `B130001101088010` | 2026-08-23 | LG03 | 0.33 | post |
| `B130001101088310` | 2026-08-23 | LG03 | 0.36 | post |
| `B140001100FB4410` | 2026-08-23 | LG04 | 0.36 | post |
| `B050001100601110` | 2026-08-24 | GE01 | 0.61 | post |

23 more acquisitions are in `items.parquet` (group by `catalog_id`).

The publisher dates the event 2026-08-14; 6 of the 48 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/indonesia-earthquakes-aug-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Indonesia-Earthquakes-Aug-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
