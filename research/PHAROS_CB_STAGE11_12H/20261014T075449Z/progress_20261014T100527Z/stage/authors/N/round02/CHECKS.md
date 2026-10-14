# Integrity checks, not mathematical verification

The current round has no fact_submit or independent review. All new
mathematics is AUTHOR_UNVERIFIED. No checksum is a proof verdict.

Completed checks before the final output manifest:

* Twelve entries of SOURCE_HASHES.sha256 passed from the worker cwd.
* All seventeen entries of round01/SHA256SUMS passed from round01's
  directory, including all complete versions and its mandatory report.
* GM 6f7be6dcc3206544 evidence exactly matched the full v01 file.
* GM 59dd58d9703a91e5 evidence exactly matched the full v02 file;
  its returned status was unverified, fact_id null.
* Final v02 is 774 lines and 37726 bytes. Its SHA256 matches the value
  recorded in OUTPUT_INDEX.md and the timestamped report.

After this file and the report are written, final validation consists
of comparing DERIVATION.md to v02 and ROUND_REPORT.md to the required
worker_report file, generating SHA256SUMS over the explicit listed
outputs plus that report, and checking that manifest. The actual final
outcome is recorded in the shared-memory natural-return direction.
The manifest excludes itself; there is no circular self-hash claim.
