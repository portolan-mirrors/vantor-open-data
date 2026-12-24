# Hurricane Ian 9-26-2022, Maxar Open Data

Maxar Open Data Program imagery released for the event `Hurricane-Ian-9-26-2022`. The publisher gives no description of this event.

This collection holds 4,207 STAC items from 89 satellite acquisitions, captured between 2021-04-29 and 2022-10-08 by WV02 (2126), WV03 (776), WV01 (714), GE01 (591). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10200100B0214600` | 2021-04-29 | WV01 | 0.86-0.93 | 115 |
| `10200100B0344500` | 2021-05-02 | WV01 | 0.58-0.60 | 63 |
| `10200100B01E7400` | 2021-05-07 | WV01 | 0.76-0.85 | 61 |
| `105001002591D500` | 2021-07-10 | GE01 | 0.49-0.51 | 21 |
| `10200100B5D89900` | 2021-08-17 | WV01 | 0.50 | 20 |
| `10500100274A7C00` | 2021-09-24 | GE01 | 0.48-0.51 | 38 |
| `105001002757D500` | 2021-09-27 | GE01 | 0.41-0.42 | 49 |
| `1050010028AE6C00` | 2021-12-10 | GE01 | 0.46-0.47 | 6 |
| `1050010028B99200` | 2021-12-13 | GE01 | 0.46-0.49 | 18 |
| `10200100BC21AC00` | 2021-12-18 | WV01 | 0.51-0.53 | 90 |
| `10300100CBCC2400` | 2021-12-22 | WV02 | 0.54-0.55 | 60 |
| `105001002908EA00` | 2021-12-24 | GE01 | 0.45-0.49 | 32 |
| `10300100CB5B9E00` | 2021-12-27 | WV02 | 0.46 | 20 |
| `10300100CCC6CD00` | 2022-01-12 | WV02 | 0.52-0.53 | 49 |
| `10300100CCA6AB00` | 2022-01-18 | WV02 | 0.55 | 18 |
| `10400100703E5500` | 2022-01-21 | WV03 | 0.56-0.58 | 35 |
| `1040010072528400` | 2022-01-30 | WV03 | 0.37-0.39 | 104 |
| `1050010029A68300` | 2022-02-03 | GE01 | 0.42-0.44 | 30 |
| `10300100CD936D00` | 2022-02-14 | WV02 | 0.47-0.48 | 14 |
| `10300100CE603100` | 2022-02-14 | WV02 | 0.51-0.52 | 34 |
| `105001002A0D5C00` | 2022-02-19 | GE01 | 0.48-0.51 | 15 |
| `10200100C0DA0700` | 2022-02-24 | WV01 | 0.53-0.54 | 64 |
| `105001002A491800` | 2022-03-05 | GE01 | 0.42-0.44 | 23 |
| `105001002A491900` | 2022-03-05 | GE01 | 0.45-0.49 | 39 |
| `1040010075B43400` | 2022-03-07 | WV03 | 0.41-0.42 | 41 |

64 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (3,493 of 4,207).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/hurricane-ian-9-26-2022/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Hurricane-Ian-9-26-2022` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
