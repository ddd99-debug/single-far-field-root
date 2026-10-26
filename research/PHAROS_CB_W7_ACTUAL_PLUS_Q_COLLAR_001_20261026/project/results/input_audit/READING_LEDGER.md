# Input-audit reading ledger

Reader: `subagents/sub1`. Date: 2026-10-26. This records a bounded source
audit, not an independent mathematical review or a new accepted fact.

The [machine-readable ledger](READING_LEDGER.json) is the complete identity
record: each source has its exact W7-local path, freshly measured whole-file
byte count and SHA-256, personal reading coverage, and—where supplied—the
archive commit, repository path and expected identity. Its 51 project-source
records comprise **43 full direct reads and eight partial direct reads**.
The full reads include metadata, other readers' summaries and review records;
that count is not a count of original mathematical proofs read or verified.

All **39 archived sources** used here match the supplied bytes and SHA-256 in
`control/INPUT_BINDING.json`. The other 12 records are current project/task
documents, hashed locally without asserting an archive identity. These
checks were completed at 10:57:40 UTC. No remote repository was queried.
Hashing an entire file does not turn a partial read into a full read.

**Coverage convention.** Line numbers are one-based and inclusive. `all`
means all text in that file. `full_direct_summary`, `full_direct_advice`,
`full_direct_review_record` and metadata variants mean that the indicated
summary/advice/review/metadata document itself was read, not that every source
it cites was read. `full_direct_unaccepted_blueprint` supplies no accepted
theorem. A file's exact coverage and explanatory limitations are in the JSON
record's `ranges` and `purpose` fields. Initially truncated displays were
followed by explicit range reads; filename inventories and search hits carry
no full-reading credit.

The complete 1,070-line W6 proof was read directly in successive ranges.
Its required statement, dependencies, source bindings, review scope, actual
public review, native status, coordinator records and terminal records were
also read. The four fixed W6 anchors agree exactly:

| Record | Bytes | SHA-256 |
|---|---:|---|
| W6_STATEMENT | 4219 | `009e4e3c591b954f1a5430c035c5c173d9f18f27c96812309504fe07e1f62e95` |
| W6_PROOF | 65744 | `01d5f180cb2f9dbf00927bf6c1a36a2850e82f4f545d4ed3ef58a7070ed0ae43` |
| W6_REVIEW | 20230 | `06c02d19203d8d85d6d5ff0dfc7d6afeba934c7d7e3e1c1686ec383b85ea9b62` |
| W6_REVIEW_JSON | 15483 | `797adc9e01300bddaa4c5b32ab8196d62961cd2c0bd32f30062a4b8caf7556c3` |

**Partial and inherited boundaries.** W4's submitted proof was read in full;
only the mathematical portion of its statement and the identity/statement
portion of its persisted accepted fact were read. The long accepted-file
external-reference line was not fully displayed, and its embedded proof was
read through the separate submitted copy. The supplied readback reports
equality after line-end normalization, not byte identity of these formats.

W5's 315,133-byte assembled proof was **not** read in full: §7 and the exact
W3 rejection location were read directly. W5's actual rejection, the two
architecture reports, and the consumer blueprint were read in full. AC6,
AFFC and BE009 were read only in the ranges below; their other portions are
unread or known through the separately identified W6/W4 summaries. No
independent full-reading credit is claimed for W1 or other original sources
merely quoted inside these records. External papers cited by earlier authors
were not opened or used as theorem premises.

The three W6 inherited reading files contain **reference-only pointers** to
W3 ledgers at ref `bc5a47508897c68d64dc753f9e2de093edb02d4e`. The pointer
files were read; their targets were not reopened. Their unchanged target
hashes are:

- `READING_STATUS.json`: `b915118a2b17e1949ee2999727e74fb2cc8b6bde31bf77962f0c0c96ce334dee`.
- `NEW_UNIQUE_FULL_READ_RECEIPTS.jsonl`: `8ef10aa139a53386ced27d521158a666dc36cd84cb3c92ae4538b58f02f3a316`.
- `REMAINING_CURSOR_DELTA.json`: `45089f7984251b10b677d9e601cf246201473738b52addfe89cfcc97e6265ed9`.

**No historical unread cursor is retired by this audit.** Earlier readers'
receipts remain theirs. W4's acceptance, W5's rejection and W6's public-only
correct verdict retain their distinct scopes and statuses.

The deployment's `prior-work/SKILL.md` was also inspected in full as an
instruction document; its path, bytes and hash are recorded separately under
`ancillary_deployment_read`. Its broad survey/delegation workflow was not
applied to this bounded no-recursion assignment. No actor private memory,
other live project, or new mathematical computation was used.

