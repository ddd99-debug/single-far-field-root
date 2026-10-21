# Present-dated clarification of R002 provenance

Recorded 2026-10-21 03:25 UTC during R003. This is a new clarification, not a replacement or retroactive edit of R002. All R001/R002 files and first reports remain unchanged.

The statement in R002/TARGETED_REVIEW_002.md lines 26--28 that some C raw logs listed by the supplied manifests were not copied to the inbox was a **prose mistake**. The corresponding statements in R002/FAILURES_AND_SCOPE_002.md lines 25--27 and the scope sentence of INPUT_HASH_CHECK_002.json are also incorrect. No evidence identifies a different set of historical references that would make those specific statements true.

The actual R002/INPUT_HASH_CHECK_002.json, recorded at 2026-10-21T02:20:19.1618437Z, lists all 39 supplied entries as present=true and matches=true. That includes all eight supplied C raw-log entries. R002/READ_LEDGER_002.json has an empty missing_author_manifest_files array. These structured records contradict the prose, and control this clarification.

The eight logs were interval_screen_final_raw_001.log, interval_screen_raw_001.log, interval_screen_v2_raw_001.log, nonlinear_probe_N16_raw_001.log, nonlinear_probe_N24_raw_001.log, package_build_raw_001.log, source_probe_raw_001.log and source_probe_success_raw_001.log. A current reinspection of the same 39 paths again finds all present and hash-matching; full details are in R002_PROVENANCE_RECHECK_003.json. This current check does not invent historical reading times or assert that their bodies were read during R002. The old reading ledger explicitly says other present inbox files were hash-checked only. Hashing and reading are distinct.

Fixed old-file hashes:

| R002 object | SHA256 |
|---|---|
| INPUT_HASH_CHECK_002.json | b7a44877f5f491725b9f453d9788b57a4aec9798254001fa0874c13659413f64 |
| TARGETED_REVIEW_002.md | 628c6908f7cb15da954f35e2aa19e96e56a2514b0c6486d7894d522bf0989861 |
| FAILURES_AND_SCOPE_002.md | 7932bb7634ba484f4cef79f1b4f7addd09d050bcd201f0c63e380137170b4c55 |
| READ_LEDGER_002.json | 191cfe69c5a717ad37a5827050b83b28c47bc5b48a872317edcc4dea593f0e8c |

The mathematical scopes do not change merely because of this correction. R002's certificate review used the supplied proof/code/final output and its own separately saved actual replay; this clarification neither adds a new theorem review nor upgrades any historical raw run. No missing persistence is invented. The clarification is placed in the new R003 directory to obey the instruction to leave R002 untouched.
