# Replay GOAL20B round13: full_amplitude_feedback_v001

## Scope

This increment certifies the ORIGINAL physical mixed system's amplitude row on ALL n>=128 real high outgoing inputs, including the COMPLETE adjoint residual `s_amp=a_phys|X_H-Y_amp D_phys`.
It gives a bounded amplitude component of the full preconditioned feedback. It does **not** certify the remaining primal/RHS norms, phase component, total feedback, full Schur inverse or physical zero.
The input norm remains `max(||y||l2/8,||x||l2)` and the dual norm is `8||ell_y||l2+||ell_x||l2`.

## Dependencies and fixed identities

Python3.11 or newer; standard library only for both acceptance and regression.
`INPUT_FILES.json` lists11 exact numerical files. Seven prior-export raw files are carried at their unchanged paths.
`PROOF_INPUT_FILES.json` records six complete preceding proof texts carried unchanged. Four old originals (Y, Rhat, the S19 physical phase raw and the S17 physical high inverse raw) are referenced at inherited commit `bdc5b66b35475e3b9ff58c4ebe64ab176985a286`.
All11 numerical files must exist with their exact hash and length; hash-only placeholders are rejected.

The checker binds common physical-source intervals, the complete Gaussian coefficient file to its original domain,
Rhat's amplitude column to the prior exact column, old Y/Rhat to the centre input identities, and S19 to the SAME S17 high inverse.
The same original D has norm8 inverse<22.318. There is no reuse of the alternate remote high-block normalization.

## Finite foreground replay

From the repository root containing the declared inputs:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_amplitude_feedback_v001/code/replay.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b13-full-amplitude-replay
```

The output directory must be fresh. The wrapper invokes the following two finite programs and records stdout,stderr and actual subprocess exit status:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_amplitude_feedback_v001/code/certify_high_amplitude.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b13-full-amplitude-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_amplitude_feedback_v001/code/verify_identities.py --out ../goal20b13-full-amplitude-replay/identities
```

Choose either the wrapper or individual commands for a given output tree, not both into already-populated directories.
No preceding research main, node grid, FFT, original inverse or field/density fit is run. No publication, network, watcher, package installer or local RH is used.

## Expected displays

Exact rational/interval fields, not these decimal strings, are authoritative:

```text
COMPARISON_COMPLETE_HIGH_AMPLITUDE 0.00000261546215182023570695174774674101217459246778870
PHYSICAL_ALL_HIGH_TRANSPORT 2.08927920761268700024895644915165807532748407706E-7
PHYSICAL_COMPLETE_HIGH_AMPLITUDE 0.00000282439007258150440697664339165617798212521619641
FULL_Y_AMP_D 1.77603146170179978886947716118224213055527209430E-7
COMPLETE_AMPLITUDE_DUAL_RESIDUAL 0.00000300199321875168438586359110777440219518074340584
PRECONDITIONED_AMPLITUDE_DUAL_COMPONENT 0.00000106524654700593302960431844902439779413596916695
FULL_AMPLITUDE_FEEDBACK_GAIN 0.0000237741724360784133547091791453265099695265598679
PRIMAL_AND_PHASE_DUAL_NOT_YET_CERTIFIED
STRICT_GATES 22
EXACT_FINITE_CHECKS 800 PASS
```

The full raw contains128 pairs of complete previously validated amplitude intervals, the entire n>=256 tail,
all-n>=128 value/radial sums, strictly positive complete outgoing odd tails, physical-background/representation/geometry/source transfer,
all256 original Y_amp coefficients and all259 preconditioned dual/gain rows.
No negative Laurent component, original source constraint, physical amplitude high input or background outgoing tail is deleted.

## Actual repeated execution

Both final component programs completed in two output trees; their two JSON outputs and four stdout/stderr files match byte-for-byte.
The second combined wrapper was interrupted after its acceptance subprocess had completed and its exit0 had been captured; the regression was then completed by a separate foreground invocation, with its actual exit recorded.
This is NOT described as two uninterrupted full-wrapper runs. Earlier pre-binding pilot outputs and a parser-format failure are not the accepted evidence; the failure/execution notes distinguish them.
`REPLAY.json` identifies final code hashes, the actual stage records and all comparisons. Only one full copy of identical numerical JSON is exported, with both sets of logs.
These are same-author checks, not an independent PDE audit. Finite regression does not prove the inherited continuum statements.

## How the new bound is used

With `Rpre=Pnu^-1 Wfin^-1 Rhat` and `e_amp=e258`,

```text
s_dual = (I-e_amp e_amp^T)s_dual + e_amp s_amp,
||Rpre e_amp s_amp D^-1 r Wfin|| <= g_amp ||r Wfin||,
||Rpre e_amp s_amp D^-1 r_f|| <= g_amp ||r_f||.
```

The primal and RHS norms on the right are NOT supplied by this increment. Do not add `g_amp` itself to the known stationary-centre defect.
The latter defect remains0.457592696856038889..., not a new full Schur acceptance.
The amplitude row is the original mixed-system algebraic extension of the physical shape-amplitude condition; an arbitrary high outgoing field is not automatically a valid physical wall motion.

## Export

`PUBLISH_MANIFEST.json` covers all other nondirectory ZIP members at final authorized WEB paths. No old ZIP is nested.
Only the existing user-authorized local publisher writes to GitHub. `EXPORT_READY / PUBLISH_PENDING` does not claim an actual push or fixed-SHA readback.
