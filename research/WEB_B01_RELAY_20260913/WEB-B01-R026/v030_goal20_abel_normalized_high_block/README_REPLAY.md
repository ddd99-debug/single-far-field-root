# Replaying round17 without rerunning the old research

Use Python 3 and its standard library. From this version directory:

```sh
python code/certify_abel_high_block.py --out replay/certificate
python code/verify_identities.py --out replay/identities
```

The first program verifies every entry in INPUT_FILES.json, imports only the
locked dyadic-arithmetic helper, and computes the new full angular and coupled
operator bounds with denominator 2^512. It does not call any parent main,
root finder, predictor, field fitter, or matrix generator. The expected default
cutoff is 128, full preconditioned upper bound <0.873399, and high inverse
upper bound <22.318. The optional `--N` argument is restricted to N>=128 and
uses the same proved formulas; it is not a search for a physical zero.

The second program performs exact Fraction regressions. Its 11655 cases do not
replace the general operator proof in RESULT.md or independently audit the PDE.

The new main output includes all exact interval endpoints, the two wall bounds,
full even and odd radiation estimates, four block bounds and Neumann-series
remainder bounds. There are no unprovided fitted numerical arrays for this new
calculation. The parent physical inputs remain inherited author premises.

The full ZIP includes the original round16 ZIP unchanged under archives/.
That parent recursively retains the old fields, proofs, solvers and raw evidence.
It is not necessary to rerun those solvers to reproduce these new acceptance
bounds. Do not mistake a successful scalar rerun for an independent PDE audit.

```sh
python code/verify_archive.py /path/to/WEB_B01_GOAL20_ROUND17_ABEL_NORMALIZED_HIGH_BLOCK.zip
```

This checks CRC and every internal SHA-256 entry. The separate `.zip.sha256`
checks the entire ZIP. The manifest intentionally excludes itself.

The complete 259-dimensional physical Schur block is NOT assembled or certified
by these programs. They verify its economical full high-block prerequisite;
all source/high-output and physical-amplitude/high-input feedback remain in the
exact Schur formula. No new F=0 or pure-plane-wave terminal is claimed.
