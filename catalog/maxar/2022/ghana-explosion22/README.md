# Ghana Explosion 2022, Maxar Open Data

On Sunday, January 20, 2022, a motorbike collided with a truck carrying 10 tons of explosives causing a blast that leveled the entire town of Apiate, located in western Ghana. The explosives were being delivered to the nearby Chirano gold mine. The small town was reduced to rubble, timber and twisted metal, with a large crater at the center of the explosion. As of January 24, 13 people had been killed and approximately 200 injured.

This collection holds 223 STAC items from 3 satellite acquisitions, captured between 2020-01-06 and 2022-01-22 by WV02 (150), GE01 (73). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001009F749C00` | 2020-01-06 | WV02 | 0.46-0.52 | 150 |
| `10500100295DD600` | 2022-01-16 | GE01 | 0.48-0.52 | 50 |
| `105001002974C700` | 2022-01-22 | GE01 | 0.54-0.57 | 23 |

Every item has `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `ms_analytic`, `pan_analytic`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster`. Not every item has `visual` (221 of 223). The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/ghana-explosion22/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`ghana-explosion22` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
