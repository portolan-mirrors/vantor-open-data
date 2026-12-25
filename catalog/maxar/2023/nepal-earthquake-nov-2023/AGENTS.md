# AGENTS.md: Nepal Earthquake 2023, Maxar Open Data

697 items from 8 acquisitions, 2014-12-04 to 2023-11-09, upstream event `Nepal-Earthquake-Nov-2023`. COG CRS: `EPSG:32644`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001003B39FB00` | 2014-12-04 | WV02 | 0.50 | 9 |
| `10300100EF116000` | 2023-11-08 | WV02 | 0.72-0.74 | 33 |
| `10300100EF530C00` | 2023-11-09 | WV02 | 0.79-0.85 | 127 |
| `10300100F0347800` | 2023-11-09 | WV02 | 0.71-0.83 | 123 |
| `10300100F0515300` | 2023-11-09 | WV02 | 0.63-0.72 | 113 |
| `10300100F0921000` | 2023-11-09 | WV02 | 0.62-0.64 | 94 |
| `10300100F0D1BA00` | 2023-11-09 | WV02 | 0.58-0.63 | 108 |
| `10300100F0446700` | 2023-11-09 | WV02 | 0.58-0.59 | 90 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/nepal-earthquake-nov-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(81.878351, 28.429098))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Nepal-Earthquake-Nov-2023/ard/44/120220012023/2023-11-09/10300100F0446700-visual.tif`

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `healthy-vegetation-mask`, `healthy-vegetation-mask-raster`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `pan-flare-mask`, `pan-flare-mask-raster`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster` is missing from some items.
- Acquisitions span 2014 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
