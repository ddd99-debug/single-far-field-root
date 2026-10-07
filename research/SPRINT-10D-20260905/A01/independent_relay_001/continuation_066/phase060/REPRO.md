# Phase060 analytic reproduction and actual operations

This is an analytical proof, with no numerical certificate, discretized wall, solver run, tail computation or formalization. No package installation, service restart or settings change occurred. All paths below are within this generation workspace unless identifying the already installed executable.

## Reconstructing the exact candidate

Run the existing Python on phase_060/build.py FROM this generation cwd. It joins P_CORE.md with the exact staged059 SUBMITTED_STATEMENT.md and SUBMITTED_PROOF.md as raw bytes, records their offsets and SHA256, writes S/P submission copies and req1.json, and checks UTF8 round trips. WARNING: this build script is a PRE-SUBMISSION materializer and rewrites REQUEST_STATUS.json to PREPARED_NOT_CALLED. Do not rerun it over a finalized phase; inspect it or reproduce into a separately authorized future output directory instead. No rerun is required for the current proof.

Current request contains statement3122B and proof48101B, with exact old statement4012B and proof24640B appended. See EXACT_INPUT_BINDING.json for hashes and offsets. New core19304B. All texts are UTF8; no newline normalization was used when constructing the proof. Old dependency bytes are copied unchanged, including historical status prose. That prose is not a current control assertion.

## Analytical check order

1. Inspect the exact059(A) statement and full proof in the appendix: actual chamber implies alignment and exact P_M(L)U=0 on the actual connected exterior. Verify the fixed-domain regularity/radiation/Rellich foundation F included there. No old verdict is a proof premise.
2. For the NEW proof, verify invariance of the meridian domain, the safe section at pi, the constant Vandermonde inverse and smooth coefficient recovery.
3. Check the complete ball/orbit inequality and all q cases. Apply ODE uniqueness only on the actual connected fluid arc.
4. Verify equality on an OPEN fluid product neighborhood before differentiating in rho,z; then force every finite Helmholtz-residual coefficient to zero.
5. Check Cartesian axis regularity by equality with u where rho<h-r. Check genuine smooth matching at every sphere point, all A walls and infinity.
6. Independently integrate the two signed source formulas and confirm the ball source cancels only by the proved Cauchy matching; A remains.
7. Apply exterior uniqueness to identify F with actual U_A. Only then use the aligned unit plane and rotation invariance of A.
8. Verify K, the two sphere endpoints and the OPEN swept set T contained in G_A. Analytic continuation and the nonzero unit incident amplitude give the contradiction.
9. For far-field equality, apply Rellich only in connected G_(B union C) and take the whole exterior trace on B. No field is continued through B by this step.

## Actual retrieval

retrieve.py used installed standard-library urllib and installed Poppler. It performed one GET of existing8092/health and one primary arXiv PDF download. Both succeeded; extraction exit0. Raw PDF/text, headers, hashes and operation logs are retained. The full relevant primary theorem/proof was read as recorded in LITERATURE.md. The health explicitly returned model gpt-6-astra and reasoning_effort ultra; this is configuration evidence, not hidden-backend attestation.

## Fresh verification

One actual native verify_proof_service call is recorded in REQUEST_STATUS.json and actual request/return files. It receives the exact req1 statement/proof strings; no filename-only, hash-only or summary-only dependency submission. The user requested the existing3600-second service timeout; the exposed tool schema accepts only statement and proof, so no tool timeout argument or configuration was changed. Timeout behavior beyond the actual exposed interface is not independently attested here. Keep actual runtime outcome distinct from that request. No second service call is authorized merely for agreement or unchanged activity.

The complete exposed actual return must be read before acceptance. Private verifier transcripts not exposed by the tool will not be claimed read. The final acceptance and response bindings, when present, control the reviewed scope. Original full-class theorem remains unresolved regardless of a local verdict.
