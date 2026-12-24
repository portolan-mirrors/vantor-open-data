# Nepal Flooding Aug 2026, Vantor Open Data

On August 26, 2026, a major flash flood caused by a glacier collapse struck Rasuwa District in northern Nepal after a sudden and intense surge of water entered the Bhote Koshi River from the Tibet (China) side at approximately 9:15 AM local time. The event rapidly affected the border areas of Timure and Rasuwagadhi before moving downstream towards Syabrubesi and the Trishuli River corridor.

This collection holds 33 STAC items from 33 satellite acquisitions, captured between 2021-10-16 and 2026-09-18 by WV02 (10), WV03 (5), LG03 (4), LG04 (4), LG06 (4), LG02 (3), GE01 (2), LG01 (1). The publisher labels 29 as `post`-event and 4 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10300100C86CED00` | 2021-10-16 | WV02 | 0.57 | pre |
| `10500100364E8400` | 2023-09-17 | GE01 | 0.43 | pre |
| `10300100FCB83600` | 2024-05-29 | WV02 | 0.58 | pre |
| `B160001100CDB210` | 2026-02-05 | LG06 | 0.35 | pre |
| `B040001100881410` | 2026-08-27 | WV03 | 0.35 | post |
| `B040001100881610` | 2026-08-27 | WV03 | 0.31 | post |
| `B040001100881710` | 2026-08-27 | WV03 | 0.37 | post |
| `B040001100882F10` | 2026-08-27 | WV03 | 0.32 | post |
| `B030001100CF1110` | 2026-08-28 | WV02 | 0.55 | post |
| `B030001100CF1210` | 2026-08-28 | WV02 | 0.49 | post |
| `B030001100CF1310` | 2026-08-28 | WV02 | 0.53 | post |
| `B030001100CF1610` | 2026-08-28 | WV02 | 0.48 | post |
| `B110001101165110` | 2026-08-28 | LG01 | 0.36 | post |
| `B130001101153A10` | 2026-08-31 | LG03 | 0.59 | post |
| `B1400011010A2910` | 2026-09-01 | LG04 | 0.40 | post |
| `B1400011010A2E10` | 2026-09-01 | LG04 | 0.49 | post |
| `B120001101226410` | 2026-09-05 | LG02 | 0.61 | post |
| `B0500011006DC010` | 2026-09-06 | GE01 | 0.69 | post |
| `B120001101250A10` | 2026-09-07 | LG02 | 0.54 | post |
| `B1300011011E5610` | 2026-09-07 | LG03 | 0.35 | post |
| `B1300011011E5810` | 2026-09-07 | LG03 | 0.37 | post |
| `B14000110114DC10` | 2026-09-07 | LG04 | 0.42 | post |
| `B160001101DA4B10` | 2026-09-07 | LG06 | 0.39 | post |
| `B030001100EF5110` | 2026-09-08 | WV02 | 0.71 | post |
| `B030001100EF5210` | 2026-09-08 | WV02 | 0.77 | post |

8 more acquisitions are in `items.parquet` (group by `catalog_id`).

The publisher dates the event 2026-08-26; 4 of the 33 acquisitions predate it. Every item has `thumbnail`, `visual`.

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/nepal-flooding-aug-2026/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0". The
[root README](../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Nepal-Flooding-Aug-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
