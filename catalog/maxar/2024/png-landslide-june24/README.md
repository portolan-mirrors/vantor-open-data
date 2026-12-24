# Papua New Guinea Landslide 2024, Maxar Open Data

A massive landslide has buried homes in a remote village in northern Papua New Guinea, causing over 300 casualties thus far.

This collection holds 48 STAC items from 2 satellite acquisitions, captured between 2023-06-27 and 2024-05-27 by WV03 (30), GE01 (18). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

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

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/png-landslide-june24/items.parquet), a stac-geoparquet file that
DuckDB, GeoPandas and QGIS read over HTTPS. [AGENTS.md](AGENTS.md) has queries.

## Contents

| | |
|---|---|
| Event (upstream id) | `PNG-Landslide-June24` |
| Program | Maxar Open Data Program |
| Items | 48 |
| Acquisitions | 2 |
| Acquired | 2023-06-27 to 2024-05-27 |
| Satellites | WV03 (30), GE01 (18) |

Item assets, by how many items carry them:

| Asset key | Items | Roles |
|---|---|---|
| `data-mask` | 48 | data-mask, metadata |
| `ms_analytic` | 48 | data |
| `pan_analytic` | 48 | data |
| `visual` | 48 | visual |

## Provenance

- Source: the [Maxar Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://maxar-opendata.s3.amazonaws.com/events/catalog.json](https://maxar-opendata.s3.amazonaws.com/events/catalog.json), event collection `PNG-Landslide-June24`.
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
