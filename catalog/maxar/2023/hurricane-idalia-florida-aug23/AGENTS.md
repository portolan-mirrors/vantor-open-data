# AGENTS.md: Hurricane Idalia 2023, Maxar Open Data

677 items from 14 acquisitions, 2017-10-20 to 2023-08-30, upstream event `Hurricane-Idalia-Florida-Aug23`. COG CRS: `EPSG:32617`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001000C7F2100` | 2017-10-20 | GE01 | 0.48-0.53 | 74 |
| `105001000F069300` | 2018-03-21 | GE01 | 0.49-0.52 | 77 |
| `103001008E94E400` | 2019-03-28 | WV02 | 0.49-0.50 | 75 |
| `1040010061205400` | 2020-12-01 | WV03 | 0.34-0.35 | 31 |
| `1050010027D71900` | 2021-10-25 | GE01 | 0.44-0.45 | 56 |
| `10300100CF310800` | 2022-03-18 | WV02 | 0.53 | 50 |
| `10300100D18C0D00` | 2022-04-12 | WV02 | 0.57-0.58 | 31 |
| `1040010077338D00` | 2022-05-12 | WV03 | 0.37-0.38 | 63 |
| `10300100D71DB500` | 2022-07-18 | WV02 | 0.54-0.55 | 48 |
| `10300100DE2A5A00` | 2023-01-11 | WV02 | 0.57-0.58 | 19 |
| `1040010081581C00` | 2023-01-12 | WV03 | 0.33 | 41 |
| `1040010080859100` | 2023-01-12 | WV03 | 0.33-0.35 | 50 |
| `1040010081181200` | 2023-01-12 | WV03 | 0.37 | 39 |
| `10200100DEB4C800` | 2023-08-30 | WV01 | 0.62-0.64 | 23 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/hurricane-idalia-florida-aug23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-82.640159, 28.826239))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Idalia-Florida-Aug23/ard/17/031331100020/2023-08-30/10200100DEB4C800-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2017 to 2023: filter on `datetime` to separate pre-event from post-event imagery.
