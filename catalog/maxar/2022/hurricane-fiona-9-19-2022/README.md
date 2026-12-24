# Hurricane Fiona 9-19-2022, Maxar Open Data

Maxar Open Data Program imagery released for the event `Hurricane-Fiona-9-19-2022`. The publisher gives no description of this event.

This collection holds 274 STAC items from 16 satellite acquisitions, captured between 2022-02-07 and 2022-09-29 by GE01 (139), WV03 (99), WV01 (24), WV02 (12). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010073586A00` | 2022-02-07 | WV03 | 0.39 | 23 |
| `10400100735AA800` | 2022-02-12 | WV03 | 0.34-0.35 | 23 |
| `10400100739AD300` | 2022-02-12 | WV03 | 0.36-0.37 | 15 |
| `105001002BD72900` | 2022-05-19 | GE01 | 0.49 | 10 |
| `105001002C5F6600` | 2022-06-07 | GE01 | 0.48 | 13 |
| `10300100D7C2AD00` | 2022-08-03 | WV02 | 0.50-0.51 | 12 |
| `104001007B2A1300` | 2022-09-21 | WV03 | 0.31 | 9 |
| `104001007A2F5600` | 2022-09-22 | WV03 | 0.55-0.56 | 9 |
| `105001002ED01C00` | 2022-09-23 | GE01 | 0.46-0.47 | 9 |
| `105001002F010400` | 2022-09-25 | GE01 | 0.72-0.76 | 22 |
| `105001002F010700` | 2022-09-25 | GE01 | 0.62-0.65 | 19 |
| `105001002F010900` | 2022-09-25 | GE01 | 0.52-0.54 | 16 |
| `105001002F064B00` | 2022-09-26 | GE01 | 0.64-0.69 | 31 |
| `105001002F064C00` | 2022-09-26 | GE01 | 0.55-0.59 | 19 |
| `10200100CC2E3800` | 2022-09-28 | WV01 | 0.57-0.60 | 24 |
| `104001007A43AE00` | 2022-09-29 | WV03 | 0.35 | 20 |

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (250 of 274).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/hurricane-fiona-9-19-2022/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Hurricane-Fiona-9-19-2022` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
