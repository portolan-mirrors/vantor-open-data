# AGENTS.md: Morocco Earthquake 2023, Maxar Open Data

8,724 items from 238 acquisitions, 2010-06-02 to 2023-09-11, upstream event `Morocco-Earthquake-Sept-2023`. COG CRS: `EPSG:32629`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1030050003F8D200` | 2010-06-02 | WV02 | 0.48 | 28 |
| `1030010006CA6400` | 2010-08-26 | WV02 | 0.48-0.49 | 103 |
| `103001000DA1E700` | 2011-08-26 | WV02 | 0.47-0.50 | 40 |
| `103001001A7CAE00` | 2012-08-29 | WV02 | 0.48 | 43 |
| `10300100295F5E00` | 2013-11-12 | WV02 | 0.47-0.48 | 120 |
| `103001003B745200` | 2014-12-16 | WV02 | 0.47-0.48 | 111 |
| `103001003B299500` | 2014-12-16 | WV02 | 0.47-0.48 | 104 |
| `1040010006B2B200` | 2015-01-08 | WV03 | 0.31-0.32 | 93 |
| `1050410012230300` | 2015-02-01 | GE01 | 0.47-0.49 | 16 |
| `1030010053894200` | 2016-04-17 | WV02 | 0.47-0.48 | 74 |
| `1050010007D50700` | 2017-01-20 | GE01 | 0.43-0.49 | 119 |
| `10400100300A1900` | 2017-08-25 | WV03 | 0.34 | 41 |
| `1030010076672300` | 2017-12-15 | WV02 | 0.49-0.50 | 117 |
| `104001003659B000` | 2017-12-28 | WV03 | 0.37-0.38 | 30 |
| `1040010037027600` | 2018-01-03 | WV03 | 0.34-0.35 | 16 |
| `1040010037542B00` | 2018-01-03 | WV03 | 0.37-0.38 | 16 |
| `104001003E687200` | 2018-06-28 | WV03 | 0.36 | 20 |
| `104001003F7B9A00` | 2018-07-17 | WV03 | 0.36-0.38 | 97 |
| `10400100406FA800` | 2018-07-23 | WV03 | 0.33-0.34 | 66 |
| `1040010040D30400` | 2018-07-23 | WV03 | 0.34-0.39 | 71 |
| `104001003FAD9700` | 2018-07-29 | WV03 | 0.36 | 65 |
| `1030010083A10700` | 2018-08-09 | WV02 | 0.48-0.49 | 96 |
| `103001008244DA00` | 2018-08-09 | WV02 | 0.47-0.48 | 91 |
| `10400100405FEB00` | 2018-08-17 | WV03 | 0.34 | 96 |
| `69ba0f63-4e24-41b8-bdac-7de80adc868c-inv` | 2018-08-20 | WV04 | 0.39-0.40 | 35 |

213 more acquisitions are in `items.parquet` (group by `catalog_id`).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/morocco-earthquake-sept-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-8.100988, 30.547227))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Morocco-Earthquake-Sept-2023/ard/29/120202032201/2023-09-11/10300500E4F92300-visual.tif`

## Particular to this event

- Acquisitions span 2010 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
