# AGENTS.md: Cyclone Chido 2024, Maxar Open Data

118 items from 29 acquisitions, 2024-05-23 to 2025-01-01, upstream event `Cyclone-Chido-Dec15`. COG CRS: `EPSG:32737`, `EPSG:32738`, `EPSG:32739`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100FB783900` | 2024-05-23 | WV02 | 0.55 | 1 |
| `10300100FBCF0200` | 2024-05-23 | WV02 | 0.50-0.51 | 4 |
| `10300100FCA98200` | 2024-05-23 | WV02 | 0.49 | 4 |
| `105001003B734D00` | 2024-06-04 | GE01 | 0.49 | 5 |
| `10300100FD45EF00` | 2024-06-06 | WV02 | 0.59 | 5 |
| `104001009713BA00` | 2024-06-11 | WV03 | 0.37 | 4 |
| `1040010096411F00` | 2024-06-16 | WV03 | 0.34 | 8 |
| `10300100FAB49300` | 2024-06-17 | WV02 | 0.47 | 1 |
| `10300100FD270C00` | 2024-06-20 | WV02 | 0.57-0.58 | 3 |
| `1040010099BADE00` | 2024-06-22 | WV03 | 0.36-0.37 | 7 |
| `1040010097231700` | 2024-06-23 | WV03 | 0.37 | 3 |
| `1040010098764700` | 2024-06-29 | WV03 | 0.32 | 5 |
| `10400100987A4A00` | 2024-06-29 | WV03 | 0.35 | 6 |
| `105001003C07F000` | 2024-06-29 | GE01 | 0.41 | 8 |
| `10300100FC931700` | 2024-07-01 | WV02 | 0.54-0.55 | 4 |
| `10300100FD302500` | 2024-07-12 | WV02 | 0.53 | 1 |
| `10300100FEAEBC00` | 2024-07-12 | WV02 | 0.58 | 1 |
| `1040010099B49500` | 2024-07-19 | WV03 | 0.39 | 2 |
| `104001009ABAB800` | 2024-07-19 | WV03 | 0.31 | 4 |
| `104001009BD3C900` | 2024-09-01 | WV03 | 0.35 | 1 |
| `104001009990E600` | 2024-09-13 | WV03 | 0.39 | 2 |
| `104001009B1D0C00` | 2024-09-13 | WV03 | 0.35 | 2 |
| `1030010109005A00` | 2024-11-22 | WV02 | 0.55 | 1 |
| `1030010109A55E00` | 2024-11-22 | WV02 | 0.65 | 1 |
| `103001010A3A8400` | 2024-12-14 | WV02 | 0.57-0.58 | 13 |

4 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/cyclone-chido-dec15/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(45.293937, -12.845429))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Cyclone-Chido-Dec15/ard/38/300200022310/2025-01-01/104001009F6F0800-visual.tif`

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask` is missing from some items.
