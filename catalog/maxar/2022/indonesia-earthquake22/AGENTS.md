# AGENTS.md: Indonesia Earthquake22 2022, Maxar Open Data

124 items from 8 acquisitions, 2021-07-04 to 2022-11-28, upstream event `Indonesia-Earthquake22`. COG CRS: `EPSG:32748`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001006B084C00` | 2021-07-04 | WV03 | 0.37 | 15 |
| `10300100C5655B00` | 2021-09-09 | WV02 | 0.46 | 4 |
| `10300100C912CA00` | 2021-11-27 | WV02 | 0.57-0.58 | 15 |
| `10300100CB626A00` | 2022-01-04 | WV02 | 0.54-0.55 | 22 |
| `105001002EA2FA00` | 2022-09-14 | GE01 | 0.52 | 12 |
| `10300100DE5CCF00` | 2022-11-23 | WV02 | 0.79-0.80 | 18 |
| `10300100DE2DD700` | 2022-11-28 | WV02 | 0.50 | 13 |
| `10300100DD6AE200` | 2022-11-28 | WV02 | 0.86-0.90 | 25 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/indonesia-earthquake22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(107.172636, -6.778394))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Indonesia-Earthquake22/ard/48/300020130202/2022-11-28/10300100DD6AE200-visual.tif`

## Particular to this event

- None beyond the program's.
