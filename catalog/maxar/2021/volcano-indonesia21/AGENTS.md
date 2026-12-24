# AGENTS.md: Mount Semeru Eruption 2021, Maxar Open Data

284 items from 7 acquisitions, 2019-05-18 to 2021-12-11, upstream event `volcano-indonesia21`. COG CRS: `EPSG:32749`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10500100164C2D00` | 2019-05-18 | GE01 | 0.50-0.51 | 78 |
| `1050010019B44B00` | 2019-11-15 | GE01 | 0.44-0.45 | 36 |
| `10300100C2996600` | 2021-07-12 | WV02 | 0.56-0.59 | 45 |
| `10300100CA7F9E00` | 2021-12-08 | WV02 | 0.56-0.57 | 31 |
| `1050010028AC8900` | 2021-12-10 | GE01 | 0.63-0.66 | 38 |
| `10300100CA894800` | 2021-12-11 | WV02 | 0.46-0.47 | 28 |
| `10300100CA966300` | 2021-12-11 | WV02 | 0.47 | 28 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/volcano-indonesia21/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(113.331647, -8.067552))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/volcano-indonesia21/ard/49/300020330031/2021-12-11/10300100CA894800-visual.tif`

## Particular to this event

- Acquisitions span 2019 to 2021: filter on `datetime` to separate pre-event from post-event imagery.
- 284 items name upstream assets the bucket does not hold (`cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `ms_analytic`, `pan_analytic`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster`). Those hrefs answer 404, so the mirror drops them and lists their keys in `odp:missing_assets`.
