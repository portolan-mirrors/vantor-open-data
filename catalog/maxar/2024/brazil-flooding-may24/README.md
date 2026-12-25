# Brazil Flooding 2024, Maxar Open Data

Record rainfall caused severe flooding across southern Brazil. With heavy damage to buildings and infrastructure, floodwaters have affected over a million residents.

This collection holds 824 STAC items from 38 satellite acquisitions, captured between 2018-12-17 and 2024-05-17 by WV02 (383), WV03 (285), GE01 (156). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100887C0F00` | 2018-12-17 | WV02 | 0.48 | 6 |
| `10300100890F4800` | 2018-12-17 | WV02 | 0.47 | 9 |
| `1040010064D36600` | 2021-01-15 | WV03 | 0.38-0.39 | 15 |
| `10300100CAC07500` | 2021-11-24 | WV02 | 0.58 | 9 |
| `10400100773C0E00` | 2022-06-19 | WV03 | 0.32 | 52 |
| `10400100773A4D00` | 2022-06-19 | WV03 | 0.39-0.40 | 12 |
| `104001007F8F6300` | 2022-12-12 | WV03 | 0.32 | 39 |
| `10300100E0AEE200` | 2023-01-05 | WV02 | 0.52-0.53 | 24 |
| `1050010031340400` | 2023-01-21 | GE01 | 0.46 | 20 |
| `10300100E14BEE00` | 2023-01-24 | WV02 | 0.54 | 16 |
| `10300100E0817C00` | 2023-01-24 | WV02 | 0.57-0.58 | 15 |
| `1040010080457D00` | 2023-02-01 | WV03 | 0.31 | 9 |
| `1040010087BB6100` | 2023-06-27 | WV03 | 0.32-0.34 | 29 |
| `1040010088B8BC00` | 2023-07-15 | WV03 | 0.39 | 8 |
| `1040010089696600` | 2023-07-15 | WV03 | 0.35 | 16 |
| `10300100EAB5BD00` | 2023-07-29 | WV02 | 0.59-0.60 | 9 |
| `104001008A5FB500` | 2023-08-29 | WV03 | 0.37-0.38 | 32 |
| `1040010089157600` | 2023-08-29 | WV03 | 0.36-0.37 | 12 |
| `10300100EE7AD000` | 2023-09-16 | WV02 | 0.58-0.59 | 24 |
| `10300100EE07F000` | 2023-10-02 | WV02 | 0.53-0.54 | 79 |
| `10300100ED169800` | 2023-10-02 | WV02 | 0.49-0.52 | 32 |
| `10300100F6524600` | 2024-02-02 | WV02 | 0.53-0.54 | 65 |
| `1050010039576B00` | 2024-03-02 | GE01 | 0.45-0.46 | 29 |
| `1040010091A74400` | 2024-03-24 | WV03 | 0.36-0.37 | 40 |
| `105001003AC84200` | 2024-05-07 | GE01 | 0.44-0.45 | 16 |

13 more acquisitions are in `items.parquet` (group by `catalog_id`).

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics the scenes into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/brazil-flooding-may24/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Brazil-Flooding-May24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
