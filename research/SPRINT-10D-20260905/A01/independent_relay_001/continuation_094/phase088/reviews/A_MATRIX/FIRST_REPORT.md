# C094 A_MATRIX independent nonauthor first report

**VERIFIED_IN_REVIEW — scoped base matrix, full infinite inverse, both compatibility columns, real controls, and Hilbert completion.**

**NOT_REVIEWED — original terminal counterpair, actual deformed propagation, nonlinear iteration, local-input SECTION, torus realization, and compact return.** No claim about those parts follows from the successful matrix checks.

## Binding and actual exposure

Role A_MATRIX; RH_MODE=AUDIT_RH. Requested gpt-6-astra/ultra, effective backend identity UNKNOWN. Frozen anchor metadata is `b4967d7ef36138eab49376563c45348ac0b0be41`; no Git operation was performed. The submitted proof hash exactly matches the supplied INPUT_BINDING. All reads were confined to this role's input/binding and the exact shared BOUNDARY; every new artifact is in this role's folder. No peers, old external reviews, old external certificate files, external verifier responses, Lean, services, configuration, package installation, or outside-workspace research were used.

| Input | SHA256 |
|---|---|
| ORIGINAL_PROBLEM.md | `842743f38b9623da11fbfd14577aced17d6bbc5c34be78e94111ab6fd5d26011` |
| SUBMITTED_STATEMENT_REQ1.md | `1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d` |
| SUBMITTED_PROOF_REQ1.md | `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f` |
| ERRATA.md | `bc34be4d2cee95cd101802604f3303ac28a59a60ce450866fd920bba235dfd4a` |
| INPUT_BINDING.json | `532156e89a4a4f6ac55651f191d837016ba88799ca0a6c16dfce3dde4ebce74f` |
| shared BOUNDARY.json | `a551b4807ce32739a9d08e2080e8be8f481eeb869d2996de1cf90ee31c19a031` |

EXPOSITION_ONLY — mandatory ERRATA process-verdict metadata was read but never used as evidence. This was not strict blindness. There was a disclosed protocol deviation: a truncated full-proof read and a subsequent bounded read exposed the displayed A formula and the author's mc/A/rhs code before independent assembly. A broad heading/formula search also displayed snippets of the numerical output embedded in the submitted proof. These exposures were not erased, and no assembly-first independence is claimed. The lead was promptly informed. The reconstruction uses a separately written polynomial recurrence and direct complex trace composition, was frozen before any code execution/comparison, and is judged by its recorded derivation and exact computation rather than a blindness claim. Full details are in EXPOSURE_LOG.json.

The frozen independent derivation hash is `c84102e988a4bcef7b6a6f804449fdf3bc39986ae855a420853f76adb9638e93`. The frozen independent source hash is `de055133fe1ddfd901d6c17b24b8d83439f055567b1057f2973c431e0c5bf514`.

## Reconstructed operator and loads

VERIFIED_IN_REVIEW — the exact physical inner trace and actual spherical outgoing propagation give

`F=g-gamma E(1+zeta M)h`,
`A h=Im[(alpha+beta conjugate(zeta)M) E(1+zeta M)h]`,
`r(g)=Im[(alpha+beta conjugate(zeta)M)g]/gamma`.

Expanding the composition gives every term of the submitted A, including the quadratic `(u^2+v^2) beta M ei M` with every intermediate degree. The two loads are exactly g=f and g=-if, where f is the full coefficient-one-plane mismatch. The auxiliary incidence contributes zero mismatch. The independent program builds M using the exact threefold mu recurrence, not the author's coefficient routine, and builds A by composing the complex trace factors, not by copying the expanded formula.

VERIFIED_IN_REVIEW — row0 is identically zero because Im E0=Im E3=0 and alpha E0=beta E3=-b^(-2). Both phase loads have zero row0 because f0=f3=0. This is an exact redundancy, not a tolerance decision. Original row r has bandwidth6; shifted row n has all possible columns n-3 through n+9.

VERIFIED_IN_REVIEW — the two fixed entire regular controls have mismatch `F_j=gamma zeta/(alpha v)P_j`, j=1,2. Their real projected loads are exactly P1,P2 and their compatibility vectors are -e1,-e2. The nonzero radial denominators were checked independently and also have the explicit positive phi1/phi2 formulas in the submitted text. Only the coefficients of these complex control fields are real. The sign convention used in the linear part of K8 agrees with C: d_j=(Ah-r)_j. This verifies that sign, not K8's nonlinear O(t^2) remainder.

VERIFIED_IN_REVIEW — for Y_l0=sqrt((2l+1)/(4pi))P_l, coefficients transform by sqrt(4pi/(2l+1)), and matrices by corresponding diagonal conjugation. The p=1/4 analytic Hilbert norm therefore has Legendre weight `(l+1)^(-1/2)` in its squared norm. The review retained that half-power. The all-mode theorem is axisymmetric; no inverse on arbitrary azimuthal m is claimed. The u=0 obstruction for arbitrary smooth real velocities uses separate SO(2) averaging, which is valid because the entire physical linear problem is axisymmetric.

## Directed computation and infinite completion

VERIFIED_IN_REVIEW — two fresh complete checks were executed, both with the installed interpreter and standard library only:

