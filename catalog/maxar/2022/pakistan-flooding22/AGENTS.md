# AGENTS.md: Pakistan Flooding 2022, Maxar Open Data

2,549 items from 63 acquisitions, 2019-11-29 to 2022-10-11, upstream event `pakistan-flooding22`. COG CRS: `EPSG:32642`, `EPSG:32643`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010055A5E300` | 2019-11-29 | WV03 | 0.36 | 19 |
| `1040010056061500` | 2019-12-23 | WV03 | 0.39 | 10 |
| `104001005981D000` | 2020-03-09 | WV03 | 0.38 | 12 |
| `104001005C7F6800` | 2020-06-17 | WV03 | 0.37 | 16 |
| `10400100658CED00` | 2021-01-13 | WV03 | 0.36 | 9 |
| `10300100CD5BB300` | 2022-01-23 | WV02 | 0.53-0.55 | 26 |
| `10300100D0172B00` | 2022-03-24 | WV02 | 0.47 | 9 |
| `1040010073509D00` | 2022-03-26 | WV03 | 0.34 | 27 |
| `10300100CFA70700` | 2022-03-29 | WV02 | 0.53 | 36 |
| `10300100D13F6500` | 2022-03-29 | WV02 | 0.54-0.58 | 45 |
| `1040010075532700` | 2022-04-21 | WV03 | 0.37-0.39 | 15 |
| `10300100D22AF400` | 2022-04-25 | WV02 | 0.56-0.58 | 30 |
| `105001002B614B00` | 2022-04-26 | GE01 | 0.41 | 24 |
| `1040010076369100` | 2022-04-28 | WV03 | 0.36-0.37 | 40 |
| `105001002B70AB00` | 2022-04-29 | GE01 | 0.47-0.50 | 39 |
| `10300100D24B1100` | 2022-05-25 | WV02 | 0.51-0.52 | 15 |
| `10300100D432C700` | 2022-06-05 | WV02 | 0.55 | 6 |
| `10300100D5339F00` | 2022-06-24 | WV02 | 0.54-0.57 | 27 |
| `10300100D404DA00` | 2022-06-24 | WV02 | 0.60-0.62 | 45 |
| `105001002D832D00` | 2022-07-28 | GE01 | 0.50-0.52 | 21 |
| `10300100D6CECB00` | 2022-08-01 | WV02 | 0.53 | 6 |
| `10300100D861DD00` | 2022-08-06 | WV02 | 0.65-0.67 | 29 |
| `10300100D7A78E00` | 2022-08-06 | WV02 | 0.59-0.66 | 66 |
| `10300100D8A30B00` | 2022-08-06 | WV02 | 0.66-0.69 | 103 |
| `10300100D820C400` | 2022-08-06 | WV02 | 0.70-0.80 | 104 |

38 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/pakistan-flooding22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(72.51916, 35.558925))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/pakistan-flooding22/ard/43/031133212211/2022-10-11/105001002F4D9C00-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2019 to 2022: filter on `datetime` to separate pre-event from post-event imagery.
