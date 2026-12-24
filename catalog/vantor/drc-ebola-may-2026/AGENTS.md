# AGENTS.md: DRC Ebola May 2026, Vantor Open Data

27 items from 27 acquisitions, 2025-06-25 to 2026-11-04, upstream event `DRC-Ebola-May-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10400100A9296B00` | 2025-06-25 | WV03 | 0.34 | pre |
| `B140001101EE6600` | 2025-11-19 | LG04 | 0.36 | pre |
| `B110001102C59B00` | 2025-11-23 | LG01 | 0.37 | pre |
| `B16000110143CE00` | 2025-11-27 | LG06 | 0.37 | pre |
| `10400100B24B2600` | 2026-01-26 | WV03 | 0.32 | pre |
| `10400100B3851600` | 2026-01-26 | WV03 | 0.32 | pre |
| `10400100B394EB00` | 2026-01-26 | WV03 | 0.31 | pre |
| `B120001103163E00` | 2026-01-29 | LG02 | 0.35 | pre |
| `10400100B28D7200` | 2026-02-27 | WV03 | 0.37 | post |
| `10400100B5961400` | 2026-02-27 | WV03 | 0.32 | post |
| `B12000110021E310` | 2026-02-27 | LG02 | 0.37 | post |
| `B1100011002E4A10` | 2026-03-09 | LG01 | 0.37 | post |
| `10400100B4483A00` | 2026-03-29 | WV03 | 0.34 | pre |
| `10400100B7045B00` | 2026-03-29 | WV03 | 0.37 | pre |
| `10300101253EF900` | 2026-04-13 | WV02 | 0.50 | pre |
| `B130001100551B10` | 2026-04-13 | LG03 | 0.35 | pre |
| `B1500011013FC910` | 2026-05-06 | LG05 | 0.37 | pre |
| `B1400011008A0910` | 2026-05-22 | LG04 | 0.36 | pre |
| `B1100011008C4C10` | 2026-05-25 | LG01 | 0.35 | pre |
| `1030010129740200` | 2026-05-26 | WV02 | 0.51 | pre |
| `1030010129A7DF00` | 2026-05-26 | WV02 | 0.57 | pre |
| `1030010129B21800` | 2026-05-26 | WV02 | 0.54 | pre |
| `B120001100A11810` | 2026-06-08 | LG02 | 0.37 | post |
| `B140001100FEB610` | 2026-08-25 | LG04 | 0.35 | post |
| `B1100011011C1410` | 2026-09-01 | LG01 | 0.34 | post |

2 more acquisitions are in `items.parquet` (one row each).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/drc-ebola-may-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(27.703741, 2.48928))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/DRC-Ebola-May-2026/B16000110293EE10.tif`

## Particular to this event

- 4 acquisitions labelled `post` predate the publisher's event time (2026-04-24T00:00:00Z), the first on 2026-02-27: decide on `datetime`, not on `phase` alone.
- The publisher wrote the event date as `2026-04-24:T00.00.00Z`; `odp:event_date` holds it as `2026-04-24T00:00:00Z`.
