# AGENTS.md: Nepal Flooding Aug 2026, Vantor Open Data

33 items from 33 acquisitions, 2021-10-16 to 2026-09-18, upstream event `Nepal-Flooding-Aug-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10300100C86CED00` | 2021-10-16 | WV02 | 0.57 | pre |
| `10500100364E8400` | 2023-09-17 | GE01 | 0.43 | pre |
| `10300100FCB83600` | 2024-05-29 | WV02 | 0.58 | pre |
| `B160001100CDB210` | 2026-02-05 | LG06 | 0.35 | pre |
| `B040001100881410` | 2026-08-27 | WV03 | 0.35 | post |
| `B040001100881610` | 2026-08-27 | WV03 | 0.31 | post |
| `B040001100881710` | 2026-08-27 | WV03 | 0.37 | post |
| `B040001100882F10` | 2026-08-27 | WV03 | 0.32 | post |
| `B030001100CF1110` | 2026-08-28 | WV02 | 0.55 | post |
| `B030001100CF1210` | 2026-08-28 | WV02 | 0.49 | post |
| `B030001100CF1310` | 2026-08-28 | WV02 | 0.53 | post |
| `B030001100CF1610` | 2026-08-28 | WV02 | 0.48 | post |
| `B110001101165110` | 2026-08-28 | LG01 | 0.36 | post |
| `B130001101153A10` | 2026-08-31 | LG03 | 0.59 | post |
| `B1400011010A2910` | 2026-09-01 | LG04 | 0.40 | post |
| `B1400011010A2E10` | 2026-09-01 | LG04 | 0.49 | post |
| `B120001101226410` | 2026-09-05 | LG02 | 0.61 | post |
| `B0500011006DC010` | 2026-09-06 | GE01 | 0.69 | post |
| `B120001101250A10` | 2026-09-07 | LG02 | 0.54 | post |
| `B1300011011E5610` | 2026-09-07 | LG03 | 0.35 | post |
| `B1300011011E5810` | 2026-09-07 | LG03 | 0.37 | post |
| `B14000110114DC10` | 2026-09-07 | LG04 | 0.42 | post |
| `B160001101DA4B10` | 2026-09-07 | LG06 | 0.39 | post |
| `B030001100EF5110` | 2026-09-08 | WV02 | 0.71 | post |
| `B030001100EF5210` | 2026-09-08 | WV02 | 0.77 | post |

8 more acquisitions are in `items.parquet` (one row each).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/nepal-flooding-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(85.520348, 28.208601))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Nepal-Flooding-Aug-2026/B160001101ECBD10.tif`

## Particular to this event

- Acquisitions span 2021 to 2026: filter on `datetime` to separate pre-event from post-event imagery.
