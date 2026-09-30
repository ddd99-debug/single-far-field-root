# Reproducing the exact C089 scoped evidence

Use only the already installed interpreter. No numpy, package installation, external solver, new service or model call is required for the certificate arithmetic. Keep all frozen evidence unchanged: reproduce in a new copy of the relevant source/data tree INSIDE this workspace. Do not rerun a native verifier merely to reproduce integer arithmetic.

The exact mathematical inputs, complete code and actual executed outputs are all embedded in SUBMITTED_PROOF_REQ1.md. REQ1_INPUT_BINDING.json binds its exact UTF8 bytes and the exact request strings. The module copies under submission_001_inputs are verbatim. Hashes identify bytes; they do not replace the complete proof.

## Module A

For original retained endpoints0..4, tasks/A2/reproduce_wall.py takes the case index0..4 as its command-line argument and reads FROZEN_ENDPOINTS.json; reproduce_norms.py and reproduce_aggregate.py supply full-angular norms and physical aggregation. For retained endpoints4..6, use RETAINED_FROZEN_ENDPOINTS.json with RETAINED_reproduce_wall.py case indices0..2, then RETAINED_reproduce_norms.py and RETAINED_reproduce_aggregate.py. The local indices0,1,2 here mean global endpoints4,5,6. P512 arithmetic repairs a previously unusable P256 enclosure without changing exact trial coefficients. Independent replay and exact field bindings are in reviews/ANALYSIS and reviews/PHYSICS.

## Module B

Use the compact MINIMAL_WIDTH4_INPUT.json and the matching minimal_width4_interval_jets.py/angular_arithmetic.py. Run minimal_width4_geometry.py, minimal_width4_derivative_certificate.py, minimal_width4_endpoint_norms.py, minimal_width4_directional_norm_certificate.py, then minimal_width4_physical_enclosures.py, minimal_width4_optical_consistency.py and minimal_width4_angular_bounds.py. Preserve the tasks/A1 and tasks/A2 relative layout because physical aggregation reads the two exact current/new primal wall certificates. All needed wall certificates and their producers are embedded in Modules A/B. The1218 exact scalar lexical binding check is separate from physical certification; its pass does not by itself certify a PDE.

## Module C

Use tasks/A3 ADJOINT_PROBE.json, interval_primitives.py, adjoint_certificate.py, tail_inequalities.py, decimal_binding_check.py and freeze_bounds.py in that order as appropriate. The full1024-cell real-wall source replay is intentionally more costly than the final exact Fraction aggregation. The independent analyst completed its own full replay. Pole analyticity is supplied by the solid-harmonic proof, not an analytic square-root chart.

## Modules D/E

D is an analytic complete proof; HIGH_FREQUENCY_TEST.json is not a premise. E uses the minimal exact geometry fixture and escape_angular_certificate.py in angular_repro. Its13-cell certificate is exact rational arithmetic; both reviewers independently reconstructed the root signs/energy return. The full producer/data/output are embedded in ANGULAR_COMPLETE_PACKET.md and Module E.

Exact numerators and directed rational comparisons carry all inequalities. Printed floating decimals, collocation, holdouts, solver residuals, reviewer votes and missing errors are not proof premises. Runtime elapsed fields need not match. Compare all mathematical integers and the exact input binding; do not modify an old output to obtain a byte match.

Formalization was not run. Native fresh verification is separately recorded in actual req/resp files and return binding when it finishes; no private transcript or unexposed proof echo is available.
