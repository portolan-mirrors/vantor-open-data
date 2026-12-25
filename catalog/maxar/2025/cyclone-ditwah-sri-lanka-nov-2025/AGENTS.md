# AGENTS.md: Cyclone Ditwah Sri Lanka November 2025, Maxar Open Data

433 items from 8 acquisitions, 2025-01-17 to 2025-12-05, upstream event `Cyclone-Ditwah-Sri-Lanka-Nov-2025`. COG CRS: `EPSG:32644`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001010C477F00` | 2025-01-17 | WV02 | 0.47 | 76 |
| `103001010C195B00` | 2025-01-17 | WV02 | 0.47-0.49 | 76 |
| `10400100B06C8A00` | 2025-11-30 | WV03 | 0.37-0.38 | 16 |
| `10400100B1570400` | 2025-11-30 | WV03 | 0.36 | 20 |
| `1050010045765700` | 2025-12-01 | GE01 | 0.43-0.44 | 23 |
| `10400100AFC26500` | 2025-12-01 | WV03 | 0.37 | 54 |
| `105001004581DC00` | 2025-12-04 | GE01 | 0.44-0.45 | 20 |
| `102001011D2F3500` | 2025-12-05 | WV01 | 0.69-0.79 | 148 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/cyclone-ditwah-sri-lanka-nov-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(80.068217, 6.897594))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Cyclone-Ditwah-Sri-Lanka-Nov-2025/ard/44/033313301233/2025-12-05/102001011D2F3500-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
