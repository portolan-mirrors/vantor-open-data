# AGENTS.md: Hurricane Melissa October 2025, Maxar Open Data

8,469 items from 134 acquisitions, 2022-10-13 to 2025-11-09, upstream event `Hurricane-Melissa-Oct-2025`. COG CRS: `EPSG:32617`, `EPSG:32618`, `EPSG:32619`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001007D5F5100` | 2022-10-13 | WV03 | 0.32 | 100 |
| `104001008238F900` | 2023-02-22 | WV03 | 0.31-0.32 | 18 |
| `10400100825D5400` | 2023-03-06 | WV03 | 0.34 | 24 |
| `104001008A874300` | 2023-08-13 | WV03 | 0.34 | 16 |
| `104001008DAD2900` | 2023-10-15 | WV03 | 0.32-0.33 | 26 |
| `104001008CB62200` | 2023-10-28 | WV03 | 0.36 | 18 |
| `104001008C6E8B00` | 2023-11-03 | WV03 | 0.32 | 24 |
| `104001008FCDEC00` | 2024-01-11 | WV03 | 0.38 | 27 |
| `1040010093CDE200` | 2024-03-21 | WV03 | 0.33 | 16 |
| `10400100972CEF00` | 2024-06-25 | WV03 | 0.32 | 16 |
| `1040010097D85100` | 2024-06-30 | WV03 | 0.38 | 67 |
| `1040010099735300` | 2024-07-20 | WV03 | 0.38-0.39 | 16 |
| `10400100980A4B00` | 2024-07-21 | WV03 | 0.33 | 16 |
| `104001009C1BF800` | 2024-08-09 | WV03 | 0.31 | 16 |
| `104001009D840B00` | 2024-08-15 | WV03 | 0.37 | 16 |
| `104001009C5DE300` | 2024-09-20 | WV03 | 0.36-0.37 | 19 |
| `104001109DBCE400` | 2024-10-14 | WV03 | 0.36 | 18 |
| `104001009EB89B00` | 2024-11-02 | WV03 | 0.36 | 19 |
| `10400100A309BF00` | 2025-02-03 | WV03 | 0.34-0.35 | 19 |
| `10400100A268FD00` | 2025-02-16 | WV03 | 0.35-0.36 | 20 |
| `10400100A2552200` | 2025-03-06 | WV03 | 0.32 | 15 |
| `10400100A3750100` | 2025-04-06 | WV03 | 0.34 | 17 |
| `10400100AEBB2300` | 2025-10-20 | WV03 | 0.33-0.34 | 16 |
| `103001011C343100` | 2025-10-23 | WV02 | 0.57-0.58 | 59 |
| `103001011D441E00` | 2025-10-29 | WV02 | 0.68-0.73 | 80 |

109 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/hurricane-melissa-oct-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-76.481204, 21.001095))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Melissa-Oct-2025/ard/18/033111302223/2025-11-09/10400100B1A8E900-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2022 to 2025: filter on `datetime` to separate pre-event from post-event imagery.
