# Hurricane Maria PuertoRico Oct 2017, Maxar Open Data

Maxar Open Data Program imagery released for the event `Hurricane-Maria-PuertoRico-Oct-2017`. The publisher gives no description of this event.

This collection holds 46 STAC items from 2 satellite acquisitions, captured between 2017-08-29 and 2017-10-12 by GE01 (46). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2017/hurricane-maria-puertorico-oct-2017/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `Hurricane-Maria-PuertoRico-Oct-2017` |
| Program | Maxar Open Data Program |
| Items | 46 |
| Acquisitions | 2 |
| Acquired | 2017-08-29 to 2017-10-12 |
| Satellites | GE01 (46) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 46 | data-mask, metadata |
| `ms_analytic` | 46 | data |
| `pan_analytic` | 46 | data |
| `visual` | 46 | visual |
| `cloud-mask` | 24 | cloud, metadata |
| `cloud-mask-raster` | 24 | cloud, cloud-shadow, metadata |
| `cloud-shadow-mask` | 24 | cloud-shadow, metadata |
| `healthy-vegetation-mask` | 24 | metadata |
| `healthy-vegetation-mask-raster` | 24 | metadata |
| `ms-saturation-mask` | 24 | saturation, metadata |
| `ms-saturation-mask-raster` | 24 | saturation, metadata |
| `pan-flare-mask` | 24 | metadata |
| `pan-flare-mask-raster` | 24 | metadata |
| `terrain-shadow-mask` | 24 | terrain-shadow, metadata |
| `terrain-shadow-mask-raster` | 24 | terrain-shadow, metadata |
| `water-mask` | 24 | water-mask, metadata |
| `water-mask-raster` | 24 | water-mask, metadata |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `Hurricane-Maria-PuertoRico-Oct-2017`.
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
