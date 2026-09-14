# Reproduce the new exact checks

Python 3.10+ standard library only. From this directory:

```sh
python verify_polynomial_jet_radiation.py --out /path/to/a/new/check-directory
```

The destination JSON must not exist. Compare its bytes with `run1/polynomial_jet_radiation_checks.json`; stdout matches `checks.txt`. The script checks all source hashes in INPUT.json and runs only this version's algebra. It neither computes physical zeros nor runs previous solvers, local RH, or an independent audit. The complete general argument is in RESULT.md.
