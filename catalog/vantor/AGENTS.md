# AGENTS.md: Vantor Open Data Program events, 2026

One collection per event, newest first. Each collection with more than one scene has `items.parquet`, a stac-geoparquet index of its items; a one-scene event carries its COG as a collection asset. Every COG href points at `vantor-opendata.s3.amazonaws.com`.

License: CC BY-NC 4.0, non-commercial only.

## The item model, for every Vantor event

- One item is one full acquisition strip. Its id is the upstream id.
- `visual` is the only image: an RGB COG in EPSG:4326, with roles `visual` and `data` on an item, and role `data` where a one-scene event carries it as a collection asset. The publisher's band list, which it puts in the item properties, is moved to the asset's `eo:bands`.
- `phase` (`pre` or `post`) is the publisher's label. `published` is when it released the scene.
- `platform` is copied from the publisher's `vehicle_name`, so one query works across Vantor and Maxar.

## Read a COG

```python
import rasterio
href = "https://vantor-opendata.s3.amazonaws.com/events/Tibet-Earthquake-Oct-2026/B110001101732410.tif"  # any `assets.visual.href`
with rasterio.open(href) as src:
    print(src.crs, src.shape, src.overviews(1))
    small = src.read(out_shape=(3, 512, 512))
```

## Quirks

- A strip COG can be tens of GB. Read overviews or windows, never the whole file.
- Collection ids are slugs of the upstream event ids; `odp:event_id` keeps the exact upstream id.
- `odp:event_date` is the publisher's event date, normalised to RFC 3339; where the publisher's text was malformed it is kept in `odp:event_date_upstream`.

## Events

| Event | Upstream id | Items | Acquired |
|---|---|---|---|
| [Tibet Earthquake Oct 2026, Vantor Open Data](./tibet-earthquake-oct-2026/README.md) | `Tibet-Earthquake-Oct-2026` | 6 | 2026-10-07 to 2026-11-05 |
| [DRC Ebola May 2026, Vantor Open Data](./drc-ebola-may-2026/README.md) | `DRC-Ebola-May-2026` | 27 | 2025-06-25 to 2026-11-04 |
| [Mexico Hurricane Simon Oct 2026, Vantor Open Data](./mexico-hurricane-simon-oct-2026/README.md) | `Mexico-Hurricane-Simon-Oct-2026` | 31 | 2026-10-10 to 2026-10-24 |
| [Nepal Flooding Aug 2026, Vantor Open Data](./nepal-flooding-aug-2026/README.md) | `Nepal-Flooding-Aug-2026` | 33 | 2021-10-16 to 2026-09-18 |
| [Colombia Earthquake Aug 2026, Vantor Open Data](./colombia-earthquake-aug-2026/README.md) | `Colombia-Earthquake-Aug-2026` | 23 | 2026-07-16 to 2026-09-13 |
| [Indonesia Earthquakes Aug 2026, Vantor Open Data](./indonesia-earthquakes-aug-2026/README.md) | `Indonesia-Earthquakes-Aug-2026` | 48 | 2025-08-11 to 2026-08-28 |
| [Spokane Washington Wildfire Aug 2026, Vantor Open Data](./spokane-washington-wildfire-aug-2026/README.md) | `Spokane-Washington-Wildfire-Aug-2026` | 9 | 2026-06-23 to 2026-08-08 |
| [Bordeaux France Wildfire July 2026, Vantor Open Data](./bordeaux-france-wildfire-july-2026/README.md) | `Bordeaux-France-Wildfire-July-2026` | 8 | 2025-06-28 to 2026-08-02 |
| [Marianas Typhoon Bavi Jul 2026, Vantor Open Data](./marianas-typhoon-bavi-jul-2026/README.md) | `Marianas-Typhoon-Bavi-Jul-2026` | 6 | 2026-04-25 to 2026-07-03 |
| [Venezuela Earthquake Jun 2026, Vantor Open Data](./venezuela-earthquake-jun-2026/README.md) | `Venezuela-Earthquake-Jun-2026` | 48 | 2025-11-03 to 2026-06-30 |
| [Spain Portugal Flooding Feb 2026, Vantor Open Data](./spain-portugal-flooding-feb-2026/README.md) | `Spain-Portugal-Flooding-Feb-2026` | none (one scene, a collection asset) | 2026-02-15 to 2026-02-15 |
| [Typhoon Gezani Feb 2026, Vantor Open Data](./typhoon-gezani-feb-2026/README.md) | `Typhoon-Gezani-Feb-2026` | 8 | 2025-04-09 to 2026-02-15 |
