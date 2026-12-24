# AGENTS.md: Mexico Hurricane Simon Oct 2026, Vantor Open Data

31 items from 31 acquisitions, 2026-10-10 to 2026-10-24, upstream event `Mexico-Hurricane-Simon-Oct-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B1100011014C9310` | 2026-10-10 | LG01 | 0.40 | post |
| `B130001101414210` | 2026-10-10 | LG03 | 0.38 | post |
| `B130001101414710` | 2026-10-10 | LG03 | 0.50 | post |
| `B030001101503B10` | 2026-10-12 | WV02 | 0.52 | post |
| `B030001101503C10` | 2026-10-12 | WV02 | 0.82 | post |
| `B0500011009C4110` | 2026-10-13 | GE01 | 0.74 | post |
| `B120001101505310` | 2026-10-13 | LG02 | 0.40 | post |
| `B120001101505410` | 2026-10-13 | LG02 | 0.62 | post |
| `B120001101505510` | 2026-10-13 | LG02 | 0.50 | post |
| `B120001101505610` | 2026-10-13 | LG02 | 0.60 | post |
| `B120001101516210` | 2026-10-14 | LG02 | 0.45 | post |
| `B120001101516310` | 2026-10-14 | LG02 | 0.38 | post |
| `B130001101475110` | 2026-10-14 | LG03 | 0.34 | post |
| `B130001101475210` | 2026-10-14 | LG03 | 0.34 | post |
| `B130001101475310` | 2026-10-14 | LG03 | 0.34 | post |
| `B130001101475410` | 2026-10-14 | LG03 | 0.34 | post |
| `B030001101583910` | 2026-10-15 | WV02 | 0.73 | post |
| `B040001100DEDE10` | 2026-10-15 | WV03 | 0.32 | post |
| `B13000110148A310` | 2026-10-15 | LG03 | 0.50 | post |
| `B150001102120110` | 2026-10-15 | LG05 | 0.56 | post |
| `B040001100E0ED10` | 2026-10-16 | WV03 | 0.36 | post |
| `B040001100E0F910` | 2026-10-16 | WV03 | 0.54 | post |
| `B150001102133110` | 2026-10-16 | LG05 | 0.39 | post |
| `B12000110156B210` | 2026-10-19 | LG02 | 0.39 | post |
| `B140001101427C10` | 2026-10-19 | LG04 | 0.35 | post |

6 more acquisitions are in `items.parquet` (one row each).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/mexico-hurricane-simon-oct-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-105.237907, 20.660001))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Mexico-Hurricane-Simon-Oct-2026/B13000110155FD10.tif`

## Particular to this event

- 3 acquisitions labelled `post` predate the publisher's event time (2026-10-11T00:00:00Z), the first on 2026-10-10: decide on `datetime`, not on `phase` alone.
