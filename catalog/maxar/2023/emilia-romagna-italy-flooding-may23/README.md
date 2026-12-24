# Emilia Romagna Italy Flooding 2023, Maxar Open Data

Severe flooding in Italy's Emilia-Romagna region has forced the evacuation of more than 20,000 residents after two days of torrential rain. More than 14 rivers crested their banks forcing people to climb onto the roofs of buildings and homes, awaiting rescue. Dozens of cities and towns have been submerged and thousands of landslides have occurred in what has been called the worst floods to affect Italy in a century. Up to 27,000 people have been left without power according to the Italian distributor of electricity and gas.

This collection holds 245 STAC items from 11 satellite acquisitions, captured between 2015-05-28 and 2023-05-23 by GE01 (154), WV02 (73), WV03 (18). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1050410012C31100` | 2015-05-28 | GE01 | 0.49-0.50 | 14 |
| `1040010030544E00` | 2017-08-08 | WV03 | 0.34 | 4 |
| `103005009DF96A00` | 2020-04-16 | WV02 | 0.47 | 14 |
| `10300100BF164000` | 2021-05-20 | WV02 | 0.57-0.58 | 10 |
| `10300100C48E0A00` | 2021-08-20 | WV02 | 0.50 | 15 |
| `10300100C5C14E00` | 2021-08-26 | WV02 | 0.52 | 5 |
| `104005003ADC5C00` | 2021-10-29 | WV03 | 0.37-0.38 | 14 |
| `10300500CCF8B300` | 2022-05-21 | WV02 | 0.50 | 17 |
| `1050010032B2A600` | 2023-04-06 | GE01 | 0.44-0.45 | 20 |
| `10300500DDF89E00` | 2023-04-23 | WV02 | 0.54 | 12 |
| `1050010033C95B00` | 2023-05-23 | GE01 | 0.55-0.68 | 120 |

Every item has `ms_analytic`, `pan_analytic`, `visual`. Not every item has `data-mask` (244 of 245), `cloud-mask` (1 of 245), `cloud-mask-raster` (1 of 245), `cloud-shadow-mask` (1 of 245).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/emilia-romagna-italy-flooding-may23/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Emilia-Romagna-Italy-flooding-may23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
