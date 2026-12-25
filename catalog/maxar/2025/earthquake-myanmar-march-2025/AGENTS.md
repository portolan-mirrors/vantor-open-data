# AGENTS.md: Myanmar Earthquake 2025, Maxar Open Data

200 items from 29 acquisitions, 2025-02-02 to 2025-04-04, upstream event `Earthquake-Myanmar-March-2025`. COG CRS: `EPSG:32646`, `EPSG:32647`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001010CB46500` | 2025-02-02 | WV02 | 0.48 | 2 |
| `103001010E61BB00` | 2025-02-07 | WV02 | 0.56 | 6 |
| `103001010E9B2E00` | 2025-02-13 | WV02 | 0.48 | 1 |
| `10400100A39C6A00` | 2025-02-14 | WV03 | 0.35 | 4 |
| `10400100A4C67F00` | 2025-02-14 | WV03 | 0.38 | 4 |
| `10400100A19FD600` | 2025-02-15 | WV03 | 0.34 | 8 |
| `103001010E654B00` | 2025-03-01 | WV02 | 0.53-0.54 | 3 |
| `103001010E27AD00` | 2025-03-04 | WV02 | 0.49 | 1 |
| `103001010E80EA00` | 2025-03-06 | WV02 | 0.51-0.52 | 6 |
| `103001010F543300` | 2025-03-09 | WV02 | 0.47 | 12 |
| `103001010FC3A800` | 2025-03-09 | WV02 | 0.54 | 3 |
| `10400100A615E200` | 2025-03-12 | WV03 | 0.31 | 1 |
| `10500100412C0A00` | 2025-03-15 | GE01 | 0.47-0.48 | 12 |
| `10400100A3945000` | 2025-03-18 | WV03 | 0.35-0.36 | 4 |
| `103001010F5F2A00` | 2025-03-20 | WV02 | 0.48 | 12 |
| `103001010FCDBB00` | 2025-03-23 | WV02 | 0.53 | 10 |
| `1030010110872E00` | 2025-03-23 | WV02 | 0.54-0.56 | 4 |
| `10500100415E6E00` | 2025-03-26 | GE01 | 0.46-0.47 | 12 |
| `103001011065E700` | 2025-03-28 | WV02 | 0.52 | 12 |
| `10300101109AA200` | 2025-03-29 | WV02 | 0.55 | 1 |
| `10400100A4699C00` | 2025-03-30 | WV03 | 0.37 | 4 |
| `10300101108FC600` | 2025-03-31 | WV02 | 0.49-0.50 | 10 |
| `1030010110C88400` | 2025-03-31 | WV02 | 0.48 | 6 |
| `1030010110B24A00` | 2025-04-03 | WV02 | 0.48-0.49 | 14 |
| `103001011008D900` | 2025-04-03 | WV02 | 0.49 | 8 |

4 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/earthquake-myanmar-march-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(100.590103, 13.739042))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Earthquake-Myanmar-March-2025/ard/47/122022120010/2025-04-04/102001010D34B900-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
