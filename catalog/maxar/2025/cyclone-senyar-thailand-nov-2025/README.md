# Cyclone Senyar Thailand November 2025, Maxar Open Data

Thailand received several days of record rainfall as the storm that would later develop into Cyclone Senyar passed nearby. 37 cms of rain caused widespread flooding, impacting nearly 4 million people.

This collection holds 127 STAC items from 4 satellite acquisitions, captured between 2025-12-01 and 2025-12-01 by WV02 (107), WV03 (20). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001011F2FA700` | 2025-12-01 | WV02 | 0.58-0.59 | 22 |
| `103001011FD12B00` | 2025-12-01 | WV02 | 0.55-0.56 | 20 |
| `103001012040AF00` | 2025-12-01 | WV02 | 0.54-0.55 | 65 |
| `10400100B1BC5C00` | 2025-12-01 | WV03 | 0.37 | 20 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/cyclone-senyar-thailand-nov-2025/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Cyclone-Senyar-Thailand-Nov-2025` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
