# Marshall Fire 2021, Maxar Open Data

The Marshall Fire started on December 30, 2021 west of Boulder, Colorado. Driven by high winds, the fire progressed eastwards into the towns of Superior and Louisville. Over 1000 homes and buildings were burned.

This collection holds 15 STAC items from 1 satellite acquisition, captured between 2021-12-30 and 2021-12-30 by WV01 (15). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10200100BCB1A500` | 2021-12-30 | WV01 | 0.54 | 15 |

Every item has `data-mask`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/marshall-fire-21-update/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Marshall-Fire-21-Update` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
