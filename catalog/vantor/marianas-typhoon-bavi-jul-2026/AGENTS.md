# AGENTS.md: Marianas Typhoon Bavi Jul 2026, Vantor Open Data

6 items from 6 acquisitions, 2026-04-25 to 2026-07-03, upstream event `Marianas-Typhoon-Bavi-Jul-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Phase |
|---|---|---|---|---|
| `10300101279CA500` | 2026-04-25 | WV02 | 0.50 | pre |
| `10400100B6AEE100` | 2026-04-25 | WV03 | 0.36 | pre |
| `1030010128C3B600` | 2026-05-14 | WV02 | 0.52 | pre |
| `B1200011008D3910` | 2026-05-26 | LG02 | 0.37 | pre |
| `B110001100926810` | 2026-05-30 | LG01 | 0.34 | pre |
| `B04000110015C010` | 2026-07-03 | WV03 | 0.35 | pre |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/marianas-typhoon-bavi-jul-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(145.618891, 14.985714))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://vantor-opendata.s3.amazonaws.com/events/Marianas-Typhoon-Bavi-Jul-2026/B04000110015C010.tif`

## Particular to this event

- The publisher wrote the event date as `2026-07-06:00:00:00Z`; `odp:event_date` holds it as `2026-07-06T00:00:00Z`.
