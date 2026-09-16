# Replay, without rerunning the old root or old second-order computation

Run from this version directory. The strict candidate-defect checker requires Python's standard library only. It imports the frozen interval helper module but does not execute the old solver.

```bash
python code/certify_candidate_defect.py --state candidates/candidate_M104.json --dependency inputs/v014_interval_helpers_original.py --base-certificate inputs/v014_complete_certificate_original.json --out NEW_REPLAY/M104
python code/certify_candidate_defect.py --state candidates/candidate_M256.json --dependency inputs/v014_interval_helpers_original.py --base-certificate inputs/v014_complete_certificate_original.json --out NEW_REPLAY/M256
```

The outputs certify that these exact finite candidate fields have nonzero inner traces, and certify the global existence/legality of their outer real roots. They do NOT certify new physical zero fields or exclude the corresponding geometry under its true Dirichlet solution.

The predictor requires mpmath, numpy and scipy. Its LU matrices and fixed-point matrix products use point arithmetic, not interval certification. To reevaluate a saved point without changing the root search:

```bash
OPENBLAS_NUM_THREADS=1 python code/continue_two_walls.py --N 64 --M 104 --Q 224 --dps 140 --amplitude 1e-6 --inputs inputs/v014_approximants_original.json --resume candidates/candidate_M104.json --out NEW_PREDICTOR/M104 --maxiter 1 --eval-only
OPENBLAS_NUM_THREADS=1 python code/continue_inexact.py --state candidates/candidate_M256.json --out NEW_PREDICTOR/M256 --M 256 --JM 104 --Q 112 --dps 110
```

Output directories must not exist. `unknowns` and `outgoing_corrections` belong together. `next_unknowns`, when present, is only the next proposed iterate and must not be combined with the previous field coefficients. Timed predictor JSONs need not replay byte-for-byte; the frozen rational candidate entries and the strict checker give the unambiguous mathematical objects.

`raw/predictor_history` retains intermediate accepted computational states, not accepted mathematical solutions. `raw/oversampling` uses a different point set but supplies no uniform enclosure. The exact counterchecks use mu=1, not a sampling-based acceptance of F=0.

A few foreground calculations timed out; partial completed states are retained. No asynchronous calculation remains running. The initial slow implementation is preserved solely to document arithmetic changes. The optimized implementation was then actually used for the saved final states.
