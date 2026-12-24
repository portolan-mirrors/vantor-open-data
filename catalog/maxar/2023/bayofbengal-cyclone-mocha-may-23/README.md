# Bay of Bengal Cyclone Mocha 2023, Maxar Open Data

Cyclone Mocha, a category five cyclone with 130 mph winds and torrential rain, hit parts of Myanmar and Bangladesh, forcing mass evacuations ahead of the storm. The cyclone, one of the most powerful to hit the region in the last decade, made landfall on Sunday, May 14, 2023, near Sittwe in Myanmar's Rakhine state. Rain and a storm surge caused widespread flooding in low-lying areas. The United National Office Coordination of Humanitarian Affairs stated that there had been extensive damage among already vulnerable communities and that communications with the affected areas have been difficult.

This collection holds 206 STAC items from 5 satellite acquisitions, captured between 2023-01-03 and 2023-05-22 by WV03 (121), WV02 (85). 

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001007EBB7C00` | 2023-01-03 | WV03 | 0.36 | 52 |
| `104001008216D000` | 2023-02-17 | WV03 | 0.32 | 50 |
| `1040010082988200` | 2023-03-14 | WV03 | 0.34 | 19 |
| `10300100E6747500` | 2023-05-22 | WV02 | 0.57-0.59 | 36 |
| `10300110E84B5A00` | 2023-05-22 | WV02 | 0.52-0.56 | 49 |

Every item has `data-mask`, `ms_analytic`, `pan_analytic`, `visual`. The collection asset `overview` mosaics every scene into one small COG, newest on top.
Every item is a row of [`items.parquet`](https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/bayofbengal-cyclone-mocha-may-23/items.parquet); [AGENTS.md](AGENTS.md) has queries.

## License and source

CC BY-NC 4.0, non-commercial only: credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0"
([licence notice](../../../README.md#license-non-commercial-only)). Mirrored from the
`BayofBengal-Cyclone-Mocha-May-23` collection of the [Maxar Open Data Program](https://maxar-opendata.s3.amazonaws.com/events/catalog.json); the
[Maxar guide](../../../maxar/AGENTS.md) describes the imagery and its quirks.
