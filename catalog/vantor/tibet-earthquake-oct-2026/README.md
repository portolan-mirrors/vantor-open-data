# Tibet Earthquake Oct 2026, Vantor Open Data

On October 22nd 2026 a 7.0 earthquake struck the northern part of Nagqu, part of the Tibet Autonomous Region in Southwestern China. At least 16 people were killed and 76 others were injured.

This collection holds 6 STAC items from 6 satellite acquisitions, captured between 2026-10-07 and 2026-11-05 by LG06 (2), LG01 (1), LG03 (1), LG05 (1), WV03 (1). The publisher labels 5 as `post`-event and 1 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B150001102071810` | 2026-10-07 | LG05 | 0.46 | pre |
| `B040001101034010` | 2026-10-28 | WV03 | 0.31 | post |
| `B13000110169DA10` | 2026-10-28 | LG03 | 0.62 | post |
| `B1600011028DCE10` | 2026-10-30 | LG06 | 0.43 | post |
| `B160001102901710` | 2026-11-01 | LG06 | 0.37 | post |
| `B110001101732410` | 2026-11-05 | LG01 | 0.41 | post |

The publisher dates the event 2026-10-22; 1 of the 6 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/tibet-earthquake-oct-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Tibet-Earthquake-Oct-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
