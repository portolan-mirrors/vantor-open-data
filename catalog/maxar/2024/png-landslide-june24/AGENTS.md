# AGENTS.md: Papua New Guinea Landslide 2024, Maxar Open Data

48 items from 2 acquisitions, 2023-06-27 to 2024-05-27, upstream event `PNG-Landslide-June24`. COG CRS: `EPSG:32754`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10400100864E9900` | 2023-06-27 | WV03 | 0.38-0.39 | 30 |
| `105001003B4A9000` | 2024-05-27 | GE01 | 0.41 | 18 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/png-landslide-june24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(143.443161, -5.475156))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/PNG-Landslide-June24/ard/54/300002332112/2024-05-27/105001003B4A9000-visual.tif`

## Particular to this event

- None beyond the program's.
