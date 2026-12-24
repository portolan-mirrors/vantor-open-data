# AGENTS.md: Indonesia Earthquakes Aug 2026, Vantor Open Data

48 items from 48 acquisitions, 2025-08-11 to 2026-08-28, upstream event `Indonesia-Earthquakes-Aug-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `103001011748BA00` | 2025-08-11 | WV02 | 0.63 | pre |
| `103001012628F900` | 2026-04-12 | WV02 | 0.49 | pre |
| `10400100B90B7700` | 2026-06-01 | WV03 | 0.37 | pre |
| `10300101297FF100` | 2026-06-05 | WV02 | 0.55 | pre |
| `1030010129CB7B00` | 2026-06-05 | WV02 | 0.50 | pre |
| `B1100011009D1610` | 2026-06-06 | LG01 | 0.37 | pre |
| `B140001100F3E110` | 2026-08-18 | LG04 | 0.59 | post |
| `B1200011010AC310` | 2026-08-19 | LG02 | 0.57 | post |
| `B1100011010C7E10` | 2026-08-21 | LG01 | 0.36 | post |
| `B1100011010C9710` | 2026-08-21 | LG01 | 0.35 | post |
| `B150001101CDA510` | 2026-08-21 | LG05 | 0.36 | post |
| `B150001101CDBF10` | 2026-08-21 | LG05 | 0.34 | post |
| `B030001100BE1D10` | 2026-08-22 | WV02 | 0.51 | post |
| `B030001100BE1F10` | 2026-08-22 | WV02 | 0.54 | post |
| `B030001100BE2210` | 2026-08-22 | WV02 | 0.51 | post |
| `B0400011007EEC10` | 2026-08-22 | WV03 | 0.34 | post |
| `B0400011007EED10` | 2026-08-22 | WV03 | 0.32 | post |
| `B13000110106A510` | 2026-08-22 | LG03 | 0.36 | post |
| `B13000110106DF10` | 2026-08-22 | LG03 | 0.36 | post |
| `B140001100F9B410` | 2026-08-22 | LG04 | 0.35 | post |
| `B04000110080F510` | 2026-08-23 | WV03 | 0.33 | post |
| `B130001101088010` | 2026-08-23 | LG03 | 0.33 | post |
| `B130001101088310` | 2026-08-23 | LG03 | 0.36 | post |
| `B140001100FB4410` | 2026-08-23 | LG04 | 0.36 | post |
| `B050001100601110` | 2026-08-24 | GE01 | 0.61 | post |

23 more acquisitions are in `items.parquet` (one row each).

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/indonesia-earthquakes-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(121.789255, -8.750053))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Indonesia-Earthquakes-Aug-2026/B13000110110CA10.tif`

## Particular to this event

- None beyond the program's.
