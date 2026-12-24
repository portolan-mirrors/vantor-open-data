# Kentucky Flooding 2022, Maxar Open Data

Extreme flooding in Kentucky has washed away roads, destroyed up to 50 bridges and swept away entire homes, displacing thousands of people. As of August 1, 2022, 30 people have been confirmed dead, with those number expected to rise as hundreds are currently unaccounted for. In a press conference, Kentucky Gov. Andy Beshear said more than 600 people have been rescued by aircraft and boat since the flooding began. More rain is expected in the area, further complicating emergency response efforts.

This collection holds 185 STAC items from 10 satellite acquisitions, captured between 2021-07-03 and 2022-08-07 by WV02 (107), GE01 (78). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100C12A9500` | 2021-07-03 | WV02 | 0.55-0.56 | 24 |
| `10300100CA830A00` | 2021-12-16 | WV02 | 0.54-0.55 | 24 |
| `1050010028C48D00` | 2021-12-16 | GE01 | 0.41-0.43 | 27 |
| `10300100D42A5600` | 2022-06-18 | WV02 | 0.69-0.70 | 8 |
| `10300100D5B58B00` | 2022-06-23 | WV02 | 0.71-0.73 | 23 |
| `10300100D5BC3800` | 2022-06-23 | WV02 | 0.68-0.69 | 14 |
| `105001002D912700` | 2022-07-30 | GE01 | 0.70-0.72 | 11 |
| `105001002DA58500` | 2022-08-03 | GE01 | 0.71-0.72 | 25 |
| `105001002DAB2F00` | 2022-08-04 | GE01 | 0.45-0.46 | 15 |
| `10300100D8629B00` | 2022-08-07 | WV02 | 0.81-0.83 | 14 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/kentucky-flooding-7-29-2022/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `kentucky-flooding-7-29-2022` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
