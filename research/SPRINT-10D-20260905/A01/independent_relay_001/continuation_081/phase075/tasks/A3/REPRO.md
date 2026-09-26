# A3 reproduction

Use the installed interpreter only:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`

Execute current_geometry_feedback.py and current_translation_certificate.py in this directory. Both use only the Python standard library. They write their corresponding CURRENT_*.json beside their sources. To preserve this fixed evidence, run a copied A3 directory at the same relative depth beneath a new phase directory and point OLD to the frozen phase074 directory inside this workspace; do not overwrite frozen evidence merely to obtain another run.

Read-only inputs are phase074/UPDATED_FINITE_RESPONSE.json, phase074/UPDATED_WHOLE_TRACE_CERTIFICATE.json and phase074/finite_all_angle_norms_certificate.py. The new translation program executes only the unchanged arithmetic/polynomial setup before `s1=json.loads`; it does not execute the old claims, solve a boundary system, refit a geometry, or rerun an unchanged certificate. The mathematical justification of those foundations and old whole-wall certificate is phase074/SUBMITTED_PROOF_REQ2.md at the exact scope listed in PROOF.md.

CURRENT_GEOMETRY_FEEDBACK.json records exact fractions, CURRENT_TRANSLATION_CERTIFICATE.json exact integer intervals over2^256. Their float display fields are not proof endpoints. Every check field in the final outputs is true. current_translation_raw.log and subsequent raw logs preserve the genuine sequence of newly extended computations. The final translation execution is current_translation_raw_monotonic.log; the final geometry execution is current_geometry_feedback_raw_transport_check.log. Earlier successful weaker results are preserved, not substituted for the latest proof.

No independent verifier call was made by A3. No new original blueprint_verified.md is asserted.
