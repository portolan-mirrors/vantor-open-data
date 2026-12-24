# AGENTS.md: McDougall Creek Wildfire 2023, Maxar Open Data

31 items from 2 acquisitions, 2022-05-18 to 2022-07-14, upstream event `McDougallCreekWildfire-BC-Canada-Aug-23`. COG CRS: `EPSG:32611`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100D3067400` | 2022-05-18 | WV02 | 0.49-0.50 | 14 |
| `105001002D3C0200` | 2022-07-14 | GE01 | 0.49-0.50 | 17 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/mcdougallcreekwildfire-bc-canada-aug-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-119.410255, 49.987128))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/McDougallCreekWildfire-BC-Canada-Aug-23/ard/11/013331213123/2022-07-14/105001002D3C0200-visual.tif`

## Particular to this event

- None beyond the program's.
