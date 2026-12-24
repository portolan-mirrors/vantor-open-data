# Nigeria Flooding May 2025, Maxar Open Data

Heavy rainfall caused severe flooding in the town of Mockwa, Nigeria. Initial reports estimate 200 dead, 1000 possibly missing, and thousands of homes destroyed.

This collection holds 18 STAC items from 2 satellite acquisitions, captured between 2023-10-09 and 2025-06-02 by GE01 (18). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1050010036AF0F00` | 2023-10-09 | GE01 | 0.41-0.42 | 9 |
| `1050010042BCF300` | 2025-06-02 | GE01 | 0.53-0.54 | 9 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/nigeria-flooding-may-2025/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Nigeria-Flooding-May-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
