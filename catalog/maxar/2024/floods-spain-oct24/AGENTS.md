# AGENTS.md: Floods Spain Oct24 2024, Maxar Open Data

136 items from 12 acquisitions, 2024-03-14 to 2024-11-10, upstream event `Floods-Spain-Oct24`. COG CRS: `EPSG:32630`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300500EAF8B400` | 2024-03-14 | WV02 | 0.58-0.59 | 20 |
| `10300500EDF98B00` | 2024-05-25 | WV02 | 0.51-0.52 | 16 |
| `105001003E84F500` | 2024-10-26 | GE01 | 0.47-0.48 | 16 |
| `1050050090DE8700` | 2024-10-31 | GE01 | 0.72-0.76 | 15 |
| `10300101074E6F00` | 2024-10-31 | WV02 | 0.79-0.80 | 10 |
| `105001003EA31700` | 2024-11-01 | GE01 | 0.43 | 4 |
| `10300500F7F8D500` | 2024-11-01 | WV02 | 0.78-0.79 | 5 |
| `10300500F7F8D700` | 2024-11-01 | WV02 | 0.69-0.70 | 6 |
| `1030010107742A00` | 2024-11-02 | WV02 | 0.47 | 5 |
| `103001010890C000` | 2024-11-05 | WV02 | 0.51 | 12 |
| `105001003ECB4800` | 2024-11-09 | GE01 | 0.46-0.47 | 15 |
| `1030010108767300` | 2024-11-10 | WV02 | 0.52-0.53 | 12 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/floods-spain-oct24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-0.36231, 39.427155))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Floods-Spain-Oct24/ard/30/120020121321/2024-11-10/1030010108767300-visual.tif`

## Particular to this event

- None beyond the program's.
