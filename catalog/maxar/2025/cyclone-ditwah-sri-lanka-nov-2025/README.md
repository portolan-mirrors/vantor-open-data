# Cyclone Ditwah Sri Lanka November 2025, Maxar Open Data

Cyclone Ditwah caused severe flooding in Sri Lanka, affecting nearly 1 million residents. Hundreds are reported missing or dead. The rainfall also triggered multiple fatal landslides.

This collection holds 433 STAC items from 8 satellite acquisitions, captured between 2025-01-17 and 2025-12-05 by WV02 (152), WV01 (148), WV03 (90), GE01 (43). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001010C195B00` | 2025-01-17 | WV02 | 0.47-0.49 | 76 |
| `103001010C477F00` | 2025-01-17 | WV02 | 0.47 | 76 |
| `10400100B06C8A00` | 2025-11-30 | WV03 | 0.37-0.38 | 16 |
| `10400100B1570400` | 2025-11-30 | WV03 | 0.36 | 20 |
| `10400100AFC26500` | 2025-12-01 | WV03 | 0.37 | 54 |
| `1050010045765700` | 2025-12-01 | GE01 | 0.43-0.44 | 23 |
| `105001004581DC00` | 2025-12-04 | GE01 | 0.44-0.45 | 20 |
| `102001011D2F3500` | 2025-12-05 | WV01 | 0.69-0.79 | 148 |

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (285 of 433).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/cyclone-ditwah-sri-lanka-nov-2025/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Cyclone-Ditwah-Sri-Lanka-Nov-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
