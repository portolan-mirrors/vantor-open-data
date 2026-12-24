# AGENTS.md: Belize Wildfires 2024, Maxar Open Data

90 items from 7 acquisitions, 2019-08-29 to 2024-06-03, upstream event `Belize-Wildfires-June24`. COG CRS: `EPSG:32616`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1040010051B60600` | 2019-08-29 | WV03 | 0.35 | 16 |
| `104001007D13B200` | 2022-10-23 | WV03 | 0.39-0.40 | 12 |
| `104001008884A400` | 2023-07-15 | WV03 | 0.37 | 4 |
| `10400100905FFC00` | 2024-01-09 | WV03 | 0.31-0.32 | 14 |
| `10300100F9791C00` | 2024-05-02 | WV02 | 0.48 | 9 |
| `10300100FDC7C400` | 2024-05-27 | WV02 | 0.72-0.73 | 4 |
| `105001003B701E00` | 2024-06-03 | GE01 | 0.49-0.52 | 31 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/belize-wildfires-june24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-88.871919, 16.851438))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Belize-Wildfires-June24/ard/16/033131013022/2024-06-03/105001003B701E00-visual.tif`

## Particular to this event

- Acquisitions span 2019 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
