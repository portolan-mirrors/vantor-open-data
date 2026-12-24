# AGENTS.md: Safi Morocco Flooding December 2025, Maxar Open Data

37 items from 2 acquisitions, 2025-11-11 to 2025-12-18, upstream event `Morocco-Flooding-Dec-2025`. COG CRS: `EPSG:32629`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/morocco-flooding-dec-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-9.149159, 32.221851))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Morocco-Flooding-Dec-2025/ard/29/031311331323/2025-12-18/10300101205D7300-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
