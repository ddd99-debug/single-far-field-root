# ROOT read-only timestamp filter correction

The incremental inventories used `[datetime]` to parse a UTC Z string, then compared it with `LastWriteTimeUtc`. On this Asia/Shanghai host the parsed value was converted to local time; this mixed-kind comparison returned an empty inventory despite actual new files. The complete earlier inventory, supported native snapshots and mathematical files were unaffected. No file was changed and no mathematical rejection or absence of work was inferred from the empty result.

At 2026-10-08T04:22:04Z the filter was corrected to `([datetimeoffset]'2026-10-08T04:07:43Z').UtcDateTime`. The actual new files and native completion/closure receipts were then read directly. This is a metadata reading error, not an author, verifier, service or mathematical failure. Future inventories use explicitly UTC bounds.
