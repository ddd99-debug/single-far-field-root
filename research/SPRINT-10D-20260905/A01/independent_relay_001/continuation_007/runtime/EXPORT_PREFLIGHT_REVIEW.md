# c007 export preflight review — before staging

This is a read-only review of the exporter, freezer, validator, and the local artifacts observed at 2026-09-08T20:22:27.060757+00:00. It is not an actual Git index or HEAD validation. No Git command, staging, commit, publication, native verification, B action, or mathematical search was performed in this subtask. The only new files from this review are this note and EXPORT_PREFLIGHT_REVIEW.json.

The reviewed script hashes are:

- `.runtime/export_continuation007.py`: `a7f073047c1d3ad96fb1ed9290d3d3b70101517fd772ccdab2020dc7e3d9020c`.
- `.runtime/freeze_c007.py`: `440a0b8ffe8b7ee3b53bcf018726ede6d42af748ec71a1c56560c7a2e997d2ff`.
- `continuation_007/runtime/validate_continuation.py`: `fcb88517652cbb5ea85dc52691206495a5789a0f76d67714bf7f17473efde664`.

The exact local observations, hashes, and small in-memory probe are in EXPORT_PREFLIGHT_REVIEW.json, SHA256 `86086d926f15d2bf8d530c6e06155959939ab3df0626f499d7adaca2e6525f3e`. Later controller repairs or fresh-run exports are not silently covered by these hashes.

## Required correction before native-lead terminal export

The native-lead copy loop excludes `.txt` files only when an exact path component is `sources`. Two existing complete paper extracts are elsewhere and satisfy every current inclusion condition:

| Private native relative path | Bytes | SHA256 |
| --- | ---: | --- |
| `stress_helper/Martin_2019.txt` | 97393 | `8e0f995b42a8ad1f0e859de1d22947c65b8c4eeb07ec0db23992cb9cb9f8da9c` |
| `rotation_helper/Kress_2000.txt` | 41660 | `7b07af21e43c05521b0a659750df169815488ac783e5fad52cf7dd9f5b6260f9` |

Their identities are confirmed by the native source/execution records and the extracted title-page prefixes. Once `status.state == terminal`, the reviewed loop would copy them into `continuation_007/research/native/`. They were not present at those public destinations at the observation time, and the observed native-lead state was still `running`. This is a concrete prospective full-paper-text export, not a hypothetical filename issue.

The controller should exclude these exact paths, or enforce an explicit source-fulltext exclusion list covering helper directories, before the next terminal export. Preserve the private originals and their historical hashes. The preflight did not edit the exporter or remove any artifact.

## UTF-8 coverage and the inventory exclusion label

All 354 files selected by the freezer's local walk rule at the evidence timestamp decode as UTF-8. The earlier initial walk found 332; the live task legitimately added files between the two observations. Neither number is a final inventory or a count of published Git files.

However, the `cp` helper, the generic top-level native copies, and the terminal native-lead copy do not decode every candidate as UTF-8. `freeze_c007.py` examines byte-level whitespace without decoding. The validator decodes JSON/manifests and handles explicitly declared encoding derivatives, but does not decode an ordinary `.md` or `.txt` payload merely because it is included in the checksums. A pure in-memory call to `check_exports`, with one ordinary private-source-backed `bad.md` containing invalid UTF-8 bytes and a correct SHA256, accepted that payload. No synthetic file was written, and this was not a run of `validate()` or a Git PASS.

Thus the present files are clean, but future generic exports could evade the intended UTF-8 condition. A strict decode of every new public text file during freeze, and optionally of every c007 text blob in the actual-tree validator, closes this specific gap. Any required encoding conversion must remain a separately named, explicitly bound derivative; it must not alter a frozen source or retain a byte-exact-source claim.

The current inventory has `private_logs_memory_and_literature_fulltext_exported: false`, while its 142 rows intentionally include six files under `native_details/audit_memory/`, and `detail_top` also permits `AUDIT_MEMORY_SNAPSHOT.json`. The observed files are structured audit records, not the full private session transcript, but the blanket flag does not express that distinction. The controller should use a precise exclusion description or separate booleans/list entries for full session logs, full memory snapshots, selected audit records, short runtime stdout, and full literature text. The review does not demand removal of useful inspected proof-audit records merely because their source directory contains the word `memory`.

## Exact log mapping checked

The current EXPORT_INVENTORY.json has SHA256 `c6ed68afa20ab28b8cde5f63c01508b9434405c8e6749f4503ef541ad738cba3` and contains 142 distinct destination paths. Every row was checked against both the actual private source and the actual local export. There are zero missing paths, duplicate destinations, or SHA256 mismatches.

All nine ignored author `.log` paths have the exact three-way mapping

    continuation_007/<relative>.log
      -> .runtime/author_logs/continuation_007/<relative>.log
      -> continuation_007/raw_log_exports/<relative>.log.txt

