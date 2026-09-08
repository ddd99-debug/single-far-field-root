# Continuation 008 publication integrity adaptation review

Review checkpoint: 2026-09-08T22:26:23.855409+00:00. Reviewer: `/root/azimuthal_audit`.

The adapted Git validator preserves the c007 checks. One exporter check was missing in the initial c008 text read during this review: direct comparison of each public `statement.md` and `proof.md` with its saved request. The controller restored that check before this review's evidence capture. The corrected exporter and all six current complete packages pass the independent actual-record comparisons below. This was an exporter-integrity repair, not a mathematical error or a rejected mathematical proof.

This is a bounded code and checkpoint-record review. It is **not** the final selected-index/committed-tree gate, a CI result, mathematical certification, or publication authorization. No index, commit, push, native-verifier, account, or Goal operation was performed. The original mathematical Goal remains unresolved. The reviewer previously contributed mathematical proofs in this continuation; this audit is independent of the controller's publication-script authorship, not independent of the entire research history.

## 1. Exact reviewed sources

Complete current validator: `continuation_008/runtime/validate_continuation.py`, 27166 bytes, SHA-256 `046f10d01368e3ed6e8f75a52d97ccd01f89a77239fd3f925f0ea62a5a1b4acd`.

Complete corrected exporter: `.runtime/export_continuation008.py`, 9956 bytes, SHA-256 `a42526fe618bfceaab3732e3acf263156daecdfdae886e5040a477479835d9aa`.

Complete c007 comparison validator: SHA-256 `9962fe1857d73796c14bd5430fc40e1833760a5382c54487965615631669afaf`. Complete c007 comparison exporter: SHA-256 `4a1bdb64a42c135ed4245a190ff848faabf5a40d577262b8ae0df447d42fd1c6`.

All four complete texts were read. Exact saved bytes and hashes are in `source_snapshots/` and `SOURCE_BINDINGS.json`; the two complete normalized textual diffs are retained. The snapshot filename `exporter_c008.initial.source.txt` means the first *saved* snapshot in this review; it already contains the controller's restored comparison. The earlier pre-fix version was read in tool output, but was not separately snapshotted or assigned a raw-byte hash here. The relevant pre-fix/fixed code is recorded in Section 3 without pretending to possess an earlier frozen source artifact.

## 2. Git/index adaptation retains all substantive checks

After Python text reading normalizes CRLF/CR to LF, the entire c008 validator equals the c007 text with only `c007`/`continuation_007` changed to the next continuation, the pinned commit changed, and `1812` changed to `2373`. `VALIDATOR_ADAPTATION.diff.txt` records every change. Raw files have different line endings and distinct byte hashes; no raw-byte identity is claimed.

The following mechanisms are unchanged and were checked in the complete current source:

- The selected publication comes from actual `git ls-files --stage -z` or `git ls-tree`, not a filesystem walk. Untracked and ignored files cannot count as published. Unmerged stages, intent-to-add entries, duplicate/case-colliding paths, noncanonical paths, symlinks/submodules, and invalid object IDs are rejected in the relevant scopes.
- The subprocess environment disables replacement objects, lazy fetching and optional locks, and removes inherited alternate index/worktree/object-database selectors. `--tree index` addresses the repository's actual index. Git blob bytes are loaded with `cat-file --batch` and independently checked against their object IDs, including object type, length and delimiters.
- The base is pinned to `e480ce88094aca85bee883dffeac67926a3c9f4a`. The actual base tree must contain exactly 2373 relay entries. All additions must lie in c008, all repository changes must lie in the relay, and no previously published path may be deleted. Every non-rolling baseline entry must preserve its blob and mode. The six rolling filenames are a fixed set and their old Git bytes must be saved under `baseline_controller/`.
- Private `.runtime` paths in the selected tree are rejected. Current continuation blobs must be UTF-8. Root and c008 checksum manifests must each cover exactly their respective actual selected-tree inventories, excluding only their own self-checksum. The root manifest includes the c008 manifest. Both manifest files must also equal the local intended bytes.
- Every historical and current `EXPORT_INVENTORY.json` and `EXPORT_BINDING.json` in the selected tree is inspected. Targets must be actual selected Git blobs with matching hash and declared size. Public provenance must itself be selected and match. Lossless cp936-to-UTF-8 derivatives require a separate binding and are inverted exactly to reconstruct the declared source hash and length. `.utf8.` files cannot bypass that binding. Excerpt records check target bytes, extent and the declared complete-source digest; this does not purport to recover an entire private source from an excerpt.
- `require_current=False` exists only as a helper option; `validate()` calls the default, requiring the current export inventory. No new historical-export exception was added.
- The executed validator must equal the selected validator blob. HEAD must remain stable, and an index validation re-reads the actual index to reject concurrent changes. Expected HEAD/count arguments retain their meaning.

No synthetic test suite or duplicate validator implementation was introduced. The independent script reads actual records and actual pinned Git objects. The controller's final selected-tree gate remains necessary because current local bytes are not, by themselves, evidence that those bytes have been staged or committed.

