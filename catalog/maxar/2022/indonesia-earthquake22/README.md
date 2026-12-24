# Indonesia Earthquake22 2022, Maxar Open Data

Maxar Open Data Program imagery released for the event `Indonesia-Earthquake22`. The publisher gives no description of this event.

This collection holds 124 STAC items from 8 satellite acquisitions, captured between 2021-07-04 and 2022-11-28 by WV02 (97), WV03 (15), GE01 (12). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001006B084C00` | 2021-07-04 | WV03 | 0.37 | 15 |
| `10300100C5655B00` | 2021-09-09 | WV02 | 0.46 | 4 |
| `10300100C912CA00` | 2021-11-27 | WV02 | 0.57-0.58 | 15 |
| `10300100CB626A00` | 2022-01-04 | WV02 | 0.54-0.55 | 22 |
| `105001002EA2FA00` | 2022-09-14 | GE01 | 0.52 | 12 |
| `10300100DE5CCF00` | 2022-11-23 | WV02 | 0.79-0.80 | 18 |
| `10300100DD6AE200` | 2022-11-28 | WV02 | 0.86-0.90 | 25 |
| `10300100DE2DD700` | 2022-11-28 | WV02 | 0.50 | 13 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/indonesia-earthquake22/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Indonesia-Earthquake22` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
