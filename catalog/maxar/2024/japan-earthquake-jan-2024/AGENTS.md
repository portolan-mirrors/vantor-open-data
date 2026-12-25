# AGENTS.md: Japan Earthquake Jan 2024, Maxar Open Data

242 items from 11 acquisitions, 2023-08-29 to 2024-01-02, upstream event `Japan-Earthquake-Jan-2024`. COG CRS: `EPSG:32653`, `EPSG:32654`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `104001008A509B00` | 2023-08-29 | WV03 | 0.33 | 9 |
| `104001008D76A900` | 2023-10-18 | WV03 | 0.33 | 6 |
| `10300100EF06B400` | 2023-11-09 | WV02 | 0.57-0.58 | 9 |
| `1050010038321E00` | 2023-12-30 | GE01 | 0.42-0.43 | 9 |
| `10300100F2BE1300` | 2024-01-02 | WV02 | 0.54-0.57 | 41 |
| `10300100F316CD00` | 2024-01-02 | WV02 | 0.53-0.54 | 41 |
| `10300100F304AA00` | 2024-01-02 | WV02 | 0.51-0.52 | 48 |
| `10300100F3753600` | 2024-01-02 | WV02 | 0.50-0.51 | 16 |
| `10300100F33B2600` | 2024-01-02 | WV02 | 0.85-0.92 | 45 |
| `10200100E6723900` | 2024-01-02 | WV01 | 0.68-0.70 | 9 |
| `10200100E6D1C700` | 2024-01-02 | WV01 | 0.73-0.75 | 9 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/japan-earthquake-jan-2024/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(137.255899, 36.650178))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/Japan-Earthquake-Jan-2024/ard/53/120022121200/2024-01-02/10200100E6D1C700-visual.tif`

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
