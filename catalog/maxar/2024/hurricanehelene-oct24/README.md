# Hurricane Helene 2024, Maxar Open Data

Hurricane Helene made landfall in the Big Bend area of the Florida Gulf Coast as a Category 4 storm late in the evening of September 26, 2024. Helene caused significant impacts across a large portion of the Southeast U.S., especially around the southern Appalachians.

This collection holds 651 STAC items from 42 satellite acquisitions, captured between 2019-11-09 and 2024-10-06 by WV02 (385), WV03 (222), GE01 (44). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001009D035500` | 2019-11-09 | WV02 | 0.58-0.59 | 14 |
| `103001009D337C00` | 2019-11-09 | WV02 | 0.55-0.56 | 12 |
| `10300100A12E7B00` | 2020-02-09 | WV02 | 0.52 | 8 |
| `10300100CB675700` | 2022-01-07 | WV02 | 0.57 | 6 |
| `105001002B3D7E00` | 2022-04-18 | GE01 | 0.49-0.50 | 12 |
| `1040010077B81A00` | 2022-04-23 | WV03 | 0.31-0.32 | 12 |
| `10300100E5C9D100` | 2023-04-18 | WV02 | 0.57 | 24 |
| `1040010084CB6D00` | 2023-04-24 | WV03 | 0.32 | 18 |
| `10300100EC9AE400` | 2023-09-08 | WV02 | 0.48 | 9 |
| `10300100EDADE200` | 2023-09-08 | WV02 | 0.48 | 6 |
| `104001008A726E00` | 2023-11-19 | WV03 | 0.35-0.36 | 9 |
| `104001008D1B6800` | 2023-11-19 | WV03 | 0.33 | 5 |
| `10300100F09C4900` | 2023-11-29 | WV02 | 0.58-0.59 | 30 |
| `104001009035CC00` | 2024-02-03 | WV03 | 0.35-0.36 | 6 |
| `105001003A08F100` | 2024-03-29 | GE01 | 0.47-0.49 | 9 |
| `10400100976D6C00` | 2024-07-05 | WV03 | 0.32-0.33 | 9 |
| `10300101020A5400` | 2024-08-02 | WV02 | 0.53-0.54 | 21 |
| `105001003DB33100` | 2024-09-22 | GE01 | 0.48 | 8 |
| `1030010105AA2600` | 2024-09-27 | WV02 | 0.73-0.74 | 9 |
| `104001009B6E9600` | 2024-09-30 | WV03 | 0.39 | 9 |
| `104001009DA43500` | 2024-09-30 | WV03 | 0.47 | 9 |
| `10300101052E5D00` | 2024-10-02 | WV02 | 0.49-0.50 | 10 |
| `1030010106042100` | 2024-10-02 | WV02 | 0.70-0.74 | 36 |
| `10300101062F6300` | 2024-10-02 | WV02 | 0.48-0.49 | 15 |
| `103001010684C000` | 2024-10-02 | WV02 | 0.47-0.48 | 6 |

17 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `ms_analytic`, `pan_analytic`, `visual`. Not every item has `cloud-mask` (530 of 651), `cloud-mask-raster` (530 of 651), `cloud-shadow-mask` (530 of 651), `data-mask` (445 of 651), `water-mask` (324 of 651), `water-mask-raster` (324 of 651).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/hurricanehelene-oct24/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `HurricaneHelene-Oct24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