The bytes and SHA256 agree at all three locations, including the preserved v1/v2/v3 distinctions and the hostile-review initial snapshots. No transcoding occurs. The private copy is the `source_relative_to_relay` in the public export inventory; the ignored local original is not counted as a published source. Native verifier short logs have their separate direct mappings from `.runtime/verification/results/<run>/...log` to the corresponding `native_details/...log.txt`; all current such inventory rows also matched exactly. Appending `.txt` is a filename change only.

The freezer skips ignored `.log` originals and hashes the `.log.txt` exports. The actual-tree validator does not try to open private provenance, and does not require the ignored local original to be a Git blob. It binds the actual selected public destination blob to its declared hash. This is consistent with the intended private-snapshot design; a later actual Git validation remains necessary.

## Inventory coverage and historical names

EXPORT_INVENTORY.json is the ledger of byte copies made by the exporter, not the complete public-file inventory. Generated files such as `response.extracted.json`, `NATIVE_RUN_BINDING.json`, `COMPLETED_NATIVE_RUNS.json`, the export inventory itself, author sources, and this review are not necessarily copy-ledger rows. They are still selected by the freezer's complete c007 file walk and must appear in both applicable final checksum scopes. Their absence from the copy ledger alone is not a missing-public-file error.

The freezer unions all pinned baseline paths with all selected c007 paths. It excludes `.log`, `.pyc`, and `__pycache__`, rejects forbidden public formats, and then generates the c007 manifest before the relay manifest. Each scope excludes only its own CHECKSUMS.sha256; the relay manifest includes the c007 manifest. Nested historical checksums are ordinary hashed evidence, so there is no checksum cycle. The six rolling controller paths remain existing baseline paths, and the validator separately enforces their exact exception set and their six immutable baseline snapshots.

Historical author/native `FREEZE_MANIFEST.json` and nested `CHECKSUMS.sha256` payloads can still mention original `.log` filenames, private source PDF names, or other unexported native paths. They record the earlier local run or freeze, not the present public tree. Preserve their bytes; do not rewrite them to pretend the originals were published. Use the explicit export mappings for public access. The authoritative present-public inventory is the final relay/c007 checksum pair checked against actual Git blobs. The validator correctly treats historical nested checksum files as payloads, while canonical current EXPORT_BINDING.json and EXPORT_INVENTORY.json files have their special destination-binding semantics. A historical binding snapshot with another filename is not treated as a current binding.

No c007 checksum manifest existed at this observation time. The exporter must be rerun for newly completed native responses, then the final freezer must include all final reports and these review files before staging. Current live filesystem counts cannot replace that final step.

## Prepared requests, sent input, and transport distinctions

Five current public native-run bindings were checked directly: M36, M37, the rejected M38, repaired M38r1, and N_scale_identity_v1. Their request statement/proof matched their actual private native prompts under the explicitly declared newline/outer-whitespace normalization and the native statement protocol period. Their saved response data equal the native verification.json, and each binding's request, prompt, and verdict file hashes match. The old M38 remains `wrong`; it is not replaced by M38r1's `correct`.

N_scale_identity_v1 preserves the original MCP envelope as `response.mcp.raw.json`. Its extracted three report fields match `response.extracted.json`, and its structured statement matches the request. The exporter does not relabel that MCP envelope as HTTP response bytes. The four root HTTP-named responses are separately preserved as `response.raw.json`. The direct checks confirm the saved semantic data and native prompt bindings; they do not claim an independently captured HTTP wire transcript or byte-for-byte identity between a formatted local request JSON file and a network serialization.

The native `stress_identity_v1/verification_request.json` has neither a raw MCP response nor a structured native report and is explicitly described as standalone NOT_RUN in the native execution record. The later `physical_variations_v1` request has its own response/report, observed before its public completed-run export appeared. The exporter requires a real raw response for the native-map promotion and also finds the matching complete native prompt; a prepared request alone is skipped. M39 had newly acquired an HTTP-named response at the final evidence timestamp but had no exported binding yet; M40 and M41 also had no exported bindings. None of those pending publication states is treated here as a fresh verdict.

The exporter safely fails if more than one native run has the same normalized complete input instead of guessing by statement hash alone. If identical input is intentionally rerun, the controller will need an explicit run selection rather than weakening that binding.

## Final boundary

The log chains and existing copy-ledger hashes are internally consistent. The full-paper-text filter needs correction before terminal export; the UTF-8 gate and the broad exclusion label need the concrete refinements above. This preflight never executes the actual Git validator or claims `PASS_PUBLICATION_INTEGRITY`. The final index and committed-tree checks belong to the controller after the completed exports, final manifests, and actual staging/commit.
