# AGENTS.md: Northwest Territories Fires 2023, Maxar Open Data

86 items from 4 acquisitions, 2023-08-08 to 2023-08-21, upstream event `NWT-Canada-Aug-23`. COG CRS: `EPSG:32611`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001008B463900` | 2023-08-08 | WV03 | 0.32 | 16 |
| `104001008892B200` | 2023-08-15 | WV03 | 0.34 | 16 |
| `1040010088356D00` | 2023-08-21 | WV03 | 0.50-0.54 | 29 |
| `104001008A8DAA00` | 2023-08-21 | WV03 | 0.46-0.47 | 25 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/nwt-canada-aug-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-119.300328, 49.967021))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/NWT-Canada-Aug-23/ard/11/013331213311/2023-08-21/1040010088356D00-visual.tif`

## Particular to this event

- None beyond the program's.
