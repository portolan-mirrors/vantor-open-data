# AGENTS.md: Hurricane Fiona 9-19-2022, Maxar Open Data

274 items from 16 acquisitions, 2022-02-07 to 2022-09-29, upstream event `Hurricane-Fiona-9-19-2022`. COG CRS: `EPSG:32619`, `EPSG:32620`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010073586A00` | 2022-02-07 | WV03 | 0.39 | 23 |
| `10400100735AA800` | 2022-02-12 | WV03 | 0.34-0.35 | 23 |
| `10400100739AD300` | 2022-02-12 | WV03 | 0.36-0.37 | 15 |
| `105001002BD72900` | 2022-05-19 | GE01 | 0.49 | 10 |
| `105001002C5F6600` | 2022-06-07 | GE01 | 0.48 | 13 |
| `10300100D7C2AD00` | 2022-08-03 | WV02 | 0.50-0.51 | 12 |
| `104001007B2A1300` | 2022-09-21 | WV03 | 0.31 | 9 |
| `104001007A2F5600` | 2022-09-22 | WV03 | 0.55-0.56 | 9 |
| `105001002ED01C00` | 2022-09-23 | GE01 | 0.46-0.47 | 9 |
| `105001002F010400` | 2022-09-25 | GE01 | 0.72-0.76 | 22 |
| `105001002F010700` | 2022-09-25 | GE01 | 0.62-0.65 | 19 |
| `105001002F010900` | 2022-09-25 | GE01 | 0.52-0.54 | 16 |
| `105001002F064B00` | 2022-09-26 | GE01 | 0.64-0.69 | 31 |
| `105001002F064C00` | 2022-09-26 | GE01 | 0.55-0.59 | 19 |
| `10200100CC2E3800` | 2022-09-28 | WV01 | 0.57-0.60 | 24 |
| `104001007A43AE00` | 2022-09-29 | WV03 | 0.35 | 20 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/hurricane-fiona-9-19-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-63.504555, 44.648454))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Fiona-9-19-2022/ard/20/031111311022/2022-09-29/104001007A43AE00-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
