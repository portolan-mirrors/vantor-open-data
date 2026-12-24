# Hurricane Milton 2024, Maxar Open Data

Less than two weeks after Hurricane Helene, Hurrican Milton formed in the Gulf of Mexico and grew to a Category 5 storm. Though it weakened to Category 3 before making landfall in Florida, it still killed 28 people and caused 30b USD in damages.

This collection holds 1,066 STAC items from 15 satellite acquisitions, captured between 2023-11-04 and 2024-10-10 by WV02 (422), GE01 (368), WV03 (276). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100EF2D2500` | 2023-11-04 | WV02 | 0.51-0.53 | 164 |
| `1040010092953300` | 2024-02-01 | WV03 | 0.37-0.39 | 99 |
| `10300100F58F2200` | 2024-02-02 | WV02 | 0.54-0.56 | 110 |
| `1050010038B82300` | 2024-02-03 | GE01 | 0.43-0.45 | 103 |
| `1050010038C4D000` | 2024-02-06 | GE01 | 0.43-0.45 | 32 |
| `1050010038C4D100` | 2024-02-06 | GE01 | 0.41 | 31 |
| `1050010038C4D200` | 2024-02-06 | GE01 | 0.42-0.44 | 35 |
| `1050010038C4D300` | 2024-02-06 | GE01 | 0.46-0.50 | 39 |
| `10300100F54C6000` | 2024-02-08 | WV02 | 0.56-0.57 | 42 |
| `1040010097D1F500` | 2024-06-03 | WV03 | 0.37-0.38 | 53 |
| `1030010106B32D00` | 2024-10-10 | WV02 | 0.60-0.68 | 106 |
| `104001009C4AC400` | 2024-10-10 | WV03 | 0.35-0.37 | 46 |
| `104001009C902400` | 2024-10-10 | WV03 | 0.35-0.36 | 37 |
| `104001009CA31F00` | 2024-10-10 | WV03 | 0.37 | 41 |
| `105001003E362500` | 2024-10-10 | GE01 | 0.62-0.76 | 128 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. Not every item has `cloud-mask` (708 of 1,066), `cloud-mask-raster` (708 of 1,066), `cloud-shadow-mask` (708 of 1,066), `healthy-vegetation-mask` (708 of 1,066), `healthy-vegetation-mask-raster` (708 of 1,066), `ms-saturation-mask` (708 of 1,066), `ms-saturation-mask-raster` (708 of 1,066), `pan-flare-mask` (708 of 1,066), `pan-flare-mask-raster` (708 of 1,066), `terrain-shadow-mask` (708 of 1,066), `terrain-shadow-mask-raster` (708 of 1,066), `water-mask` (708 of 1,066), `water-mask-raster` (708 of 1,066).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/hurricanemilton-oct24/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `HurricaneMilton-Oct24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
