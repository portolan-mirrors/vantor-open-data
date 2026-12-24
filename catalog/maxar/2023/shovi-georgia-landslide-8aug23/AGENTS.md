# AGENTS.md: Shovi Landslide 2023, Maxar Open Data

18 items from 3 acquisitions, 2011-09-19 to 2023-08-08, upstream event `shovi-georgia-landslide-8Aug23`. COG CRS: `EPSG:32638`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10504100013A2F00` | 2011-09-19 | GE01 | 0.49 | 4 |
| `105001000A76A200` | 2017-06-27 | GE01 | 0.46-0.47 | 9 |
| `104001008931FF00` | 2023-08-08 | WV03 | 0.38 | 5 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/shovi-georgia-landslide-8aug23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(43.779352, 42.746451))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/shovi-georgia-landslide-8Aug23/ard/38/031113103302/2023-08-08/104001008931FF00-visual.tif`

## Particular to this event

- Acquisitions span 2011 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
