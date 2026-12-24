# AGENTS.md: Maxar Open Data Program events, 2015 to 2025

One subcatalog per event year, one collection per event. License: CC BY-NC 4.0, non-commercial only.

## The item model, for every Maxar event

- One item is one Maxar ARD tile of one acquisition, cut to a quadkey grid per UTM zone. Item ids are `<catalog_id>-z<utm_zone>-<quadkey>`; upstream ids are `<utm_zone>/<quadkey>/<catalog_id>`. Group by `catalog_id` for one acquisition.
- COGs are in the tile's UTM zone, given in `proj:code` (for example `EPSG:32630`), not EPSG:4326. Footprints in `geometry` are EPSG:4326.
- Tiles usually carry `pan_analytic` and `ms_analytic` (role `data`), `visual`, and masks (role `metadata`): the vector masks are GeoPackage, the `*-raster` masks are COGs. None of them is guaranteed; each collection's AGENTS.md names the keys some of its items lack.
- Upstream items have no pre/post `phase` label. Compare `datetime` with the event yourself; several events include imagery from years before.

## Read a COG

```python
import rasterio
href = "https://maxar-opendata.s3.amazonaws.com/events/Morocco-Flooding-Dec-2025/ard/29/031311331323/2025-12-18/10300101205D7300-visual.tif"  # any raster asset: visual, pan_analytic, ms_analytic
with rasterio.open(href) as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Quirks

- Upstream writes `datetime` as `2021-05-07 19:02:56Z`; it is normalised to RFC 3339.
- Collection ids are slugs of the upstream event ids (`Iceland-Volcano_Eruption-Dec-2023` is `iceland-volcano-eruption-dec-2023`); `odp:event_id` keeps the exact upstream id.
- The upstream item is linked from each item with `rel: derived_from`.
