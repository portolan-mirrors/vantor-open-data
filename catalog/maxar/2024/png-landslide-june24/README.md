# Papua New Guinea Landslide 2024, Maxar Open Data

A massive landslide has buried homes in a remote village in northern Papua New Guinea, causing over 300 casualties thus far.

This collection holds 48 STAC items from 2 satellite acquisitions, captured between 2023-06-27 and 2024-05-27 by WV03 (30), GE01 (18). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10400100864E9900` | 2023-06-27 | WV03 | 0.38-0.39 | 30 |
| `105001003B4A9000` | 2024-05-27 | GE01 | 0.41 | 18 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/png-landslide-june24/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`PNG-Landslide-June24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
