# AGENTS.md: Nigeria Flooding May 2025, Maxar Open Data

18 items from 2 acquisitions, 2023-10-09 to 2025-06-02, upstream event `Nigeria-Flooding-May-2025`. COG CRS: `EPSG:32631`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1050010036AF0F00` | 2023-10-09 | GE01 | 0.41-0.42 | 9 |
| `1050010042BCF300` | 2025-06-02 | GE01 | 0.53-0.54 | 9 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/nigeria-flooding-may-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(5.097039, 9.257965))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Nigeria-Flooding-May-2025/ard/31/122200321132/2025-06-02/1050010042BCF300-visual.tif`

## Particular to this event

- Acquisitions span 2023 to 2025: filter on `datetime` to separate pre-event from post-event imagery.
