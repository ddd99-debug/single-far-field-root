# Reproduce the exact algebra

From the current isolated generation workspace, use the already installed
interpreter and a fresh simple output filename:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_graph_trace/graph_helper/check_polynomial.py --output EXACT_POLYNOMIAL_REPLAY.json
```

The script refuses to overwrite an output and writes only inside its own
helper directory. It uses Python Fraction and installed FLINT fmpq matrices.
No package installation, internet access, old imports or verifier is needed.

The original run passed 200 exact identity assertions. For each of the
four fixed graph divisors it forms the complete linear map on all 84
complex polynomial quotient monomials of total degree at most six,
equivalently 168 real coefficients. It computes the exact rational rank
of that map, not a floating rank threshold. All four ranks are 168.

The source also implements exact kernel-vector extraction if a tested
matrix has nonzero kernel; none did in the retained run. The rank tests
are separate from the all-degree proofs in `PROOF.md`.
