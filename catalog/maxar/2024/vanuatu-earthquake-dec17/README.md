# Vanuatu Earthquake 2024, Maxar Open Data

A magnitude 7.3 earthquake off the coast of Vanuatu rocked the Pacific island nation, causing landslides and widespread structural damage.

This collection holds 18 STAC items from 6 satellite acquisitions, captured between 2024-09-21 and 2024-12-02 by WV02 (15), WV03 (2), GE01 (1). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1030010105395900` | 2024-09-21 | WV02 | 0.48-0.49 | 4 |
| `1030010105CED800` | 2024-10-02 | WV02 | 0.50 | 1 |
| `105001003E2D2500` | 2024-10-08 | GE01 | 0.45 | 1 |
| `1030010107D6DD00` | 2024-10-19 | WV02 | 0.50 | 9 |
| `104001009CD41800` | 2024-11-10 | WV03 | 0.37 | 2 |
| `1030010109153D00` | 2024-12-02 | WV02 | 0.55 | 1 |

Every item has `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/vanuatu-earthquake-dec17/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Vanuatu-Earthquake-Dec17` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