The following table lists every project-source reading record. Full hashes
and supplied commit bindings for **every row** are in the JSON ledger.

| Source (exact local copy) | Reading category | Lines read | Whole-file bytes |
|---|---|---|---:|
| [TASK](../../tasks/helper_input_audit.md) | `full_direct` | all | 1841 |
| [PROBLEM](../../PROBLEM.md) | `full_direct` | 1-480 | 24937 |
| [AGENTS](../../AGENTS.md) | `full_direct` | 1-424 | 25390 |
| [OPERATOR](../../OPERATOR.md) | `partial_direct` | 1-90 | 49749 |
| [INPUT_INDEX](../../INPUT_INDEX.md) | `full_direct` | all | 2079 |
| [GUIDANCE](../../expert_guidance/GUIDANCE.md) | `full_direct` | all | 4426 |
| [EXECUTION](../../control/EXECUTION_CONTRACT.md) | `full_direct` | all | 3459 |
| [EVIDENCE](../../control/EVIDENCE_SCOPE.md) | `full_direct` | all | 423 |
| [ARCHIVE](../../control/ARCHIVE_CONTRACT.md) | `full_direct` | all | 861 |
| [STOP](../../control/STOP_CONTROL.md) | `full_direct` | all | 437 |
| [LOCAL_MAP](../../control/W6_SOURCE_LOCAL_MAP.json) | `full_direct_metadata` | 1-299 | 18084 |
| [INPUT_BINDING](../../control/INPUT_BINDING.json) | `partial_direct_metadata_and_machine_lookup` | 1-30; exact file entries for this ledger looked up mechanically | 1169259 |
| [W6_INDEX](../../materials/W6_FIXED_81d3c9c3/INDEX.md) | `full_direct_metadata` | 1-123 | 20252 |
| [W6_STATEMENT](../../materials/W6_FIXED_81d3c9c3/files/math/frozen/packet001/MATHEMATICAL_STATEMENT.md) | `full_direct` | all | 4219 |
| [W6_PROOF](../../materials/W6_FIXED_81d3c9c3/files/math/frozen/packet001/PROOF.md) | `full_direct` | 1-283;284-565;566-796;797-1070 | 65744 |
| [W6_DEPS](../../materials/W6_FIXED_81d3c9c3/files/math/frozen/packet001/DEPENDENCIES.md) | `full_direct` | all | 2050 |
| [W6_BINDINGS](../../materials/W6_FIXED_81d3c9c3/files/math/frozen/packet001/SOURCE_BINDINGS.json) | `full_direct_metadata` | 1-272 | 17797 |
| [W6_REVIEW_SCOPE](../../materials/W6_FIXED_81d3c9c3/files/math/frozen/packet001/REVIEW_SCOPE.md) | `full_direct` | all | 1135 |
| [W6_REVIEW](../../materials/W6_FIXED_81d3c9c3/files/review/frozen/review001/REPORT.md) | `full_direct_review_record` | 1-116 | 20230 |
| [W6_REVIEW_JSON](../../materials/W6_FIXED_81d3c9c3/files/review/frozen/review001/PUBLIC_REVIEW.json) | `full_direct_review_record` | 1-393 | 15483 |
| [W6_NATIVE](../../materials/W6_FIXED_81d3c9c3/files/review/NATIVE_REGISTRATION_STATUS.json) | `full_direct_metadata` | all | 833 |
| [W6_AUDIT](../../materials/W6_FIXED_81d3c9c3/files/coordinator/FROZEN_INPUT_AUDIT.md) | `full_direct_summary` | all | 1395 |
| [W6_COMPARISON](../../materials/W6_FIXED_81d3c9c3/files/coordinator/ACTUAL_COMPARISON_TABLE.md) | `full_direct_summary` | all | 1776 |
| [W6_RESOURCE](../../materials/W6_FIXED_81d3c9c3/files/coordinator/RESOURCE_DELTA.md) | `full_direct_summary` | all | 3808 |
| [W6_OPEN](../../materials/W6_FIXED_81d3c9c3/files/coordinator/FIRST_UNPROVED_ARROW.md) | `full_direct_summary` | all | 610 |
| [W6_NEXT](../../materials/W6_FIXED_81d3c9c3/files/coordinator/NEXT_BACKEND_RECOMMENDATION.md) | `full_direct_summary` | all | 1260 |
| [W6_RESULT](../../materials/W6_FIXED_81d3c9c3/files/coordinator/RESULT.md) | `full_direct_summary` | all | 3438 |
| [W6_TERMINAL_INDEX](../../materials/W6_terminal_FIXED_c99ef21f/INDEX.md) | `full_direct_metadata` | all | 1811 |
| [W6_RECEIPT](../../materials/W6_terminal_FIXED_c99ef21f/files/terminal/FINAL_RECEIPT.md) | `full_direct_metadata` | all | 2888 |
| [W6_TERMINATION](../../materials/W6_terminal_FIXED_c99ef21f/files/terminal/OWNED_TERMINATION_READBACK.json) | `full_direct_metadata` | all | 2599 |
| [W4_INDEX](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/INDEX.md) | `full_direct_metadata` | all | 5104 |
| [W4_STATEMENT](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/submission/SUBMITTED_STATEMENT.md) | `partial_direct` | 1-155 | 37922 |
| [W4_PROOF](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/submission/SUBMITTED_PROOF.md) | `full_direct` | 1-147;148-434;435-728 | 49949 |
| [W4_ACCEPTED](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/accepted/bd62f7fad5a34b2f.md) | `partial_direct` | 1-6;11-165 | 115451 |
| [W4_REVIEW](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/review/verification.json) | `full_direct_review_record` | all | 3135 |
| [W4_RETURN](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/review/RAW_TOOL_RETURN.json) | `full_direct_metadata` | all | 541 |
| [W4_READBACK](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/accepted/FACT_READBACK.json) | `full_direct_metadata` | all | 406 |
| [W5_PROOF](../../materials/W5_FIXED_b9a22aff/project/archives/mathematics_001/submission/SUBMITTED_PROOF.md) | `partial_direct` | 536-637;4255-4276 | 315133 |
| [W5_REVIEW](../../materials/W5_FIXED_b9a22aff/project/archives/mathematics_001/review/verification.json) | `full_direct_review_record` | all | 4144 |
| [W5_RETURN](../../materials/W5_FIXED_b9a22aff/project/archives/mathematics_001/review/RAW_TOOL_RETURN.json) | `full_direct_metadata` | all | 8857 |
| [W5_HOUSING](../../materials/W5_FIXED_b9a22aff/project/results/main/HOUSING_RESPONSE_ARCHITECTURE.md) | `full_direct_advice` | 1-82 | 12323 |
| [W5_TRANSFER](../../materials/W5_FIXED_b9a22aff/project/results/main/NORMALIZED_TRANSFER_METHOD_REPORT.md) | `full_direct_advice` | 1-311 | 24023 |
| [W5_CONSUMER](../../materials/W5_FIXED_b9a22aff/project/results/max2/CONSUMER_INTERFACE.md) | `full_direct_unaccepted_blueprint` | 1-280 | 19455 |
| [AC6](../../materials/W5_FIXED_b9a22aff/project/materials/W4_FIXED_3e77d17/project/materials/history/HISTORICAL_CORPUS/20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c.md) | `partial_direct` | 21-273;370-534;576-832;935-1108 | 62249 |
| [AFFC](../../materials/W5_FIXED_b9a22aff/project/materials/W4_FIXED_3e77d17/project/materials/history/HISTORICAL_CORPUS/564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md) | `partial_direct` | 1-275;338-410;763-1197 | 63635 |
| [BE009](../../materials/W5_FIXED_b9a22aff/project/literature/sources/be009316fe50f7a8.bound.md) | `partial_direct` | 18-77;374-1013 | 62369 |
| [W6_READING_ROOT](../../materials/W6_FIXED_81d3c9c3/files/reading/COORDINATOR_CURRENT_READ_SCOPE.json) | `full_direct_metadata` | all | 1161 |
| [W6_READING_ADD](../../materials/W6_FIXED_81d3c9c3/files/reading/COORDINATOR_CURRENT_READ_SCOPE_ADDITION_001.json) | `full_direct_metadata` | all | 790 |
| [W6_INHERITED_STATUS](../../materials/W6_FIXED_81d3c9c3/files/reading/INHERITED_READING_STATUS.json) | `full_direct_metadata_reference_only` | all | 362 |
| [W6_INHERITED_RECEIPTS](../../materials/W6_FIXED_81d3c9c3/files/reading/INHERITED_NEW_UNIQUE_FULL_READ_RECEIPTS.json) | `full_direct_metadata_reference_only` | all | 378 |
| [W6_INHERITED_CURSOR](../../materials/W6_FIXED_81d3c9c3/files/reading/INHERITED_REMAINING_CURSOR_DELTA.json) | `full_direct_metadata_reference_only` | all | 370 |
