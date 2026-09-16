# Replaying round19: continuous adjoint functional gate

## Exact scope

This package does **not** certify the physical finite Schur matrix, the full current derivative inverse, or a zero.
It proves the unboundedness of the ideal exact-node *unfiltered* infinite-mode extension at the current physical endpoint,
and certifies scalar bounds for a bounded Cauchy–Abel replacement of the phase coefficient functionals.
The Cauchy values themselves have NOT been numerically evaluated/certified.
The small filter-error bound must not be used as an error bound for the old point-sampled arrays.

The endpoint, original source and all PDE statements are inherited author-candidate evidence, not independently reviewed.
No old solver, root finder, field generator or local RH program is invoked by these commands.

## Replay with Python standard library

From this version directory:

```sh
python code/certify_continuous_adjoint.py --root "$PWD" --out replay/acceptance
python code/verify_identities.py --out replay/identities
```

The first program verifies all paths in `INPUT_FILES.json`, plus the original Q/Y hashes against the parent finite-array
certificate and the coupled-parent hash against its Abel-parent record. Every inherited bound is loaded from integer
endpoints. Decimal displays are not accepted as input. New operations are exact rational operations with outward dyadic
square roots (512 bits); no floating matrix multiplication or inversion is used for acceptance.

`schur_Y_original.txt` has shape256x259 and stores transposes of the dual rows. The test phase indices are inner0..255
and outer1..258; the physical amplitude is not silently treated as an extra phase coefficient.
The complete Q/Y arrays and all259 row witnesses/row bounds are retained.

The two output directories `run1` and `run2` contain equal final JSON and stdout; see `REPLAY.json` for exact hashes.
The algebra program verifies only finite regression identities. The full proofs of unboundedness and the complete
filtered-functional norm are in `RESULT.md`; finite regression does not imply a general PDE theorem.

## Restoring preceding work

The new ZIP carries the original `WEB_B01_GOAL20_ROUND18_SCHUR_FEEDBACK.zip` without changing any byte.
It retains the original full X/Y/xf, finite blocks, field arrays, source data and recursively included parent packages.
Only direct inputs necessary for this round are duplicated in `inputs/`.

Verify a checkpoint ZIP using:

```sh
python code/verify_archive.py /absolute/path/to/WEB_B01_GOAL20_ROUND19_CONTINUOUS_ADJOINT_GATE.zip
```

The checker verifies CRC, unique names and every archive checksum; it does not equate file integrity with mathematical
validity or claim independent review. The `.zip.sha256` checks the outer archive bytes.

## Crucial implementation boundary

Use the Hardy/Cauchy projection before evaluating at rho*zeta. Do NOT evaluate the raw physical trace at a radially
shrunk phase coordinate, and do NOT compute that Cauchy boundary integral using the same unfiltered Q-point rule without
an independent complete tail bound. Both substitutions invalidate the claimed bounded-functional channel.
Any approximate Cauchy values add a separate evaluation error, amplified by the recorded row-dependent factors.

`development/` contains only surviving, non-accepted exploratory files and an explicit scope note. They are not replay
inputs. No inaccessible old temporary stdout or timing has been reconstructed.
