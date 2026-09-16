# Sources and scope

[S1] `sources/R026_v014_RESULT_original.md` and `sources/R026_v014_HANDOFF_original.md`: preceding full mixed-source bifurcation result, accepted only as an author candidate. Its complete original package is `dependencies/GOAL20_ROUND01_original.zip`.
[S2] `sources/R002_SOURCE_original.md`: exact original auxiliary source and dimensionless radii. No old root search or old second-order solver was run.
[S3] `inputs/v014_complete_certificate_original.json`: existing dyadic enclosures of the fixed constants. `inputs/v014_interval_helpers_original.py` is imported only for arithmetic and special-function helpers, never its old solver/main.
[S4] `inputs/v014_approximants_original.json`: untrusted stored point approximants, used only to initialize the new predictor. They are not a nonlinear existence certificate.

[E1] NIST DLMF §§10.49, 10.51 and 10.60; primary pages read in this round. Used for the finite spherical Hankel expression, derivative recurrence, and plane-wave normalization, not as a theorem about this free-boundary problem.

```text
https://dlmf.nist.gov/10.49
https://dlmf.nist.gov/10.51
https://dlmf.nist.gov/10.60
```

All new numerical values are in the frozen raw files. They are distinguished from the outward-rounded certificate conclusions in RESULT §4–5. No publication-priority survey or independent mathematical audit was performed.
