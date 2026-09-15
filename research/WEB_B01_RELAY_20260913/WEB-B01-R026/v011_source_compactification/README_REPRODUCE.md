# Reproduce the new algebra only

Python 3.10 or later; no third-party package is needed.

```bash
python verify_source_compactification.py --out new_run
```

The program refuses to overwrite its raw output. It checks the source identities in INPUT.json and writes source_compactification_checks.json. Compare its bytes with run1/source_compactification_checks.json and its stdout with checks.txt.
These tests do not compute a scattering field, source rank, geometry zero sequence, or certify the general analytic/PDE theorems. Read RESULT.md for those proofs and their explicit hypotheses.
