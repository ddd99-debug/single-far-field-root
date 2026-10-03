# Current binding helper repair

The first current invocation exited 1 at the expected-28-file assertion before
writing either deliverable. Its source is preserved as
prepare_contract_bindings.failed_001.py. The initial 27-row manifest and the
one-row supplement have different explicit schemas: the supplement directly
names the historical source commit and same_bytes_at_baseline, rather than
using historical_source_commit/local_equals_frozen. The first helper therefore
skipped that row. It did not discover different mathematics or alter any input.

The repair handles each existing schema explicitly, checks the actual staged
and local bytes, and performs read-only git show checks at BOTH frozen commits
for every bound file. All 28 rows must be distinct and byte-exact. The initial
input manifests are preserved. This is a tool bookkeeping error, not a
mathematical rejection, certificate replay or new acceptance.
