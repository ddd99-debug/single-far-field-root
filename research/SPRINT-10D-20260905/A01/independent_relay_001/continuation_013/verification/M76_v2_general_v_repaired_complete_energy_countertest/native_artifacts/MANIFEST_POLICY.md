# Static checksum scope

CHECKSUMS.sha256 lists an explicit finite allowlist of finalized verifier-owned
files relative to this result directory. It includes the complete immutable
INPUT_PACKET.md copy, sequential/reference/failure records, independent
foundations, source, original failed execution, corrected execution, final
verification.json, RESULT.md, STATE_DELTA.json and DEPENDENCY_GRAPH.mmd.

Excluded explicitly:
- CHECKSUMS.sha256 itself, to avoid self-reference.
- prompt.md, which is the runtime-owned input; the static INPUT_PACKET.md copy
  is hashed instead and checked for byte equality.
- log.md and any live runtime-owned log, console, transcript, trace, rollout,
  transport, resume or session files that the native controller may append.
- The live memory/20260909T081842Z_9d286852dec5/*.jsonl channels and meta.json.
  Their finalized record snapshots in this result directory are hashed.
- Any file outside the explicit allowlist; no blanket recursive enumeration
  is treated as a frozen manifest.

The manifest is an integrity record, not a mathematical or backend certificate.
The failed attempt is preserved under attempt1 names. Unsuffixed arithmetic
stdout/stderr also retain that failed run. Attempt2 stdout/stderr and
exact_checks.json describe the corrected passing run.

