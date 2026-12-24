# Texas Flooding July 2025, Maxar Open Data

Beginning July 4th, 2025, several days of heavy rain caused the Guadalupe River in Kerr County, Texas (USA) to rise nearly 30 feet. As of July 9th over one hundred people were confirmed to have drowned in the flood and hundreds are still missing.

This collection holds 124 STAC items from 4 satellite acquisitions, captured between 2025-07-08 and 2025-07-09 by WV02 (79), GE01 (45). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1030010116430E00` | 2025-07-08 | WV02 | 0.58-0.59 | 23 |
| `10300101172CC800` | 2025-07-08 | WV02 | 0.61-0.62 | 25 |
| `10300101175C9900` | 2025-07-09 | WV02 | 0.64-0.66 | 31 |
| `1050010043672D00` | 2025-07-09 | GE01 | 0.48 | 45 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/texas-flooding-july-2025/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Texas-Flooding-July-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
