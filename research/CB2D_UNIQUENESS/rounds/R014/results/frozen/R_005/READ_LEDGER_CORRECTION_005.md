# R005 — dated correction to raw-log availability

2026-10-20 UTC, after the initial 17:24:53.411452Z stage-005 freeze.
This addendum preserves every initially frozen 005 byte as well as
all 001–004 bytes.

READ_LEDGER_005.md incorrectly says that the original raw logs listed
in C003's frozen manifest are absent from the supplied inbox. The
initial `rg --files` listing omitted these files; that listing was
incorrectly treated as an existence check.

The final exact manifest check in ARTIFACT_CHECKS_005.json establishes
the correct fact: **all files listed in C003's frozen manifest are
present and match their recorded byte lengths and SHA-256 hashes**.
Its `unavailable_original_manifest_files_not_claimed_read` array is empty.
In particular the five original raw logs are present.

Their reading scope remains precise: the original raw log contents
were not separately read as mathematical proof. Their existence and
hashes were checked. The author RUN_LOG_003.md was read in full, and
R005 also generated its own actual reproduction stdout and exit-code
receipt. The complete mathematical proof, certificate source, exact
vector and certificate output were read/processed as stated.

This corrects only the availability paragraph in READ_LEDGER_005.md.
It does not change the source versions, executed certificate, dual
bounds, full-tail reconstruction, cost conclusion or review boundary.
No original or frozen result file was edited. The correction and its
binding receipt have a separate addendum checksum manifest.
