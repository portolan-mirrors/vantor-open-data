# AGENTS.md: Vanuatu Earthquake 2024, Maxar Open Data

18 items from 6 acquisitions, 2024-09-21 to 2024-12-02, upstream event `Vanuatu-Earthquake-Dec17`. COG CRS: `EPSG:32759`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/vanuatu-earthquake-dec17/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(168.293219, -17.768723))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Vanuatu-Earthquake-Dec17/ard/59/211331002112/2024-12-02/1030010109153D00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
