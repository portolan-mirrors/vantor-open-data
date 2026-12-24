# Spokane Washington Wildfire Aug 2026, Vantor Open Data

On August 1, 2026, a wildfire started outside of Spokane, Washington. Driven by high winds, the fire quickly grew and within 24 hours had caused 65,000 people to be evacuated and destroyed approximately 700 structures.

This collection holds 9 STAC items from 9 satellite acquisitions, captured between 2026-06-23 and 2026-08-08 by GE01 (2), LG01 (2), LG02 (2), WV03 (2), WV02 (1). The publisher labels 7 as `post`-event and 2 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B040001100002410` | 2026-06-23 | WV03 | 0.35 | pre |
| `B040001100002710` | 2026-06-23 | WV03 | 0.37 | pre |
| `B0500011003DB010` | 2026-08-03 | GE01 | 0.48 | post |
| `B110001100F60310` | 2026-08-04 | LG01 | 0.41 | post |
| `B110001100F63410` | 2026-08-04 | LG01 | 0.39 | post |
| `B050001100414A10` | 2026-08-05 | GE01 | 0.56 | post |
| `B0300011008F4310` | 2026-08-06 | WV02 | 0.58 | post |
| `B120001100FCD710` | 2026-08-08 | LG02 | 0.36 | post |
| `B120001100FCD810` | 2026-08-08 | LG02 | 0.35 | post |

The publisher dates the event 2026-08-01; 2 of the 9 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/spokane-washington-wildfire-aug-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Spokane-Washington-Wildfire-Aug-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
