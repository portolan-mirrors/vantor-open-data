# AGENTS.md: Nigeria Flooding 2024, Maxar Open Data

18 items from 2 acquisitions, 2024-01-12 to 2024-03-25, upstream event `Nigeria-Floods-Sept-2024`. COG CRS: `EPSG:32633`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001003861BB00` | 2024-01-12 | GE01 | 0.43-0.44 | 12 |
| `10300100F6AA7400` | 2024-03-25 | WV02 | 0.47 | 6 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/nigeria-floods-sept-2024/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(13.177137, 11.783057))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Nigeria-Floods-Sept-2024/ard/33/033133233022/2024-03-25/10300100F6AA7400-visual.tif`

## Particular to this event

- None beyond the program's.
