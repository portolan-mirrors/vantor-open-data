# AGENTS.md: Typhoons Kalmaegi and Fung-wong November 2025, Maxar Open Data

1,420 items from 31 acquisitions, 2025-03-04 to 2025-11-14, upstream event `Typhoon-Kalmaegi-Nov-2025`. COG CRS: `EPSG:32648`, `EPSG:32649`, `EPSG:32651`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10400100A1616C00` | 2025-03-04 | WV03 | 0.36 | 16 |
| `103001011E5A8900` | 2025-11-09 | WV02 | 0.69-0.70 | 28 |
| `10400100B11A5F00` | 2025-11-09 | WV03 | 0.50-0.52 | 198 |
| `1050010045253300` | 2025-11-09 | GE01 | 0.54-0.62 | 79 |
| `102001011B156F00` | 2025-11-09 | WV01 | 0.58-0.59 | 26 |
| `102001011C2A2400` | 2025-11-09 | WV01 | 0.54-0.56 | 25 |
| `10400100AE552200` | 2025-11-10 | WV03 | 0.35 | 61 |
| `10400100B29F1700` | 2025-11-11 | WV03 | 0.50-0.51 | 42 |
| `103001011E066900` | 2025-11-11 | WV02 | 0.46 | 16 |
| `103001011D6CBE00` | 2025-11-11 | WV02 | 0.47 | 12 |
| `102001011A1E0700` | 2025-11-11 | WV01 | 0.79-0.84 | 63 |
| `102001011B166800` | 2025-11-11 | WV01 | 0.85-0.91 | 71 |
| `102001011B093000` | 2025-11-11 | WV01 | 0.85-0.93 | 74 |
| `103001011F77CA00` | 2025-11-12 | WV02 | 0.79-0.82 | 62 |
| `103001011E2AD300` | 2025-11-12 | WV02 | 0.61-0.63 | 42 |
| `103001011F901300` | 2025-11-12 | WV02 | 0.67-0.70 | 33 |
| `10400100AF49D500` | 2025-11-12 | WV03 | 0.55-0.57 | 28 |
| `10400100AF087800` | 2025-11-12 | WV03 | 0.47-0.48 | 24 |
| `10400100AF491A00` | 2025-11-12 | WV03 | 0.36-0.37 | 48 |
| `102001011BC24E00` | 2025-11-12 | WV01 | 0.56-0.59 | 83 |
| `1020010118801100` | 2025-11-12 | WV01 | 0.52-0.53 | 79 |
| `102001011C980300` | 2025-11-12 | WV01 | 0.56-0.57 | 25 |
| `102001011BBE5900` | 2025-11-12 | WV01 | 0.52-0.53 | 28 |
| `102001011C520500` | 2025-11-12 | WV01 | 0.68-0.72 | 33 |
| `102001011CCD0600` | 2025-11-12 | WV01 | 0.74-0.76 | 35 |

6 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/typhoon-kalmaegi-nov-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(120.678257, 14.846354))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Typhoon-Kalmaegi-Nov-2025/ard/51/033131221332/2025-11-14/103001011EC98300-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
