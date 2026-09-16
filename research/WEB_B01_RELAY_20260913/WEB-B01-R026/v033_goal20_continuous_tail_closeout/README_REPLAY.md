# Round20 replay and campaign closeout

The original plane-wave construction is unresolved after 20/20 research replies.
No new zero or accepted geometric/source step is asserted. Read RESULT.md first.

## Full local arithmetic replay

Run from this version directory, using Python's standard library:

```sh
python code/certify_continuous_tail.py --root "$PWD" --out replay/acceptance --verify-parents
python code/verify_moment_identities.py --out replay/identities
```

The first command checks the exact parent bytes, then derives all real-meridian
multiplier, radial-series and complete adjoint-tail bounds from CORE_INPUTS.json.
It includes all259 amplitude inverse-column coefficients. The program does not
execute any old solver, numerical root search, predictor, matrix inverse or RH.
The second command checks finite rational contour/tail identities, not the PDE.

CORE_INPUTS.json uses conservative enclosing rationals verified against original
512-bit parent endpoints. The original whole parent19 certificate, whole saved
Schur inverse and Y, and the actual endpoint record remain in inputs/. The
extraction record is run1/parent_input_extraction.json. This is not independent
validation of the inherited author-candidate PDE proofs.

The supplied run1/run2 full certificate, identity results and stdout/stderr were
actually rerun and compared byte-for-byte. See REPLAY.json.

## Compact published arithmetic core

```sh
python code/replay_published_core.py
```

This additional self-contained program reads PUBLISHED_CORE_INPUTS.json and
recomputes the final tail inequalities from outward bounds already derived by
the full local program. Its exact output is run1/published_core_raw.json.
run1/published_core_enclosure_check.json verifies every published upper bound
against the full new certificate. This core replays the *tail calculation*, not
the extraction of the original PDE bounds or all old proof dependencies.

## Unfinished work remains unfinished

The continuous values for retained modes 128..T-1, the full primal/dual residuals,
and the physical stationary Schur center were NOT numerically certified. The
new tail estimate does not validate the old unfiltered point-sampled arrays.
The real-meridian coefficient formula is exact, includes the moving output, and
does not change the physical phase level; its integrals still need a validated
implementation to finish the retained portion. No Cauchy values are claimed.

The original 19th-round ZIP is included byte-for-byte. It recursively contains
this campaign's parent archives. No previous proof/code/raw is reconstructed
from a summary. This does not assert that all historical R001--R007 material
predating the campaign is complete or newly published.

Publication scope and actual readback are recorded separately in publication/.
No branch update means no publication. No independent audit was executed.
