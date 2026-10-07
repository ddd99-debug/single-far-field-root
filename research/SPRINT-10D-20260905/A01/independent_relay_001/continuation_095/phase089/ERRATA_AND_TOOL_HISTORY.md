# C095 errata and tooling history

## Mathematical correction

Frozen P1364's entire differentiated-product signature is explicitly corrected in revision/ERRATUM_1364.md and the exact minimal diff. The coefficient-derivative estimate, full Leibniz input derivatives, same-width A_tau^(r+1/4) to A_tau^(r-3/4), and actual r=0,4 calls are retained. No frozen input changed. Independent C095 classification is pending in its own reports.

## Editorial transcription/layout repairs

The authors preserved their initial drafts and diffs before fixing literal TeX escapes (infinity, exterior-radius text, maximum, spacing), two stray exponent commas, the binomial command, and long displays. The existing positive width loss is explicit as H0>Hinfinity. These changes occurred before v002 review freeze. The final compiled source hashes are in its build receipt.

## Actual tool/preparation failures

1. The first generated certificate runner had an unterminated newline string before execution of either certificate. It exited1; the failed wrapper and HARNESS_ERROR_001 are preserved. The repaired wrapper uses chr(10); both subsequent certificate runs exited0 and reproduced supplied full JSON fields. No mathematical rejection.
2. A Node display attempted an array method on the INPUT_BINDING files object; the read presentation was repaired using object entries. No mathematical/input mutation.
3. The first source-map script materialization was rejected by the Node parser because an embedded Markdown fence terminated its JavaScript template. No file was written by that failed call. The generated source then exposed a regex literal-TeX escaping error; failed source is preserved as tooling_versions/assemble_source_map_v1_failed.py. The repair uses re.escape for literal TeX. Actual successful QA reports220 map rows,60 formal objects, none unmapped.
4. First review snapshot copy v001 stopped on a long Windows destination path. It was never dispatched and remains marked INCOMPLETE. The wrapper alone gained Windows extended-path handling; complete v002 has66 exact files with successful hash binding. No source mathematics changed.
5. Initial successful TeX build had overfull displays and a label-rerun warning. The corrected two-pass build exits0 with no overfull or undefined-reference warnings; five cosmetic underfull paragraph warnings remain. Actual earlier logs are retained.

No service call, mathematical fresh rejection, fresh acceptance or formalization occurred. These tooling records are not theorem verdicts.

## Packet locator under review

Frozen v002 Chinese guide uses the private erratum basename ERRATUM_1364 rather than the portable ERRATUM.md. This is a known minor locator issue for a later transparent package-only correction; frozen review bytes remain untouched.

## v003 status update (prior observations retained above)

The portable guide locator is corrected to ERRATUM.md in both languages. The explicit small-I/interior-qbar and outer-X1/terminal-tau scopes were restored by the original writer with exact frozen source ranges; earlier drafts and two-hunk diffs remain. No new carrying estimate was introduced. The source-map QA now records232 rows and60 formal objects, none unmapped.

A clean build required three passes to stabilize all references; the earlier two-pass claim applied only to its incremental build. Final v003 has no overfull, undefined-reference or rerun warning and five cosmetic underfull warnings.

The frozen proof literal seed code fence is9249 bytes, while the historical standalone export is9248 bytes. Their exact difference is one terminating LF. Both are retained unchanged, with FENCE_EXTRACTION_BINDING.json and a transparent diff. This is an E0 byte-provenance correction, not a changed interval computation.

The two new nonauthors preserve their first findings and separately bind the revised v003 recheck. Final classifications are in their exact reports; this operational note does not replace them.
