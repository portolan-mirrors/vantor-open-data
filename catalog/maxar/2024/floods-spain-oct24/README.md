# Floods Spain Oct24 2024, Maxar Open Data

Maxar Open Data Program imagery released for the event `Floods-Spain-Oct24`. The publisher gives no description of this event.

This collection holds 136 STAC items from 12 satellite acquisitions, captured between 2024-03-14 and 2024-11-10 by WV02 (86), GE01 (50). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300500EAF8B400` | 2024-03-14 | WV02 | 0.58-0.59 | 20 |
| `10300500EDF98B00` | 2024-05-25 | WV02 | 0.51-0.52 | 16 |
| `105001003E84F500` | 2024-10-26 | GE01 | 0.47-0.48 | 16 |
| `10300101074E6F00` | 2024-10-31 | WV02 | 0.79-0.80 | 10 |
| `1050050090DE8700` | 2024-10-31 | GE01 | 0.72-0.76 | 15 |
| `10300500F7F8D500` | 2024-11-01 | WV02 | 0.78-0.79 | 5 |
| `10300500F7F8D700` | 2024-11-01 | WV02 | 0.69-0.70 | 6 |
| `105001003EA31700` | 2024-11-01 | GE01 | 0.43 | 4 |
| `1030010107742A00` | 2024-11-02 | WV02 | 0.47 | 5 |
| `103001010890C000` | 2024-11-05 | WV02 | 0.51 | 12 |
| `105001003ECB4800` | 2024-11-09 | GE01 | 0.46-0.47 | 15 |
| `1030010108767300` | 2024-11-10 | WV02 | 0.52-0.53 | 12 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/floods-spain-oct24/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Floods-Spain-Oct24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
