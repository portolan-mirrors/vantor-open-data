# Iceland Volcano 2023, Maxar Open Data

A volcano on the Reykjanes peninsula in Iceland began erupting on December 18, 2023. Lava and smoke spewing from a miles-long fissure forced the evacuation of the nearby town of Grindavik.

This collection holds 32 STAC items from 1 satellite acquisition, captured between 2023-07-08 and 2023-07-08 by GE01 (32). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105005005BDEA700` | 2023-07-08 | GE01 | 0.42-0.43 | 32 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/iceland-volcano-eruption-dec-2023/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Iceland-Volcano_Eruption-Dec-2023` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
