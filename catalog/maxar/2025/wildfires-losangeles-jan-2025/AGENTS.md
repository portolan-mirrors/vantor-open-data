# AGENTS.md: Los Angeles Wildfires 2025, Maxar Open Data

525 items from 40 acquisitions, 2024-12-14 to 2025-01-20, upstream event `WildFires-LosAngeles-Jan-2025`. COG CRS: `EPSG:32611`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001010A705C00` | 2024-12-14 | WV02 | 0.58-0.59 | 12 |
| `104001009F982A00` | 2024-12-14 | WV03 | 0.36 | 7 |
| `10400100A0AEFE00` | 2024-12-14 | WV03 | 0.32 | 4 |
| `10400100A1989500` | 2024-12-14 | WV03 | 0.33-0.34 | 8 |
| `10400100A0BD9A00` | 2024-12-21 | WV03 | 0.38 | 2 |
| `10400100A17B5900` | 2024-12-21 | WV03 | 0.34-0.35 | 17 |
| `105001003FC45900` | 2024-12-25 | GE01 | 0.47 | 5 |
| `10400100A1028F00` | 2024-12-26 | WV03 | 0.37 | 3 |
| `10400100A17E8600` | 2025-01-01 | WV03 | 0.36 | 9 |
| `104001009C64B300` | 2025-01-08 | WV03 | 0.33 | 3 |
| `10400100A1349500` | 2025-01-08 | WV03 | 0.34 | 2 |
| `10400100A24E1900` | 2025-01-08 | WV03 | 0.36 | 2 |
| `104001009F2ED400` | 2025-01-09 | WV03 | 0.39 | 2 |
| `10400100A069A700` | 2025-01-09 | WV03 | 0.37-0.38 | 22 |
| `10400100A20D9300` | 2025-01-09 | WV03 | 0.38-0.39 | 20 |
| `1050010040277300` | 2025-01-10 | GE01 | 0.41-0.42 | 9 |
| `1050010040277400` | 2025-01-10 | GE01 | 0.44 | 2 |
| `1050010040277500` | 2025-01-10 | GE01 | 0.47-0.48 | 7 |
| `103001010B9A1B00` | 2025-01-13 | WV02 | 0.76-0.77 | 39 |
| `103001010C360000` | 2025-01-14 | WV02 | 0.52-0.53 | 9 |
| `103001010C7D2D00` | 2025-01-14 | WV02 | 0.57-0.59 | 19 |
| `10400100A06B8000` | 2025-01-14 | WV03 | 0.36 | 18 |
| `10400100A07CE400` | 2025-01-14 | WV03 | 0.32 | 9 |
| `10400100A0BAD600` | 2025-01-14 | WV03 | 0.33 | 24 |
| `10400100A1AFE700` | 2025-01-14 | WV03 | 0.35-0.38 | 30 |

15 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/wildfires-losangeles-jan-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-118.528706, 34.004217))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/WildFires-LosAngeles-Jan-2025/ard/11/031311102233/2025-01-20/10400100A1B60B00-visual.tif`

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `healthy-vegetation-mask`, `healthy-vegetation-mask-raster`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `pan-flare-mask`, `pan-flare-mask-raster`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster` is missing from some items.
