# North India Floods 2023, Maxar Open Data

On October 4, 2023 a sudden cloudburst rainstorm caused the glacial South Lhonak lake in Sikkim, India to breach, flooding the Teesta river region. Severe flooding has caused over 70 deaths with at least 100 people still missing.

This collection holds 51 STAC items from 6 satellite acquisitions, captured between 2022-03-07 and 2023-10-06 by WV02 (30), WV03 (12), GE01 (9). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100CE36CE00` | 2022-03-07 | WV02 | 0.56-0.57 | 6 |
| `10300100CE8D0400` | 2022-03-07 | WV02 | 0.49 | 9 |
| `10300100CF621C00` | 2022-03-07 | WV02 | 0.46 | 6 |
| `1040010073381800` | 2022-03-14 | WV03 | 0.37 | 12 |
| `10300100E34B4D00` | 2023-02-07 | WV02 | 0.58 | 9 |
| `1050010036A0EC00` | 2023-10-06 | GE01 | 0.49 | 9 |

Every item has `ms_analytic`, `pan_analytic`, `visual`. Not every item has `data-mask` (33 of 51), `cloud-mask` (18 of 51), `cloud-mask-raster` (18 of 51), `cloud-shadow-mask` (18 of 51).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/india-floods-oct-2023/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `India-Floods-Oct-2023` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
