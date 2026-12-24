# Libya Floods 2023, Maxar Open Data

Thousands of people are reported to have died and at least 10,000 more are missing in Libya after a devastating Mediterranean storm burst dams, triggering flash floods that swept away buildings and wiped out as much as a quarter of the eastern coastal city of Derna. The death toll is likely to be much higher once emergency crews are able to access the entire area. As of Tuesday, September 12, 2023, more than 40,000 have been displaced.

This collection holds 186 STAC items from 15 satellite acquisitions, captured between 2023-01-22 and 2023-09-22 by GE01 (100), WV02 (53), WV03 (33). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## License

**CC BY-NC 4.0, non-commercial use only.** The s3://maxar-opendata bucket's
[LICENSE.TXT](https://maxar-opendata.s3.amazonaws.com/LICENSE.TXT) says its contents "are copyright
Maxar Intelligence and are provided under the Creative Commons
Attribution-NonCommercial license 4.0". Credit the imagery as:

> Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0

Commercial use needs separate terms from Vantor. The collection declares
`license: CC-BY-NC-4.0`, the keyword `license:noncommercial` and
`odp:non_commercial: true`, so a client can filter it out.

## Item index

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/libya-floods-sept-2023/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Libya-Floods-Sept-2023` |
| Program | Maxar Open Data Program |
| Items | 186 |
| Acquisitions | 15 |
| Acquired | 2023-01-22 to 2023-09-22 |
| Satellites | GE01 (100), WV02 (53), WV03 (33) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 186 | data-mask, metadata |
| `ms_analytic` | 186 | data |
| `pan_analytic` | 186 | data |
| `visual` | 186 | visual |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Libya-Floods-Sept-2023`.
- Listed on AWS Open Data as [Maxar Open Data Program](https://registry.opendata.aws/maxar-open-data/).
- The STAC metadata is crawled by
  [`tools/crawl_upstream.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/crawl_upstream.py) and rebuilt by
  [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py); `updated` in
  `collection.json` records the last sync. The build makes asset hrefs absolute,
  normalises datetimes to RFC 3339 and gives each scene a data role.
  It writes one item per scene and `items.parquet`.
  It copies no imagery. A daily job adds new scenes and events, see the
  [repository](https://github.com/portolan-mirrors/vantor-open-data#how-this-mirror-stays-current).
- Report a problem in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
