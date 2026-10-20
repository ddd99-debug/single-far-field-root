# R014 R — read and evidence ledger 002

All filesystem reads stayed inside the isolated R cwd. Only new 002 files
under results/R014_R were written. Reading a manifest's external source
locator did not cause a read of that external path. No Git or service was
used to resolve those locators.

## Exact frozen mathematical inputs

| Local file under input/inbox | Actual reading | SHA256 |
|---|---|---|
| P_001/PERSONAL_DERIVATION_001.md | Entire mathematical draft, before FIRST_REPORT_002; selected equations reread afterward | b726211bd00305a37e104f2c9baf6fc357383d8b161d052945dfca7b82b5926a |
| C_001/PERSONAL_CONSTRUCTION_001.md | Entire mathematical draft, including §§6–7 and §9, before FIRST_REPORT_002; selected formulas reread afterward | d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09 |
| MAIN_001/PERSONAL_DERIVATION_001.md | Entire mathematical draft, including complete-source §5 and second-order §6, before FIRST_REPORT_002 | f92c7adea8b1b9c8724b14eddb7049058bb883c93e4926025d56418ed273bb89 |
| R_001/TARGETED_CHALLENGE_001.md | Entirely authored and checked in R's preceding stage; inbox hash bound and §§4–6 locators/formulas reread here; not independent evidence | dcd1c4d73c7798e31267618c6f7427e1ba40a67e0009895e4df937911b116943 |

The four FROZEN_MANIFEST.json files were read as byte/scope bindings.
CHECK_FILES_002.ps1 verifies all listed copied files against them; hashing
a file is not proof reading of that file. P and C RESULT_001 were read for
their exact claim limits. MAIN's complete mathematical draft itself
states its status; its ancillary result is not an additional proof.
R's own STATE_DELTA_001 was reread to preserve the old state.

Some combined tool output truncated. The entire P and C mathematical
drafts were then read in separate calls before the report freeze; MAIN
and the phase-history text were also separately reread in full. A later
combined selected C/TASK reread truncated; it adds no full-read claim.

## Targeted old phase history, completely read

| File under input/targeted_history | Actual reading | SHA256 |
|---|---|---|
| R006_C002_PHASE_ENERGY.md | Entire file, §§1–7 | 7f4c040bb3b528bf6e9fdde3a632417634704e4eded48ce38ad30a3c4b0b71a5 |
| RECOVERY_C002_REVIEW_EXCERPT.md | Entire supplied §8 excerpt, original lines 319–339 | ad22bebc9ec72fa03f4cb6dbbe86adaa40badc9530d767ac86e233587cc1dad3 |
| TARGETED_PHASE_HISTORY_BINDING.json | Entire binding | bd322d341d5dcb8f02d3c9186c236da8cc103cccdae2db1884d751c654ee2e04 |

Both source locators use fixed historical ref
`e4dbeae4ff28f0e7932890a87d65a255498d63f6`. The original complete recovery
FIRST_REPORT has reported hash
`901071163b02253b5666de031ef20f98004bf225ee715ad9ea7d93dbc4b237e9`
and 38689 bytes. That full report was NOT supplied/read here; only its
exact section-8 excerpt was. The binding's `input/references` locators
differ from this packet's `input/targeted_history` placement; the content
hashes and byte counts match. No whole-history inverse was requested.

Historical use: strict phase energy, all-contour Stokes identity, and the
qualified zero-free/nonzero-wall-q annulus formula. They do not certify
P's extended cutoff or a general source exclusion.

## Coordinator and physical sources

| File | Reading and use |
|---|---|
| input/coordinator/COORDINATOR_OFF_ROOT_JOINT_INTERFACE_004.md | Entire file before FIRST_REPORT; hash 0966336863abbf1e61bb9ab878c8207c8d6d97107747acd25b2b80b523905420. Recomputed on the same T,b,q₊. |
| input/coordinator/COORDINATOR_JOINT_CHORD_003.md | Entire file after FIRST_REPORT. Recomputed its optical chord algebra, then retained the conversion term for trace Newton. |
| Other coordinator notes 001/002 | Filenames enumerated only in this stage; not carrying. |
| data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md | Entire supplied file reread; source, optical and force constants explicitly reconstructed. |
| data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md | Entire supplied file reread; no old claim silently changed. |
| data/cb2d/CB2D-R001-20261016.refs/R001_BOUNDARY_ORDER.md | Entire supplied self-contained file read after FIRST_REPORT; its older phase-work pointers do not constitute reading those older proofs. No new use of a hidden boundary-order theorem is needed for the cutoff. |
| R001_GEOMETRY / R001_ACTIVE_CELLS cited by P | Not supplied in this R packet. Their exact full-cell conclusions are recorded as conditional premises, not independently accepted here. |
| Original problem, USER_REQUEST, TASK, MATHEMATICAL_TARGETS, SOURCE_MAP, identity and clock | Full foundational reading in preceding R001 stage. USER_REQUEST and MATHEMATICAL_TARGETS fully reread here; clock and PROJECT_BINDING reread; later TASK reread partially truncated. Original physical target unchanged. |
| input/ENVIRONMENT_READONLY.json | Fully reread as a supplied receipt, not a live backend/service probe. Actual weights remain UNKNOWN; reported service failure was not retried. |

R013 reports/scope, MAIN002 §9, MAIN003, C093_RESULT and the full supplied
C095 method excerpt/binding were read in preceding R001 as recorded in
READ_LEDGER_001 and READ_INDEX_001. They are not claimed as newly reread.
No complete C095 historical inverse is imported. No 3D favorable review
is a planar premise. R013 finite fibers are not re-proved.

Primary Hankel normalization/series identities were already read from
NIST DLMF in stage 001, with exact URLs and scopes in that ledger
(Wronskian 10.5, series 10.2/10.8/10.12, large argument 10.17 and
large order 10.19). No new external paper theorem is imported here.
C's quoted Nicholson formula is not used as an opaque external dependency:
its supplied integral/ODE proof is reconstructed in CROSS_CHALLENGE §3.3.
No web/search/memory retry was made in this stage.

## Read boundaries, failed probes, and evidence class

- FIRST_REPORT_002 was written before the C3 repair and R's new graph
  interface, then bound by FIRST_REPORT_BINDING_002. It is not rewritten.
- Two PowerShell metadata commands had a foreach-pipeline parse error;
  corrected read-only commands subsequently supplied the hashes/metadata.
  Neither failed command mutated files.
- A read of `input/IDENTITY.json` failed because that filename does not
  exist. The supplied PROJECT_BINDING.json and ENVIRONMENT_READONLY.json
  were then read; no identity was invented.
- A local `python -c` availability probe for Python/SymPy returned exit 1
  with no Python output. No symbolic/numerical calculation or theorem
  relies on it. No installation, environment change or retry followed.
- All mathematical checks are displayed derivations. No numerical result,
  model consensus, formal certificate or service return is claimed.
- The artifact-check script and JSON log concern bytes, scopes, JSON
  parsing and file preservation only. They do not verify a theorem.

The mathematical sources remain author/history evidence unless their
separate existing status is explicitly stated. R is a participating
challenger who contributed repairs, not a fresh final auditor.
READ_INDEX_002.json gives machine-readable paths, full hashes and read
scopes; CHECKSUMS_002.sha256 binds the final new artifacts.
