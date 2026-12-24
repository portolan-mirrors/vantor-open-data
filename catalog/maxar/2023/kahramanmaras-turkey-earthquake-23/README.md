# Turkey and Syria Earthquake 2023, Maxar Open Data

A devastating magnitude 7.8 earthquake struck the Turkish province of Kahramanmaras, approximately 23 kilometers east of Nurdagi in the Gaziantep province near the Syrian border, at 4:17 a.m. local time on Monday, February 6, 2023, followed by a 7.5 magnitude aftershock nine hours later. More than 6,000 people have died in Turkey and Syria, and tens of thousands of people have been injured. Those numbers are expected to increase as search and rescue activities continue. At least 13 million people in the region have been impacted by the earthquake and aftershock. Turkey's president declared a three-month state of emergency in the 10 provinces hardest hit by the earthquake.

This collection holds 2,115 STAC items from 76 satellite acquisitions, captured between 2021-02-28 and 2023-03-11 by WV02 (1615), WV03 (436), GE01 (58), WV01 (6). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010067C49900` | 2021-02-28 | WV03 | 0.39 | 12 |
| `10200100B5C3A800` | 2021-08-17 | WV01 | 0.52 | 6 |
| `104001006D138700` | 2021-08-18 | WV03 | 0.36 | 4 |
| `10500500F0DD9700` | 2021-09-09 | GE01 | 0.49-0.50 | 9 |
| `10300500BFF94800` | 2021-09-27 | WV02 | 0.59-0.60 | 12 |
| `10300500BFF94C00` | 2021-09-27 | WV02 | 0.51 | 4 |
| `10300500BFF95000` | 2021-09-27 | WV02 | 0.57-0.58 | 17 |
| `1040010077137900` | 2022-06-18 | WV03 | 0.37-0.38 | 12 |
| `10300100D6740900` | 2022-07-20 | WV02 | 0.56-0.57 | 14 |
| `10300100D6789800` | 2022-07-20 | WV02 | 0.55 | 8 |
| `10300100D797E100` | 2022-07-26 | WV02 | 0.54 | 4 |
| `10300100D76F1300` | 2022-08-05 | WV02 | 0.58 | 8 |
| `10300100DB913300` | 2022-10-10 | WV02 | 0.51-0.52 | 9 |
| `104001007DAE2D00` | 2022-10-17 | WV03 | 0.35-0.36 | 4 |
| `104001007E564300` | 2022-10-17 | WV03 | 0.36 | 6 |
| `10300100DC08C900` | 2022-10-31 | WV02 | 0.57 | 9 |
| `10300100DD62DB00` | 2022-12-16 | WV02 | 0.57-0.58 | 13 |
| `10300100DF6BFE00` | 2022-12-22 | WV02 | 0.50-0.51 | 9 |
| `10300100DF069700` | 2022-12-27 | WV02 | 0.50 | 4 |
| `10300100E0287700` | 2022-12-27 | WV02 | 0.49-0.50 | 14 |
| `10300100DF1DB000` | 2023-01-02 | WV02 | 0.52-0.53 | 12 |
| `10300100DFA9DD00` | 2023-01-02 | WV02 | 0.55 | 9 |
| `104001008058CD00` | 2023-01-07 | WV03 | 0.37 | 7 |
| `10300500D8F90C00` | 2023-01-18 | WV02 | 0.47 | 4 |
| `10300100E1700300` | 2023-01-26 | WV02 | 0.65-0.66 | 9 |

51 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `visual`. Not every item has `pan_analytic` (2,096 of 2,115), `ms_analytic` (2,090 of 2,115), `building-centroids` (19 of 2,115), `building-footprints` (19 of 2,115), `cloud-mask` (19 of 2,115), `cloud-mask-raster` (19 of 2,115), `cloud-shadow-mask` (19 of 2,115).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/kahramanmaras-turkey-earthquake-23/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Kahramanmaras-turkey-earthquake-23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
