# McDougall Creek Wildfire 2023, Maxar Open Data

The McDougall Creek Wildfire started on August 15, 2023 near the town of West Kelowna in British Columbia, Canada. Driven by high winds the fire jumped Okanagan Lake to also threaten the City of Kelowna. 35,000 people were evacuated and 190 structures were lost.

This collection holds 31 STAC items from 2 satellite acquisitions, captured between 2022-05-18 and 2022-07-14 by GE01 (17), WV02 (14). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100D3067400` | 2022-05-18 | WV02 | 0.49-0.50 | 14 |
| `105001002D3C0200` | 2022-07-14 | GE01 | 0.49-0.50 | 17 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/mcdougallcreekwildfire-bc-canada-aug-23/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`McDougallCreekWildfire-BC-Canada-Aug-23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
