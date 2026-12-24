# AGENTS.md: McDougall Creek Wildfire 2023, Maxar Open Data

31 items from 2 acquisitions, 2022-05-18 to 2022-07-14, upstream event `McDougallCreekWildfire-BC-Canada-Aug-23`. COG CRS: `EPSG:32611`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/mcdougallcreekwildfire-bc-canada-aug-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-119.410255, 49.987128))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/McDougallCreekWildfire-BC-Canada-Aug-23/ard/11/013331213123/2022-07-14/105001002D3C0200-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
