# R014 MAIN003 — actual read ledger

Recorded UTC: 2026-10-20T16:48:21.1132660Z

FULL means complete supplied bytes read in this stage; hashing is separate.
All paths are local to this isolated cwd. Manifest source locators outside it were not accessed.

| File | Actual scope | Bytes / lines | SHA256 |
|---|---|---|---|
| input/RUN_CLOCK.json | FULL | 512 / 13 | b481940ae69d478a67a496b29d38e618f859136717ffb1585720d6f8d1435cd3 |
| input/PROJECT_BINDING.json | FULL | 778 / 16 | 5c6b1a69692121507b37fbf21d75712f03c80bd5e5f00b0e4c00a880d60ab38e |
| input/inbox/C_002/PERSONAL_CONSTRUCTION_002.md | FULL | 40989 / 971 | 425cd4e4a54098f64aff52da59db3857d2b72849adc38df5be36b16b3f050f97 |
| input/inbox/C_002/RESULT_002.md | FULL | 5015 / 95 | 85ed9682fcf28095bc801c818757c7838c46d2d0f59c4086efabcd60fd4e5f27 |
| input/inbox/C_002/READ_LEDGER_002.md | FULL | 6401 / 89 | ef7f9c0a9886044fd67b7e5f9f1141a1461bec058dadf70dc642a1bc1087b8f9 |
| input/inbox/R_002/CROSS_CHALLENGE_002.md | FULL | 46592 / 991 | 2cba6ed83d6989c5393e1cbfdfac664f7ea2cc277c3456959c875927c460eafa |
| input/inbox/R_002/FIRST_REPORT_002.md | FULL | 5338 / 93 | d849d8c2472901b242bd1b3e3bac41cda7094bb5b378f02e31180e2e0f8e4f34 |
| input/inbox/R_002/RESULT_002.md | FULL | 5022 / 87 | 120a4c6493130fd1e7660bbed9f7b4d7cd90c9b55f51d333c1f8c7e07180136b |
| input/inbox/R_002/READ_LEDGER_002.md | FULL | 7216 / 100 | 7bca7842e5eb93cba66f95f6724673a531de327c9eded7dd941eca1a9fc35f2c |
| input/inbox/R_002/FIRST_REPORT_BINDING_002.json | FULL | 276 / 8 | 37c0254015b28148cec841437c90499ee16174c32366e65d94f8fb67b7e384a8 |
| input/inbox/R_002/FREEZE_002.json | FULL | 731 / 17 | 35c54ebdbd7e5ec9b2e260f90ce5acbae3516cd74d0471a18cc0726b1cbca7e1 |
| input/inbox/P_002/PERSONAL_DERIVATION_002.md | FULL | 26028 / 631 | 04dd91c0c89c0b32d3a8a6d3c09b491f8f8e905c76a7bb775ba34dbab144c730 |
| input/inbox/P_002/RESULT_002.md | FULL | 4371 / 90 | 2e2dece0be09a1576eccd67283ad343a3c15a64c17c640888899c340418ae319 |
| input/inbox/P_002/READ_LEDGER_002.md | FULL | 8683 / 144 | a4da761ef9b2f745aa614fb77fde66d17192f9a65ea2851231c00cdcd58d4caa |
| input/coordinator/COORDINATOR_EXACT_OPTICAL_ROW_005.md | FULL | 3569 / 77 | a0a60fda1af79505e5ada4f392660789168010cb28b82b1a64ef2e43f2a3c713 |
| input/coordinator/COORDINATOR_ACTUAL_GRAPH_PROBE_006.md | FULL | 3901 / 72 | e03d469fc48d785e4fdb7392ff43615c700f54ac243d27c040571c5156d54f49 |
| input/coordinator/COORDINATOR_TWO_SOURCE_SEPARATOR_007.md | FULL | 4438 / 97 | 39a89f96231817027e6625d200d40aad9b145fcf9bb68bb75e35877ff6520ce7 |
| input/coordinator/COORDINATOR_TRANSVERSE_TWO_MONOPOLES_008.md | FULL | 5562 / 145 | 699c36a3932cb8adfc53dd9bdc978ae52c8b4300bf6cc2a24bc4beca5320641a |
| input/coordinator/COORDINATOR_TWO_FIELD_PROBE_009.md | FULL | 2508 / 47 | b6b0103cb6b39ba06afb9d665daef78491c0f234abed37ece83785ad98476d92 |
| input/coordinator/coordinator_probe_006/ACTUAL_JOINT_LINEAR_PROBE.json | FULL | 24114 / 601 | 566add52f62d84f8a4975deab8f2f007baeb6f93633eb3feb8e5f4cc6725c9d4 |
| input/coordinator/coordinator_probe_009/ACTUAL_TWO_FIELD_LINEAR_PROBE.json | FULL | 24963 / 610 | c12872e624c2b9af1c336fd87f4c9a6fecb4f8514202676052d836727d665cfb |
| input/inbox/C_002/FROZEN_MANIFEST.json | FULL | 2210 / 69 | a33345293917232692f35b458b643481da831b74e09a866e28e3c76ae8193406 |
| input/inbox/R_002/FROZEN_MANIFEST.json | FULL | 3792 / 119 | bba745de3602f2fc3b7377d4bb5fe470eb2cc1d84bb4b9eaa6debcdba457fecd |
| input/inbox/P_002/FROZEN_MANIFEST.json | FULL | 4790 / 149 | 5b3bdfd9dd4b8ca30d9da87ba09b07dc0ef9c084c751acad7987464a513ac2ed |
| input/inbox/MAIN_002/FROZEN_MANIFEST.json | FULL | 3047 / 94 | 61daad4bb30f8b8d988de95c98196c0c2dfe82ec6c58a51a4ded33697e890500 |

