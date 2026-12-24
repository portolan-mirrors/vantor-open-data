# AGENTS.md: Nepal Earthquake Apr 2015, Maxar Open Data

12 items from 1 acquisitions, 2023-10-25 to 2023-10-25, upstream event `Nepal-Earthquake-Apr-2015`. COG CRS: `EPSG:32645`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10500100371C7600` | 2023-10-25 | GE01 | 0.48-0.50 | 12 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2015/nepal-earthquake-apr-2015/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(85.59064, 28.251227))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Nepal-Earthquake-Apr-2015/ard/45/031331102320/2023-10-25/10500100371C7600-visual.tif`

## Particular to this event

- Every acquisition is from 2023 or later, after the event year 2015: this is the publisher's data, mirrored as is.
