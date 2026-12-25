# AGENTS.md: Maui Fires 2023, Maxar Open Data

123 items from 5 acquisitions, 2023-08-09 to 2023-08-12, upstream event `Maui-Hawaii-fires-Aug-23`. COG CRS: `EPSG:32604`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10503F0006FE4B00` | 2023-08-09 | GE01 | 0.74-0.76 | 44 |
| `10300100EB592000` | 2023-08-09 | WV02 | 0.73-0.75 | 37 |
| `10300100EC8B7900` | 2023-08-12 | WV02 | 0.54 | 12 |
| `10300100EB15FF00` | 2023-08-12 | WV02 | 0.52-0.53 | 14 |
| `105001003590C300` | 2023-08-12 | GE01 | 0.49-0.51 | 16 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/maui-hawaii-fires-aug-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-156.289362, 20.833124))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Maui-Hawaii-fires-Aug-23/ard/04/122000331020/2023-08-12/105001003590C300-visual.tif`

## Particular to this event

- None beyond the program's.
