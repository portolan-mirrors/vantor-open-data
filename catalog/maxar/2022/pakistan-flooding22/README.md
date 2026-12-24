# Pakistan Flooding 2022, Maxar Open Data

Torrential rains and flash floods have killed more than 300 people and injured hundreds in Pakistan. In Karachi, home to more than 16 million people, extreme weather has left many neighborhoods in knee-deep water, leaving roads impassable and vehicles submerged. Changing weather patterns and heavy monsoon rains have been increasingly harder to predict, leading to the loss of billions of rupees in the commercial sectors.

This collection holds 2,549 STAC items from 63 satellite acquisitions, captured between 2019-11-29 and 2022-10-11 by WV02 (858), WV01 (783), WV03 (603), GE01 (305). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010055A5E300` | 2019-11-29 | WV03 | 0.36 | 19 |
| `1040010056061500` | 2019-12-23 | WV03 | 0.39 | 10 |
| `104001005981D000` | 2020-03-09 | WV03 | 0.38 | 12 |
| `104001005C7F6800` | 2020-06-17 | WV03 | 0.37 | 16 |
| `10400100658CED00` | 2021-01-13 | WV03 | 0.36 | 9 |
| `10300100CD5BB300` | 2022-01-23 | WV02 | 0.53-0.55 | 26 |
| `10300100D0172B00` | 2022-03-24 | WV02 | 0.47 | 9 |
| `1040010073509D00` | 2022-03-26 | WV03 | 0.34 | 27 |
| `10300100CFA70700` | 2022-03-29 | WV02 | 0.53 | 36 |
| `10300100D13F6500` | 2022-03-29 | WV02 | 0.54-0.58 | 45 |
| `1040010075532700` | 2022-04-21 | WV03 | 0.37-0.39 | 15 |
| `10300100D22AF400` | 2022-04-25 | WV02 | 0.56-0.58 | 30 |
| `105001002B614B00` | 2022-04-26 | GE01 | 0.41 | 24 |
| `1040010076369100` | 2022-04-28 | WV03 | 0.36-0.37 | 40 |
| `105001002B70AB00` | 2022-04-29 | GE01 | 0.47-0.50 | 39 |
| `10300100D24B1100` | 2022-05-25 | WV02 | 0.51-0.52 | 15 |
| `10300100D432C700` | 2022-06-05 | WV02 | 0.55 | 6 |
| `10300100D404DA00` | 2022-06-24 | WV02 | 0.60-0.62 | 45 |
| `10300100D5339F00` | 2022-06-24 | WV02 | 0.54-0.57 | 27 |
| `105001002D832D00` | 2022-07-28 | GE01 | 0.50-0.52 | 21 |
| `10300100D6CECB00` | 2022-08-01 | WV02 | 0.53 | 6 |
| `10300100D7A78E00` | 2022-08-06 | WV02 | 0.59-0.66 | 66 |
| `10300100D820C400` | 2022-08-06 | WV02 | 0.70-0.80 | 104 |
| `10300100D8484400` | 2022-08-06 | WV02 | 0.80-0.85 | 103 |
| `10300100D861DD00` | 2022-08-06 | WV02 | 0.65-0.67 | 29 |

38 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (1,766 of 2,549).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/pakistan-flooding22/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `pakistan-flooding22` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
