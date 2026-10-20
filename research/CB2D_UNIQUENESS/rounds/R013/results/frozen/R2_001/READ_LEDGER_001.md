# R013 R2_001 — actual reading and binding ledger

All paths below are relative to the isolated R2 workspace. Every listed file was read in full, with the qualification that the first combined long output truncated part of the context-input group; the original problem, assessment, and manifest were then reread in full in an untruncated output. No reading of an unsupplied ancestor, external paper, other review, or author workspace is claimed.

The candidate was read in numbered chunks covering lines 1–220, 219–440, and 440–530. All four mathematical foundations were read in untruncated outputs. Hashes and byte counts were obtained directly from the local files.

## Fixed mathematical review inputs

| File | Lines read | Bytes | Actual SHA256 | Use |
|---|---:|---:|---|---|
| `data/cb2d/CB2D-R001-20261016.md` | 1–60 | 3827 | `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876` | Original exact hypotheses, PDE, radiation, source convention, scope |
| `input/review/MAIN002_FROZEN.md` | 1–530 | 28659 | `7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56` | Frozen review object; full proof review of §§2–7 and separate §9 |
| `data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md` | 1–91 | 6134 | `d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e` | Weighted harmonic proof and planar lift reconstructed |
| `data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md` | 1–97 | 8850 | `408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3` | Tangency calculation; accessible-wall scope distinguished from common-germ extension |
| `data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md` | 1–96 | 6511 | `42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a` | Original source/radiation and optical constants rederived; unrelated Gram theorem not independently audited |
| `data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_ERRATA_001.md` | 1–10 | 1138 | `f6c99f92f12b675e4265ce6eaf3b80b22389a675ad343fcec34bc5ca1440bfb5` | Exact supplied corrections and historical dependency cautions |

The original problem hash matches `input/PROJECT_BINDING.json`. Candidate size and hash match the visible prompt and `input/EXACT_REVIEW_INPUTS.json`. All four foundation sizes and hashes match the latter. The listed historical commits/blob IDs were read as provenance data; no Git query was made or implied.

## Task, clock, and scope inputs

| File | Lines read | Bytes | Actual SHA256 |
|---|---:|---:|---|
| `AGENTS.md` | 1–247 | 18412 | `0150361af469c771581bf53eb1cf17f73a8d5a30834bc9ee5e1850601616b254` |
| `input/USER_REQUEST.md` | 1–52 | 2307 | `594e4206c27b87136e641e4b83730662f66e8bf242dbd16cb77945090e432e41` |
| `input/TASK.md` | 1–107 | 10755 | `de8c40edd750a33eb7361961737185aef1eeb8ace8263de4d14dac018e90e668` |
| `input/ASSESSMENT_AND_SOURCES.md` | 1–91 | 7908 | `ecc92f2f75f8dad7a328decd0ef8d3950d997397e96a2c20144abad7740a0c7c` |
| `input/MANIFEST.json` | 1–24 | 784 | `fab7c50bd7bc2be1a6b08c4b1db6989a27d452499ac5de54ae0be5978e24be8e` |
| `input/RUN_CLOCK.json` | 1–12 | 458 | `09cb8aa46a99c60c9a39b5c456e47f4629b10f729569acd6b1d59ccefd3920b2` |
| `input/PROJECT_BINDING.json` | 1–15 | 749 | `8deb27d9c83ce59461dad4ddb4def8238bb1d1f46cc273116af09976eb548a24` |
| `input/EXACT_REVIEW_INPUTS.json` | 1–45 | 2044 | `ab20703c2ae62f829ce71c3b33a1f187d4271dc634b2753a0393a4ec76e41540` |

The task and assessment match their manifest byte counts and SHA256 values. The original task's prepared-state language was not treated as a new activation instruction: the current visible review instruction and existing run clock fix the already-active original interval.

Live UTC checks were made using the clock tool. The first read was 2026-10-20 09:01:00 UTC; subsequent reads at 09:04:00 and 09:14:52 remained before the 13:40:14 hard end. No replacement activation or clock was written.

## What was not read or inherited

- No other reviewer report or author-side workspace was supplied or read.
- The unsupplied A001/B001/C001/MAIN001/coordinator documents mentioned in candidate §1 were not read. Their hashes in the candidate were not treated as independent evidence of their mathematics.
- The external Stefanov–Uhlmann text referenced in candidate §8 was not supplied in this review packet and was not read. The area estimate needed here was reconstructed directly from Fourier Plancherel; it does not depend on that attribution.
- Historical three-dimensional ancestors, including C033, were not read. The supplied BO proof closes the local boundary-order dependency without requiring their omitted text.
- No external search or paper retrieval was used to support an imported theorem.
- No memory/search persistence success, prior verifier verdict, author-side agreement, or old correct label was inherited.

## Newly produced files and immutability

`FIRST_REPORT_001.md` was created at filesystem UTC 2026-10-20 09:07:22, after the first complete reconstruction and before the remaining reports. Its immediately measured SHA256 was `15d01c6fa4883f9848f45ddf00f022ab22974d6c971bfdea3707bad997a21578`, with 12255 bytes. That first report remains unchanged.

The other delivery files are the complete reconstruction, scope record, this reading ledger, result summary, and checksum manifest. They are reviewer outputs, not additional historical evidence. `CHECKSUMS_001.sha256` binds the five Markdown reports and intentionally does not hash itself.
