# Yellowstone Flooding 2022, Maxar Open Data

On June 13 Yellowstone National Park experienced a 500-year flood event. Approximately 9 inches of rain fell in the following 24 hours, causing flooding, mudslides, and road damage.

This collection holds 280 STAC items from 5 satellite acquisitions, captured between 2022-06-15 and 2022-06-18 by WV02 (250), GE01 (30). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100D4769200` | 2022-06-15 | WV02 | 0.48 | 25 |
| `10300100D5B65A00` | 2022-06-15 | WV02 | 0.56 | 27 |
| `105001002C8C5600` | 2022-06-16 | GE01 | 0.44-0.46 | 30 |
| `10300100D4AFA800` | 2022-06-18 | WV02 | 0.50-0.51 | 106 |
| `10300100D51B8C00` | 2022-06-18 | WV02 | 0.49-0.50 | 92 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/yellowstone-flooding22/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `yellowstone-flooding22` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
