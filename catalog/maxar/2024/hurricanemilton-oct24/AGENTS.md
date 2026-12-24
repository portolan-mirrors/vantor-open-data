# AGENTS.md: Hurricane Milton 2024, Maxar Open Data

1,066 items from 15 acquisitions, 2023-11-04 to 2024-10-10, upstream event `HurricaneMilton-Oct24`. COG CRS: `EPSG:32617`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `10300100EF2D2500` | 2023-11-04 | WV02 | 0.51-0.53 | 164 |
| `1040010092953300` | 2024-02-01 | WV03 | 0.37-0.39 | 99 |
| `10300100F58F2200` | 2024-02-02 | WV02 | 0.54-0.56 | 110 |
| `1050010038B82300` | 2024-02-03 | GE01 | 0.43-0.45 | 103 |
| `1050010038C4D000` | 2024-02-06 | GE01 | 0.43-0.45 | 32 |
| `1050010038C4D100` | 2024-02-06 | GE01 | 0.41 | 31 |
| `1050010038C4D200` | 2024-02-06 | GE01 | 0.42-0.44 | 35 |
| `1050010038C4D300` | 2024-02-06 | GE01 | 0.46-0.50 | 39 |
| `10300100F54C6000` | 2024-02-08 | WV02 | 0.56-0.57 | 42 |
| `1040010097D1F500` | 2024-06-03 | WV03 | 0.37-0.38 | 53 |
| `1030010106B32D00` | 2024-10-10 | WV02 | 0.60-0.68 | 106 |
| `104001009C4AC400` | 2024-10-10 | WV03 | 0.35-0.37 | 46 |
| `104001009C902400` | 2024-10-10 | WV03 | 0.35-0.36 | 37 |
| `104001009CA31F00` | 2024-10-10 | WV03 | 0.37 | 41 |
| `105001003E362500` | 2024-10-10 | GE01 | 0.62-0.76 | 128 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/hurricanemilton-oct24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-82.602993, 28.083592))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/HurricaneMilton-Oct24/ard/17/031331120020/2024-10-10/1030010106B32D00-visual.tif`

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask`, `healthy-vegetation-mask`, `healthy-vegetation-mask-raster`, `ms-saturation-mask`, `ms-saturation-mask-raster`, `pan-flare-mask`, `pan-flare-mask-raster`, `terrain-shadow-mask`, `terrain-shadow-mask-raster`, `water-mask`, `water-mask-raster` is missing from some items.
