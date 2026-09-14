# Reproduce the saved exact checks

Python 3.10+; standard library only.

    python verify_adjoint_nonlinear_obstruction.py --out /path/to/new-output-directory

The script verifies INPUT source bytes before the new algebra checks. It refuses to overwrite an existing raw JSON. Compare the generated adjoint_nonlinear_obstruction_checks.json and stdout with run1/ and checks.txt.

This reproduces finite sign/quotient/block/remainder checks only. No executable PDE certificate of the general theorem, numerical source-cokernel rank or numerical geometry sequence is included or claimed. The full proof is RESULT.md. Previous source scripts are not executed.
