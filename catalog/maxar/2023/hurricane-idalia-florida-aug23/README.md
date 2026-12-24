# Hurricane Idalia 2023, Maxar Open Data

Hurricane Idalia made landfall on Wednesday, August 30, 2023, as a Category 3 storm, hitting the Gulf Coast of Florida with catastrophic flooding and record-breaking storm surge. Maximum sustained winds reached 125 mph causing flooded street, closed airports and widespread power outages. Storm surge damage could stretch over 200 miles along Florida's coast. Both Georgia and South Carolina had announced a state of emergency in anticipation of the storm's possible effects on the region.

This collection holds 677 STAC items from 14 satellite acquisitions, captured between 2017-10-20 and 2023-08-30 by WV03 (224), WV02 (223), GE01 (207), WV01 (23). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/hurricane-idalia-florida-aug23/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Hurricane-Idalia-Florida-Aug23` |
| Program | Maxar Open Data Program |
| Items | 677 |
| Acquisitions | 14 |
| Acquired | 2017-10-20 to 2023-08-30 |
| Satellites | WV03 (224), WV02 (223), GE01 (207), WV01 (23) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 677 | data-mask, metadata |
| `pan_analytic` | 677 | data |
| `visual` | 677 | visual |
| `ms_analytic` | 654 | data |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Hurricane-Idalia-Florida-Aug23`.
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
