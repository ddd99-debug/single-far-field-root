# Reproduce the new exact checks

Run with Python 3.10 or later; only the standard library is used:

    python verify_stable_tail.py --out a_new_directory

The script verifies all four supplied source byte identities, generic polynomial identities, the exact real coefficient splitting, critical four-cycle norm and factorial-shift algebra. It refuses to overwrite an existing raw output. Compare the new stable_tail_checks.json with run1/stable_tail_checks.json and stdout with checks.txt.

These are exact algebra checks, not a numerical PDE calculation, old-root replay, verification of a finite truncation, or independent audit. The full analysis and physical nonlinear proof are in RESULT.md.
