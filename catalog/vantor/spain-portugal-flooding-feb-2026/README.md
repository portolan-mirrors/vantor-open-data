# Spain Portugal Flooding Feb 2026, Vantor Open Data

Heavy rains in early 2026 caused severe flooding across Spain and Portugal.

This collection holds 1 STAC items from 1 satellite acquisitions, captured between 2026-02-15 and 2026-02-15 by WV02 (1). The publisher labels 1 as `post`-event imagery. The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition, and it stays in the publisher's `s3://vantor-opendata` bucket on AWS Open Data. This collection links its one scene in place as a collection asset. **Non-commercial use only**: the imagery is © Vantor under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [AGENTS.md](AGENTS.md) for queries.

## License

**CC BY-NC 4.0, non-commercial use only.** The s3://vantor-opendata bucket's
[LICENSE.TXT](https://vantor-opendata.s3.amazonaws.com/LICENSE.TXT) says its contents "are copyright
Vantor and are provided under the Creative Commons
Attribution-NonCommercial license 4.0". Credit the imagery as:

> Imagery © Vantor, CC BY-NC 4.0

Commercial use needs separate terms from Vantor. The collection declares
`license: CC-BY-NC-4.0`, the keyword `license:noncommercial` and
`odp:non_commercial: true`, so a client can filter it out.

## Contents

| | |
|---|---|
| Event (upstream id) | `Spain-Portugal-Flooding-Feb-2026` |
| Program | Vantor Open Data Program |
| Items | 1 |
| Acquisitions | 1 |
| Acquired | 2026-02-15 to 2026-02-15 |
| Satellites | WV02 (1) |

The publisher's `phase` property marks each scene as `pre` or `post` event: 1 `post`.

The scene's assets, which the collection carries itself:

| Asset key | Scenes | Roles |
|---|---|---|
| `visual` | 1 | visual, data |

## Provenance

- Source: the [Vantor Open Data Program](https://vantor.com/company/open-data-program/) STAC catalog at
  [https://vantor-opendata.s3.amazonaws.com/events/catalog.json](https://vantor-opendata.s3.amazonaws.com/events/catalog.json), event collection `Spain-Portugal-Flooding-Feb-2026`.
- Listed on AWS Open Data as [Vantor Open Data Program](https://registry.opendata.aws/vantor-open-data/).
- The STAC metadata is crawled by
  [`tools/crawl_upstream.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/crawl_upstream.py) and rebuilt by
  [`tools/build_catalog.py`](https://github.com/portolan-mirrors/vantor-open-data/blob/main/tools/build_catalog.py); `updated` in
  `collection.json` records the last sync. The build makes asset hrefs absolute,
  normalises datetimes to RFC 3339 and gives each scene a data role.
  This event has one scene, so its COG is a collection asset and there are no items.
  It copies no imagery. A daily job adds new scenes and events, see the
  [repository](https://github.com/portolan-mirrors/vantor-open-data#how-this-mirror-stays-current).
- Report a problem in the [issue tracker](https://github.com/portolan-mirrors/vantor-open-data/issues).
