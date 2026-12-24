# Nepal Flooding 2024, Maxar Open Data

The 2024 monsoon season caused destructive flooding in Nepal, with a late September storm delivering nearly a foot of rain to the capital city of Kathmandu. Hundreds are dead or missing and thousands of buildings were destroyed.

This collection holds 533 STAC items from 17 satellite acquisitions, captured between 2022-03-26 and 2024-10-06 by WV01 (253), WV02 (190), WV03 (50), GE01 (40). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100D0939200` | 2022-03-26 | WV02 | 0.58-0.59 | 39 |
| `10200100C45E6A00` | 2022-05-25 | WV01 | 0.59-0.61 | 40 |
| `104001007E549C00` | 2022-11-22 | WV03 | 0.37 | 15 |
| `10300100E30B3400` | 2023-03-28 | WV02 | 0.58-0.59 | 36 |
| `1040010085132700` | 2023-04-04 | WV03 | 0.32 | 15 |
| `10200100D7BBA500` | 2023-05-09 | WV01 | 0.53-0.55 | 52 |
| `10300100F2BCCF00` | 2024-01-13 | WV02 | 0.55-0.56 | 20 |
| `10300100F5AB8000` | 2024-01-13 | WV02 | 0.56-0.57 | 10 |
| `10200100EC671A00` | 2024-04-25 | WV01 | 0.51 | 40 |
| `10200100EDC41500` | 2024-04-25 | WV01 | 0.49-0.50 | 40 |
| `10200100EDC72A00` | 2024-04-25 | WV01 | 0.62-0.64 | 41 |
| `10200100EFADC400` | 2024-04-25 | WV01 | 0.55-0.59 | 40 |
| `1040010095519A00` | 2024-04-25 | WV03 | 0.33 | 20 |
| `10300100FC189500` | 2024-05-29 | WV02 | 0.55-0.57 | 45 |
| `10300100FC47D100` | 2024-06-04 | WV02 | 0.50-0.51 | 40 |
| `105001003E1F0500` | 2024-10-06 | GE01 | 0.71-0.75 | 25 |
| `105001003E1F0600` | 2024-10-06 | GE01 | 0.53-0.55 | 15 |

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (280 of 533).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/nepal-floods-sept-2024/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Nepal-Floods-Sept-2024` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
