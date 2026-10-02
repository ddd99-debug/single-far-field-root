# Exact reproduction and returned author state

Bounded AUTHOR A is finished. Terminal verdict: CHECKPOINT. Read FINAL_AUTHOR_BOUNDARY.md first; it supersedes the first packet's provisional stopping note without changing its bytes. CB/SC unresolved; all scattering diagnostics UNCERTIFIED; no further run is requested. The lead owns joining this role and the Goal's safe pause.

## Files that carry the work

- Initial exact geometry/source: INITIAL_DERIVATION.md, REAL_PAIR_AND_FIELDS.md, PROOF.md, STATEMENT.md, PACKET01_ERRATA.md.
- Initial finite experiment: code/joint_mfs.js; logs/baseline_v1.json; logs/optimization_v1.json and optimization_v1.json.jsonl.
- Countertests: code/countertests.js; logs/resolution_v1.json, flux_v1.json, envelope_v1.json.
- True normal-coordinate combined followthrough: JOINT_SECOND_PHASE_TEST.md; code/joint_second_phase_v2.js; logs/joint_second_phase_v1.json. The original unsuffixed script is retained as a failed syntax version.
- Exact geometry bookkeeping: code/exact_geometry_cost.js; logs/exact_geometry_cost_v1.json. It certifies ONLY rational geometry/cost arithmetic.
- Frozen80-ring source coordinates/coefficients: logs/frozen_fields_and_cost_v1.json. Its generator wrote this file and then failed in its separate read-log step; do not rerun code/freeze_evidence.js.
- Read/exposure/failures: READ_LOG.jsonl, ROLE_EXPOSURE.md, logs/FAILED_RUNS.md, logs/FREEZE_READLOG_FAILURE.md, logs/REQUEST_STATUS.md.
- Retired analytic attempt: nonlocal_return/; read DEDUP_AND_STOP.md before its independent proof.
- Exact plain-text aliases: mathlog_txt/ and ALIAS_MANIFEST.json there, including the raw optimization jsonl and all failed code. Downloaded public-source text is already plain text under downloads/.

## Observed numerical commands, not instructions to rerun now

Run environment was Node v24.21.0, with no external numerical package; working directory was the same native generation workspace. Python resolved to an unavailable WindowsApps shim, so no Python numeric run succeeded and no installation was made.

The actual successful commands were:

```powershell
node results/c018_topology/T004/authors/A/code/joint_mfs.js baseline baseline_v1.json
node results/c018_topology/T004/authors/A/code/joint_mfs.js optimize optimization_v1.json
node results/c018_topology/T004/authors/A/code/countertests.js resolution resolution_v1.json
node results/c018_topology/T004/authors/A/code/countertests.js flux flux_v1.json
node results/c018_topology/T004/authors/A/code/countertests.js envelope envelope_v1.json
node results/c018_topology/T004/authors/A/code/exact_geometry_cost.js
node results/c018_topology/T004/authors/A/code/joint_second_phase_v2.js
```

These commands are recorded for exact reproducibility, not executed again at closeout. `optimize` writes a24-step nine-control experiment from its fixed code input. The three countertests read optimization_v1.json. The second-phase script uses the already fixed INITIAL geometry, not an optimized new seed, and tries only the five recorded step scales. All numerical parameters and source placement are explicit in the scripts and raw json.

If a later authorized reproducer needs an independent rerun, copy code/ to a NEW child directory under this A directory with an empty logs/ directory. For countertests or exact cost only, copy the immutable optimization_v1.json into that new logs/ directory. Keep the original code/logs unchanged. The exact-cost and second-phase scripts intentionally refuse to overwrite existing result files. The read-log and finalization utilities are provenance utilities anchored to the original author location and are not part of numerical reproduction.

## Mathematical reproduction

Check the whole-box radial positivity and Euclidean gap proof directly, followed by the rational cost output. Distinguish sampled uniform-t RMS from a certified continuous L2 norm. The physical p remains coefficient one; all generated scattered basis functions are outgoing. Inspect the7 active box faces, source-field recomputation at every geometry, normal q convention, full complex constraints at q zeros, and sampled-only outer normal graph in the reduced joint test.

Do not infer physical precision from the high agreement of multiple source placements, flux identities or boundary holdouts. A whole boundary residual norm, ring/azimuthal tail and boundary-to-field stability error are missing. No exact contraction or attainable threshold has been produced.

## Runtime and next decision

All A-owned calls returned. The only long shell session IDs observed,52870 and49913, both later returned exit0. All subsequent commands returned synchronously, including failed runs with recorded exit1. No child agent, reviewer, verifier or model-test request was made. Same Goal/native binding is stated in staged inputs; actual upstream runtime, model identity and other roles' queues are UNKNOWN to A. No Goal/Git/GitHub/account/config/service/database action was taken.

First open arrow: controlled nonlinear elimination of the WHOLE actual second-phase residual at a legal, distinct, positive-gap endpoint. No automatic new branch, role or C100 is authorized by this report.
