# Morocco Earthquake 2023, Maxar Open Data

A strong magnitude 6.8 earthquake struck Morocco at 11:11 p.m. local time on Friday, September 8, 2023. The epicenter was located in the High Atlas mountain range, 72 kilometers southwest of Marrakech, a city of more than 840,000 people. More than 300,000 people in Marrakech and the surrounding region were impacted by the quake, and the area nearest to the Atlas Mountains were hardest hit, with some towns completely destroyed. As of Sunday, September 10, the media reported more than 2,100 people have been killed and 2,400 injured, with numbers expected to rise.

This collection holds 8,724 STAC items from 238 satellite acquisitions, captured between 2010-06-02 and 2023-09-11 by WV03 (4626), WV02 (2830), GE01 (1028), WV04 (240). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1030050003F8D200` | 2010-06-02 | WV02 | 0.48 | 28 |
| `1030010006CA6400` | 2010-08-26 | WV02 | 0.48-0.49 | 103 |
| `103001000DA1E700` | 2011-08-26 | WV02 | 0.47-0.50 | 40 |
| `103001001A7CAE00` | 2012-08-29 | WV02 | 0.48 | 43 |
| `10300100295F5E00` | 2013-11-12 | WV02 | 0.47-0.48 | 120 |
| `103001003B299500` | 2014-12-16 | WV02 | 0.47-0.48 | 104 |
| `103001003B745200` | 2014-12-16 | WV02 | 0.47-0.48 | 111 |
| `1040010006B2B200` | 2015-01-08 | WV03 | 0.31-0.32 | 93 |
| `1050410012230300` | 2015-02-01 | GE01 | 0.47-0.49 | 16 |
| `1030010053894200` | 2016-04-17 | WV02 | 0.47-0.48 | 74 |
| `1050010007D50700` | 2017-01-20 | GE01 | 0.43-0.49 | 119 |
| `10400100300A1900` | 2017-08-25 | WV03 | 0.34 | 41 |
| `1030010076672300` | 2017-12-15 | WV02 | 0.49-0.50 | 117 |
| `104001003659B000` | 2017-12-28 | WV03 | 0.37-0.38 | 30 |
| `1040010037027600` | 2018-01-03 | WV03 | 0.34-0.35 | 16 |
| `1040010037542B00` | 2018-01-03 | WV03 | 0.37-0.38 | 16 |
| `104001003E687200` | 2018-06-28 | WV03 | 0.36 | 20 |
| `104001003F7B9A00` | 2018-07-17 | WV03 | 0.36-0.38 | 97 |
| `10400100406FA800` | 2018-07-23 | WV03 | 0.33-0.34 | 66 |
| `1040010040D30400` | 2018-07-23 | WV03 | 0.34-0.39 | 71 |
| `104001003FAD9700` | 2018-07-29 | WV03 | 0.36 | 65 |
| `103001008244DA00` | 2018-08-09 | WV02 | 0.47-0.48 | 91 |
| `1030010083A10700` | 2018-08-09 | WV02 | 0.48-0.49 | 96 |
| `10400100405FEB00` | 2018-08-17 | WV03 | 0.34 | 96 |
| `69ba0f63-4e24-41b8-bdac-7de80adc868c-inv` | 2018-08-20 | WV04 | 0.39-0.40 | 35 |

213 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/morocco-earthquake-sept-2023/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Morocco-Earthquake-Sept-2023` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
