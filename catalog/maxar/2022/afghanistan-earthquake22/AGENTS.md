# AGENTS.md: Afghanistan Earthquake 2022, Maxar Open Data

395 items from 15 acquisitions, 2021-06-09 to 2022-06-27, upstream event `afghanistan-earthquake22`. COG CRS: `EPSG:32642`, `EPSG:32645`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100C0C06900` | 2021-06-09 | WV02 | 0.53-0.54 | 18 |
| `10300100C028B900` | 2021-06-09 | WV02 | 0.47 | 50 |
| `10300100BFCFAF00` | 2021-06-09 | WV02 | 0.51-0.54 | 40 |
| `10300100C04CC000` | 2021-06-09 | WV02 | 0.56-0.57 | 40 |
| `10300100C084CC00` | 2021-06-14 | WV02 | 0.57-0.59 | 50 |
| `105001002998D400` | 2022-01-31 | GE01 | 0.42 | 9 |
| `10400100737B8400` | 2022-02-04 | WV03 | 0.38-0.39 | 16 |
| `1040010077B01400` | 2022-06-23 | WV03 | 0.39 | 21 |
| `1040010077468F00` | 2022-06-23 | WV03 | 0.36-0.38 | 20 |
| `10400100777CAA00` | 2022-06-23 | WV03 | 0.35 | 20 |
| `10400100779DDF00` | 2022-06-24 | WV03 | 0.55-0.57 | 42 |
| `105001002CB61600` | 2022-06-25 | GE01 | 0.56-0.59 | 21 |
| `105001002CB9D600` | 2022-06-26 | GE01 | 0.49-0.50 | 12 |
| `10300100D5B4AB00` | 2022-06-27 | WV02 | 0.49-0.50 | 16 |
| `10300100D4928800` | 2022-06-27 | WV02 | 0.51-0.52 | 20 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/afghanistan-earthquake22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(69.72081, 33.156266))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/afghanistan-earthquake22/ard/42/120200201121/2022-06-27/10300100D4928800-visual.tif`

## Particular to this event

- None beyond the program's.
