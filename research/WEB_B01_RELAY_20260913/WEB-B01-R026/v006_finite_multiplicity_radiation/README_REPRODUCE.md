# Reproduce only the new algebra

Python 3, standard library only:

    python verify_finite_multiplicity_radiation.py --out NEW_EMPTY_DIRECTORY

Compare its finite_multiplicity_radiation_checks.json and standard output with run1/ and checks.txt. INPUT source byte checks are enabled. Existing raw output is never overwritten. This replays the exact finite algebra, not a PDE solver, actual shell eigenvalue certification or independent review. The full mathematical proofs are in RESULT.md.
