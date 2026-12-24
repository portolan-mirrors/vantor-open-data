# Nigeria Flooding 2024, Maxar Open Data

Multiple storms have caused severe flooding events in Nigeria. As of October over 300 people have died, with 1.2 million people across 31 states affected.

This collection holds 18 STAC items from 2 satellite acquisitions, captured between 2024-01-12 and 2024-03-25 by GE01 (12), WV02 (6). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001003861BB00` | 2024-01-12 | GE01 | 0.43-0.44 | 12 |
| `10300100F6AA7400` | 2024-03-25 | WV02 | 0.47 | 6 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/nigeria-floods-sept-2024/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Nigeria-Floods-Sept-2024` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
