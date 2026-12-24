# Nepal Earthquake 2023, Maxar Open Data

Nepal experienced a significant 5.6 magnitude earthquake within its mountainous northwestern regions. Infrastructure in the affected areas suffered major damage, causing over 150 deaths.

This collection holds 697 STAC items from 8 satellite acquisitions, captured between 2014-12-04 and 2023-11-09 by WV02 (697). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001003B39FB00` | 2014-12-04 | WV02 | 0.50 | 9 |
| `10300100EF116000` | 2023-11-08 | WV02 | 0.72-0.74 | 33 |
| `10300100EF530C00` | 2023-11-09 | WV02 | 0.79-0.85 | 127 |
| `10300100F0347800` | 2023-11-09 | WV02 | 0.71-0.83 | 123 |
| `10300100F0446700` | 2023-11-09 | WV02 | 0.58-0.59 | 90 |
| `10300100F0515300` | 2023-11-09 | WV02 | 0.63-0.72 | 113 |
| `10300100F0921000` | 2023-11-09 | WV02 | 0.62-0.64 | 94 |
| `10300100F0D1BA00` | 2023-11-09 | WV02 | 0.58-0.63 | 108 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. Not every item has `cloud-mask` (90 of 697), `cloud-mask-raster` (90 of 697), `cloud-shadow-mask` (90 of 697), `healthy-vegetation-mask` (90 of 697), `healthy-vegetation-mask-raster` (90 of 697), `ms-saturation-mask` (90 of 697), `ms-saturation-mask-raster` (90 of 697), `pan-flare-mask` (90 of 697), `pan-flare-mask-raster` (90 of 697), `terrain-shadow-mask` (90 of 697), `terrain-shadow-mask-raster` (90 of 697), `water-mask` (90 of 697), `water-mask-raster` (90 of 697).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/nepal-earthquake-nov-2023/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Nepal-Earthquake-Nov-2023` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
