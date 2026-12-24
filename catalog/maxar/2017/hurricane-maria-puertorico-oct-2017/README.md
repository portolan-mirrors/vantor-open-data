# Hurricane Maria PuertoRico Oct 2017, Maxar Open Data

Maxar Open Data Program imagery released for the event `Hurricane-Maria-PuertoRico-Oct-2017`. The publisher gives no description of this event.

This collection holds 46 STAC items from 2 satellite acquisitions, captured between 2017-08-29 and 2017-10-12 by GE01 (46). The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition, and it stays in the publisher's `s3://maxar-opendata` bucket on AWS Open Data. Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. **Non-commercial use only**: the imagery is © Maxar Intelligence under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001000B8E2F00` | 2017-08-29 | GE01 | 0.52 | 24 |
| `105001000C60ED00` | 2017-10-12 | GE01 | 0.43-0.45 | 22 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. Not every item has `cloud-mask` (24 of 46), `cloud-mask-raster` (24 of 46), `cloud-shadow-mask` (24 of 46), `healthy-vegetation-mask` (24 of 46), `healthy-vegetation-mask-raster` (24 of 46), `ms-saturation-mask` (24 of 46), `ms-saturation-mask-raster` (24 of 46), `pan-flare-mask` (24 of 46), `pan-flare-mask-raster` (24 of 46), `terrain-shadow-mask` (24 of 46), `terrain-shadow-mask-raster` (24 of 46), `water-mask` (24 of 46), `water-mask-raster` (24 of 46).

Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2017/hurricane-maria-puertorico-oct-2017/items.parquet). [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0". The
[root README](../../../README.md#license-non-commercial-only) quotes the licence notice.
Upstream: the `Hurricane-Maria-PuertoRico-Oct-2017` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json),
mirrored by [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py) and kept
current by the daily sync. Report problems in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
