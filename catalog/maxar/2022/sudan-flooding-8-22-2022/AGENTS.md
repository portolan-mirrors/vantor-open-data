# AGENTS.md: Sudan Flooding 2022, Maxar Open Data

57 items from 7 acquisitions, 2022-03-23 to 2022-09-07, upstream event `Sudan-flooding-8-22-2022`. COG CRS: `EPSG:32634`, `EPSG:32637`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001002A97E200` | 2022-03-23 | GE01 | 0.43-0.44 | 6 |
| `104001007487BA00` | 2022-03-24 | WV03 | 0.35 | 6 |
| `104001007ABC4D00` | 2022-07-07 | WV03 | 0.39 | 9 |
| `10200100C99E2700` | 2022-08-27 | WV01 | 0.84-0.86 | 9 |
| `105001002E48BA00` | 2022-08-27 | GE01 | 0.72 | 9 |
| `104001007BB6D600` | 2022-09-02 | WV03 | 0.55-0.56 | 9 |
| `105001002E827C00` | 2022-09-07 | GE01 | 0.67-0.68 | 9 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/sudan-flooding-8-22-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(23.34223, 10.551925))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Sudan-flooding-8-22-2022/ard/34/122200130231/2022-09-07/105001002E827C00-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
