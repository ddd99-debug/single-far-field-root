# Noncyclic manifest policy

CHECKSUMS.sha256 hashes the frozen artifacts explicitly selected by finalize_artifacts.py, using paths relative to this run directory.

Explicit exclusions:
- CHECKSUMS.sha256 itself, to avoid self-reference.
- log.md: live runtime-owned native transcript, potentially still appended after the verifier finishes.
- prompt.md: runtime-owned input source; the byte-identical INPUT_PACKET.md copy is included instead.
- The live ../../memory/20260909T075013Z_e3123c8a6ebb/ files: memory tools update their timestamps and events. Final immutable copies under memory_snapshot/ are included instead.
- Any later runtime-owned resume logs, native worker logs, stdout wrappers or files not in the explicit allowlist.

The manifest includes verification.json after its successful write, output validation, the full preserved input, audit records, independent foundational proofs, supplied executable/provenance/raw log, raw rerun stdout/stderr, rejected retrieval results, package metadata and the final memory snapshot. A failed supplied-log equality check is preserved without changing its original metadata.

No file contains its own hash, and no included finalizer output hashes CHECKSUMS.sha256. Verification of the manifest prints to the current tool output without creating an included live log. Hashes provide integrity only and do not certify the mathematical proof.

