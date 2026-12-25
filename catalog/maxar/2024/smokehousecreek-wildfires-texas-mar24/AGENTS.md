# AGENTS.md: Smokehouse Creek Wildfires 2024, Maxar Open Data

782 items from 16 acquisitions, 2021-07-31 to 2024-03-04, upstream event `SmokeHouseCreek-Wildfires-Texas-Mar24`. COG CRS: `EPSG:32614`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100C33E2200` | 2021-07-31 | WV02 | 0.47 | 64 |
| `10300100C6D49600` | 2021-09-23 | WV02 | 0.53-0.54 | 44 |
| `105001002E402600` | 2022-08-25 | GE01 | 0.41-0.45 | 64 |
| `105001002F299F00` | 2022-10-03 | GE01 | 0.50-0.51 | 21 |
| `10300100DD72CA00` | 2022-12-18 | WV02 | 0.50 | 44 |
| `10300100E8336F00` | 2023-06-16 | WV02 | 0.50-0.51 | 77 |
| `10300100E8599F00` | 2023-06-16 | WV02 | 0.52-0.58 | 70 |
| `10300100EBB7D100` | 2023-08-01 | WV02 | 0.54-0.55 | 96 |
| `10300100EB27F000` | 2023-08-04 | WV02 | 0.54 | 22 |
| `1050010036C23400` | 2023-10-13 | GE01 | 0.45-0.46 | 23 |
| `10300100EE932C00` | 2023-10-17 | WV02 | 0.50-0.51 | 90 |
| `10300100EF6AD700` | 2023-11-08 | WV02 | 0.54 | 5 |
| `1050010039531300` | 2024-03-01 | GE01 | 0.43-0.48 | 68 |
| `10300100F6038B00` | 2024-03-01 | WV02 | 0.50 | 6 |
| `1050010039625500` | 2024-03-04 | GE01 | 0.43-0.47 | 52 |
| `1050010039625600` | 2024-03-04 | GE01 | 0.42 | 36 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/smokehousecreek-wildfires-texas-mar24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-100.806249, 36.010534))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/SmokeHouseCreek-Wildfires-Texas-Mar24/ard/14/031133211131/2024-03-04/1050010039625600-visual.tif`

## Particular to this event

- Acquisitions span 2021 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
