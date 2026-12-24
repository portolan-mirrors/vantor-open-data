# AGENTS.md: Hurricane Maria PuertoRico Oct 2017, Maxar Open Data

46 items from 2 acquisitions, 2017-08-29 to 2017-10-12, upstream event `Hurricane-Maria-PuertoRico-Oct-2017`. COG CRS: `EPSG:32619`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2017/hurricane-maria-puertorico-oct-2017/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-66.095166, 18.475295))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Maria-PuertoRico-Oct-2017/ard/19/122002311321/2017-10-12/105001000C60ED00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `healthy-vegetation-mask`, `healthy-vegetation-mask-raster`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `pan-flare-mask`, `pan-flare-mask-raster`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster` is missing from some items.
