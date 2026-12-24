# AGENTS.md: Iceland Volcano 2023, Maxar Open Data

32 items from 1 acquisitions, 2023-07-08 to 2023-07-08, upstream event `Iceland-Volcano_Eruption-Dec-2023`. COG CRS: `EPSG:32627`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/iceland-volcano-eruption-dec-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-22.295196, 64.080021))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Iceland-Volcano_Eruption-Dec-2023/ard/27/013113330031/2023-07-08/105005005BDEA700-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
