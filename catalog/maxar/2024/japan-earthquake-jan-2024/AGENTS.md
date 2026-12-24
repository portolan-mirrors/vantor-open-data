# AGENTS.md: Japan Earthquake Jan 2024, Maxar Open Data

242 items from 11 acquisitions, 2023-08-29 to 2024-01-02, upstream event `Japan-Earthquake-Jan-2024`. COG CRS: `EPSG:32653`, `EPSG:32654`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/japan-earthquake-jan-2024/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(137.255899, 36.650178))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Japan-Earthquake-Jan-2024/ard/53/120022121200/2024-01-02/10200100E6D1C700-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
