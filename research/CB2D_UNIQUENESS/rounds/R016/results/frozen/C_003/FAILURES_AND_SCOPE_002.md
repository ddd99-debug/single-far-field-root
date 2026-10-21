# C002 failures, reproducibility and scope

CHECKPOINT. All C001 files and its original checksum manifest are frozen.
All commands below ran locally under the existing permission profile.
There were no model/service calls, environment changes, Git/Goal actions,
or memory/search retries. Node is the existing executable. Paths below
are relative to this results directory.

1. `node event_tangent_002.js`: a complete-series derivative diagnostic at
   the circular source minimum. Its linear cancellation uses coefficient
   sum costs 2.59686/7.34424/29.96006. The derived strain estimate 3.41006
   greatly exceeds the old sufficient .004 complement budget. Failure:
   Jacobian rank is not an executable source-zero step. Output and raw
   return are event_tangent_output_002.json and event_tangent_raw_002.log.

2. `node event_forward_002.js N scan 4`, N=24,40,56: real outer wall
   r=b-t cos4theta, with the actual original Dirichlet plane recomputed by
   outgoing Hankel least squares. These are guided amplitude samples of
   the event candidate, not radius scans. Failure: boundary errors at
   t≈1--1.5 are too large for its source minima. All three complete outputs
   and raw returns are retained. Sampled low q and sampled winding from
   these runs are not used as event evidence.

3. `node event_nystrom_002.js 128 scan 4`: replaced the inadequate forward
   representation with the complete combined single-layer normal equation,
   discretized by logarithmic product integration. No certified inverse
   or quadrature bound. The improved convergence is discovery only.

4. `node event_nystrom_002.js 192 newton 4 1.6 .31` and
   `node event_nystrom_002.js 256 newton 4 1.603939303 .306698093`:
   candidate symmetric source-zero location. Failure of certification:
   Newton residual is for the discrete source; its C0 physical error is
   not enclosed. The full grid source minimum near the root need not be
   near zero because the actual zero's wall location is off grid.

5. `node event_unfolding_002.js N .05`, N=192,256: source zero splitting
   under eta sin3theta, and computed 0-to-1-to-0 full-wall winding.
   The outer geometry is actual and legal; no exact locked inner geometry
   for eta=.05 is supplied. The two resolutions are a convergence check,
   not a full-spectrum certificate or validated winding theorem.

6. `node event_shell_002.js N`, N=31,63: finite odd-angular Schur solve
   on the symmetric shell. Failure is decisive: at the source-event
   amplitude the wall defect increases from .2003835 to 5.3559734, although
   the scalar root and radius look stable. These finite matrices cannot
   supply the kernel normals, Gram projection, actual A(t), or an exact
   rank-two claim. The entire raw outputs retain every coefficient,
   normalization, scalar history and sampled defect. No third degree was
   tried after this failure.

7. `node event_checks_002.js`: independent circle-series comparison,
   nine event-rectangle samples, source-event unfolding derivative,
   recomputation of complete physical far-field formula for two explicitly
   declared UNLOCKED inner circles, and floating previews of geometric
   bounds. Missing between-sample, inverse and tail bounds remain missing.
   None of these tests provides (7.1) in PERSONAL_CONSTRUCTION_002.md.

8. `node rational_budget_002.js`: exact BigInt rational cross-products
   for the variational/geometry bounds, conditional on the explicitly
   inherited brackets for b and pi. This is distinct from all floating
   discovery files. It proves inequalities in the author argument;
   independent proof acceptance is still required.

The combined-layer routine was generalized to accept eta after its first
eta=0 runs. The default eta=0 behavior and filenames remain reproducible;
the original eta=0 logs were preserved. C001's source_probe_001.js is
imported as a read-only numerical library; its standalone output routine
is not invoked. The original manifest is rechecked by package_build_002.js.

The first unpaid arrow is the uniform ACTUAL source bound (7.1). Full NN
cluster isolation and quantitative three-real inner compensation are
additional later obligations for a locked symmetry-breaking branch.
No finite-source projection residual, near-root or terminal candidate was
certified. Body/lift terms from the failed shell solve remain nonzero and
unbounded, and all far-field source/quad/tail errors remain explicit.
