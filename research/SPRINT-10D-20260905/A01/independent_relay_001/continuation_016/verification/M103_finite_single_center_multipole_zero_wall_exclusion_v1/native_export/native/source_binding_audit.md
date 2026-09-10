# Current-packet source-binding audit

Run: `20260910T203748Z_2c3a9f90eb0a`. RH_MODE: `AUDIT_RH`.
Allowed visibility: only this run's supplied `prompt.md` and its embedded source packet.
This is a mechanical provenance subtask, with no mathematical terminal verdict.

All 25 declared complete source texts recover exactly, with the stated byte lengths
and SHA256 digests, after explicit CRLF-to-LF normalization of the local prompt.
All 81 internal checks pass. No mathematical source is missing from the packet.

The local `prompt.md` is 147331 bytes, SHA256
`585bf137e62444eefdcdeea77030c12fd950d47bdaa27f98357d7a51cf96fff5`,
UTF-8 without BOM, with 2891 CRLF pairs. Its literal spans therefore differ from
the advertised LF originals. The normalized complete prompt is 144440 bytes,
SHA256 `897539a381035004ea10d44516bda81e03e95e90b9dd6c129a5cad2e254a4f27`.
The preserved LF source copies in `source_binding_recovered_lf/` match every
advertised original digest. This resolves source-text recovery while retaining
the transport qualification: the local prompt's literal substrings were not LF.
No original file outside the verification workspace was opened or compared.

The complete first author proof was extracted first at its declared `. Proof:`
boundary. The 24 complete accompanying S-files occur in the advertised order.
Every attachment's declared source length reaches its exact body end; the first
author proof is followed by the two declared framing newlines. Both raw CRLF and
normalized LF half-open byte spans and their separate hashes are in
`source_binding_audit.json`.

The original author proof S06 equals S23, adverse checks S01 equal S22, and
statement S11 equals S24. S11 also equals the opening statement text, and the
complete S25 root corollary equals its earlier statement-side occurrence.
The S06 original proof is 13756 recovered bytes, SHA256
`b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0`.
The S16 reconstruction is 14177 recovered bytes, SHA256
`24d7164606cf6bee99103023d16d8d9bd755eb3b40cffc5d91681234bc49079d`.
The S25 corollary is 7356 recovered bytes, SHA256
`aa8f41f06fe714c1690b923bd37faf3ea0f605f9f7911ce8ce4e4d0f79071232`.

## File and field coverage

All supplied S01 through S25 sources were read as complete packet spans.
Their logical names, advertised bindings, both sets of actual byte spans, and
recovered digests are enumerated individually in the JSON report. In particular:

- S01/S22 adverse checks, S03 initial assessment, S05 original problem, S06/S23
  original proof, S08 run record, S10 source record, S11/S24 statement, S12
  adverse report, S15 preliminary assessment, S16 eight-section reconstruction,
  S18 scope record, and S25 new corollary were preserved in full. Historical
  opinions and statements about earlier activity are not fresh evidence.
- S02 contains nine checksum entries, each freshly matched to its recovered
  source. S13 contains eleven entries, each similarly matched, including its
  manifest entry.
- S04 MANIFEST parses as JSON. Every `files` path/bytes/hash tuple and the
  `original_problem_exact_binding` match supplied recovered sources. `format`,
  `mathematical_status` and `original_goal` are retained status labels;
  `created_utc`, `original_problem_source`, `code_experiments` and
  `native_or_verifier_calls` describe historical activity, not facts established
  by this audit. The source pathname was not opened.
- S07 READBACK parses. Every file binding, `checksummed_files`, and
  `checksums_sha256` match the supplied bytes. `utc`, `mechanical_status`, and
  `original_problem_exact_match` are historical assertions. The recorded
  `mathematical_verdict: null` is preserved; no mathematical verdict is inferred.
- S14 MANIFEST parses. All ten `relative_path`/bytes/hash bindings match.
  Absolute `path` fields identify historical locations; `scope` is a label.
  No historical location was accessed.
- S17 READBACK parses. All four `math_files` bindings and
  `complete_source_count` match the supplied packet. Source-duplicate equality
  is freshly checked directly. `status`, `at_utc`, receipt/previous action
  declarations, `numerical_experiments`, `native_model_verifier_calls`, the
  previous `mathematical_counterexample_or_gap_found` opinion, scope
  qualification, absence-of-premise/use/claim declarations, and empty revision
  list remain historical self-attestations. Both programs' static parseability
  is freshly checked without relying on the historical AST flag.
- S19 SEAL parses. `manifest_sha256`, `checksums_sha256`, `readback_sha256`,
  `source_receipt_sha256` and `manifest_file_count` all match. `status` and
  `fresh_verification: false` are historical scope labels.
- S21 SOURCE_RECEIPT parses. Every source `name`, bytes and hash matches both
  supplied copies. `path`, `snapshot`, `source_root`, `at_utc` and individual
  `complete_read_receipt` values describe earlier locations or actions, which
  are not freshly authenticated. `status`, `read_scope`,
  `additional_math_sources_read`, `external_page_or_API_calls`, `source_edits`
  and `mathematical_basics` are retained declarations, not authorizing any
  additional source access or deciding mathematical validity.
- SOURCE_BINDINGS parses. IDs cover S01-S25 exactly; attachment order,
  first-proof binding, per-file length/hash, and snapshot naming all match.
  `logical_path` identifies the supplied source; `source_relative_to_relay`
  is a historical locator and was not opened. `format`, `role`,
  `independent_math_status` and `code_scope` are scope metadata. The asserted
  `transport_text` and `transport_normalization` require the explicit CRLF
  qualification above for the available local prompt. The `POST: false`
  assertion describes historical activity, not an action independently proved
  by the packet.

## Static code review and limitations

S09 and S20 were read in full and successfully parsed with Python's `ast.parse`.
They use filesystem copying, JSON serialization, SHA256, byte assertions, and
timestamps. S20 also parses its own code. Their displayed source-file tables,
manifest/checksum layout, and snapshot equality checks agree with the supplied
records. They contain no mathematical experiment. Their code would write files
if executed; neither was executed. Past execution, timestamps, receipt IDs, and
claims about which sources a past author read cannot be established merely from
these internally consistent records.

The fresh audit itself ran only the preinstalled interpreter at
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.
No package or runtime was installed, downloaded, upgraded or replaced. No
external source, frozen workspace, Git, control file, Goal, shared memory
channel, or final verification JSON was accessed or modified by this subtask.

To reproduce, place a byte copy of this run's `prompt.md` and
`source_binding_audit.py` together in a new empty subdirectory of this same run,
then invoke the installed interpreter on that audit script. The script requires
new output paths and refuses to overwrite its previously recovered source
directory/report. It never executes either embedded `seal.py`.

The findings establish complete source recovery and packet consistency under
the stated transport transformation. They do not decide mathematical truth or
authenticate prior authors' activity.
