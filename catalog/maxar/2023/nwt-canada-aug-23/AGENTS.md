# AGENTS.md: Northwest Territories Fires 2023, Maxar Open Data

86 items from 4 acquisitions, 2023-08-08 to 2023-08-21, upstream event `NWT-Canada-Aug-23`. COG CRS: `EPSG:32611`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/nwt-canada-aug-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-119.300328, 49.967021))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/NWT-Canada-Aug-23/ard/11/013331213311/2023-08-21/1040010088356D00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
