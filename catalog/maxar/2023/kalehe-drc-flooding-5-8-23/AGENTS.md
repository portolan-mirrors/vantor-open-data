# AGENTS.md: Kalehe DRC Flooding 2023, Maxar Open Data

24 items from 2 acquisitions, 2023-04-10 to 2023-05-12, upstream event `Kalehe-DRC-Flooding-5-8-23`. COG CRS: `EPSG:32735`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/kalehe-drc-flooding-5-8-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(28.943836, -2.09058))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Kalehe-DRC-Flooding-5-8-23/ard/35/300000303231/2023-05-12/1040010084614200-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
