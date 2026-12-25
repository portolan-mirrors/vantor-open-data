# AGENTS.md: Tibet Earthquake Oct 2026, Vantor Open Data

6 items from 6 acquisitions, 2026-10-07 to 2026-11-05, upstream event `Tibet-Earthquake-Oct-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B150001102071810` | 2026-10-07 | LG05 | 0.46 | pre |
| `B13000110169DA10` | 2026-10-28 | LG03 | 0.62 | post |
| `B040001101034010` | 2026-10-28 | WV03 | 0.31 | post |
| `B1600011028DCE10` | 2026-10-30 | LG06 | 0.43 | post |
| `B160001102901710` | 2026-11-01 | LG06 | 0.37 | post |
| `B110001101732410` | 2026-11-05 | LG01 | 0.41 | post |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/tibet-earthquake-oct-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(92.063923, 31.44266))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Tibet-Earthquake-Oct-2026/B110001101732410.tif`

## Particular to this event

- None beyond the program's.
