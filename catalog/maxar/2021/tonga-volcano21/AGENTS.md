# AGENTS.md: Tonga Volcano 2021, Maxar Open Data

339 items from 10 acquisitions, 2021-03-27 to 2022-01-18, upstream event `tonga-volcano21`. COG CRS: `EPSG:32701`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100BC131900` | 2021-03-27 | WV02 | 0.57 | 25 |
| `10300100CCD4E100` | 2022-01-14 | WV02 | 0.52-0.54 | 20 |
| `10500100295B2900` | 2022-01-15 | GE01 | 0.78-0.81 | 51 |
| `10300100CB08B200` | 2022-01-17 | WV02 | 0.51 | 20 |
| `10300100CC09BB00` | 2022-01-17 | WV02 | 0.52 | 18 |
| `10300100CDADC400` | 2022-01-17 | WV02 | 0.51 | 20 |
| `10300100CB37CA00` | 2022-01-17 | WV02 | 0.54-0.55 | 85 |
| `1040010071C26C00` | 2022-01-18 | WV03 | 0.40-0.41 | 28 |
| `1040010072C90800` | 2022-01-18 | WV03 | 0.40-0.42 | 35 |
| `10400100718A2000` | 2022-01-18 | WV03 | 0.42-0.43 | 37 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/tonga-volcano21/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-175.20046, -21.333888))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/tonga-volcano21/ard/01/300222122101/2022-01-18/10400100718A2000-visual.tif`

## Particular to this event

- None beyond the program's.
