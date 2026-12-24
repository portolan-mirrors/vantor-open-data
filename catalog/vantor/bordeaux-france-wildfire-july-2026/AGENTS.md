# AGENTS.md: Bordeaux France Wildfire July 2026, Vantor Open Data

8 items from 8 acquisitions, 2025-06-28 to 2026-08-02, upstream event `Bordeaux-France-Wildfire-July-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B110002101F01500` | 2025-06-28 | LG01 | 0.49 | pre |
| `B13000110028C410` | 2026-03-04 | LG03 | 0.34 | pre |
| `B1400011003A5A10` | 2026-03-20 | LG04 | 0.35 | pre |
| `B140001100C98210` | 2026-07-11 | LG04 | 0.35 | pre |
| `B1600011019EED10` | 2026-07-21 | LG06 | 0.40 | pre |
| `B160001101B07110` | 2026-08-01 | LG06 | 0.38 | post |
| `B160001101B0A210` | 2026-08-01 | LG06 | 0.42 | post |
| `B150002101AF5610` | 2026-08-02 | LG05 | 0.38 | post |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/bordeaux-france-wildfire-july-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-0.909737, 44.884797))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Bordeaux-France-Wildfire-July-2026/B150002101AF5610.tif`

## Particular to this event

- None beyond the program's.
