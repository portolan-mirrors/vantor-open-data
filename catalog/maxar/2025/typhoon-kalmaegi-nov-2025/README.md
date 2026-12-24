# Typhoons Kalmaegi and Fung-wong November 2025, Maxar Open Data

Typhoon Kalmaegi made landfall in the Philippines on November 4 and caused serious damage to the Cebu City area, killing hundreds and displacing thousands. It then continued westwards causing more death and destruction in Vietnam. It was then followed by Typhoon Fung-wong which took a northern path, causing flooding and damage in Manila and surrounds.

This collection holds 1,420 STAC items from 31 satellite acquisitions, captured between 2025-03-04 and 2025-11-14 by WV01 (542), WV03 (501), WV02 (298), GE01 (79). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10400100A1616C00` | 2025-03-04 | WV03 | 0.36 | 16 |
| `102001011B156F00` | 2025-11-09 | WV01 | 0.58-0.59 | 26 |
| `102001011C2A2400` | 2025-11-09 | WV01 | 0.54-0.56 | 25 |
| `103001011E5A8900` | 2025-11-09 | WV02 | 0.69-0.70 | 28 |
| `10400100B11A5F00` | 2025-11-09 | WV03 | 0.50-0.52 | 198 |
| `1050010045253300` | 2025-11-09 | GE01 | 0.54-0.62 | 79 |
| `10400100AE552200` | 2025-11-10 | WV03 | 0.35 | 61 |
| `102001011A1E0700` | 2025-11-11 | WV01 | 0.79-0.84 | 63 |
| `102001011B093000` | 2025-11-11 | WV01 | 0.85-0.93 | 74 |
| `102001011B166800` | 2025-11-11 | WV01 | 0.85-0.91 | 71 |
| `103001011D6CBE00` | 2025-11-11 | WV02 | 0.47 | 12 |
| `103001011E066900` | 2025-11-11 | WV02 | 0.46 | 16 |
| `10400100B29F1700` | 2025-11-11 | WV03 | 0.50-0.51 | 42 |
| `1020010118801100` | 2025-11-12 | WV01 | 0.52-0.53 | 79 |
| `102001011BBE5900` | 2025-11-12 | WV01 | 0.52-0.53 | 28 |
| `102001011BC24E00` | 2025-11-12 | WV01 | 0.56-0.59 | 83 |
| `102001011C520500` | 2025-11-12 | WV01 | 0.68-0.72 | 33 |
| `102001011C980300` | 2025-11-12 | WV01 | 0.56-0.57 | 25 |
| `102001011CCD0600` | 2025-11-12 | WV01 | 0.74-0.76 | 35 |
| `103001011E2AD300` | 2025-11-12 | WV02 | 0.61-0.63 | 42 |
| `103001011F77CA00` | 2025-11-12 | WV02 | 0.79-0.82 | 62 |
| `103001011F901300` | 2025-11-12 | WV02 | 0.67-0.70 | 33 |
| `10400100AF087800` | 2025-11-12 | WV03 | 0.47-0.48 | 24 |
| `10400100AF491A00` | 2025-11-12 | WV03 | 0.36-0.37 | 48 |
| `10400100AF49D500` | 2025-11-12 | WV03 | 0.55-0.57 | 28 |

6 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (878 of 1,420).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/typhoon-kalmaegi-nov-2025/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Typhoon-Kalmaegi-Nov-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
