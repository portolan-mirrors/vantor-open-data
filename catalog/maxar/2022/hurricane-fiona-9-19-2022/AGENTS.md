# AGENTS.md: Hurricane Fiona 9-19-2022, Maxar Open Data

274 items from 16 acquisitions, 2022-02-07 to 2022-09-29, upstream event `Hurricane-Fiona-9-19-2022`. COG CRS: `EPSG:32619`, `EPSG:32620`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/hurricane-fiona-9-19-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-63.504555, 44.648454))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Fiona-9-19-2022/ard/20/031111311022/2022-09-29/104001007A43AE00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
