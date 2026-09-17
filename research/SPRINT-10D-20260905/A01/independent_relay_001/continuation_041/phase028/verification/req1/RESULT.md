# Verification result

Terminal verdict: **PROVED**

Native verification verdict: **correct**

Run: 20260917T113622Z_5f406e8ac92a  
RH_MODE: AUDIT_RH  
Scope: the submitted conditional theorem, “Inner-boundary control recovers outer physical compactness.”

The proof passes the strict verification rule: no critical errors and no gaps were identified. This result does not assert existence of an approaching physical sequence or resolve the original mathematical problem.

## Statement and hypotheses

The exact submitted statement and proof are retained in the existing, unmodified prompt.md. The theorem fixes the original physical frequency k>0, direction d, and coefficient-one plane p. It assumes actual nested whole-wall same-data pairs for entire axisymmetric incidences converging to p after the stipulated normalization, together with real-symmetric holomorphic annular maps, a fixed complex collar, uniform first and second derivative upper bounds, and a lower chord bound only on the inner circle.

Under these hypotheses, the proof establishes a subsequential modulus in (0,1), holomorphic compactness near the closed annulus, injectivity and a nonzero derivative on the entire closed annulus, outer Jordan regularity with exactly two regular poles, a uniform whole-annulus lower chord bound, and distinct limiting analytic obstacles sharing the same nonzero outgoing scattered field for p.

## Sequential verification

The complete step records are in statement_checks.jsonl, in the submitted order.

| Location | Verification |
| --- | --- |
| Section 0 | The coordinate choice, physical scale, meridian interpretation, nesting and dependency boundary agree with the statement. |
| Section 1: layers | The weak kernel singularities give compactness on continuous densities. The regularity bootstrap provides the traces used in the nullspace argument. The exterior value jump and single-layer normal jump have the stated signs. |
| Section 1: inverse | When the exterior potential vanishes, the interior traces satisfy V^-=-mu and partial_nu V^-=i V^-. The imaginary Green identity forces mu=0. Compactness gives invertibility. Exterior uniqueness uses the complete outgoing expansion. |
| Section 1: continuity | Pullback under C2-close embeddings gives operator-norm convergence. Inverse convergence and observation-kernel differentiation give convergence of the actual scattered fields. |
| Section 1: scaling | The two scaled potential kernels contribute epsilon^2 and epsilon. Coupling 1 in scaled coordinates becomes physical coupling 1/epsilon, yielding the actual O(epsilon) scattered field away from the center. |
| Section 2: thin shell | The shell field is a nonzero H0^1 eigenfield. The Fourier calculation gives volume at least 3 pi^2/(2 sqrt(2) k^3); the meridian Jacobian gives the stated upper bound and excludes Q approaching 1. |
| Section 2: small inner wall | The derivative lower bound, holomorphic Taylor remainder, Laurent decay and polar divided differences give a full C2 sphere perturbation after scaling, including both poles. The actual scattered-field estimate then contradicts a whole outer zero trace for a limiting plane. |
| Section 2: limit | Normal-family compactness, the limiting inner chord bound, pole regularity and Rouche root counting give a regular inner wall and interior univalence. |
| Section 3 | An outer/inner contact would create two interior preimages through the inner local inverse. The resulting positive separation permits actual-field convergence near all prospective outer points and passage of their zero traces. |
| Section 4 | The off-axis leading jet is a planar harmonic polynomial with simple angular zeros. The analytic implicit function theorem gives all local branches, with distinct tangents. On the axis, the displayed recurrence forces a nonzero axial coefficient and forbids an axial leading tangent of a zero arc. |
| Section 5 | Positivity excludes critical extra axis contacts; the remaining regular axial tangencies contradict the nodal argument. Boundary-side univalence bounds the local degree by two, and the axial argument excludes degree two at the two real endpoints. |
| Section 6 | Analytic straightening gives the regular and quadratic-fold local alternatives. Interior univalence restricts their overlaps. The resulting compact connected one-manifold has winding one, so it is a Jordan curve; the covering degree then forces a single regular parametrization. |
| Section 7 | Boundary/interior overlap is excluded by local open images. The positive derivative minimum and compactness give the uniform difference quotient on the moving closed annuli. Revolving the limit produces the stated distinct admissible obstacles and actual common outgoing field. |
| Section 8 | The spherical-integral density, derivative bound and exact translation/far-field factors are consistent. The phase variable chi has its usual real-phase meaning in the stated auxiliary incidence. Arbitrary real axial shifts do not enlarge its density norm. |
| Section 9 | The test family is geometrically admissible before the endpoint and retains the inner lower chord bound. Its limiting non-retracing cusp is incompatible with the actual limiting field. |
| Section 10 and final theorem | The conclusion is conditional and does not import a historical verdict, uninspected WEB object, unsubmitted derivation, or hidden formal axiom. |

Two supporting reviewers separately checked Sections 0--3 and Sections 4--9. The verifier independently reconstructed the deductions; agreement between reviewers is not mathematical evidence.

## Dependencies and reference verification

The mathematical dependencies are the supplied layer, energy, compactness, local nodal and winding arguments, together with the elementary analysis and topology used in those arguments. The dependency graph is in DEPENDENCY_GRAPH.mmd.

The required arXiv theorem search was performed first. Its five results concerned different inverse problems and were rejected as nonmatches. The web fallback located the full [author-hosted Stefanov--Uhlmann paper](https://www.math.purdue.edu/~stefanop/publications/obst.pdf). Its sound-soft obstacle definitions, unit-ball-volume constant, fixed-plane data, small-volume hypothesis, and filled common-exterior construction agree with the comparison in Section 10. That paper is not a carrying theorem for the new implication. The submitted Fourier proof supplies the volume estimate actually used.

The reference details and retrieval limitation on the AMS page are retained in reference_checks.jsonl. The accessible primary paper was sufficient to verify the comparison.

## Exact computation and reproduction

The submitted cusp.py was executed with the already installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260917T113622Z_5f406e8ac92a/run_diagnostic.py'

The wrapper runs the submitted source, preserves its raw stdout and stderr, and compares all nine exact rational coefficient rows with the submitted output. Every row and the determinant 4/3 agree. The source, wrapper, raw logs, generated cusp.json and diagnostic_run.json are included.

This computation verifies only the finite Taylor diagnostic. The geometric inequalities and physical exclusion rest on the analytic proof. No physical pair is numerically or formally constructed.

## First unsupported line and limitations

First unsupported or false line within the submitted conditional proof: **none identified**.

The single first open original-project arrow is:

**Construct an actual t_n -> 1 same-data physical sequence satisfying the fixed complex collar, derivative upper bounds, and inner-circle chord bound.**

The absence of that construction is outside the theorem's conditional conclusion. No original claim status, canonical project file, Git branch, device routing, or Goal status was changed. No runtime or package was installed. No Lean or Horizon formal proof is asserted.

## Artifacts

- verification.json: validated native output, written with write_verification_output.
- STATE_DELTA.json: scoped local result and explicit absence of canonical promotion.
- statement_checks.jsonl, reference_checks.jsonl, verification_reports.jsonl, failed_checks.jsonl, events.jsonl: run-memory snapshots.
- CHECKSUMS.sha256: immutable output and input-packet hashes.

The existing log.md is the live native transcript and is left unmodified. It is excluded from the immutable checksum list because the runtime can continue appending to it after this verifier writes its artifacts.
