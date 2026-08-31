# R000 Evidence Import Report

## Result

- Materialized evidence files: **20**
- Confirmed missing artifact: **1** (`PAIR019_FINAL_MASTER.md`)
- Resolved ambiguous ledger aliases: **2**
- `ROUND012` three Library copies: byte-identical
- `ROUND013` three Library copies: byte-identical
- `ROUND015` two materialized copies: byte-identical
- `ROUND017` two Library copies: byte-identical
- JSON syntax for `ROUND026_STATE.json` and `ROUND027_STATE.json`: PASS
- UTF-8 decoding for all text artifacts: PASS

## Load-bearing hash matches independently recovered

| Artifact | SHA-256 | Match status |
|---|---|---|
| `ROUND005_EXACT_STANDING_WAVE_SHEET_AND_ENDPOINT_MASTER_CN.md` | `18d0de502628daf5e02c97e0a2fdfeb4d9a502f7f08459b5d70eef362060f690` | matches recorded ROUND005 authority hash |
| `ROUND012_ASSIMILATED_TERMINAL_MASTER_CN.md` | `00ccbe04d40ca0ce3f772fd4e3f01e5f9cf98b0e3498cbf249f3aff9c52a355a` | matches ROUND027 input ledger |
| `ROUND013_MINIMAL_MULTIPLICITY_MASTER_CN.md` | `17b3c1af34c7241fb18dc9499ef45dd3c4eaa2d8e0c23bf548ced991cb9639a8` | matches ROUND027 input ledger |
| `ROUND018_ASSIMILATED_PAIR_CORE_AUDITED_CN.md` | `ae0529ef2eae2e44b145dbc13e391e82b6582b212a43fc5643f5931bc599f978` | matches ROUND019 frozen authority |
| `ROUND019_ASSIMILATED_PAIR019_FINAL_CN.md` | `0a0c586a2b4c27e81a4a1bb5ab243da252f5e34035636215f2a8ead9205af29c` | matches final assimilation checksum ledger |
| `ROUND019_FINITE_RADIUS_PA0_MASTER_CN.md` | `980e58264a2cdb31e5eec2db3871c2c31fe8afe1ea97f7bbb5e4ca881e5fe61b` | matches ROUND019 frozen authority |
| `ROUND025_CANONICAL_CROSS_RESIDUE_HERGLOTZ_N2_MASTER.md` | `b758e0b7cc38da5b65f048f0be3640aa81c1063411356bf69245e9ff48c91776` | matches ROUND027 input ledger |
| `ROUND026_REAL_SINGLE_LAYER_RADIATION_GRAMIAN_MASTER.md` | `b1726c2a40a9abc99c5a880274c9333ef0cea8df049c81b46b6cb300a4c6aee3` | matches ROUND027 input ledger |
| `ROUND026_STATE.json` | `77bf16135c682674aad779374338bc800f5f3cc184b815a999cffd726bc0ec55` | matches ROUND027 input ledger |
| `one-plane-wave-half-wavelength-slab(1).pdf` | `2a6d63da6f328b68227a3507a2f17cfcaaca5ae090ffd98fbfd7e358295bc7e8` | matches ROUND024/027 input ledgers |

## Scope warning

This packet establishes materialized bytes and hash provenance only. It does **not** promote any theorem and does **not** replace the independent account-B takeover audit.
