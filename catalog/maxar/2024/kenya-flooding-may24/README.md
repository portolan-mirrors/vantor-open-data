# Kenya Flooding 2024, Maxar Open Data

Heavy rainfall has caused significant flooding across southern Kenya. Multiple dams have burst and sent destructive waves of water, mud, and debris downstream into impacted communities, resulting in hundreds of fatalities.

This collection holds 55 STAC items from 2 satellite acquisitions, captured between 2023-11-30 and 2024-05-11 by GE01 (31), WV03 (24). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001008E063C00` | 2023-11-30 | WV03 | 0.32 | 24 |
| `105001003B003900` | 2024-05-11 | GE01 | 0.67-0.69 | 31 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/kenya-flooding-may24/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Kenya-Flooding-May24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
