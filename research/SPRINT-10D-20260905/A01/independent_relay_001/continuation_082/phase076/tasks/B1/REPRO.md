# Reproduction and evidence limits

Run only the authorized installed interpreter:
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

From this generation workspace:
1. Execute phase_076/tasks/B1/cup_probe.py with argument scan, or refine 4.5, using its full results/c018_original/C018_NATIVE_LEAD_001 prefix.
2. Execute cup_newton.py for the preserved original capped Newton algorithm; add --repair for the backtracking repair.
3. The fixed-source refinement was executed by importing run from cup_probe and calling run(4.5,0.6,0.6/(2*sqrt(2)),0.6*log(2)/(2*sqrt(2)),N,M,eta) with (80,512,.2),(120,512,.2),(160,768,.2),(120,768,.28). fixed_source_refine.py reproduces those exact calls.
4. cup_probe_v1.py preserves the rejected original radius parameterization.

MFS uses continuous-ring Green kernels approximated by periodic trapezoidal quadrature, and a complex pivoted Gaussian elimination for collocation coefficients. Coefficients enforce the unit-plane boundary condition only at collocation nodes under that quadrature. The residual is sampled at 2N+1 separately located boundary points; it is NOT a supremum certificate. The plane-disk checks use20 radial points. The reported pivot ratio is a diagnostic, not a condition number.

Missing certification: rigorous geometry/source-coordinate intervals; ring-quadrature tails; linear solve error; continuous boundary residual; resolvent/Poisson operator bound taking residual to disk-trace error. None is silently inferred from grid agreement.

Native memory was initialized before reasoning. Own initial judgment was saved before the C081 scope/result and prior proofs. Exposure is HISTORY_AWARE, not pristine blind. Native arXiv searches returned off-target statements; no retrieved paper theorem is used as a proof premise. Raw preserved searches are SEARCH_RAW.json and CUP_SEARCH_RAW.json. The first sphere search is in the native tool transcript but was not separately copied before its rejection; no fabricated reconstruction is supplied.

No independent verifier was invoked by B1. This packet is a researched construction failure/conditional bridge, not a full original blueprint.
