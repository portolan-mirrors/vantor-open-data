# AGENTS.md: Kentucky Flooding 2022, Maxar Open Data

185 items from 10 acquisitions, 2021-07-03 to 2022-08-07, upstream event `kentucky-flooding-7-29-2022`. COG CRS: `EPSG:32617`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100C12A9500` | 2021-07-03 | WV02 | 0.55-0.56 | 24 |
| `10300100CA830A00` | 2021-12-16 | WV02 | 0.54-0.55 | 24 |
| `1050010028C48D00` | 2021-12-16 | GE01 | 0.41-0.43 | 27 |
| `10300100D42A5600` | 2022-06-18 | WV02 | 0.69-0.70 | 8 |
| `10300100D5B58B00` | 2022-06-23 | WV02 | 0.71-0.73 | 23 |
| `10300100D5BC3800` | 2022-06-23 | WV02 | 0.68-0.69 | 14 |
| `105001002D912700` | 2022-07-30 | GE01 | 0.70-0.72 | 11 |
| `105001002DA58500` | 2022-08-03 | GE01 | 0.71-0.72 | 25 |
| `105001002DAB2F00` | 2022-08-04 | GE01 | 0.45-0.46 | 15 |
| `10300100D8629B00` | 2022-08-07 | WV02 | 0.81-0.83 | 14 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/kentucky-flooding-7-29-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-83.112437, 37.149435))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/kentucky-flooding-7-29-2022/ard/17/031133013012/2022-08-07/10300100D8629B00-visual.tif`

## Particular to this event

- None beyond the program's.
