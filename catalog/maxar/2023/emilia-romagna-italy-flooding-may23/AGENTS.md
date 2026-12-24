# AGENTS.md: Emilia Romagna Italy Flooding 2023, Maxar Open Data

245 items from 11 acquisitions, 2015-05-28 to 2023-05-23, upstream event `Emilia-Romagna-Italy-flooding-may23`. COG CRS: `EPSG:32632`, `EPSG:32633`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1050410012C31100` | 2015-05-28 | GE01 | 0.49-0.50 | 14 |
| `1040010030544E00` | 2017-08-08 | WV03 | 0.34 | 4 |
| `103005009DF96A00` | 2020-04-16 | WV02 | 0.47 | 14 |
| `10300100BF164000` | 2021-05-20 | WV02 | 0.57-0.58 | 10 |
| `10300100C48E0A00` | 2021-08-20 | WV02 | 0.50 | 15 |
| `10300100C5C14E00` | 2021-08-26 | WV02 | 0.52 | 5 |
| `104005003ADC5C00` | 2021-10-29 | WV03 | 0.37-0.38 | 14 |
| `10300500CCF8B300` | 2022-05-21 | WV02 | 0.50 | 17 |
| `1050010032B2A600` | 2023-04-06 | GE01 | 0.44-0.45 | 20 |
| `10300500DDF89E00` | 2023-04-23 | WV02 | 0.54 | 12 |
| `1050010033C95B00` | 2023-05-23 | GE01 | 0.55-0.68 | 120 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/emilia-romagna-italy-flooding-may23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(12.377892, 44.338589))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Emilia-Romagna-Italy-flooding-may23/ard/33/031111212112/2023-05-23/1050010033C95B00-visual.tif`

## Particular to this event

- Check the asset key before you request it: `data-mask`, `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask` is missing from some items.
- Acquisitions span 2015 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
