# Cyclone Emnati 2022, Maxar Open Data

Tropical Cyclone Emnati made landfall onto Madagascar on February 22, 2022, inundating a country already soaked by Cyclone Basrati two week prior. Flooding and high winds damaged roads and buildings, displacing 44,000 people.

This collection holds 794 STAC items from 6 satellite acquisitions, captured between 2020-08-11 and 2022-02-28 by GE01 (482), WV02 (259), WV03 (53). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001001F17C100` | 2020-08-11 | GE01 | 0.50-0.52 | 125 |
| `10300100C1AAE600` | 2021-06-30 | WV02 | 0.49-0.55 | 130 |
| `1040010068610000` | 2021-06-30 | WV03 | 0.39-0.40 | 53 |
| `10300100C2D81700` | 2021-07-11 | WV02 | 0.55-0.58 | 129 |
| `10500100289B7E00` | 2021-12-05 | GE01 | 0.50-0.51 | 174 |
| `105001002A31C400` | 2022-02-28 | GE01 | 0.49-0.52 | 183 |

Every item has `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `ms_analytic`, `pan_analytic`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `visual`, `water-mask`, `water-mask-raster`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/cyclone-emnati22/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `cyclone-emnati22` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
