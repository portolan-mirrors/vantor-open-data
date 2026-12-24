# Hurricane Milton 2024, Maxar Open Data

Less than two weeks after Hurricane Helene, Hurrican Milton formed in the Gulf of Mexico and grew to a Category 5 storm. Though it weakened to Category 3 before making landfall in Florida, it still killed 28 people and caused 30b USD in damages.

This collection holds 1,066 STAC items from 15 satellite acquisitions, captured between 2023-11-04 and 2024-10-10 by WV02 (422), GE01 (368), WV03 (276). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/hurricanemilton-oct24/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `HurricaneMilton-Oct24` |
| Program | Maxar Open Data Program |
| Items | 1,066 |
| Acquisitions | 15 |
| Acquired | 2023-11-04 to 2024-10-10 |
| Satellites | WV02 (422), GE01 (368), WV03 (276) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 1,066 | data-mask, metadata |
| `ms_analytic` | 1,066 | data |
| `pan_analytic` | 1,066 | data |
| `visual` | 1,066 | visual |
| `cloud-mask` | 708 | cloud, metadata |
| `cloud-mask-raster` | 708 | cloud, cloud-shadow, metadata |
| `cloud-shadow-mask` | 708 | cloud-shadow, metadata |
| `healthy-vegetation-mask` | 708 | metadata |
| `healthy-vegetation-mask-raster` | 708 | metadata |
| `ms-saturation-mask` | 708 | saturation, metadata |
| `ms-saturation-mask-raster` | 708 | saturation, metadata |
| `pan-flare-mask` | 708 | metadata |
| `pan-flare-mask-raster` | 708 | metadata |
| `terrain-shadow-mask` | 708 | terrain-shadow, metadata |
| `terrain-shadow-mask-raster` | 708 | terrain-shadow, metadata |
| `water-mask` | 708 | water-mask, metadata |
| `water-mask-raster` | 708 | water-mask, metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `HurricaneMilton-Oct24`.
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
