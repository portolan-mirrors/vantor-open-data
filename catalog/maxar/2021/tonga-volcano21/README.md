# Tonga Volcano 2021, Maxar Open Data

Scientists are calling the eruption of an underwater volcano the biggest recorded anywhere on the planet in more than 30 years. Tonga's Hunga-Tonga-Hunga-Haa'pai volcano erupted on Saturday, January 15, 2022, with a huge plume of ash, gas and steam that spewed up to 13 miles into the atmosphere. The mushroom-like cloud covered the entire South Pacific Island kingdom and the tsunami that coastal areas experienced was frightening for many but rose 3 feet (80 centimeters), allowing most to escape. Communications to the island has been difficult with the local government stating there was damage to underwater fiber optic cables, cutting off most communications to the outside world.

This collection holds 339 STAC items from 10 satellite acquisitions, captured between 2021-03-27 and 2022-01-18 by WV02 (188), WV03 (100), GE01 (51). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/tonga-volcano21/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `tonga-volcano21` |
| Program | Maxar Open Data Program |
| Items | 339 |
| Acquisitions | 10 |
| Acquired | 2021-03-27 to 2022-01-18 |
| Satellites | WV02 (188), WV03 (100), GE01 (51) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `cloud-mask` | 339 | metadata |
| `cloud-mask-raster` | 339 | metadata |
| `cloud-shadow-mask` | 339 | metadata |
| `data-mask` | 339 | metadata |
| `ms-saturation-mask` | 339 | metadata |
| `ms-saturation-mask-raster` | 339 | metadata |
| `ms_analytic` | 339 | data |
| `pan_analytic` | 339 | data |
| `terrain-shadow-mask` | 339 | metadata |
| `terrain-shadow-mask-raster` | 339 | metadata |
| `visual` | 339 | visual |
| `water-mask` | 339 | metadata |
| `water-mask-raster` | 339 | metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `tonga-volcano21`.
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
