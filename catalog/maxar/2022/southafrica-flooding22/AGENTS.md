# AGENTS.md: South Africa Flooding 2022, Maxar Open Data

933 items from 13 acquisitions, 2022-04-12 to 2022-04-21, upstream event `southafrica-flooding22`. COG CRS: `EPSG:32736`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001002B1CF100` | 2022-04-12 | GE01 | 0.43 | 20 |
| `105001002B1CF200` | 2022-04-12 | GE01 | 0.43 | 20 |
| `10200100C2BD1E00` | 2022-04-14 | WV01 | 0.89-0.95 | 201 |
| `10200100C3078400` | 2022-04-14 | WV01 | 0.88-0.96 | 190 |
| `104001007602E200` | 2022-04-14 | WV03 | 0.33 | 28 |
| `10300100D0751B00` | 2022-04-15 | WV02 | 0.57-0.58 | 128 |
| `10300100D0CF0800` | 2022-04-15 | WV02 | 0.59-0.63 | 123 |
| `105001002B2C3300` | 2022-04-15 | GE01 | 0.74-0.75 | 44 |
| `10300100D17EB700` | 2022-04-20 | WV02 | 0.60-0.61 | 26 |
| `10300100D1983D00` | 2022-04-20 | WV02 | 0.48-0.50 | 28 |
| `10400100770EF000` | 2022-04-20 | WV03 | 0.38-0.39 | 53 |
| `105001002B445D00` | 2022-04-20 | GE01 | 0.54-0.55 | 44 |
| `1040010076566100` | 2022-04-21 | WV03 | 0.35-0.36 | 28 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/southafrica-flooding22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(30.992912, -30.007217))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/southafrica-flooding22/ard/36/213131033001/2022-04-21/1040010076566100-visual.tif`

## Particular to this event

- Check the asset key before you request it: `healthy-vegetation-mask`, `healthy-vegetation-mask-raster`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `pan-flare-mask`, `pan-flare-mask-raster`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster`, `ms_analytic` is missing from some items.
- 1 item name upstream assets the bucket does not hold (`ms_analytic`). Those hrefs answer 404, so the mirror drops them and lists their keys in `odp:missing_assets`.
