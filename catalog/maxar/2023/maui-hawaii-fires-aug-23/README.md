# Maui Fires 2023, Maxar Open Data

A series of grassland wildfires driven by high winds broke out on the Hawaiian island of Hawaii on August 8, 2023. The fires spread to the town of Lahaina, killing at least 97 people and leaving at least 31 others missing.

This collection holds 123 STAC items from 5 satellite acquisitions, captured between 2023-08-09 and 2023-08-12 by WV02 (63), GE01 (60). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100EB592000` | 2023-08-09 | WV02 | 0.73-0.75 | 37 |
| `10503F0006FE4B00` | 2023-08-09 | GE01 | 0.74-0.76 | 44 |
| `10300100EB15FF00` | 2023-08-12 | WV02 | 0.52-0.53 | 14 |
| `10300100EC8B7900` | 2023-08-12 | WV02 | 0.54 | 12 |
| `105001003590C300` | 2023-08-12 | GE01 | 0.49-0.51 | 16 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/maui-hawaii-fires-aug-23/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Maui-Hawaii-fires-Aug-23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
