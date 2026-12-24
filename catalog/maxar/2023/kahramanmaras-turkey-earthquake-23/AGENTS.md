# AGENTS.md: Turkey and Syria Earthquake 2023, Maxar Open Data

2,115 items from 76 acquisitions, 2021-02-28 to 2023-03-11, upstream event `Kahramanmaras-turkey-earthquake-23`. COG CRS: `EPSG:32636`, `EPSG:32637`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/kahramanmaras-turkey-earthquake-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(36.404213, 36.105042))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Kahramanmaras-turkey-earthquake-23/ard/37/031133210001/2023-03-11/10300100E49E8000-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `pan_analytic`, `ms_analytic`, `building-centroids`, `building-footprints`, `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask` is missing from some items.
- Acquisitions span 2021 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
