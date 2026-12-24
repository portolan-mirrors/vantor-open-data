# AGENTS.md: Indonesia Earthquake22 2022, Maxar Open Data

124 items from 8 acquisitions, 2021-07-04 to 2022-11-28, upstream event `Indonesia-Earthquake22`. COG CRS: `EPSG:32748`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/indonesia-earthquake22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(107.172636, -6.778394))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Indonesia-Earthquake22/ard/48/300020130202/2022-11-28/10300100DD6AE200-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
