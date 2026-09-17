# Replaying GOAL20B round09: rankone_resolvent_v001

## Scope

This increment encloses the **same complete root-transport rank-one column** defined in round08, retaining the original dotu equation.
It certifies `1-nu[256] > 0`, the full inverse of `I-nu e_256^T`, and propagation of the already bounded connected centre channels through that inverse.
It is NOT a full physical Schur/DF inverse, nonlinear zero, or original plane-wave terminal.

The unknown density and the signed central values of nu are not numerically solved. The rigorous symmetric inclusions nevertheless exclude zero from the denominator.
The signed arrays in `complete_signed_test_pairings.json` are the **known continuous test/Legendre pairings**, not the unknown density moments.

## Inputs

`INPUT_FILES.json` contains ten exact direct dependency entries, checked by path, byte length and SHA256.
Nine direct preceding-export files are carried unchanged. The old same-phase raw is already published and pinned to
`bdc5b66b35475e3b9ff58c4ebe64ab176985a286` at
`research/WEB_B01_RELAY_20260913/WEB-B01-R026/v024_goal20_same_phase_fredholm/run1/same_phase_certificate.json`.
It is byte-identical to the `same_phase_parent.json` used by the round01 density certificate, and this binding is checked.
Two additional carried proof texts are identified in SOURCES and the payload manifest. No older ZIP is nested.

All inherited PDE statements retain their author-candidate status. An absent or different dependency is rejected; a hash-only placeholder cannot replace data.
The inherited helper supplies integer/Fraction and outward scalar primitives only. Its previous main is never executed.

## Finite terminating commands

Python 3.11 or newer; standard library only. Run from repository root with the declared original dependencies:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/rankone_resolvent_v001/code/certify_rankone_unit.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-round09/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/rankone_resolvent_v001/code/verify_identities.py --out /tmp/goal20b-round09/identities
```

Any fresh writable output directory may replace `/tmp/...`. Existing nonempty stage directories are refused.
These commands terminate. They do not fit a field/density, recalculate a root or old node grid, invert an old matrix,
run parent research mains, install packages, publish, start a watcher, or invoke local RH.

Expected accepted displays; exact fraction and integer JSON fields are authoritative:

```text
BOUNDARY_OPERATOR_DIFFERENCE 0.00658348586817708927933058086499677503328144308261
NU_MAX 0.818633107952296760973228028909112278517629648303
NU_SOURCE_DIAGONAL_ABS 0.0960418750151787814138489126023144932018358865197
DENOMINATOR_LOWER 0.903958124984821218586151087397685506798164113480
EXACT_RANKONE_INVERSE 1.90560954686484267214411534676048463194188658548
KNOWN_CONNECTED_ERROR_AFTER_RANKONE_INVERSE 0.457592696848199306315262762826566563731148684431
STRICT_GATES 34
EXACT_FINITE_CHECKS 6076
```

## Full numerical content

`run1/acceptance/rankone_resolvent_certificate.json` contains all boundary-kernel constants, all320 radial factors,
all259 full-mode moment budgets, eleven root-comparison contours, all258 coefficient error choices, the259 complete nu intervals,
and their rowwise known-error propagation. Its mode tails cover **every n>=320**.

`run1/acceptance/complete_signed_test_pairings.json` contains every exact finite test numerator/common denominator and every lower/upper integer
in the259x320 signed paired Legendre matrix. The paired scaling is explicitly recorded; it avoids tiny-coefficient rounding followed by huge angular amplification.

The sphere is auxiliary, not a replacement for the physical obstacle. All coefficient extraction for auxiliary fields is justified on a smaller legal circle;
no unproved A_9.92 trace is assigned to arbitrary sphere L2 data. Both non-spherical correction terms in the exact identity remain in the computed bounds.

Two complete runs were performed. REPLAY.json gives code identities, exit codes and all JSON/stdout/stderr comparisons.
One full set of JSONs and both sets of logs are exported; identical second JSONs are omitted only to avoid duplication.
The exact finite regression is not an independent audit of the PDE evidence.

## What remains

The original finite weighted norm has not changed. The inverse norm1.905610 belongs only to `I-nu e_256^T`.
The `<0.457593` quantity covers only the **already connected** centre channels after that exact inverse.
The continuous inner/amplitude-to-array and exact-table-to-machine errors, full primal/dual/RHS feedback,
actual nonlinear domain and zero closure, and the pure-plane-wave endpoint remain unaccepted.
No midpoint of any interval is applied as a physical update.

## Export

ZIP root is `PUBLISH_MANIFEST.json`; every other entry is its final authorized repository path.
Only the user's existing local sole publisher performs writes. This increment remains `EXPORT_READY / PUBLISH_PENDING` until actual publication readback.
