# AGENTS.md: Libya Floods 2023, Maxar Open Data

186 items from 15 acquisitions, 2023-01-22 to 2023-09-22, upstream event `Libya-Floods-Sept-2023`. COG CRS: `EPSG:32634`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300500D8F96700` | 2023-01-22 | WV02 | 0.47 | 6 |
| `1050050058DEA900` | 2023-06-23 | GE01 | 0.51-0.52 | 14 |
| `1050050059DEBF00` | 2023-06-29 | GE01 | 0.42 | 7 |
| `105005005ADE7C00` | 2023-07-01 | GE01 | 0.46-0.47 | 25 |
| `1040010087AB7E00` | 2023-08-01 | WV03 | 0.32-0.33 | 9 |
| `10300100EC0F0E00` | 2023-08-20 | WV02 | 0.51 | 15 |
| `1050050064DEAB00` | 2023-08-30 | GE01 | 0.50-0.51 | 6 |
| `10500100363D0900` | 2023-09-13 | GE01 | 0.42 | 20 |
| `10500100363D0A00` | 2023-09-13 | GE01 | 0.42 | 16 |
| `10300100ED0AD100` | 2023-09-14 | WV02 | 0.49 | 8 |
| `10300100EDD79100` | 2023-09-14 | WV02 | 0.50 | 12 |
| `104001008B282A00` | 2023-09-15 | WV03 | 0.37-0.38 | 12 |
| `10500100364AF200` | 2023-09-16 | GE01 | 0.43-0.44 | 12 |
| `104001008BAC6F00` | 2023-09-20 | WV03 | 0.36-0.37 | 12 |
| `10300100ED044500` | 2023-09-22 | WV02 | 0.47 | 12 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/libya-floods-sept-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(20.894077, 32.445319))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Libya-Floods-Sept-2023/ard/34/031311331130/2023-09-22/10300100ED044500-visual.tif`

## Particular to this event

- None beyond the program's.
