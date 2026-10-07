# C098 publication-format correction

The first unpublished candidate commit failed the unchanged repository file policy:
three author-A mathematical outputs had .json names but contained two JSON Lines
records each. These are author-side diagnostics/certificates, not a new verifier
rejection or a modification of the accepted statement/proof.

The original native files and first local curated copies remain byte-exact.
The corrected archive publishes each as `<original-name>.json.txt`. For replay,
copy each text alias back to the original name without parsing or reserialization.
The full names, sizes, hashes and two-record counts are in
runtime/publication/ARCHIVE_FORMAT_REPAIR.json. No output is discarded or rounded.
Restore these names before checking an original native whole-directory checksum.

The original policy/diff outputs, rejected commit identity and previous allowlist,
readiness and approval bindings are preserved in runtime/publication/rejected_prepare_001.
The old full private PR payload remains local only. No failed candidate was pushed.
ARCHIVE_CURATION.json describes the first local copies; the corrected publication
ALLOWLIST and exact alias map identify the three raw names intentionally not pushed.

Statement, complete submitted proof, both frozen packets, independent reviews,
actual fresh return, Goal states, old evidence and canonical are unchanged.
This is packaging only; no mathematical acceptance is inherited to changed bytes.
The same repository policy must pass on the corrected commit before publication.
Frozen whitespace diagnostics are adjudicated separately on the actual final diff.
