# AGENTS.md: Colombia Earthquake Aug 2026, Vantor Open Data

23 items from 23 acquisitions, 2026-07-16 to 2026-09-13, upstream event `Colombia-Earthquake-Aug-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B0300011004DF110` | 2026-07-16 | WV02 | 0.73 | pre |
| `B0300011004DF310` | 2026-07-16 | WV02 | 0.73 | pre |
| `B1500011019C7E10` | 2026-07-21 | LG05 | 0.57 | pre |
| `B0300011007CD410` | 2026-07-31 | WV02 | 0.81 | pre |
| `B050001100497810` | 2026-08-10 | GE01 | 0.72 | post |
| `B0400011006AFC10` | 2026-08-11 | WV03 | 0.38 | post |
| `B0400011006AFD10` | 2026-08-11 | WV03 | 0.35 | post |
| `B0300011009E4B10` | 2026-08-11 | WV02 | 0.56 | post |
| `B0300011009E4D10` | 2026-08-11 | WV02 | 0.66 | post |
| `B030001100A12710` | 2026-08-12 | WV02 | 0.69 | post |
| `B11000110100E710` | 2026-08-12 | LG01 | 0.35 | post |
| `B11000110100E810` | 2026-08-12 | LG01 | 0.45 | post |
| `B0400011006CDE10` | 2026-08-12 | WV03 | 0.52 | post |
| `B0500011004EF210` | 2026-08-13 | GE01 | 0.74 | post |
| `B110001101025510` | 2026-08-13 | LG01 | 0.47 | post |
| `B110001101025710` | 2026-08-13 | LG01 | 0.45 | post |
| `B140001100EE0910` | 2026-08-13 | LG04 | 0.58 | post |
| `B130001100FA3F10` | 2026-08-15 | LG03 | 0.52 | post |
| `B130001100FA4010` | 2026-08-15 | LG03 | 0.54 | post |
| `B050001100598210` | 2026-08-19 | GE01 | 0.48 | post |
| `B1100011010A6410` | 2026-08-19 | LG01 | 0.37 | post |
| `B1400011010F1510` | 2026-09-03 | LG04 | 0.34 | post |
| `B030001100FF9510` | 2026-09-13 | WV02 | 0.50 | post |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/colombia-earthquake-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-75.916497, 4.425435))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Colombia-Earthquake-Aug-2026/B030001100FF9510.tif`

## Particular to this event

- None beyond the program's.
