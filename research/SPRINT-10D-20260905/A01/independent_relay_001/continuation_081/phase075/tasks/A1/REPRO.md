# A1 reproduction and evidence boundary

Use the existing installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe and its standard library. No installation is needed.

For a short independent exact-check run, create a NEW reproduction subdirectory within this A1 workspace. Copy interval_support.py, norm_support.py, current_wall_certificate.py, current_norm_certificate.py and assemble_bounds.py into it. Copy EXACT_FIXTURE.json as CURRENT_RESPONSE.json. Run current_wall_certificate.py, current_norm_certificate.py, then assemble_bounds.py. The wall program covers four whole surfaces and takes several minutes. It writes a record immediately after each completed surface. Timing fields can differ; compare the exact integer numerator/denominator records. All physical checks must be true.

The binary64 selection is independently reproducible by current_response.py, which reads the immutable phase074 current trial fixture and selected standard-library helper functions. Its output is diagnostic. prepare_support.py reproduces the complete interval helper sources from the unchanged phase074 sources; package_exact_fixture.py prepares the compact exact fixture and verbatim CARRYING_FOUNDATIONS.md. These preparation scripts are not needed for the short exact-check run once the owned support files have been copied.

The exact beta2 coefficient strings remain unchanged. The selected eta fractions are new, and the new endpoint is defined by rational addition beta2+eta, not by rounding a decimal refit. W and endpoint outgoing trial coefficients are exact decimal-rational fixtures whose discrepancy from the actual PDE solutions is proved by the complete own-wall estimates in PROOF.md.

CURRENT_RESPONSE.json contains the actual finite solves and hostile finite-difference diagnostics. CURRENT_NORM_CERTIFICATE.json contains all-angle rational enclosures. CURRENT_WALL_CERTIFICATE.json contains whole-meridian value/derivative bounds including poles and analytic complex tails. ACTUAL_PHYSICAL_BOUNDS.json propagates these to full physical quantities. Logs preserve actual output. FAILED_ATTEMPTS.md distinguishes invalid inference attempts and the unsuccessful optional primary-PDF transfer from mathematical conclusions.

No independent verifier was called by A1. A local author certificate does not resolve the original fixed-incidence problem. The terminal task verdict and first open physical arrow are in RESULT.md.
