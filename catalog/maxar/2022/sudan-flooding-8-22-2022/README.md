# Sudan Flooding 2022, Maxar Open Data

Sudan has declared a state of emergency due to floods in six states. It is estimated that over 136,000 have been affected by flooding in Sudan this year, with more than 31,000 homes damaged or destroyed. Sudanese officials estimate that the water levels of the Blue Nile and White Nile rivers are expected to rise again as this is the height of the rainy season. The United Nations Office for Coordination of Humanitarian Affairs warns of water-borne diseases such as cholera and malaria, and that people are in serious need of basic aid.

This collection holds 57 STAC items from 7 satellite acquisitions, captured between 2022-03-23 and 2022-09-07 by GE01 (24), WV03 (24), WV01 (9). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001002A97E200` | 2022-03-23 | GE01 | 0.43-0.44 | 6 |
| `104001007487BA00` | 2022-03-24 | WV03 | 0.35 | 6 |
| `104001007ABC4D00` | 2022-07-07 | WV03 | 0.39 | 9 |
| `10200100C99E2700` | 2022-08-27 | WV01 | 0.84-0.86 | 9 |
| `105001002E48BA00` | 2022-08-27 | GE01 | 0.72 | 9 |
| `104001007BB6D600` | 2022-09-02 | WV03 | 0.55-0.56 | 9 |
| `105001002E827C00` | 2022-09-07 | GE01 | 0.67-0.68 | 9 |

Every item has `data-mask`, `pan_analytic`, `visual`. Not every item has `ms_analytic` (48 of 57).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/sudan-flooding-8-22-2022/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Sudan-flooding-8-22-2022` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
