# Hurricane Idalia 2023, Maxar Open Data

Hurricane Idalia made landfall on Wednesday, August 30, 2023, as a Category 3 storm, hitting the Gulf Coast of Florida with catastrophic flooding and record-breaking storm surge. Maximum sustained winds reached 125 mph causing flooded street, closed airports and widespread power outages. Storm surge damage could stretch over 200 miles along Florida's coast. Both Georgia and South Carolina had announced a state of emergency in anticipation of the storm's possible effects on the region.

This collection holds 677 STAC items from 14 satellite acquisitions, captured between 2017-10-20 and 2023-08-30 by WV03 (224), WV02 (223), GE01 (207), WV01 (23). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001000C7F2100` | 2017-10-20 | GE01 | 0.48-0.53 | 74 |
| `105001000F069300` | 2018-03-21 | GE01 | 0.49-0.52 | 77 |
| `103001008E94E400` | 2019-03-28 | WV02 | 0.49-0.50 | 75 |
| `1040010061205400` | 2020-12-01 | WV03 | 0.34-0.35 | 31 |
| `1050010027D71900` | 2021-10-25 | GE01 | 0.44-0.45 | 56 |
| `10300100CF310800` | 2022-03-18 | WV02 | 0.53 | 50 |
| `10300100D18C0D00` | 2022-04-12 | WV02 | 0.57-0.58 | 31 |
| `1040010077338D00` | 2022-05-12 | WV03 | 0.37-0.38 | 63 |
| `10300100D71DB500` | 2022-07-18 | WV02 | 0.54-0.55 | 48 |
| `10300100DE2A5A00` | 2023-01-11 | WV02 | 0.57-0.58 | 19 |
| `1040010080859100` | 2023-01-12 | WV03 | 0.33-0.35 | 50 |
| `1040010081181200` | 2023-01-12 | WV03 | 0.37 | 39 |
| `1040010081581C00` | 2023-01-12 | WV03 | 0.33 | 41 |
| `10200100DEB4C800` | 2023-08-30 | WV01 | 0.62-0.64 | 23 |

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (654 of 677).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/hurricane-idalia-florida-aug23/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Hurricane-Idalia-Florida-Aug23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
