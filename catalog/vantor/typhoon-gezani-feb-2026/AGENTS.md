# AGENTS.md: Typhoon Gezani Feb 2026, Vantor Open Data

8 items from 8 acquisitions, 2025-04-09 to 2026-02-15, upstream event `Typhoon-Gezani-Feb-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10400100A4305600` | 2025-04-09 | WV03 | 0.38 | pre |
| `B120001102F60700` | 2026-01-04 | LG02 | 0.36 | pre |
| `B150001101A36400` | 2026-01-04 | LG05 | 0.36 | pre |
| `B150001101B05900` | 2026-01-16 | LG05 | 0.35 | pre |
| `B13000110002C910` | 2026-02-02 | LG03 | 0.35 | pre |
| `B160001100D2AF10` | 2026-02-08 | LG06 | 0.34 | post |
| `1030010122291A00` | 2026-02-12 | WV02 | 0.81 | post |
| `B140001100103610` | 2026-02-15 | LG04 | 0.48 | post |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/typhoon-gezani-feb-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(49.383097, -18.185827))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Typhoon-Gezani-Feb-2026/B140001100103610.tif`

## Particular to this event

- None beyond the program's.
