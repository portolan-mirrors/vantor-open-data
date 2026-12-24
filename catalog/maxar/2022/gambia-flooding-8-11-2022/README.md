# Gambia flooding 8-11-2022, Maxar Open Data

Maxar Open Data Program imagery released for the event `Gambia-flooding-8-11-2022`. The publisher gives no description of this event.

This collection holds 80 STAC items from 6 satellite acquisitions, captured between 2022-03-15 and 2022-08-13 by WV03 (56), WV02 (18), GE01 (6). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100CFC9A500` | 2022-03-15 | WV02 | 0.47 | 18 |
| `1040010073D77D00` | 2022-03-15 | WV03 | 0.39 | 10 |
| `105001002BD68F00` | 2022-05-19 | GE01 | 0.51-0.52 | 6 |
| `104001007A565700` | 2022-08-13 | WV03 | 0.39-0.40 | 18 |
| `104001007B1A7600` | 2022-08-13 | WV03 | 0.50-0.52 | 8 |
| `104001007C806A00` | 2022-08-13 | WV03 | 0.47-0.48 | 20 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/gambia-flooding-8-11-2022/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Gambia-flooding-8-11-2022` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
