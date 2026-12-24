# Texas Flooding July 2025, Maxar Open Data

Beginning July 4th, 2025, several days of heavy rain caused the Guadalupe River in Kerr County, Texas (USA) to rise nearly 30 feet. As of July 9th over one hundred people were confirmed to have drowned in the flood and hundreds are still missing.

This collection holds 124 STAC items from 4 satellite acquisitions, captured between 2025-07-08 and 2025-07-09 by WV02 (79), GE01 (45). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1030010116430E00` | 2025-07-08 | WV02 | 0.58-0.59 | 23 |
| `10300101172CC800` | 2025-07-08 | WV02 | 0.61-0.62 | 25 |
| `10300101175C9900` | 2025-07-09 | WV02 | 0.64-0.66 | 31 |
| `1050010043672D00` | 2025-07-09 | GE01 | 0.48 | 45 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/texas-flooding-july-2025/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Texas-Flooding-July-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
