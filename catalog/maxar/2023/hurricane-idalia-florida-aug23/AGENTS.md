# AGENTS.md: Hurricane Idalia 2023, Maxar Open Data

677 items from 14 acquisitions, 2017-10-20 to 2023-08-30, upstream event `Hurricane-Idalia-Florida-Aug23`. COG CRS: `EPSG:32617`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/hurricane-idalia-florida-aug23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-82.640159, 28.826239))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Idalia-Florida-Aug23/ard/17/031331100020/2023-08-30/10200100DEB4C800-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2017 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
