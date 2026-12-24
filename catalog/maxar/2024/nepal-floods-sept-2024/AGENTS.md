# AGENTS.md: Nepal Flooding 2024, Maxar Open Data

533 items from 17 acquisitions, 2022-03-26 to 2024-10-06, upstream event `Nepal-Floods-Sept-2024`. COG CRS: `EPSG:32644`, `EPSG:32645`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100D0939200` | 2022-03-26 | WV02 | 0.58-0.59 | 39 |
| `10200100C45E6A00` | 2022-05-25 | WV01 | 0.59-0.61 | 40 |
| `104001007E549C00` | 2022-11-22 | WV03 | 0.37 | 15 |
| `10300100E30B3400` | 2023-03-28 | WV02 | 0.58-0.59 | 36 |
| `1040010085132700` | 2023-04-04 | WV03 | 0.32 | 15 |
| `10200100D7BBA500` | 2023-05-09 | WV01 | 0.53-0.55 | 52 |
| `10300100F2BCCF00` | 2024-01-13 | WV02 | 0.55-0.56 | 20 |
| `10300100F5AB8000` | 2024-01-13 | WV02 | 0.56-0.57 | 10 |
| `10200100EC671A00` | 2024-04-25 | WV01 | 0.51 | 40 |
| `10200100EDC41500` | 2024-04-25 | WV01 | 0.49-0.50 | 40 |
| `10200100EDC72A00` | 2024-04-25 | WV01 | 0.62-0.64 | 41 |
| `10200100EFADC400` | 2024-04-25 | WV01 | 0.55-0.59 | 40 |
| `1040010095519A00` | 2024-04-25 | WV03 | 0.33 | 20 |
| `10300100FC189500` | 2024-05-29 | WV02 | 0.55-0.57 | 45 |
| `10300100FC47D100` | 2024-06-04 | WV02 | 0.50-0.51 | 40 |
| `105001003E1F0500` | 2024-10-06 | GE01 | 0.71-0.75 | 25 |
| `105001003E1F0600` | 2024-10-06 | GE01 | 0.53-0.55 | 15 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/nepal-floods-sept-2024/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(85.387734, 27.765132))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Nepal-Floods-Sept-2024/ard/45/031331122002/2024-10-06/105001003E1F0600-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2022 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
