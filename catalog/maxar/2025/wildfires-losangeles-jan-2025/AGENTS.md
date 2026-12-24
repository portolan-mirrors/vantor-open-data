# AGENTS.md: Los Angeles Wildfires 2025, Maxar Open Data

525 items from 40 acquisitions, 2024-12-14 to 2025-01-20, upstream event `WildFires-LosAngeles-Jan-2025`. COG CRS: `EPSG:32611`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/wildfires-losangeles-jan-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-118.528706, 34.004217))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/WildFires-LosAngeles-Jan-2025/ard/11/031311102233/2025-01-20/10400100A1B60B00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `healthy-vegetation-mask`, `healthy-vegetation-mask-raster`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `pan-flare-mask`, `pan-flare-mask-raster`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster` is missing from some items.
