# AGENTS.md: Ghana Explosion 2022, Maxar Open Data

223 items from 3 acquisitions, 2020-01-06 to 2022-01-22, upstream event `ghana-explosion22`. COG CRS: `EPSG:32630`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `103001009F749C00` | 2020-01-06 | WV02 | 0.46-0.52 | 150 |
| `10500100295DD600` | 2022-01-16 | GE01 | 0.48-0.52 | 50 |
| `105001002974C700` | 2022-01-22 | GE01 | 0.54-0.57 | 23 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/ghana-explosion22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-1.952961, 5.58963))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/ghana-explosion22/ard/30/122220010311/2022-01-22/105001002974C700-visual.tif`

## Particular to this event

- Check the asset key before you request it: `visual` is missing from some items.
- Acquisitions span 2020 to 2022: filter on `datetime` to separate pre-event from post-event imagery.
- 2 items name upstream assets the bucket does not hold (`visual`). Those hrefs answer 404, so the mirror drops them and lists their keys in `odp:missing_assets`.
