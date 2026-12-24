# AGENTS.md: Texas Flooding July 2025, Maxar Open Data

124 items from 4 acquisitions, 2025-07-08 to 2025-07-09, upstream event `Texas-Flooding-July-2025`. COG CRS: `EPSG:32614`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1030010116430E00` | 2025-07-08 | WV02 | 0.58-0.59 | 23 |
| `10300101172CC800` | 2025-07-08 | WV02 | 0.61-0.62 | 25 |
| `10300101175C9900` | 2025-07-09 | WV02 | 0.64-0.66 | 31 |
| `1050010043672D00` | 2025-07-09 | GE01 | 0.48 | 45 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/texas-flooding-july-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-99.436684, 29.987679))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Texas-Flooding-July-2025/ard/14/031313312111/2025-07-09/1050010043672D00-visual.tif`

## Particular to this event

- None beyond the program's.
