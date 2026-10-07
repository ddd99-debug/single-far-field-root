# Exact current reading order

1. RESULT.md, STATE_DELTA.json, REQUEST_STATUS.json and ACCEPT.md for final exact scope and no-pending state.
2. Accepted A-D: SUBMITTED_STATEMENT_REQ2.md and COMPLETE SUBMITTED_PROOF_REQ2.md; actual resp2_structured.json/text/wrapper and RESP2_BINDING.json.
3. Accepted E1-E3/F: SUBMITTED_STATEMENT_REQ4.md and COMPLETE SUBMITTED_PROOF_REQ4.md; actual resp4_structured.json/text/wrapper and RESP4_BINDING.json. MOVING_DOMAIN_REPAIR_REQ4.md and P_CORE_REQ4.md isolate the new reasoning but do not replace the full proof's dependencies.
4. Real rejects: original S.md/P.md/SUBMITTED_STATEMENT.md/SUBMITTED_PROOF.md and req1 are the REJECTED first version. SUBMITTED_*_REQ3 and req3 are the separately REJECTED E version. Read full resp1/resp3 and REJECTION/REPAIR records; favorable parts are not independent acceptances.
5. S_F/P_F and RESULT_PREPARED_PENDING_REQ4 are preparation records. P_F contains the pre-repair E dependency and is not the accepted complete proof. Use actual req4 above. The old initial/proposed status labels in generated JSON/source are preserved historically; they are not edited to manufacture acceptance.
6. PATHS_AND_COSTS, PERMITTED_FAMILY_AND_SCREEN, CONTRIBUTION_MAP, DEPENDENCY_COVERAGE_TABLE, POST_LOCAL_DECISION and SELF_REVIEW separate paths, literature scope and author route decisions.
7. REPRO specifies the complete source/data sequences; run copies in a new in-workspace subdirectory. CHECKSUMS and FILE_INVENTORY preserve exact current bytes. No private verifier transcript or raw HTTP provenance is claimed.

Original remains UNRESOLVED; final verdict CHECKPOINT. No canonical/Goal/Git change or next phase.
