# File-binding finalizer path correction

2026-10-20 UTC, current stage. The actual ordinary exec call
node results/R015_MAIN/FINALIZE_001.cjs returned exit code 1,
chunk_id 5d679b, with ENOENT for input/references/R014_REPORT.md.

This is a source-catalog path relocation, not an approval denial
or mathematical failure. The read and present copy is
data/cb2d/CB2D-R001-20261016.refs/R014_REPORT.md.
The original index's local path is not present in this isolated
workspace. No ledger or checksum had yet been written by that
failed finalizer. The original failed script is preserved.

FINALIZE_001_v2.cjs checks the actual read copy against the exact
indexed hash/byte count, records the missing original staging path,
and checks a staging copy additionally only if it exists. It never
reads outside this workspace. This note transcribes the failure
from the visible public tool return; it is not a provider receipt.

An intervening functions.exec wrapper was rejected before execution
with SyntaxError: missing ) after argument list. It made no file
or mathematical change.
