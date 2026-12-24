# Nepal Flooding Aug 2026, Vantor Open Data

On August 26, 2026, a major flash flood caused by a glacier collapse struck Rasuwa District in northern Nepal after a sudden and intense surge of water entered the Bhote Koshi River from the Tibet (China) side at approximately 9:15 AM local time. The event rapidly affected the border areas of Timure and Rasuwagadhi before moving downstream towards Syabrubesi and the Trishuli River corridor.

This collection holds 33 STAC items from 33 satellite acquisitions, captured between 2021-10-16 and 2026-09-18 by WV02 (10), WV03 (5), LG03 (4), LG04 (4), LG06 (4), LG02 (3), GE01 (2), LG01 (1). The publisher labels 29 as `post`-event and 4 as `pre`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## License

**CC BY-NC 4.0, non-commercial use only.** The s3://vantor-opendata bucket's
[LICENSE.TXT](https://vantor-opendata.s3.amazonaws.com/LICENSE.TXT) says its contents "are copyright
Vantor and are provided under the Creative Commons
Attribution-NonCommercial license 4.0". Credit the imagery as:

> Imagery © Vantor, CC BY-NC 4.0

Commercial use needs separate terms from Vantor. The collection declares
`license: CC-BY-NC-4.0`, the keyword `license:noncommercial` and
`odp:non_commercial: true`, so a client can filter it out.

## Item index

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/nepal-flooding-aug-2026/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Nepal-Flooding-Aug-2026` |
| Program | Vantor Open Data Program |
| Items | 33 |
| Acquisitions | 33 |
| Acquired | 2021-10-16 to 2026-09-18 |
| Satellites | WV02 (10), WV03 (5), LG03 (4), LG04 (4), LG06 (4), LG02 (3), GE01 (2), LG01 (1) |

The publisher's `phase` property marks each scene as `pre` or `post` event: 29 `post`, 4 `pre`.

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `thumbnail` | 33 | thumbnail |
| `visual` | 33 | visual, data |

## Provenance

- Source: the [Vantor Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://vantor-opendata.s3.amazonaws.com/events/catalog.json](https://vantor-opendata.s3.amazonaws.com/events/catalog.json), event collection `Nepal-Flooding-Aug-2026`.
- Listed on AWS Open Data as [Vantor Open Data Program](https://registry.opendata.aws/vantor-open-data/).
- The STAC metadata is crawled by
  [`tools/crawl_upstream.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/crawl_upstream.py) and rebuilt by
  [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py); `updated` in
  `collection.json` records the last sync. The build makes asset hrefs absolute,
  normalises datetimes to RFC 3339 and gives each scene a data role.
  It writes one item per scene and `items.parquet`.
  It copies no imagery. A daily job adds new scenes and events, see the
  [repository](https://github.com/portolan-mirrors/vantor-open-data#how-this-mirror-stays-current).
- Report a problem in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
