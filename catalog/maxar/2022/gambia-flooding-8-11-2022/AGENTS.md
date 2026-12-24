# AGENTS.md: Gambia flooding 8-11-2022, Maxar Open Data

80 items from 6 acquisitions, 2022-03-15 to 2022-08-13, upstream event `Gambia-flooding-8-11-2022`. COG CRS: `EPSG:32628`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/gambia-flooding-8-11-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-16.570575, 13.450518))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Gambia-flooding-8-11-2022/ard/28/033133031330/2022-08-13/104001007B1A7600-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
