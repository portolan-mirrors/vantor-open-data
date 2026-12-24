# AGENTS.md: North India Floods 2023, Maxar Open Data

51 items from 6 acquisitions, 2022-03-07 to 2023-10-06, upstream event `India-Floods-Oct-2023`. COG CRS: `EPSG:32645`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/india-floods-oct-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(88.110421, 27.897334))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/India-Floods-Oct-2023/ard/45/120220030321/2023-10-06/1050010036A0EC00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `data-mask`, `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask` is missing from some items.
