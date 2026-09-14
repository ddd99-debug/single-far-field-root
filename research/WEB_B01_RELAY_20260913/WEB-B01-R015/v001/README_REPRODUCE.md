# R015 reproduction

This directory contains the complete new proof and all new structural-check data. No package installation is needed; Python's standard library suffices.

Run only the new checks into a fresh directory:

```sh
python verify_analytic_chart.py --out /tmp/r015-fresh
```

With the complete cumulative WEB directory in its original relative structure, also verify the two frozen local input hashes:

```sh
python verify_analytic_chart.py --out /tmp/r015-with-inputs --check-local-inputs
```

The second command reproduces run1/analytic_chart_checks.json and checks.txt byte for byte. The first omits local hash checks and therefore intentionally has a different JSON hash. Output paths are not included in stdout. Existing output JSON files are never overwritten.

No old solver, spherical base/root refinement, first-field or quadratic computation, local RH, Lean or external service is called. The dyadic constants in the raw file are an abstract algebra example, explicitly not physical estimates. General all-mode and complex-geometry proofs are in RESULT.md; finite script checks do not substitute for them.

The complete carrying C038/A, B and C2 proofs are identified at the immutable historical Git commit in INPUT.json and SOURCES.md. Their contents, not merely their hashes, are the mathematical antecedents. The historical cumulative archive remains necessary for earlier unuploaded rounds, but it is not executed by the ordinary new check command.
