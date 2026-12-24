# AGENTS.md: Cyclone Ditwah Sri Lanka November 2025, Maxar Open Data

433 items from 8 acquisitions, 2025-01-17 to 2025-12-05, upstream event `Cyclone-Ditwah-Sri-Lanka-Nov-2025`. COG CRS: `EPSG:32644`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/cyclone-ditwah-sri-lanka-nov-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(80.068217, 6.897594))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Cyclone-Ditwah-Sri-Lanka-Nov-2025/ard/44/033313301233/2025-12-05/102001011D2F3500-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
