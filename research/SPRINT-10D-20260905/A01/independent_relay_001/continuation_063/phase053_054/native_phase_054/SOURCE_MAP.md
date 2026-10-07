# Source and computation provenance

Exact original target: ../../../../data/c018_original/C018_NATIVE_LEAD_001.md relative to this phase's generation workspace ancestry; authoritative workspace-relative path is data/c018_original/C018_NATIVE_LEAD_001.md. Use the latter to avoid ambiguous relative navigation. It was read, not modified.

INPUTS.json records byte-exact copies of053/joint_response.py and053/kernel_reference.py. prepare.py parses053/tangent_c.json and copies only the explicitly listed seed/config fields with the full source hash; seed.json is an extracted structured input, not a contemporaneous copy of the whole predecessor report. The original source remains frozen. These sources generate the SAME unit plane plus one full finite outgoing response for both old components.

New sources and their actual outputs:

|Source|Actual outputs|Scope|
|---|---|---|
|nodal_grid.py|NODAL_GRID.json,NODAL_TEST.json,nodal_grid.log|Finite branch search; refinement routine had zero cases|
|coupled_peak.py|COUPLED_PEAK.json,coupled_peak.log|Six full response peak steps|
|mass_tangent_probe.py|MASS_JACOBIAN.json,MASS_PROBE.json,mass_tangent_probe.log|One full Jacobian,eight nonlinear retracted candidates|
|phase_feedback.py|PHASE_FEEDBACK.json,phase_feedback.log|Finite actual-residual linear fit,not a nonlinear inverse|
|linear_hostile.py|LINEAR_HOSTILE.json,linear_hostile.log|Four nonlinear refits plus one geometry-guarded unevaluated fraction|
|independent_refit.py|INDEPENDENT.json,independent_refit.log|Author64/44-ring refinements and azimuthal samples,not independent verification|
|hostile_refit.py|HOSTILE_REFIT.json,hostile_refit.log|Two source-placement refinements of SAME large-step geometry|
|hostile_comparison.py|HOSTILE_COMPARISON.json,hostile_comparison.log|Shared-shell amplitude/shape diagnostic|
|summarize.py|NUMERICAL_SUMMARY.md/json|Derived report of actual JSON values|

All numerical fields are finite floating approximations with nonzero old traces; none is identified with U_D. No executable exact mathematical certificate or fresh proof request exists.

SEARCH_DTN.json and SEARCH_NODAL.json are actual native returns. MEMORY_DTN.json is the actual large memory-query return, not a statement that its entire historical proof contents were reread or accepted. The selected publisher PDF/text and PUBLISHER_SOURCE.json bind the successful primary retrieval. LITERATURE_FETCH.json retains the failed Python repository download. Web responses not actually materialized are not claimed as byte archives.

DERIVATION is author reasoning, with explicit unproved premises and full source accounting. No historical PASS, outer binding or publication is a mathematical premise. The adopted supplements remain through the existing parent RESUME chain; no WEB theorem was imported.

Finalization provenance: finalize_v0_ENCODING_FAILED.py.txt is the actual failed script snapshot. FINALIZATION_ENCODING_ERROR.txt reproduces the actual default-encoding parse failure. JSON_ENCODING_CHECK.json records unchanged original JSON hashes and successful explicit UTF-8 decoding. finalize.py changes encoding only; INTEGRITY.json and CHECKSUMS.sha256 are artifact integrity outputs, not mathematical certificates.
