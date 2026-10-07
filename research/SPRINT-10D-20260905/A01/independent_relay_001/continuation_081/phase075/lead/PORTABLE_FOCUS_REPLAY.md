# Portable focused-proof extraction note

Preferred reproduction retains the existing tasks/A1/focus_departure layout and its parent first-round A1 files. All are inside this workspace and hash-bound.

If extracting only ASSEMBLED_FOCUS_REVIEW_PROOF.md into a fresh directory, its CARRYING_INPUT_FIXTURE.json includes the exact two current beta3 wall records as CURRENT_WALL_CERTIFICATE_beta3_records. The unchanged assemble_repair_bounds.py reads ../CURRENT_WALL_CERTIFICATE.json and selects records[2:]. Therefore materialize a parent object with:
records = [null, null] + fixture["CURRENT_WALL_CERTIFICATE_beta3_records"].
Alternatively, an explicitly recorded portable adapter may read those two fixture rows directly. Do not alter the frozen original script or claim an adapter was used in the actual historical computation.

The optional base_wall_certificate_reproducer.py writes BASE_WALL_RECHECK.json; the original assembler does not automatically consume that file. Its new output would need a separately recorded mapping if used in a future replay.

This note is an extraction-layout clarification. The actual executed workspace contains the complete exact parent dependency already; no mathematical datum is missing, no author certificate was rewritten, and no new verification verdict is implied.
