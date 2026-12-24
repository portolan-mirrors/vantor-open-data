# AGENTS.md: Marshall Fire 2021, Maxar Open Data

15 items from 1 acquisitions, 2021-12-30 to 2021-12-30, upstream event `Marshall-Fire-21-Update`. COG CRS: `EPSG:32613`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10200100BCB1A500` | 2021-12-30 | WV01 | 0.54 | 15 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/marshall-fire-21-update/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-105.104211, 39.926746))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Marshall-Fire-21-Update/ard/13/031131113310/2021-12-30/10200100BCB1A500-visual.tif`

## Particular to this event

- None beyond the program's.
