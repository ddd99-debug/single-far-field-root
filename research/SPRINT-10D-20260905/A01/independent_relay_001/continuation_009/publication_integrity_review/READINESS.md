# Publication schema readiness — bounded read-only review

The current same-session resume exports are compatible with the c009
validator. No current byte mismatch or schema failure was found. This is
**not an actual Git index/HEAD validation**, and it does not decide whether
a mathematical candidate is accepted. No exporter, Git command, native
request or mathematical replay was run by this task.

Both complete source files were read: the actual private
`.runtime/export_continuation009.py` and the public
`continuation_009/runtime/validate_continuation.py`. Their observed bytes,
the supporting records, and all mechanical findings are bound in
`MECHANICAL_BINDING.json`.

## Same native session: exact existing path through the schema

For M54, the original `TRANSPORT.json` remains `TRANSPORT_UNCERTAIN` with
its failed HTTP call. There is no `response.raw.json`. The exporter selects
the separate `resumed_result.raw.json`, checks equality with the native
`verification.json`, requires the resumed transport to be TERMINAL with
exit 0, and matches both Run_id and session UUID. The generated binding
explicitly has `http_response_available=false` and describes the result
as an official CLI resumption of the same independent audit. This does
not fabricate an HTTP receipt or count the resumed audit as a new fresh
submission.

The existing M54 records were also checked beyond the exporter's own
assertions: original request hashes join TRANSPORT, RESUMED_TRANSPORT and
NATIVE_RUN_BINDING; original private/public prompt bytes agree; the old
failed native log hash is unchanged; the three complete result objects
agree; terminal result hashes, resume metadata hash, baseline and resume
prompt evidence all match. The exported final response evidence is
byte-exact. No original native file was modified by this review.

`saved_response_equals_native_json=true` is a legacy generic field name
in NATIVE_RUN_BINDING. For this resumed record it refers to the saved
native result object, **not** an HTTP response: the neighboring explicit
completion mode, origin and `http_response_available=false` determine
that meaning. Final prose must retain those qualifiers.

The resume evidence copies have ordinary inventory rows with private
`.runtime/...` source paths. The validator accepts those provenance
paths without opening them. The direct local files
`TRANSPORT.json`, `RESUMED_TRANSPORT.json`, `resumed_result.raw.json` and
`NATIVE_RUN_BINDING.json` are not `cp` exports, so they do not need fake
copy-inventory rows. They must be included as actual public files in
the two final checksum manifests and the staged tree. The validator's
exact-set manifest checks then cover every one of their bytes. This
is the same distinction already used for direct request/transport files.

## Historical baseline and actual final validation

The validator still pins commit
`39614c1f6d7876bd64e124bc6d82921fb5be4c7b`, with 3336 baseline relay
files. Exactly six rolling root files are allowed to change; all other
3330 files and their modes must equal the actual baseline Git objects.
The six saved rolling snapshots must equal the original objects. Every
new path must be under c009, every private `.runtime` path is forbidden
in the selected tree, and selected paths must be regular Git blobs.
There is no new exception for resumed results or recovered logs.

Root and c009 checksum manifests each exclude only themselves from their
own scope; the root still includes c009's manifest. Their inventories
must exactly equal the selected actual tree, and executed validator
bytes must equal its selected Git blob. Current c009 blobs undergo the
UTF-8 check. None of those requirements conflicts with the new JSON
records or `.log.txt` rename-only evidence.

For this preflight only, the validator's **pure `check_exports` function**
was exercised on an explicitly local working-copy fixture, not Git
objects. All 9 current/historical inventory schemas, 1806 inventory rows,
112 selected binding rows, 3 excerpt rows and the single existing
lossless UTF-8 derivative were accepted. The function's inherited output
key contains the words `bound_to_git_blobs`; in this isolated test that
key is only a row counter over the supplied local fixture. It must not
be quoted as an actual Git check. Separately, all 278 current export
rows matched both actual source and export bytes. All 3330 nonrolling
working files and the six saved snapshots matched the recorded baseline
hashes. These are useful preflight facts, not a substitute for reading
the final index/HEAD objects.

The actual final validator remains to be run by root after final export,
reporting, complete inventory generation and staging. No final checksum
manifests were generated or checked against Git here.

## Concrete final-report/schema actions

1. **Keep terminal records separate from accepted versions.** The exporter
   now sees M55 v1 as a completed correct native request, and v2 has its own
   candidate directory and exact input. That is correct execution history.
   The generic COMPLETED_NATIVE_RUNS list does not encode the author's later
   scope correction or which version is adopted. The final scope table must
   label v1 as historical, state the author's explicit correction, and
   identify v2 by its own statement/request and eventual full receipt.
   Do not overwrite v1, report a fabricated native rejection, or combine
   both as one theorem with an unchanged statement. The same principle
   applies to M57's separate complete submission.
2. **Use both transport schemas when building final status.** A consumer
   that requires every old TRANSPORT to become FINISHED would incorrectly
   reject the preserved M54 history. Completion may instead be backed by
   terminal RESUMED_TRANSPORT plus its matching native result and binding.
   A missing ordinary `response.raw.json` is expected in that branch.
3. **Preserve provenance joins in the final receipt checks.** The current
   exporter checks resume state/exit/Run_id/session and whole-result
   equality; it does not itself compare every `original_request_sha256`,
   `original_prompt_sha256`, `native_verdict_sha256` and old-log field in
   RESUMED_TRANSPORT. These joins currently pass for M54 in this review.
   Apply the same explicit joins to M56 after its actual terminal result.
   This can remain a separate receipt check; no generic validator weakening
   or historical binding rewrite is required. If root adds exporter
   assertions, they should reject mismatches, not silently regenerate old
   evidence.
4. **Only run final exports on terminal evidence.** The present pending
   M55 v2/M56/M57 status is ongoing work, not a blocker. Once terminal,
   rerun the normal export/inventory procedure, inspect any byte-exact
   copy conflicts instead of overwriting, then regenerate intended
   manifests and check actual Git blobs. No request should be replayed
   merely to obtain an HTTP-shaped receipt.

## Third-pass termination and controller assembly

The complete lead binding preserves the exit sequence **0, 0, 1**.
The third pass's terminal exit 1 is the actual quota interruption.
Its mathematical RESULT/CHECKPOINT text and already-written artifacts
must not be used to infer a successful native process exit.

`CONTROLLER_POST_INTERRUPT_ASSEMBLY.json` separately records that at
2026-09-09 01:32:18Z the controller executed the already-written author
finalize script: assemble and static checksums each exited 0, with
142 frozen files unchanged and 72 static files hash-checked. Its origin
explicitly says this was not native model completion or mathematical
validation. Those two successful utility exits do not replace the third
research pass's exit 1.

Suitable final wording is:

> 三轮原生研究实际退出为 0、0、额度中断 1。第三轮之后，控制器执行此前已写好的装配与静态校验脚本，两步 exit 0；这一记录保留了现有数学产物和冻结字节，不是原生模型成功完成或数学 verdict。各完整候选的独立验证及同会话恢复结果另外按实际回执列出。

This wording is supported directly by the inspected records. It does
not need to treat current pending work as a deadlock. The original full
uniqueness/counterexample Goal remains open, and this readiness review
is not mathematical progress or a completion criterion for that Goal.

## Execution receipt

The bounded mechanical script completed once with exit 0 and 20 passing
checks. It parsed the exporter but did not execute it, imported only the
validator's definitions and called its pure export function, and read
local bytes. It never called `validate()`, constructed a Git client,
ran an index/HEAD check, staged files or changed another artifact.
