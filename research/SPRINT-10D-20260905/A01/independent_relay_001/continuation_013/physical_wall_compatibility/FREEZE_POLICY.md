# Noncyclic freeze and reproducibility

The root CHECKSUMS.sha256 records SHA-256 digests with paths relative to the
isolated generation workspace. It covers this new result tree, the stopped
new native-memory snapshot, the new reference tree, two stationary logs,
the authoritative current input and AGENTS.md, and the earlier manifest
used for the read-only preservation check.

Explicit exclusions:

- this root CHECKSUMS.sha256 itself;
- FREEZE_RECEIPT.json, because it records the final manifest digest;
- all live runtime logs/status, including
  logs/relay001/continuation_013_postcomparison/native.log and run_status.json;
- any Python bytecode/cache directory;
- all other unspecified runtime logs.

Only exact_shape_tests.stdout.json and preservation_check.json are included
from the new logs root. The helper's stationary exact-mode log and its
already completed noncyclic manifest are included under results. The root
manifest may hash that helper manifest; the helper never hashes the root
manifest. FREEZE_RECEIPT.json points one way to the final root manifest;
neither hashes itself. There is no cyclic digest dependency.

No new native-memory append is made after this freeze. Later reasoning
requires a newly authorized namespace. The live runtime can append to its
excluded log or update its excluded status without invalidating this freeze.
Earlier files, including the first-pass 71-entry manifest and all its
declared content, are never written by these scripts.

Use the already installed interpreter from the workspace:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B results/relay001/continuation_013_postcomparison/freeze_artifacts.py --check

This check is read-only. It verifies every root manifest entry and its
receipt digest. It also checks the frozen first-pass manifest entries and
the nested helper manifest. The initial freeze refuses to overwrite an
existing root manifest/receipt.

The core exact shape test prints its result without file writes:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B results/relay001/continuation_013_postcomparison/exact_shape_tests.py

Compare its JSON to the retained stationary log. The helper's exact-mode
script writes its JSON into its own directory; preserve this frozen copy
and run that script only in a newly authorized copied audit workspace.
The packet builder also writes its assembled files and must not be rerun
on the frozen packet. No installation or extra package is needed.
