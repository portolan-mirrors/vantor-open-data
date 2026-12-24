# Mount Semeru Eruption 2021, Maxar Open Data

On December 4, 2021, Mount Semeru volcano erupted on Java Island, Indonesia. Semeru, the tallest mountain on Java, spewed ash that blanketed nearby villages and sent people fleeing in panic. The eruption destroyed buildings and severed a bridge connecting two areas in the nearby district of Lumajang, with the city of Malang. As of December 7, the Indonesian disaster agency said the death toll rose to 34, with up to 27 missing. The volcano erupted again on Monday, December 6, and Indonesia's Center for Volcanology and Geological Hazard Mitigation warned of continued seismic activity.

This collection holds 284 STAC items from 7 satellite acquisitions, captured between 2019-05-18 and 2021-12-11 by GE01 (152), WV02 (132). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10500100164C2D00` | 2019-05-18 | GE01 | 0.50-0.51 | 78 |
| `1050010019B44B00` | 2019-11-15 | GE01 | 0.44-0.45 | 36 |
| `10300100C2996600` | 2021-07-12 | WV02 | 0.56-0.59 | 45 |
| `10300100CA7F9E00` | 2021-12-08 | WV02 | 0.56-0.57 | 31 |
| `1050010028AC8900` | 2021-12-10 | GE01 | 0.63-0.66 | 38 |
| `10300100CA894800` | 2021-12-11 | WV02 | 0.46-0.47 | 28 |
| `10300100CA966300` | 2021-12-11 | WV02 | 0.47 | 28 |

Every item has `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `ms_analytic`, `pan_analytic`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `visual`, `water-mask`, `water-mask-raster`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/volcano-indonesia21/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `volcano-indonesia21` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
