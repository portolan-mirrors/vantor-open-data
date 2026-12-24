# Mount Semeru Eruption 2021, Maxar Open Data

On December 4, 2021, Mount Semeru volcano erupted on Java Island, Indonesia. Semeru, the tallest mountain on Java, spewed ash that blanketed nearby villages and sent people fleeing in panic. The eruption destroyed buildings and severed a bridge connecting two areas in the nearby district of Lumajang, with the city of Malang. As of December 7, the Indonesian disaster agency said the death toll rose to 34, with up to 27 missing. The volcano erupted again on Monday, December 6, and Indonesia's Center for Volcanology and Geological Hazard Mitigation warned of continued seismic activity.

This collection holds 284 STAC items from 7 satellite acquisitions, captured between 2019-05-18 and 2021-12-11 by GE01 (152), WV02 (132). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/volcano-indonesia21/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `volcano-indonesia21` |
| Program | Maxar Open Data Program |
| Items | 284 |
| Acquisitions | 7 |
| Acquired | 2019-05-18 to 2021-12-11 |
| Satellites | GE01 (152), WV02 (132) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `cloud-mask` | 284 | metadata |
| `cloud-mask-raster` | 284 | metadata |
| `cloud-shadow-mask` | 284 | metadata |
| `data-mask` | 284 | metadata |
| `ms-saturation-mask` | 284 | metadata |
| `ms-saturation-mask-raster` | 284 | metadata |
| `ms_analytic` | 284 | data |
| `pan_analytic` | 284 | data |
| `terrain-shadow-mask` | 284 | metadata |
| `terrain-shadow-mask-raster` | 284 | metadata |
| `visual` | 284 | visual |
| `water-mask` | 284 | metadata |
| `water-mask-raster` | 284 | metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `volcano-indonesia21`.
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
