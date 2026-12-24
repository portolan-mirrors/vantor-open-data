# Bordeaux France Wildfire July 2026, Vantor Open Data

Around July 23rd,a wildfire started outside of Bordeaux, France. The fire spread to become the largest wildfire to date in the country's history. Approximately 250,000 people were evacuated.

This collection holds 8 STAC items from 8 satellite acquisitions, captured between 2025-06-28 and 2026-08-02 by LG06 (3), LG04 (2), LG01 (1), LG03 (1), LG05 (1). The publisher labels 3 as `post`-event and 5 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B110002101F01500` | 2025-06-28 | LG01 | 0.49 | pre |
| `B13000110028C410` | 2026-03-04 | LG03 | 0.34 | pre |
| `B1400011003A5A10` | 2026-03-20 | LG04 | 0.35 | pre |
| `B140001100C98210` | 2026-07-11 | LG04 | 0.35 | pre |
| `B1600011019EED10` | 2026-07-21 | LG06 | 0.40 | pre |
| `B160001101B07110` | 2026-08-01 | LG06 | 0.38 | post |
| `B160001101B0A210` | 2026-08-01 | LG06 | 0.42 | post |
| `B150002101AF5610` | 2026-08-02 | LG05 | 0.38 | post |

The publisher dates the event 2026-07-23; 5 of the 8 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/bordeaux-france-wildfire-july-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Bordeaux-France-Wildfire-July-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
