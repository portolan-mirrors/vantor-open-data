# Morocco Earthquake 2023, Maxar Open Data

A strong magnitude 6.8 earthquake struck Morocco at 11:11 p.m. local time on Friday, September 8, 2023. The epicenter was located in the High Atlas mountain range, 72 kilometers southwest of Marrakech, a city of more than 840,000 people. More than 300,000 people in Marrakech and the surrounding region were impacted by the quake, and the area nearest to the Atlas Mountains were hardest hit, with some towns completely destroyed. As of Sunday, September 10, the media reported more than 2,100 people have been killed and 2,400 injured, with numbers expected to rise.

This collection holds 8,724 STAC items from 238 satellite acquisitions, captured between 2010-06-02 and 2023-09-11 by WV03 (4626), WV02 (2830), GE01 (1028), WV04 (240). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/morocco-earthquake-sept-2023/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Morocco-Earthquake-Sept-2023` |
| Program | Maxar Open Data Program |
| Items | 8,724 |
| Acquisitions | 238 |
| Acquired | 2010-06-02 to 2023-09-11 |
| Satellites | WV03 (4626), WV02 (2830), GE01 (1028), WV04 (240) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 8,724 | data-mask, metadata |
| `ms_analytic` | 8,724 | data |
| `pan_analytic` | 8,724 | data |
| `visual` | 8,724 | visual |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Morocco-Earthquake-Sept-2023`.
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
