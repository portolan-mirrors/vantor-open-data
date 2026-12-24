# Northwest Territories Fires 2023, Maxar Open Data

Thousands of residents are evacuating Yellowknife, the capital of Canada's Northwest Territories, to escape unprecedented fires burning across the region. Authorities in Yellowknife, home to approximately 20,000 residents, called for an evacuation of the city and surrounding areas by Friday, August 18, 2023. More than 1,000 fires are currently burning across Canada as the country in what is the worst fire season on record. Extreme winds and lack of rain have complicated efforts to contain the fires.

This collection holds 86 STAC items from 4 satellite acquisitions, captured between 2023-08-08 and 2023-08-21 by WV03 (86). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001008B463900` | 2023-08-08 | WV03 | 0.32 | 16 |
| `104001008892B200` | 2023-08-15 | WV03 | 0.34 | 16 |
| `1040010088356D00` | 2023-08-21 | WV03 | 0.50-0.54 | 29 |
| `104001008A8DAA00` | 2023-08-21 | WV03 | 0.46-0.47 | 25 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/nwt-canada-aug-23/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`NWT-Canada-Aug-23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
