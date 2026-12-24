# Japan Earthquake Jan 2024, Maxar Open Data

Maxar Open Data Program imagery released for the event `Japan-Earthquake-Jan-2024`. The publisher gives no description of this event.

This collection holds 242 STAC items from 11 satellite acquisitions, captured between 2023-08-29 and 2024-01-02 by WV02 (200), WV01 (18), WV03 (15), GE01 (9). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001008A509B00` | 2023-08-29 | WV03 | 0.33 | 9 |
| `104001008D76A900` | 2023-10-18 | WV03 | 0.33 | 6 |
| `10300100EF06B400` | 2023-11-09 | WV02 | 0.57-0.58 | 9 |
| `1050010038321E00` | 2023-12-30 | GE01 | 0.42-0.43 | 9 |
| `10200100E6723900` | 2024-01-02 | WV01 | 0.68-0.70 | 9 |
| `10200100E6D1C700` | 2024-01-02 | WV01 | 0.73-0.75 | 9 |
| `10300100F2BE1300` | 2024-01-02 | WV02 | 0.54-0.57 | 41 |
| `10300100F304AA00` | 2024-01-02 | WV02 | 0.51-0.52 | 48 |
| `10300100F316CD00` | 2024-01-02 | WV02 | 0.53-0.54 | 41 |
| `10300100F33B2600` | 2024-01-02 | WV02 | 0.85-0.92 | 45 |
| `10300100F3753600` | 2024-01-02 | WV02 | 0.50-0.51 | 16 |

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (224 of 242).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/japan-earthquake-jan-2024/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Japan-Earthquake-Jan-2024` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
