# AGENTS.md: Smokehouse Creek Wildfires 2024, Maxar Open Data

782 items from 16 acquisitions, 2021-07-31 to 2024-03-04, upstream event `SmokeHouseCreek-Wildfires-Texas-Mar24`. COG CRS: `EPSG:32614`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/smokehousecreek-wildfires-texas-mar24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-100.806249, 36.010534))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/SmokeHouseCreek-Wildfires-Texas-Mar24/ard/14/031133211131/2024-03-04/1050010039625600-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2021 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
