# Libya Floods 2023, Maxar Open Data

Thousands of people are reported to have died and at least 10,000 more are missing in Libya after a devastating Mediterranean storm burst dams, triggering flash floods that swept away buildings and wiped out as much as a quarter of the eastern coastal city of Derna. The death toll is likely to be much higher once emergency crews are able to access the entire area. As of Tuesday, September 12, 2023, more than 40,000 have been displaced.

This collection holds 186 STAC items from 15 satellite acquisitions, captured between 2023-01-22 and 2023-09-22 by GE01 (100), WV02 (53), WV03 (33). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300500D8F96700` | 2023-01-22 | WV02 | 0.47 | 6 |
| `1050050058DEA900` | 2023-06-23 | GE01 | 0.51-0.52 | 14 |
| `1050050059DEBF00` | 2023-06-29 | GE01 | 0.42 | 7 |
| `105005005ADE7C00` | 2023-07-01 | GE01 | 0.46-0.47 | 25 |
| `1040010087AB7E00` | 2023-08-01 | WV03 | 0.32-0.33 | 9 |
| `10300100EC0F0E00` | 2023-08-20 | WV02 | 0.51 | 15 |
| `1050050064DEAB00` | 2023-08-30 | GE01 | 0.50-0.51 | 6 |
| `10500100363D0900` | 2023-09-13 | GE01 | 0.42 | 20 |
| `10500100363D0A00` | 2023-09-13 | GE01 | 0.42 | 16 |
| `10300100ED0AD100` | 2023-09-14 | WV02 | 0.49 | 8 |
| `10300100EDD79100` | 2023-09-14 | WV02 | 0.50 | 12 |
| `104001008B282A00` | 2023-09-15 | WV03 | 0.37-0.38 | 12 |
| `10500100364AF200` | 2023-09-16 | GE01 | 0.43-0.44 | 12 |
| `104001008BAC6F00` | 2023-09-20 | WV03 | 0.36-0.37 | 12 |
| `10300100ED044500` | 2023-09-22 | WV02 | 0.47 | 12 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/libya-floods-sept-2023/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Libya-Floods-Sept-2023` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