C002 was read in contiguous slices 1–350, 351–750, 751–end. R002 was read in 1–300, 301–700, 701–end; the combined display of its middle slice truncated, so that entire slice was reread alone. P002 was read in 1–360 and 361–end. No truncated output is relied on as a full read.

Use: C002 supplies its exact two-operator spaces, all-mode estimates, source distinction and endpoint limits. R002 supplies its current-graph calculations and participating review scope. P002 and coordinator007/008 are read for family disposition only; their supplied new author proofs are not promoted to independent acceptance. The P arithmetic certificate/code were hash-checked as manifest entries, not rerun or read as carrying code. Numeric records are completely read data, not revalidated infinite-tail conclusions; their generating scripts were not supplied/read.

## Same-context prior full reads, now identity checked only

| File | Current scope and previous use | SHA256 |
|---|---|---|
| AGENTS.md | HASH/IDENTITY ONLY now; prior full read/authoring documented in MAIN001/002 ledgers | d8e848f2e5bfeb719723150fd0fe8a8c62b4378bac97165ece6c861784703edd |
| data/cb2d/CB2D-R001-20261016.md | HASH/IDENTITY ONLY now; prior full read/authoring documented in MAIN001/002 ledgers | 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 |
| data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md | HASH/IDENTITY ONLY now; prior full read/authoring documented in MAIN001/002 ledgers | 42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a |
| data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md | HASH/IDENTITY ONLY now; prior full read/authoring documented in MAIN001/002 ledgers | f6c99f92f12b675e4265ce6eaf3b80b22389a675ad343fcec34bc5ca1440bfb5 |
| input/inbox/C_002/PERSONAL_CONSTRUCTION_001.md | HASH/IDENTITY ONLY now; prior full read/authoring documented in MAIN001/002 ledgers | d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09 |
| results/R014_MAIN/PERSONAL_DERIVATION_001.md | HASH/IDENTITY ONLY now; prior full read/authoring documented in MAIN001/002 ledgers | f92c7adea8b1b9c8724b14eddb7049058bb883c93e4926025d56418ed273bb89 |
| results/R014_MAIN/PERSONAL_CONFLUENCE_002.md | HASH/IDENTITY ONLY now; prior full read/authoring documented in MAIN001/002 ledgers | 4e2857f19f3b05409f20d2d48731669541d1d49d526fc471151d0bb1fd30ebdb |

The exact unchanged original problem, current TASK/USER_REQUEST/source map and R013 scope retain the prior MAIN001/002 reading boundaries. They were not newly fully reread here. No old geometry library, external theorem or unprovided inverse was imported. C001 section 9 carries only its previously read local physical differentiation, not a global uniform nonlinear inverse.

## Tool evidence and limits

All four frozen packet manifests match, including every entry merely indexed; INPUT_CHECKS_003.json records that byte check. All old MAIN001/002 local files match their supplied freeze. Those statements do not assert full reading of every manifest file.

The exact rational source-coefficient script ran once successfully. EXACT_SOURCE_CURVATURE_TOOL_RETURN_003.json preserves the visible actual exec return; the generated JSON holds rational intervals. This is author arithmetic, not independent review. The Bessel tail arguments and Hessian are publicly written in the proof. No numeric SVD, optimization, additional physical incidence, auxiliary model, verifier, web or memory/search call was made.

An attempted read of input/R014_INBOX_STATUS.json returned path-not-found. It was not retried; the delivered manifests were used. Optional runtime/SUPERVISOR_NOTICES.md was absent at the conditional check. These absences do not imply any pending report outcome. Two apply_patch context-match failures made no changes; the corrected normal patch then succeeded. They were editing errors, not approval denials or mathematical evidence.

The new P reconstruction of C002 and later R challenge of coordinator008/MAIN002 are PENDING/NOT_RECEIVED in this stage. R002 FIRST_REPORT is an earlier, differently scoped object. No future verdict is invented. Earlier memory/search denials and failed MAIN002 primary URL opens are unchanged and were not retried.
