# Private M100 candidate for root review

The proposed spec is M100_PRIVATE_SPEC.json. No request has been posted.
The complete standalone statement and full proof supply seven limited
acceptance groups, with all load-bearing proofs included in full.
The original physical alternatives and complete Psi0 lower remain open.

All 113 selected originals are under snapshot and recover exactly from
the submitted proof, SOURCE_BYTES and REPORT_VALUES using decode_sources.
Actual decoder tool05cb63 restored all113 files, compared five complete
reports/5049 leaves, then this separate script directly compared each
restored file against its still-unchanged original and snapshot.

The decoder includes two explicitly reviewed data encodings beyond the
prior decoder: ordered original-base byte edits (every old byte checked),
and exact fixed pretty-JSON serialization from full report values with
the actual LF/CRLF convention, followed by original byte count and SHA.
Complete code is readable and separately encoded, including mixed endings.
Full adaptation diff and original/current decoder hashes are retained.
All earlier mechanical failures remain in the parent preparation directory.

To reproduce only restoration, use the supplied Python decoder with
SOURCE_BYTES.json, PROOF.md, REPORT_VALUES.json, and a NEW output directory.
It does not execute source code or contact any endpoint. Hash-sensitive
math programs, if run by a reviewer, must use the restored original files
in a separate isolated working directory; preserve the supplied actual
reports rather than overwriting them. Current native M02 and archived M02
have distinct exact source SHA bindings; their reports differ in that
one source_sha256 field and are each completely preserved.

TRANSPORT_SIZE_BINDING records a simulated request, not an actual POST:
wire926932 bytes, pre-wrapper headroom121644 under the known1048576 cap.
The expected Windows request SHA is
3b8a7268aacfa2699b0084fed761037aca26fa43bbd2e12d88b532c4c17c5209.
Do not treat this preparation or an author audit as a fresh acceptance.
