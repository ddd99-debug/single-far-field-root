# Reproduction and scope

Use the existing installed Python; all scripts use only the standard library. No install or service change is needed. Run from the generation cwd and prefix script paths with results/c018_original/C018_NATIVE_LEAD_001/phase_046/.

The ACCEPTED exact geometry check is standalone: provide TRIAL_SNAPSHOT.json and geometry_test.py together, then execute geometry_test.py. It reads the immutable decimal list as exact rationals and verifies every displayed arithmetic inequality. No nonlinear computation, old phase, model service or PDE theorem is needed to reproduce this certificate. The full polynomial/logarithmic proof is P.md. The original actual certificate output is retained; routine unchanged replay is unnecessary during continuation.

The AUTHOR_ONLY nonlinear observations used these exact sources and arguments:

```
nonlinear_v1.py 48 64 150 1e-40 n48_tiny
nonlinear_v2.py 64 84 170 1e-40,1e-36,1e-32 n64_full
nonlinear_v3.py 80 108 190 1e-40,1e-38 n80_sensitivity
nonlinear_v4.py 64 160 180 1e-40,1e-39,1e-38 n64_source_repair
nonlinear.py 64 160 180 1e-38 n64_residual_repair n64_source_repair.json
```

The second and third actual runs were intentionally stopped after documented divergence; restarting their commands does not reproduce that external stop automatically. Use different output tags for any fresh investigation so original outputs remain preserved. The final command reuses the retained last finite state and repairs the stopping criterion. It is not an unchanged replay and does not establish a certified physical solution.

base_lib.py and rad.py are deterministic necessary numerical materializations recorded in PREPARATION.json. seed.json and INIT120.json are initialization, not accepted all-mode certificates. check_derivative.py reproduces the finite centered-difference diagnostic. summarize_runs.py reads existing output without rerunning the calculations. materialize.py produced req1 and must not be used to rewrite frozen submitted bytes after source preservation.

Current code evaluates the entire incident plane exactly in the model and with high-precision elementary series in arithmetic. Finite outgoing terms, quadrature, sampled trace checks and Newton stopping remain approximations. No interval error, infinite-tail correction, physical zero or original endpoint is inferred from reproduction.
