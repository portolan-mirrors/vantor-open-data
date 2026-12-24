# AGENTS.md: Spokane Washington Wildfire Aug 2026, Vantor Open Data

9 items from 9 acquisitions, 2026-06-23 to 2026-08-08, upstream event `Spokane-Washington-Wildfire-Aug-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `B040001100002410` | 2026-06-23 | WV03 | 0.35 | pre |
| `B040001100002710` | 2026-06-23 | WV03 | 0.37 | pre |
| `B0500011003DB010` | 2026-08-03 | GE01 | 0.48 | post |
| `B110001100F60310` | 2026-08-04 | LG01 | 0.41 | post |
| `B110001100F63410` | 2026-08-04 | LG01 | 0.39 | post |
| `B050001100414A10` | 2026-08-05 | GE01 | 0.56 | post |
| `B0300011008F4310` | 2026-08-06 | WV02 | 0.58 | post |
| `B120001100FCD710` | 2026-08-08 | LG02 | 0.36 | post |
| `B120001100FCD810` | 2026-08-08 | LG02 | 0.35 | post |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/spokane-washington-wildfire-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-117.140518, 47.697133))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Spokane-Washington-Wildfire-Aug-2026/B120001100FCD810.tif`

## Particular to this event

- None beyond the program's.
