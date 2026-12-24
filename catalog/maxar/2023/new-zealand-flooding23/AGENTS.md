# AGENTS.md: New Zealand Flooding 2023, Maxar Open Data

37 items from 3 acquisitions, 2022-11-01 to 2023-02-08, upstream event `New-Zealand-Flooding23`. COG CRS: `EPSG:32760`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/new-zealand-flooding23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(174.764549, -36.774501))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/New-Zealand-Flooding23/ard/60/213311213220/2023-02-08/10300100E23B4300-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
