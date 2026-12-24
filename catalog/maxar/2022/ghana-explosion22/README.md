# Ghana Explosion 2022, Maxar Open Data

On Sunday, January 20, 2022, a motorbike collided with a truck carrying 10 tons of explosives causing a blast that leveled the entire town of Apiate, located in western Ghana. The explosives were being delivered to the nearby Chirano gold mine. The small town was reduced to rubble, timber and twisted metal, with a large crater at the center of the explosion. As of January 24, 13 people had been killed and approximately 200 injured.

This collection holds 223 STAC items from 3 satellite acquisitions, captured between 2020-01-06 and 2022-01-22 by WV02 (150), GE01 (73). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/ghana-explosion22/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `ghana-explosion22` |
| Program | Maxar Open Data Program |
| Items | 223 |
| Acquisitions | 3 |
| Acquired | 2020-01-06 to 2022-01-22 |
| Satellites | WV02 (150), GE01 (73) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `cloud-mask` | 223 | metadata |
| `cloud-mask-raster` | 223 | metadata |
| `cloud-shadow-mask` | 223 | metadata |
| `data-mask` | 223 | metadata |
| `ms-saturation-mask` | 223 | metadata |
| `ms-saturation-mask-raster` | 223 | metadata |
| `ms_analytic` | 223 | data |
| `pan_analytic` | 223 | data |
| `terrain-shadow-mask` | 223 | metadata |
| `terrain-shadow-mask-raster` | 223 | metadata |
| `visual` | 223 | visual |
| `water-mask` | 223 | metadata |
| `water-mask-raster` | 223 | metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `ghana-explosion22`.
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
