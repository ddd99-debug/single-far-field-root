# R011 reproduction

The complete mathematical argument is RESULT.md. The code tests the exact new operator countermodel; it does not solve the physical PDE, establish the missing matching domains, or numerically construct the compact model.

Standard-library execution in a new output directory:

    python verify_symbol_loop.py --out /tmp/r011-new

This reads only INPUT.json next to the code. It verifies six rational parameter samples and the exact two-width Chebyshev identities. Whole-tail norms are evaluated as exact rational geometric sums. The all-parameter, all-mode proof and the nonorientation conclusion are in RESULT.md section 6.

In the full cumulative archive, reproduce the saved raw output including four old byte bindings:

    python research/WEB_B01_RELAY_20260913/WEB-B01-R011/v001/verify_symbol_loop.py --out /tmp/r011-full-new --check-local-inputs

Old files are hashed, never imported or executed. run2/symbol_loop.json and checks.txt are the final raw outputs. run1 and checks_run1_initial.txt preserve the initial run; only the stdout description was clarified, not any mathematical constant. The author replay comparison is REPLAY.json. It is not an independent audit.

All extra mismatch coordinates in the mathematical model are residuals, not allowed permanent source controls. The Toeplitz countermodel has no established Helmholtz realization.
