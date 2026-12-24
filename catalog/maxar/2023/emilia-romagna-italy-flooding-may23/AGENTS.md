# AGENTS.md: Emilia Romagna Italy Flooding 2023, Maxar Open Data

245 items from 11 acquisitions, 2015-05-28 to 2023-05-23, upstream event `Emilia-Romagna-Italy-flooding-may23`. COG CRS: `EPSG:32632`, `EPSG:32633`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/emilia-romagna-italy-flooding-may23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(12.377892, 44.338589))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Emilia-Romagna-Italy-flooding-may23/ard/33/031111212112/2023-05-23/1050010033C95B00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `data-mask`, `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask` is missing from some items.
- Acquisitions span 2015 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
