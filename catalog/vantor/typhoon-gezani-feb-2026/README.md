# Typhoon Gezani Feb 2026, Vantor Open Data

Cyclone Gezani made landfall on February 10, 2026 near the city of Toamasina, Madagascar. Early estimates have 75% of buildings destroyed.

This collection holds 8 STAC items from 8 satellite acquisitions, captured between 2025-04-09 and 2026-02-15 by LG05 (2), LG02 (1), LG03 (1), LG04 (1), LG06 (1), WV02 (1), WV03 (1). The publisher labels 3 as `post`-event and 5 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10400100A4305600` | 2025-04-09 | WV03 | 0.38 | pre |
| `B120001102F60700` | 2026-01-04 | LG02 | 0.36 | pre |
| `B150001101A36400` | 2026-01-04 | LG05 | 0.36 | pre |
| `B150001101B05900` | 2026-01-16 | LG05 | 0.35 | pre |
| `B13000110002C910` | 2026-02-02 | LG03 | 0.35 | pre |
| `B160001100D2AF10` | 2026-02-08 | LG06 | 0.34 | post |
| `1030010122291A00` | 2026-02-12 | WV02 | 0.81 | post |
| `B140001100103610` | 2026-02-15 | LG04 | 0.48 | post |

Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/typhoon-gezani-feb-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Typhoon-Gezani-Feb-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
