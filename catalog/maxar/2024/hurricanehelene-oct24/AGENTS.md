# AGENTS.md: Hurricane Helene 2024, Maxar Open Data

651 items from 42 acquisitions, 2019-11-09 to 2024-10-06, upstream event `HurricaneHelene-Oct24`. COG CRS: `EPSG:32616`, `EPSG:32617`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/hurricanehelene-oct24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-83.007103, 34.745914))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/HurricaneHelene-Oct24/ard/17/031133233231/2024-10-06/104001009C0CE600-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `data-mask`, `water-mask`, `water-mask-raster` is missing from some items.
- Acquisitions span 2019 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
