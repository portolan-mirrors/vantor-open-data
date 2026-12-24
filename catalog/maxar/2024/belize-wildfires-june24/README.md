# Belize Wildfires 2024, Maxar Open Data

Wildfires have been burning for 3 weeks across Belize, displacing villages, destroying forest reserves and farms and causing massive livestock casualties.

This collection holds 90 STAC items from 7 satellite acquisitions, captured between 2019-08-29 and 2024-06-03 by WV03 (46), GE01 (31), WV02 (13). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010051B60600` | 2019-08-29 | WV03 | 0.35 | 16 |
| `104001007D13B200` | 2022-10-23 | WV03 | 0.39-0.40 | 12 |
| `104001008884A400` | 2023-07-15 | WV03 | 0.37 | 4 |
| `10400100905FFC00` | 2024-01-09 | WV03 | 0.31-0.32 | 14 |
| `10300100F9791C00` | 2024-05-02 | WV02 | 0.48 | 9 |
| `10300100FDC7C400` | 2024-05-27 | WV02 | 0.72-0.73 | 4 |
| `105001003B701E00` | 2024-06-03 | GE01 | 0.49-0.52 | 31 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/belize-wildfires-june24/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`Belize-Wildfires-June24` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
