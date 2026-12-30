# Indonesia Kodepos

[English](README.md) · [Bahasa Indonesia](README.id.md)

A village postcode lookup keyed by `KDEPUM`, the Kemendagri code for a desa or kelurahan. The lookup uses the same village identifiers as the companion [Indonesia Administrative Boundaries `v2026.06` release](https://github.com/dmxsan/indonesia-admin-boundaries/releases/tag/v2026.06). Join on `KDEPUM` to add a postcode to a feature in that release. Keep both codes as strings.

- **Pinned Release:** Download versioned files and `SHA256SUMS.txt` from [Release `v2026.12`](https://github.com/dmxsan/indonesia-kodepos/releases/tag/v2026.12).
- **Interactive Search:** Look up villages and postcodes on the map in [XLab Boundary Explorer](https://lab.dmxsan.dev/indo-boundaries/).

| File | Contents |
| --- | --- |
| [CSV](data/kodepos.csv) | 83,529 village codes with locality names, postcode, and source |
| [JSON](data/kodepos.json) | Postcode and source indexed by `KDEPUM` |
| [Audit](audit/KODEPOS-AUDIT.md) | Match methods, province totals, and the unresolved queue |

The Pos Indonesia directory supports 83,513 of the matches. The other 16 include 13 unverified community-table values and three blank postcodes for relocated villages. Check `postcode_source` before using either file. The check date records when the directory was consulted. Effective dates for individual postcode assignments are unknown. Confirm the full address with [Pos Indonesia](https://kodepos.posindonesia.co.id/) before mailing.

## Join Example

Join `indonesia-kodepos-v2026.12.csv` to a `05-villages` GeoJSON from `indonesia-admin-boundaries` using `KDEPUM` as a string:

```python
import geopandas as gpd
import pandas as pd

villages = gpd.read_file("Kota_Surakarta.geojson")
postcodes = pd.read_csv(
    "https://github.com/dmxsan/indonesia-kodepos/releases/download/v2026.12/indonesia-kodepos-v2026.12.csv",
    dtype={"KDEPUM": str, "postcode": str},
)
joined = villages.merge(postcodes[["KDEPUM", "postcode", "postcode_source"]], on="KDEPUM", how="left")
```

## Rebuild

Use Python 3 and these three inputs.

1. [BIG release catalog](https://github.com/dmxsan/indonesia-admin-boundaries/releases/download/v2026.06/catalog.json).
2. [BIG release archive for levels 04–05](https://github.com/dmxsan/indonesia-admin-boundaries/releases/download/v2026.06/simplified_04-subdistricts_05-villages.zip). Verify both BIG inputs against the [release checksums](https://github.com/dmxsan/indonesia-admin-boundaries/releases/download/v2026.06/SHA256SUMS.txt).
3. [Pinned Pos Indonesia directory capture](https://raw.githubusercontent.com/rizmaprawira/kodepos_indonesia/92270eca9a1ec5fee3dfd7a788f660e42834f2c5/data/final/kodepos_posindonesia.csv). The CSV SHA-256 is `d3558bdd68ff21012a14ee1cb761c5f81d2fe04802a70852d4bea8fd91517048`.

```sh
python3 scripts/build.py catalog.json simplified_04-subdistricts_05-villages.zip kodepos_posindonesia.csv
```

The build applies the reviewed rows in `audit/kodepos-formatting-review.csv` and uses the pinned capture for the original locality-name matches. The audit records the evidence used for manual decisions.

## Verify a village postcode join

Run `python3 -m unittest discover -s tests -v` from the repository root with Python 3.10 or later. No third-party packages are required.

The check joins all CSV village codes to the JSON index. Keude Bakongan must resolve to 23773. A relocated village must retain its unconfirmed status and null postcode. An unknown code must have no match. Expect one passing test. A mismatch identifies the village code or the unmatched file.
