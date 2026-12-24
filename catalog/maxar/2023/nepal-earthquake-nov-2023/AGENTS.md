# AGENTS.md: Nepal Earthquake 2023, Maxar Open Data

697 items from 8 acquisitions, 2014-12-04 to 2023-11-09, upstream event `Nepal-Earthquake-Nov-2023`. COG CRS: `EPSG:32644`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/nepal-earthquake-nov-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(81.878351, 28.429098))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Nepal-Earthquake-Nov-2023/ard/44/120220012023/2023-11-09/10300100F0446700-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `healthy-vegetation-mask`, `healthy-vegetation-mask-raster`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `pan-flare-mask`, `pan-flare-mask-raster`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster` is missing from some items.
- Acquisitions span 2014 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
