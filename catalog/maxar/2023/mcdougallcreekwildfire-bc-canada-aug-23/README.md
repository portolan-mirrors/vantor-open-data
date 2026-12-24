# McDougall Creek Wildfire 2023, Maxar Open Data

The McDougall Creek Wildfire started on August 15, 2023 near the town of West Kelowna in British Columbia, Canada. Driven by high winds the fire jumped Okanagan Lake to also threaten the City of Kelowna. 35,000 people were evacuated and 190 structures were lost.

This collection holds 31 STAC items from 2 satellite acquisitions, captured between 2022-05-18 and 2022-07-14 by GE01 (17), WV02 (14). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100D3067400` | 2022-05-18 | WV02 | 0.49-0.50 | 14 |
| `105001002D3C0200` | 2022-07-14 | GE01 | 0.49-0.50 | 17 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/mcdougallcreekwildfire-bc-canada-aug-23/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `McDougallCreekWildfire-BC-Canada-Aug-23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
