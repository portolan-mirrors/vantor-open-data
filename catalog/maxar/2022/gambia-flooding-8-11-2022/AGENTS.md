# AGENTS.md: Gambia flooding 8-11-2022, Maxar Open Data

80 items from 6 acquisitions, 2022-03-15 to 2022-08-13, upstream event `Gambia-flooding-8-11-2022`. COG CRS: `EPSG:32628`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010073D77D00` | 2022-03-15 | WV03 | 0.39 | 10 |
| `10300100CFC9A500` | 2022-03-15 | WV02 | 0.47 | 18 |
| `105001002BD68F00` | 2022-05-19 | GE01 | 0.51-0.52 | 6 |
| `104001007A565700` | 2022-08-13 | WV03 | 0.39-0.40 | 18 |
| `104001007C806A00` | 2022-08-13 | WV03 | 0.47-0.48 | 20 |
| `104001007B1A7600` | 2022-08-13 | WV03 | 0.50-0.52 | 8 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/gambia-flooding-8-11-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-16.570575, 13.450518))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Gambia-flooding-8-11-2022/ard/28/033133031330/2022-08-13/104001007B1A7600-visual.tif`

## Particular to this event

- None beyond the program's.
