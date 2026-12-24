# AGENTS.md: Vanuatu Earthquake 2024, Maxar Open Data

18 items from 6 acquisitions, 2024-09-21 to 2024-12-02, upstream event `Vanuatu-Earthquake-Dec17`. COG CRS: `EPSG:32759`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `1030010105395900` | 2024-09-21 | WV02 | 0.48-0.49 | 4 |
| `1030010105CED800` | 2024-10-02 | WV02 | 0.50 | 1 |
| `105001003E2D2500` | 2024-10-08 | GE01 | 0.45 | 1 |
| `1030010107D6DD00` | 2024-10-19 | WV02 | 0.50 | 9 |
| `104001009CD41800` | 2024-11-10 | WV03 | 0.37 | 2 |
| `1030010109153D00` | 2024-12-02 | WV02 | 0.55 | 1 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/vanuatu-earthquake-dec17/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(168.293219, -17.768723))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Vanuatu-Earthquake-Dec17/ard/59/211331002112/2024-12-02/1030010109153D00-visual.tif`

## Particular to this event

- None beyond the program's.
