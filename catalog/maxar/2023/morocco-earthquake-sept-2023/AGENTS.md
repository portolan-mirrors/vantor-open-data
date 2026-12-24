# AGENTS.md: Morocco Earthquake 2023, Maxar Open Data

8,724 items from 238 acquisitions, 2010-06-02 to 2023-09-11, upstream event `Morocco-Earthquake-Sept-2023`. COG CRS: `EPSG:32629`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/morocco-earthquake-sept-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-8.100988, 30.547227))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Morocco-Earthquake-Sept-2023/ard/29/120202032201/2023-09-11/10300500E4F92300-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2010 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
