# Indonesian Village Postcode Audit (`kodepos`)

This audit covers **83,529 unique village identifiers** from [BIG-derived boundaries release `v2026.06`](https://github.com/dmxsan/indonesia-admin-boundaries/releases/tag/v2026.06). The original name matches use a pinned Pos Indonesia directory capture. The follow-up audit records live directory checks on 17 December 2026 where available.

## Coverage Summary

| `postcode_source` | Villages | Share | Description |
|---|---:|---:|---|
| `pos_indonesia_exact` | 79,045 | 94.63% | Exact province, regency, subdistrict, and village match on Pos Indonesia |
| `pos_indonesia_normalized` | 1,731 | 2.07% | Unique 1-to-1 match after case, spacing, and punctuation normalization |
| `pos_indonesia_documented_alias` | 2,722 | 3.26% | Unique 1-to-1 match backed by Kemendagri transfer history (`@nusawilayah/data`), regional regulations (Perda/Perbup), Kampung Adat decrees, or live Pos Indonesia directory alias checks |
| `pos_indonesia_shared_alias` | 15 | 0.02% | Two BIG villages share one Pos Indonesia directory row with the same 5-digit postcode |
| `fallback_code_table_unverified` | 13 | 0.02% | No directory match was established; `postcode` falls back to `postcode_by_code` |
| `relocated_unconfirmed` | 3 | 0.00% | Mt. Sinabung–relocated Karo villages (`12.06.04.2034`–`2036`); `postcode` is left blank pending Pos Indonesia confirmation |
| **Total** | **83,529** | **100.00%** | **83,513 (99.98%) matched to Pos Indonesia directory data** |

## Public Audit Files

- [`kodepos-formatting-review-by-province.csv`](./kodepos-formatting-review-by-province.csv) — Province-level reconciliation across all 38 provinces (`83,529` villages).
- [`kodepos-formatting-review.csv`](./kodepos-formatting-review.csv) — Per-village audit for all `4,484` villages that did not match directly by exact string, including `postcode`, `postcode_source`, `postal_postcode`, and `alias_evidence_url`.
- [`kodepos-unresolved-queue.csv`](./kodepos-unresolved-queue.csv) — The `16` villages (`13` unverified fallbacks + `3` relocated Karo villages) that still lack a direct Pos Indonesia row.

## Disclaimer

- **Source of truth:** The BIG-derived release supplies the village geometry and carries the Kemendagri village identifier `KDEPUM`. Pos Indonesia (`kodepos.posindonesia.co.id`) is the primary reference for 5-digit postcodes.
- **Provenance field:** Downstream users should inspect `postcode_source` before treating a postcode as verified. Rows with a `pos_indonesia_*` source are backed by a directory match. The audit fields `live_checked_on` and `live_result` identify follow-up live checks.
- **Unverified fallbacks (13 villages):** The audit did not establish a directory match for these villages. Their `postcode` value falls back to a third-party Kemendagri code lookup (`postcode_by_code`) and `postal_postcode` is intentionally left blank.
- **Relocated villages (3 villages):** Sukameriah, Bekerah, and Simacem in Kabupaten Karo were relocated to Kecamatan Tigapanah after the Mt. Sinabung eruption ([Perda/JDIH Karo #515](https://jdih.karokab.go.id/jdih/document/515)). Pos Indonesia still lists them under their former subdistricts, so their `postcode` is left blank until Pos Indonesia updates their entries.
