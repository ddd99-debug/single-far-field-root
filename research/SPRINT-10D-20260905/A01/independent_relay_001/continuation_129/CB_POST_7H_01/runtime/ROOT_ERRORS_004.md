# ROOT closeout input and schema corrections

At closeout two guessed read names, `M002_ACTUAL_RESPONSE_AND_REJECTION.md`
and `REQUEST_RECORD.md`, did not exist. The read failures were tool/path errors,
not mathematical rejections. The current inventory supplied the actual names:
`lead/M002_FOCAL_TYPE_HYPOTHESIS_TO_TEST.md` and `REQUEST_RECORD.json`.
Both actual files were then read fully; no absent-source verdict was inferred.
The inventory output was long and partly truncated, so it is not a full semantic
reading receipt. The bounded final integrity script separately enumerates every
actual native file and checks its exact bytes.

Before its first execution the prepared curation script was found to expect the
key `stage` in native FINAL_READY. The actual sealed schema uses `logical_stage`.
Only that read-key assertion is corrected, with the prepared version preserved.
No native record, mathematical statement, prior verdict or frozen input changes.
