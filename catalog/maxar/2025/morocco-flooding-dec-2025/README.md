# Safi Morocco Flooding December 2025, Maxar Open Data

Flash flooding in Safi, Morocco swept through the old market town, burying the area in mud and debris. Dozens are confirmed dead

This collection holds 37 STAC items from 2 satellite acquisitions, captured between 2025-11-11 and 2025-12-18 by WV02 (25), WV03 (12). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10400100AE4DC200` | 2025-11-11 | WV03 | 0.33 | 12 |
| `10300101205D7300` | 2025-12-18 | WV02 | 0.51 | 25 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/morocco-flooding-dec-2025/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Morocco-Flooding-Dec-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
