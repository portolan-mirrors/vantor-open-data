# Kalehe DRC Flooding 2023, Maxar Open Data

Devastating floods and landslides in the Democratic Republic of Congo's South Kivu province have killed more than 400 people in one of the country's deadliest disasters in recent history. Flash floods washed away homes and buried the villages of Bushushu and Nyamukubi in debris. According to United Nations officials, hundreds of people remain unaccounted for, and 3,000 families are now homeless because of the tragedy. Climate experts say warming temperatures are increasing the intensity and frequency of Africa's rains, making these types of events more catastrophic.

This collection holds 24 STAC items from 2 satellite acquisitions, captured between 2023-04-10 and 2023-05-12 by WV03 (16), WV02 (8). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100E57BC400` | 2023-04-10 | WV02 | 0.48-0.49 | 8 |
| `1040010084614200` | 2023-05-12 | WV03 | 0.36 | 16 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/kalehe-drc-flooding-5-8-23/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Kalehe-DRC-Flooding-5-8-23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
