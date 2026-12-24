# AGENTS.md: Bay of Bengal Cyclone Mocha 2023, Maxar Open Data

206 items from 5 acquisitions, 2023-01-03 to 2023-05-22, upstream event `BayofBengal-Cyclone-Mocha-May-23`. COG CRS: `EPSG:32646`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001007EBB7C00` | 2023-01-03 | WV03 | 0.36 | 52 |
| `104001008216D000` | 2023-02-17 | WV03 | 0.32 | 50 |
| `1040010082988200` | 2023-03-14 | WV03 | 0.34 | 19 |
| `10300100E6747500` | 2023-05-22 | WV02 | 0.57-0.59 | 36 |
| `10300110E84B5A00` | 2023-05-22 | WV02 | 0.52-0.56 | 49 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/bayofbengal-cyclone-mocha-may-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(92.873912, 20.596523))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/BayofBengal-Cyclone-Mocha-May-23/ard/46/033111333101/2023-05-22/10300110E84B5A00-visual.tif`

## Particular to this event

- None beyond the program's.
