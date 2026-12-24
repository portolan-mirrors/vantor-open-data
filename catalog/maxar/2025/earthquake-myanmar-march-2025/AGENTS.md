# AGENTS.md: Myanmar Earthquake 2025, Maxar Open Data

200 items from 29 acquisitions, 2025-02-02 to 2025-04-04, upstream event `Earthquake-Myanmar-March-2025`. COG CRS: `EPSG:32646`, `EPSG:32647`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/earthquake-myanmar-march-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(100.590103, 13.739042))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Earthquake-Myanmar-March-2025/ard/47/122022120010/2025-04-04/102001010D34B900-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
