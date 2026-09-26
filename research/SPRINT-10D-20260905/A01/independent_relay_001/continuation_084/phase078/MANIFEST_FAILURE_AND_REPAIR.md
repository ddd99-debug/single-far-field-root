# Actual manifest preparation failure and repair

2026-09-26T11:22:49.582Z

The first final inventory unexpectedly reported0payload files although the preceding full-tree check saw192files. Cause: reusing a persistent REPL recursive function after rebinding its external accumulator did not populate the newly read accumulator. The generated empty inventory and one-entry manifest are preserved as INVENTORY_FAILED_ZERO.json and CHECKSUMS_FAILED_ZERO.sha256. They are INVALID as full payload inventories.

Repair: use a fresh recursive function that returns its own array explicitly, with no external mutable accumulator. Recompute every file hash, include the actual inventory in the root checksum manifest, and verify every manifest entry from disk. No mathematical proof, request, return, child evidence or old phase was changed. This is an archival preparation error, not a mathematical rejection or service failure.
