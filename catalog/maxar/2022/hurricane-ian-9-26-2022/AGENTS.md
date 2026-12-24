# AGENTS.md: Hurricane Ian 9-26-2022, Maxar Open Data

4,207 items from 89 acquisitions, 2021-04-29 to 2022-10-08, upstream event `Hurricane-Ian-9-26-2022`. COG CRS: `EPSG:32617`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/hurricane-ian-9-26-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-81.345626, 28.247627))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Ian-9-26-2022/ard/17/031331113223/2022-10-08/10200100CE910B00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
