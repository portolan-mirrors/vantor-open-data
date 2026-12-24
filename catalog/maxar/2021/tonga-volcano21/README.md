# Tonga Volcano 2021, Maxar Open Data

Scientists are calling the eruption of an underwater volcano the biggest recorded anywhere on the planet in more than 30 years. Tonga's Hunga-Tonga-Hunga-Haa'pai volcano erupted on Saturday, January 15, 2022, with a huge plume of ash, gas and steam that spewed up to 13 miles into the atmosphere. The mushroom-like cloud covered the entire South Pacific Island kingdom and the tsunami that coastal areas experienced was frightening for many but rose 3 feet (80 centimeters), allowing most to escape. Communications to the island has been difficult with the local government stating there was damage to underwater fiber optic cables, cutting off most communications to the outside world.

This collection holds 339 STAC items from 10 satellite acquisitions, captured between 2021-03-27 and 2022-01-18 by WV02 (188), WV03 (100), GE01 (51). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100BC131900` | 2021-03-27 | WV02 | 0.57 | 25 |
| `10300100CCD4E100` | 2022-01-14 | WV02 | 0.52-0.54 | 20 |
| `10500100295B2900` | 2022-01-15 | GE01 | 0.78-0.81 | 51 |
| `10300100CB08B200` | 2022-01-17 | WV02 | 0.51 | 20 |
| `10300100CB37CA00` | 2022-01-17 | WV02 | 0.54-0.55 | 85 |
| `10300100CC09BB00` | 2022-01-17 | WV02 | 0.52 | 18 |
| `10300100CDADC400` | 2022-01-17 | WV02 | 0.51 | 20 |
| `10400100718A2000` | 2022-01-18 | WV03 | 0.42-0.43 | 37 |
| `1040010071C26C00` | 2022-01-18 | WV03 | 0.40-0.41 | 28 |
| `1040010072C90800` | 2022-01-18 | WV03 | 0.40-0.42 | 35 |

Every item has `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `ms_analytic`, `pan_analytic`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `visual`, `water-mask`, `water-mask-raster`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/tonga-volcano21/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `tonga-volcano21` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
