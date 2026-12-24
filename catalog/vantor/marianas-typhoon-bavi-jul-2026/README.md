# Marianas Typhoon Bavi Jul 2026, Vantor Open Data

Typhoon Bavi has been intesifying as it travels westwards across the Pacific ocean. It is expected to reach the Mariana Islands on Monday July 6th and may strengthen to a Category 4 or 5 storm.

This collection holds 6 STAC items from 6 satellite acquisitions, captured between 2026-04-25 and 2026-07-03 by WV02 (2), WV03 (2), LG01 (1), LG02 (1). The publisher labels 6 as `pre`-event imagery. The publisher dates the event 2026-07-06; 6 of the 6 acquisitions predate it.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10300101279CA500` | 2026-04-25 | WV02 | 0.50 | pre |
| `10400100B6AEE100` | 2026-04-25 | WV03 | 0.36 | pre |
| `1030010128C3B600` | 2026-05-14 | WV02 | 0.52 | pre |
| `B1200011008D3910` | 2026-05-26 | LG02 | 0.37 | pre |
| `B110001100926810` | 2026-05-30 | LG01 | 0.34 | pre |
| `B04000110015C010` | 2026-07-03 | WV03 | 0.35 | pre |

Every item has `thumbnail`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/marianas-typhoon-bavi-jul-2026/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Vantor, CC BY-NC 4.0"
([licence notice](../../README.md#license-non-commercial-only)). Mirrored from the
`Marianas-Typhoon-Bavi-Jul-2026` collection of the [Vantor Open Data Program](https://vantor-opendata.s3.amazonaws.com/events/catalog.json); the
[Vantor guide](../../vantor/AGENTS.md) describes the imagery and its quirks.
