# AGENTS.md: Yellowstone Flooding 2022, Maxar Open Data

280 items from 5 acquisitions, 2022-06-15 to 2022-06-18, upstream event `yellowstone-flooding22`. COG CRS: `EPSG:32612`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100D4769200` | 2022-06-15 | WV02 | 0.48 | 25 |
| `10300100D5B65A00` | 2022-06-15 | WV02 | 0.56 | 27 |
| `105001002C8C5600` | 2022-06-16 | GE01 | 0.44-0.46 | 30 |
| `10300100D4AFA800` | 2022-06-18 | WV02 | 0.50-0.51 | 106 |
| `10300100D51B8C00` | 2022-06-18 | WV02 | 0.49-0.50 | 92 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/yellowstone-flooding22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-110.531954, 45.720186))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/yellowstone-flooding22/ard/12/120000002133/2022-06-18/10300100D51B8C00-visual.tif`

## Particular to this event

- None beyond the program's.
