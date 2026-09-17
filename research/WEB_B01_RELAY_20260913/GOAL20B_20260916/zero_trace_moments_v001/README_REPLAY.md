# Replaying GOAL20B round 3: zero_trace_moments_v001

## Scope

This increment bounds the zeroth-order and moving-output background replacement in the **same actual endpoint's** stationary Schur center.
It includes the previous two rounds' radial/amplitude bounds in a single combined bound. It does not certify the remaining geometric/representation/continuous-evaluation center, the full primal/dual feedback, a physical Schur inverse, a nonlinear zero, or the pure-plane-wave terminal.

The intermediate `M_sharp` uses the finite background radial data and `m_sharp=I U_tilde`, `g_sharp=Hc*m_sharp`, but keeps the **true outer root and geometry**. Since `P_u U_tilde` is generally nonzero there, this is an algebraic error-splitting operator, not a newly constructed physical derivative or the old sampled array.

## Dependencies

`INPUT_FILES.json` lists 13 exact original dependencies, including hashes and byte lengths. Earlier GOAL20 files are pinned to
`bdc5b66b35475e3b9ff58c4ebe64ab176985a286`; this is an inherited input commit, not a newly read current HEAD.
Five necessary round01/round02 original files are carried unchanged at their repository paths because their publishing receipts were not read in this reply. `CARRIED_PRIOR_FILES.json` identifies them. No parent ZIP is nested.

All old inputs must exist at their declared paths. Hash-only placeholders are not accepted. The script checks the density/endpoint linkage and the original `schur_xf.txt` hash against the original finite certificate. The helper imports only scalar/array definitions; its previous `main` is not executed.

## Finite executable commands

Python 3.11 or newer, standard library only. From the repository root:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/zero_trace_moments_v001/code/certify_zero_trace.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-zero-trace-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/zero_trace_moments_v001/code/verify_zero_trace_identities.py --out /tmp/goal20b-zero-trace-replay/identities
```

Replace the `/tmp/...` output with any writable absolute directory. The programs do finite deterministic work and terminate.
They do not publish, watch directories, install software, start RH, refit a field/density, recalculate a root or invert a matrix.

Expected primary displays (the exact JSON fractions, not displays, are authoritative):

```text
ZERO_ORDER_TRANSPORT_CENTER 0.00324331235558166170150898378833570712595267952658
COMBINED_BACKGROUND_CENTER 0.228281406210725088981475660992650294695560942104
SHADOW_HIGH_INVERSE 22.3181739669552870665474245175211490020762578951
STATIONARY_RHS_BACKGROUND 1.23533437498154814320537339647673334406378434001E-8
STRICT_COMPARISONS 69
```

There are 69 required strict domain/operator/matrix-channel comparisons. **The separate trial RHS allocation `1e-9` is not met.**
The final JSON deliberately keeps `rhs_trial_allocation_met=false`. `all_gates_pass=true` covers only the listed `strict_gates`, not this trial allocation, a full Schur test or nonlinear closure. The unchanged failed trial output is retained under `development/`.

The regression program reports 445 exact finite checks. They test algebra, indices and identities; the general PDE and infinite-tail proofs are in RESULT, conditional on the inherited author evidence. This is same-author replay, not an independent audit.

## Complete information retained

The raw contains all layer-potential moment majorants for n<256, a strictly positive upper bound on the entire n>=256 remainder, 30 continuous Laurent coefficient bounds, all contour estimates, all259 exact polynomial row combinations, all259 center budgets and all259 stationary-RHS budgets.

The row polynomial combinations use **exact integer numerators with a common denominator per row**. The first frequency and complete range are recorded. No numerical precision is lost by this representation. The main JSON is about32MB; it is not a scalar-only certificate.

The layer moments are bounded, not numerically evaluated against an unknown density. Reference contour coefficient extraction is first justified on `|w|=2`; inherited full analytic continuation then identifies the same Laurent coefficients on the comparison circle. A crude C0 density bound is not used to assert convergence of the Legendre expansion on that larger circle. Negative frequencies, exact outgoing phases and root/contour transfer remain in the proof and estimates.

## Acceptance not yet obtained

The combined `<0.228282` bound already includes round02's `<0.225039`; do not add it a second time.
It only compares `S_stat(M)` with `S_stat(M_sharp)`. The latter is not the old saved finite matrix.
The full center must still add `Rhat*(S_stat(M_sharp)-hatS)`, and the full Schur must retain `s D^-1 r` and the analogous RHS feedback.
The RHS background bound is not a Newton step estimate and does not meet the recorded trial `1e-9` budget.
No new physical endpoint, source reachability interval or full zero is certified.

## Replay and export

`REPLAY.json` records the actual two-directory byte comparison of the two final JSONs and both programs' stdout/stderr.
Prior preliminary output and the failed trial RHS allocation are clearly separate; no unsuccessful execution is used as an accepted final certificate.

The increment follows `WEB_GIT_PAYLOAD_V1`; `PUBLISH_MANIFEST.json` covers every other file at its final authorized repository path.
Only the already-authorized local publisher writes to the branch. No publisher program or guessed publishing command is supplied.
Until a local actual data-commit and fixed-SHA readback is received, the state is `EXPORT_READY / PUBLISH_PENDING`.
