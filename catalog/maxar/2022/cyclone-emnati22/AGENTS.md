# AGENTS.md: Cyclone Emnati 2022, Maxar Open Data

794 items from 6 acquisitions, 2020-08-11 to 2022-02-28, upstream event `cyclone-emnati22`. COG CRS: `EPSG:32738`, `EPSG:32739`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

| Acquisition | Date | Satellite | GSD (m) | Items |
|---|---|---|---|---|
| `105001001F17C100` | 2020-08-11 | GE01 | 0.50-0.52 | 125 |
| `10300100C1AAE600` | 2021-06-30 | WV02 | 0.49-0.55 | 130 |
| `1040010068610000` | 2021-06-30 | WV03 | 0.39-0.40 | 53 |
| `10300100C2D81700` | 2021-07-11 | WV02 | 0.55-0.58 | 129 |
| `10500100289B7E00` | 2021-12-05 | GE01 | 0.50-0.51 | 174 |
| `105001002A31C400` | 2022-02-28 | GE01 | 0.49-0.52 | 183 |

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/cyclone-emnati22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(47.719608, -24.030915))
ORDER BY datetime;
```

The newest listed scene's COG, to open as the program guide shows:
`https://maxar-opendata.s3.amazonaws.com/events/cyclone-emnati22/ard/38/302000130311/2022-02-28/105001002A31C400-visual.tif`

## Particular to this event

- Check the asset key before you request it: `pan_analytic` is missing from some items.
- Acquisitions span 2020 to 2022: filter on `datetime` to separate pre-event from post-event imagery.
- 1 item name upstream assets the bucket does not hold (`pan_analytic`). Those hrefs answer 404, so the mirror drops them and lists their keys in `odp:missing_assets`.
