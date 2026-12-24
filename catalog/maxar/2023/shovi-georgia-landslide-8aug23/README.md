# Shovi Landslide 2023, Maxar Open Data

A landslide on August 3 in the mountain resort town of Shovi in Georgia has killed up to 19 people as of Tuesday, August 9 and dozens more are missing. More than 200 people were evacuated from the area, located at the confluence of two rivers. Drone footage showed mud, trees and other debris covering the town. A geologist from Georgia's National Environmental Agency said the landslide was caused by heavy rainfall and intensified melting of two glaciers into the at the headwaters of the river.

This collection holds 18 STAC items from 3 satellite acquisitions, captured between 2011-09-19 and 2023-08-08 by GE01 (13), WV03 (5). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10504100013A2F00` | 2011-09-19 | GE01 | 0.49 | 4 |
| `105001000A76A200` | 2017-06-27 | GE01 | 0.46-0.47 | 9 |
| `104001008931FF00` | 2023-08-08 | WV03 | 0.38 | 5 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/shovi-georgia-landslide-8aug23/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `shovi-georgia-landslide-8Aug23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
