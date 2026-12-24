# AGENTS.md: Typhoons Kalmaegi and Fung-wong November 2025, Maxar Open Data

1,420 items from 31 acquisitions, 2025-03-04 to 2025-11-14, upstream event `Typhoon-Kalmaegi-Nov-2025`. COG CRS: `EPSG:32648`, `EPSG:32649`, `EPSG:32651`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/typhoon-kalmaegi-nov-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(120.678257, 14.846354))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Typhoon-Kalmaegi-Nov-2025/ard/51/033131221332/2025-11-14/103001011EC98300-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
