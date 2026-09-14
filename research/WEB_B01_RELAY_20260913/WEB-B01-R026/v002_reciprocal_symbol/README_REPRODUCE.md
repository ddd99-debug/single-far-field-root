# Reproduce the new finite checks

Run with Python 3.10 or newer (standard library only):

    python verify_reciprocal_symbol.py --out NEW_DIRECTORY

The program refuses to overwrite its raw file. It verifies all four frozen source identities before doing exact rational jet arithmetic. Compare NEW_DIRECTORY/reciprocal_symbol_checks.json with run1/reciprocal_symbol_checks.json, and stdout with checks.txt. These checks do not execute a PDE solver or certify the unknown actual source jets; see RESULT and AUTHOR_REVIEW for the analytic obligations.
