# Reproduce the finite checks

Python 3.10+; standard library only.

    python verify_type_budget.py --out new_output_directory

The program checks source bytes, exact Legendre moments, finite parameter-order partition budgets, radius-product algebra, and the coefficient inequality for the infinite zero-type example. It refuses to overwrite an existing raw output. The saved run1 JSON contains every computed finite result, not only a PASS flag. RESULT proves the all-order and full PDE assertions; the script does not certify those theorems, numerical limsups, or a new physical zero. No old scripts or local RH are called.