## 3. Concrete exporter omission and implemented repair

The initial c008 loop read the request and immediately searched for its native prompt:

```python
req=json.loads(read(dest/'request.json'))
matches=[]
```

In c007, the loop additionally compared each public statement and proof to its request. Its absence in c008 mattered for the controller-authored M packages: the earlier N-source mapping has its own request/source assertion, whereas a generic M destination need not pass through that mapping. Matching request-to-native-prompt and hashing all public files are distinct from checking that the public displayed statement/proof are the request's content.

The controller restored the direct comparison:

```python
req=json.loads(read(dest/'request.json'))
for key in ['statement','proof']:
    assert norm(req[key])==norm(read(dest/(key+'.md'))),(dest.name,key,'public text/request mismatch')
matches=[]
```

The repaired block is present in the exact corrected exporter bound above. The controller reported rerunning it; independently, this review checked all six actual packages and found no public text/request mismatch. The normalization is explicitly CRLF/CR to LF plus outer whitespace, not byte equality of Python strings and files. Native prompt matching permits only the documented native statement protocol period after that normalization.

Other adaptations are appropriate to the current records: recursive discovery accommodates the actual recovery directory; a missing `blueprint.md` may use `blueprint_verified.md` only when the resulting complete text exactly equals the request; destination-name collisions are rejected; copied exports must remain under c008; existing copied files are immutable by byte equality; no existing mathematical source is rewritten by this exporter. New exported audit/replay directory aliases change paths, not bytes. The initial and recovery lead runs remain separately recorded rather than relabeling the first exit as success.

The exporter updates its own controller inventory/completion summaries as a checkpoint. Those files are not declared permanently frozen at this stage. This does not grant an exception to the final Git validator or to frozen proof preservation. A later result requires a later export and final gate.

## 4. Actual preserved baseline and current bindings

`inspect_actual_records.py` was executed once with the existing interpreter and returned exit 0. It read the actual pinned Git tree with `ls-tree` and `cat-file`, reconstructed each Git blob object ID, and compared the actual contents with the recorded inventory and present files. It did not invoke the root final validator. HEAD before and after was the pinned base commit.

Results in `ACTUAL_RECORD_CHECKPOINT.json`:

| Check | Actual result |
|---|---|
| Pinned Git relay inventory | 2373 regular file blobs |
| `PUBLISHED_BASELINE.json` path set and SHA-256 values | Complete match, no missing/extra paths or hash mismatch |
| Non-rolling baseline files against current worktree | 2367 checked; no byte mismatch |
| Allowed rolling files | Exactly 6 |
| Rolling baseline snapshots against original Git blobs | All 6 byte-exact |
| Historical export inventory targets against baseline Git blobs | 1110 rows; no mismatch |
| Current checkpoint export files against actual public bytes and real provenance | 264 rows; every recorded hash matches and every source/export is byte-exact |
| Current complete requests | 6; all public statement/proof, native prompt, response and binding comparisons pass |
| Native generation pre-existing freeze | 629 recorded files; no mismatch |
| Recovery-entry freeze | 23 recorded files; no mismatch |

The six complete packages at this checkpoint are M42, M43, M44, M45, `N_amplitude_complete_v2`, and `N_kernel_complete_v1`. The saved native verdicts are `correct`, with their scopes retained. This review checks provenance/equality, not the mathematical verdict. M46 is not counted as completed here.

The actual current export inventory snapshot is SHA-256 `8be57cbc154d41d1c16d18e8f13fcf6b2e848b0bd6e7fab44ec9cd787d27728d`. The current completed-runs record is SHA-256 `3e70b8da98496143588011cdbc633d6add698948c499dec088e698ae5a6dad1d`. Exact per-file and per-request check results, source hashes and observation timestamps are retained rather than replacing them with a count alone.

The initial 22:16:42 inventory read lacked the newly selected M45 source-access export, as the controller had explicitly said it would. At the bound later checkpoint, `native_SOURCE_ACCESS.md` exists and is included in the 264 exact exports. Its complete 1543-byte text was read. It contains the verifier's own source-access/failure metadata and precise locators; it is not a third-party full-text copy. Its source and export SHA-256 are `00dee4b2ea086cd21bbc13bb90608d2cfc35972a08432dd126c79503ff064953`. No full PDF was copied by this reviewer. The exporter still excludes the private source-download directories for the selected verification detail exports.

## 5. Scope of the conclusion and remaining final gate

No unresolved defect was found in the inspected adaptation after the direct public-text/request check was restored. The final exporter source hash must be compared with this reviewed hash if the script changes again. Updating the native detail allowlist for a later complete result is a new checkpoint, not evidence that the later result has already been exported or checked here.

The controller must still generate the final complete inventories, stage the intended files, run the actual index gate with the expected old HEAD, and perform any authorized commit and subsequent committed-tree gate. This review did not inspect a final index, assert CI success, or certify a final publication count. All native and author proof bytes remain untouched by this review.
