# AGENTS.md: Venezuela Earthquake Jun 2026, Vantor Open Data

48 items from 48 acquisitions, 2025-11-03 to 2026-06-30, upstream event `Venezuela-Earthquake-Jun-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B130001101BE2A00` | 2025-11-03 | LG03 | 0.37 | pre |
| `B130001101BF9600` | 2025-11-04 | LG03 | 0.35 | pre |
| `B110001100029010` | 2026-01-31 | LG01 | 0.37 | pre |
| `B1400011000BDF10` | 2026-02-09 | LG04 | 0.47 | pre |
| `B150001101008110` | 2026-03-19 | LG05 | 0.42 | pre |
| `B150001101015C10` | 2026-03-20 | LG05 | 0.43 | pre |
| `B160001100FD1910` | 2026-03-20 | LG06 | 0.45 | pre |
| `B160001100FF4510` | 2026-03-21 | LG06 | 0.45 | pre |
| `B120001100513B10` | 2026-04-07 | LG02 | 0.48 | pre |
| `10400100B979DD00` | 2026-05-31 | WV03 | 0.33 | pre |
| `B110001100BB2210` | 2026-06-25 | LG01 | 0.35 | post |
| `B110001100BB2310` | 2026-06-25 | LG01 | 0.34 | post |
| `B110001100BB2510` | 2026-06-25 | LG01 | 0.46 | post |
| `B16000110179D310` | 2026-06-25 | LG06 | 0.53 | post |
| `B16000110179D410` | 2026-06-25 | LG06 | 0.49 | post |
| `B040001100074D10` | 2026-06-26 | WV03 | 0.32 | post |
| `B040001100075510` | 2026-06-26 | WV03 | 0.35 | post |
| `B040001100075610` | 2026-06-26 | WV03 | 0.38 | post |
| `B1600011017A8610` | 2026-06-26 | LG06 | 0.38 | post |
| `B0300011000DF210` | 2026-06-27 | WV02 | 0.62 | post |
| `B0300011000DF410` | 2026-06-27 | WV02 | 0.64 | post |
| `B0300011000DF510` | 2026-06-27 | WV02 | 0.67 | post |
| `B0300011000DF610` | 2026-06-27 | WV02 | 0.86 | post |
| `B0300011000DFB10` | 2026-06-27 | WV02 | 0.94 | post |
| `B0300011000DFC10` | 2026-06-27 | WV02 | 0.95 | post |

23 more acquisitions are in `items.parquet` (one row each).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/venezuela-earthquake-jun-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-68.19615, 10.480543))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Venezuela-Earthquake-Jun-2026/B1500011018A1110.tif`

## Particular to this event

- None beyond the program's.
