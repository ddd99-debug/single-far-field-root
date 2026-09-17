# Replaying GOAL20B round14: full_primal_envelope_v001

## What this increment accepts

The unchanged original physical endpoint has complete inner zero trace and strictly nonzero outer complex trace. This increment bounds the **complete positive-output primal residual** `r=C-DX` and high RHS residual `r_f=f_H-Dx_f` in the original weighted high space. It then pays the amplitude-output component of the complete Schur feedback using round13's certified physical gain.

It does not certify the phase-output feedback, full physical Schur/DF inverse, nonlinear zero, all `c_fin=0`, or the unit-coefficient pure-plane-wave terminal. The comparison background's much smaller residual is NOT renamed as the physical residual.

## Exact inputs

`INPUT_FILES.json` lists all direct scalar/array inputs, original verified node-interval blocks, original twiddle-reference outputs, and inherited proof texts with exact paths, byte counts, and SHA-256. All unverified-as-published GOAL20B dependencies in that list are carried unchanged at their original repository paths. The three older immutable files (`schur_X.txt`, `schur_xf.txt`, and `finite_feedback_certificate.json`) retain their restored commit `bdc5b66b35475e3b9ff58c4ebe64ab176985a286` and must already exist with matching bytes.

The replay wrapper checks the complete manifest before work. Missing or different bytes fail; hashes are never used as substitutes for missing inputs. The Fourier component additionally binds the original node and twiddle hashes to their parent acceptance outputs. The final acceptance binds the old X/x_f, all new residual bands, source intervals, and directly shared parent hashes.

No previous ZIP is nested. The carried node intervals are numerical evidence, not executable background services or caches. The previous PDE or root programs are not executed.

## One finite foreground command

Python 3.11 or newer, standard library only. From the repository root:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_primal_envelope_v001/code/replay.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b14-full-primal-replay
```

Use a new writable output directory. The program verifies inputs, performs the finite stages below, records actual child exits and stdout/stderr, and terminates. There is no network access, publishing, package installation, watcher, credential operation, old root iteration, density/field fit, old matrix inverse, or local RH action.

The wrapper has been syntax/`--help` checked. Its component commands actually produced the exported evidence; an additional end-to-end wrapper run is not claimed.

## Stage structure and individual commands

There are **18 Fourier batches**: nine per channel. Basis starts are `0,64,128,192,256,320,384,448,512`. Counts are 64 except the last: inner count3, outer count4 (the fourth is the independent recorded RHS).

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_primal_envelope_v001/code/primal_coefficients.py fourier --web-root research/WEB_B01_RELAY_20260913 --channel inner --start 0 --count 64 --out ../goal20b14-full-primal-replay/inner_fft_000_063
```

Each computes all1024 Fourier frequencies internally and exports the new positive band, inner `[128,512)` or outer `[131,896)`. The input comprises previously validated function rectangles; it does not re-evaluate old PDE nodes. Inner representatives are the original first513 labels plus their exact coefficient-Schwarz reflections. Outer representatives are all1024 original records.

There are **18 exact residual-contraction batches**: six inner starts `128,192,256,320,384,448`, count64; twelve outer starts `131,195,259,323,387,451,515,579,643,707,771,835`, count64 except final count61.

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_primal_envelope_v001/code/primal_coefficients.py assemble --web-root research/WEB_B01_RELAY_20260913 --channel inner --fourier-root ../goal20b14-full-primal-replay --start 128 --count 64 --out ../goal20b14-full-primal-replay/inner_residual_128_191
```

After both complete channel bands:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_primal_envelope_v001/code/certify_full_primal.py --web-root research/WEB_B01_RELAY_20260913 --bands-root ../goal20b14-full-primal-replay --out ../goal20b14-full-primal-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_primal_envelope_v001/code/verify_identities.py --out ../goal20b14-full-primal-replay/identities
```

Use either the wrapper or the individual stages, not both into an already populated output directory. All exact block names and ranges are in `replay.py`.

## Expected accepted displays

The integer/fraction fields in JSON, not displayed decimals, are authoritative.

```text
comparison_complete_primal_norm 3.27053382257389105386552480546224860348371668764E-7
comparison_complete_high_rhs_norm 1.84519889607181217790147083155417610211322759788E-21
full_physical_primal_norm_upper 1.57468850368144308890461834111744869452579990833
full_physical_high_rhs_norm_upper 1.34876579537389562480769727938686813101990517308E-8
absolute_complete_amplitude_feedback_upper 0.0000374369160196329254171345143458519121597627798925
absolute_complete_amplitude_rhs_feedback_upper 3.20657905951034469279764158742274581828200260159E-13
remaining_phase_feedback_budget 0.542369866227941477865815782747393583200772786504
STRICT_CHECKS 3582
PHASE_FEEDBACK NOT_CERTIFIED; NO_PHYSICAL_UPDATE
EXACT_FINITE_CHECKS 372 PASS
```

The 3582 checks include all per-frequency completeness/identity tests, not3582 independent PDE theorems. The regression tests exact arithmetic and identities; they do not replace the inherited PDE evidence or the general proofs in RESULT.

## Complete numerical content

`run1/` preserves all18 complete Fourier bands, all18 complete259-column residual bands and their RHS intervals, final comparison/physical envelopes, each finite alias factor, complete positive-output tails, and all physical-transfer components. The new root circle `w=9.919` lies strictly within the inherited unknown-geometry domain `H=9.92`. Root comparison retains the original source rank-one column and all remaining terms; it is not a physical zero path.

The dyadic compression is enclosing: midpoint/radius at scale2^128 include the previous2^192 endpoints. Exact signed matrix products use a common denominator of the original saved decimals. Physical acceptance separately pays all node/table, analytic alias, output-tail and true-field transfer errors.

`run2` contains the second set of logs; identical numerical JSONs are not duplicated there. `REPLAY.json` records their actual complete byte comparisons. One full copy of every numerical object exists under `run1`; no numerical evidence is replaced by a hash-only placeholder.

Both new FFT runs reuse the same parent node rectangles. No second parent PDE evaluation is claimed. The first original Fourier block's child exit was not separately captured, but its complete output matches the explicitly successful replay. The identity regression has two explicitly captured, matching confirmation executions. The initial final-acceptance attempt failed on a source-gap field name before writing any acceptance JSON; its code and stderr are retained, and the corrected program reads the unchanged original `du` field.

## Scope of the remaining budget

The amplitude error is now absolute, not merely a gain multiplying an unknown primal norm. The remaining `0.542369866...` is still a **budget**, not a proved upper bound for phase feedback. The physical primal envelope is deliberately conservative; its large source-root component must not be confused with the much smaller comparison residual or with an actual lower bound.

Full phase feedback, the complete RHS, a usable nonlinear domain/iteration and the original plane-wave terminal remain unresolved. All original sources, physical amplitude feedback, `(DE)r`, `g'Dmu`, `(Dw)g`, and `DB/DQ` remain.

## Export

The incremental ZIP root `PUBLISH_MANIFEST.json` covers every other member at its final authorized WEB path. Existing immutable files are carried byte-identically. Only the existing local authorized sole publisher writes to GitHub. `EXPORT_READY / PUBLISH_PENDING` makes no claim of a data commit, fixed-SHA readback, or independent audit.
