# AGENTS.md: Cyclone Senyar Thailand November 2025, Maxar Open Data

127 items from 4 acquisitions, 2025-12-01 to 2025-12-01, upstream event `Cyclone-Senyar-Thailand-Nov-2025`. COG CRS: `EPSG:32647`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001011F2FA700` | 2025-12-01 | WV02 | 0.58-0.59 | 22 |
| `103001011FD12B00` | 2025-12-01 | WV02 | 0.55-0.56 | 20 |
| `103001012040AF00` | 2025-12-01 | WV02 | 0.54-0.55 | 65 |
| `10400100B1BC5C00` | 2025-12-01 | WV03 | 0.37 | 20 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/cyclone-senyar-thailand-nov-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(100.42555, 6.907953))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Cyclone-Senyar-Thailand-Nov-2025/ard/47/122202211333/2025-12-01/10400100B1BC5C00-visual.tif`

## Particular to this event

- None beyond the program's.
