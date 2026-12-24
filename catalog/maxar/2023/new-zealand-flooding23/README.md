# New Zealand Flooding 2023, Maxar Open Data

New Zealand has been hit by unprecedented rainfall over the past week, which has been called the 'biggest climate event' in the country's history. An estimated 240 mm (9.8 inches) of rain fell in Auckland, New Zealand's largest city, on January 27 - an entire summer's worth of rain - making it the wettest day on record. Widespread flooding and landslides have forced evacuations and four people have died from the extreme weather. On January 30, history authorities issued a red warning for more heavy rain-the highest level of extreme weather events-for Auckland and the nearby Northland region in anticipation of up to 120 mm additional rainfall over the next few days.

This collection holds 37 STAC items from 3 satellite acquisitions, captured between 2022-11-01 and 2023-02-08 by WV02 (26), WV03 (11). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001007C86B200` | 2022-11-01 | WV03 | 0.34 | 11 |
| `10300100DE4D9300` | 2022-12-11 | WV02 | 0.55-0.56 | 12 |
| `10300100E23B4300` | 2023-02-08 | WV02 | 0.57-0.58 | 14 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/new-zealand-flooding23/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`New-Zealand-Flooding23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
