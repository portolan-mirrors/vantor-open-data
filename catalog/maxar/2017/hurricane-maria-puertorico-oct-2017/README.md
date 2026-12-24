# Hurricane Maria PuertoRico Oct 2017, Maxar Open Data

Maxar Open Data Program imagery released for the event `Hurricane-Maria-PuertoRico-Oct-2017`. The publisher gives no description of this event.

This collection holds 46 STAC items from 2 satellite acquisitions, captured between 2017-08-29 and 2017-10-12 by GE01 (46). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001000B8E2F00` | 2017-08-29 | GE01 | 0.52 | 24 |
| `105001000C60ED00` | 2017-10-12 | GE01 | 0.43-0.45 | 22 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. Not every item has `cloud-mask` (24 of 46), `cloud-mask-raster` (24 of 46), `cloud-shadow-mask` (24 of 46), `healthy-vegetation-mask` (24 of 46), `healthy-vegetation-mask-raster` (24 of 46), `ms-saturation-mask` (24 of 46), `ms-saturation-mask-raster` (24 of 46), `pan-flare-mask` (24 of 46), `pan-flare-mask-raster` (24 of 46), `terrain-shadow-mask` (24 of 46), `terrain-shadow-mask-raster` (24 of 46), `water-mask` (24 of 46), `water-mask-raster` (24 of 46). The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2017/hurricane-maria-puertorico-oct-2017/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Hurricane-Maria-PuertoRico-Oct-2017` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