1. Independent polynomial/trace assembly, directed 110-digit intervals, exact-decimal rational preconditioners, full analytic tail, both full-infinite load solutions, and the three compatibility determinants. The uniform contraction bound on u in [0.08,0.09] is <0.351069. All finite-to-tail columns32..40 and all backward infinite-tail entries are included. The actual rational preconditioner entries are stored in INDEPENDENT_CERTIFICATE.json.
2. Exact extraction and replay of the author's embedded certificate source, only after independent assembly was frozen and executed. It reproduces its sharper uniform contraction <0.288140. Both compatibility columns and all three determinant intervals overlap the independently computed intervals. This second run is a source replay, not an additional independent author context.

The independent analytic reconstruction is given in INFINITE_TAIL_AND_HILBERT_AUDIT.md. Its rational constants are checked in ANALYTIC_RATIONAL_CHECKS.json. It proves, for every tail degree rather than only the computed degrees, the y recurrence bounds, regular Bessel bound, er ratios, imaginary superfactorial bound, nonzero D_n, and total tail off-diagonal bound <0.035965. In particular the backward entries use intermediate degrees at least n; they are controlled rather than omitted. A single Neumann argument then combines the finite rational core and the complete infinite block into a two-sided bounded inverse.

The exact-decimal approximate vectors have support0..200. Their full interval residual was checked through shifted row203, and every remaining row was bounded by the decreasing complete forcing tail G204<3.733e-64. The resulting supremum solution errors are <6.159e-64 at0, <1.770e-63 at0.08, and <2.820e-63 at0.09, for each column. Thus the following coarse bounds are rigorous consequences of full-infinite solutions:

| u | det C(u) enclosure |
|---|---|
| 0 | (111320,111322) |
| 0.08 | (53365,53367) |
| 0.09 | (-41184,-41181) |

The bounded solutions acquire superfactorial coefficient decay by their complete tail equations. The review checked the resulting entire velocities, cancellation of individual complex zeros in F/B using B#F=BF#, and genuine outgoing-series reconstruction. These give the physical scope of the base linear result; no nonlinear continuation is inferred from them.

VERIFIED_IN_REVIEW — the weighted Hilbert completion in R section2 follows from a separate Schur tail argument: after exponential/polynomial conjugation, forward coefficients remain small and backward coefficients remain superfactorially small. A sufficiently late tail has row sum<0.1, column sum<1.2, and l2 norm<sqrt(0.12)<1/2. Solving that weighted tail with the finite head supplied by the supremum inverse proves the asserted Hilbert isomorphism. This argument does not assume l-infinity invertibility implies l2 invertibility.

EXPOSITION_ONLY — six separate binary-float diagnostics reproduce absolute residual0.25 in five cases and0.125 in one. The largest row absolute scale is about3.88e15; componentwise scaled residuals range from9.83e-17 to1.43e-16. Those residuals therefore neither establish nor defeat the claimed certificate. No float result contributes to the interval conclusions. The exact rational analytic-constant check is a supplementary finite check, not a third full inverse run.

## Coverage, unsupported lines, and downstream effect

| Submitted dependency | Review label and scope |
|---|---|
| Module I C sections1–2: base, physical trace algebra, two loads, M, row0 | VERIFIED_IN_REVIEW |
| C sections3–5: radial tail, complete inverse, endpoint signs | VERIFIED_IN_REVIEW, analytic proof plus two actual full runs |
| C section6: base velocities and outgoing physical reconstruction | VERIFIED_IN_REVIEW |
| C/actual-source section6 and K1–K3: real controls and endpoint determinant input | VERIFIED_IN_REVIEW |
| R section2 and R4–R5: orthonormal conversion and Hilbert completion | VERIFIED_IN_REVIEW |
| K8 linear control-sign convention | VERIFIED_IN_REVIEW only for the displayed linear algebra |
| N actual exact-width PDE propagation; R's deformed perturbation hypotheses | NOT_REVIEWED; read for the matrix interface, not independently certified |
| J nonlinear analytic iteration; K's full nonlinear winding family | NOT_REVIEWED |
| Module II local-input SECTION | NOT_REVIEWED |
| Modules III–V and original terminal counterpair | NOT_REVIEWED |

No SPECIFIC_GAP or COUNTEREXAMPLE_TO_CLAIM was identified within the reviewed matrix/infinite-tail/Hilbert scope. There is consequently no first unsupported matrix line to report. This statement does not reclassify unreviewed assertions as supported.

The exact downstream boundary is R section3's assertion that the **actual deformed** operator R8, after its Q-dependent normalization, is a small bounded-operator perturbation of R5. Its hypotheses include N's actual exact-width outgoing propagation and analytic control of the actual normals at both walls, and J supplies the asserted uniform version needed by iteration. The matrix theorem verifies the base R5 input only. If any of those physical/analytic hypotheses fail, this lane's successful matrix check does not supply SECTION, and the terminal original-plane counterpair remains unsupported by this lane. No silent repair or terminal promotion is made.

## Reproducibility and preserved artifacts

Run, from this role's directory, using the already installed interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe independent_matrix_certificate.py`

then `author_embedded_replay.py`, `compare_and_scale.py`, and `analytic_rational_checks.py`. Each script writes only within this review folder. Preserve existing outputs when making any future run; this first packet's exact source, JSON, and stdout logs are bound by FIRST_REPORT_BINDING.json and CHECKSUMS.sha256. No actual verifier call occurred in this lane. The independent source and author source each completed one full check; no failed numerical run or guessed numerical output is omitted.

The sole path error was the initial mistaken literal `S/BOUNDARY.json` locator, corrected to the shared `continuation_094/BOUNDARY.json` after coordinator clarification. The error and all later execution scopes are preserved in RUNTIME_LOG.md. This first report is frozen before any peer report or external historical certificate is inspected.
