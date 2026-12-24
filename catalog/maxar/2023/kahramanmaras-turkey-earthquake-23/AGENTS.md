# AGENTS.md: Turkey and Syria Earthquake 2023, Maxar Open Data

2,115 items from 76 acquisitions, 2021-02-28 to 2023-03-11, upstream event `Kahramanmaras-turkey-earthquake-23`. COG CRS: `EPSG:32636`, `EPSG:32637`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010067C49900` | 2021-02-28 | WV03 | 0.39 | 12 |
| `10200100B5C3A800` | 2021-08-17 | WV01 | 0.52 | 6 |
| `104001006D138700` | 2021-08-18 | WV03 | 0.36 | 4 |
| `10500500F0DD9700` | 2021-09-09 | GE01 | 0.49-0.50 | 9 |
| `10300500BFF94800` | 2021-09-27 | WV02 | 0.59-0.60 | 12 |
| `10300500BFF94C00` | 2021-09-27 | WV02 | 0.51 | 4 |
| `10300500BFF95000` | 2021-09-27 | WV02 | 0.57-0.58 | 17 |
| `1040010077137900` | 2022-06-18 | WV03 | 0.37-0.38 | 12 |
| `10300100D6740900` | 2022-07-20 | WV02 | 0.56-0.57 | 14 |
| `10300100D6789800` | 2022-07-20 | WV02 | 0.55 | 8 |
| `10300100D797E100` | 2022-07-26 | WV02 | 0.54 | 4 |
| `10300100D76F1300` | 2022-08-05 | WV02 | 0.58 | 8 |
| `10300100DB913300` | 2022-10-10 | WV02 | 0.51-0.52 | 9 |
| `104001007DAE2D00` | 2022-10-17 | WV03 | 0.35-0.36 | 4 |
| `104001007E564300` | 2022-10-17 | WV03 | 0.36 | 6 |
| `10300100DC08C900` | 2022-10-31 | WV02 | 0.57 | 9 |
| `10300100DD62DB00` | 2022-12-16 | WV02 | 0.57-0.58 | 13 |
| `10300100DF6BFE00` | 2022-12-22 | WV02 | 0.50-0.51 | 9 |
| `10300100DF069700` | 2022-12-27 | WV02 | 0.50 | 4 |
| `10300100E0287700` | 2022-12-27 | WV02 | 0.49-0.50 | 14 |
| `10300100DF1DB000` | 2023-01-02 | WV02 | 0.52-0.53 | 12 |
| `10300100DFA9DD00` | 2023-01-02 | WV02 | 0.55 | 9 |
| `104001008058CD00` | 2023-01-07 | WV03 | 0.37 | 7 |
| `10300500D8F90C00` | 2023-01-18 | WV02 | 0.47 | 4 |
| `10300100E1700300` | 2023-01-26 | WV02 | 0.65-0.66 | 9 |

51 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/kahramanmaras-turkey-earthquake-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(36.404213, 36.105042))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Kahramanmaras-turkey-earthquake-23/ard/37/031133210001/2023-03-11/10300100E49E8000-visual.tif`

## Particular to this event

- Check the asset key before you request it: `pan_analytic`, `ms_analytic` is missing from some items.
- Acquisitions span 2021 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
- 19 items name upstream assets the bucket does not hold (`building-centroids`, `building-footprints`, `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`). Those hrefs answer 404, so the mirror drops them and lists their keys in `odp:missing_assets`.
