# Independent verification result

Run: 20260908T170436Z_89dd6391325e  
Terminal verdict: AUDIT_FAILED  
Verification JSON verdict: wrong  
RH_MODE: AUDIT_RH  
Model and mathematical helper: gpt-6-astra / ultra  
History visibility: supplied root proof packet and current isolated verifier workspace. No previous verdict was used.

## Adjudication

The strict full-text audit detects one gap: Section 6's final paragraph calls differentiated tangential rank conditions and physical phase transport generally equivalent. Its reverse implication needs an injective phase Jacobian or another argument eliminating its kernel. Only the exhibited nonsingular case supplies that hypothesis.

This finding does not refute the central results. All displayed constants in Sections 2–6 were independently rederived, and the local Nash projection, physical transport mismatch, isolated meridional zero, local circle, and Section 7 proposition pass the scoped mathematical audit. There are zero critical errors and one gap. Acceptance of the unchanged full markdown is withheld under the required zero-gap rule.

## Hypotheses and frozen scope

The original incident direction is interpreted in the standard Helmholtz sense, d in S^2, with fixed k>0. No frequency or direction is changed. The use of I-dd^T and the equation for the incident Helmholtz plane both require that convention. Section 7 itself only needs real d nonzero. A standalone version should explicitly repeat the original unit-direction convention; it is not a license to quantify over arbitrary vectors, especially d=0.

The construction is in R^3, with unit e perpendicular to d, three distinct real collinear centers, fixed nonzero complex coefficients, and positive distances in a neighborhood of x*. Section 7 allows any finite real-center configuration and any nonzero fixed complex coefficients, away from all centers. Its patch is embedded, two-dimensional, real analytic, and algebraically parametrized.

No conclusion about an arbitrary C1 zero surface, a complete enclosing smooth zero boundary, all zero surfaces elsewhere of the exhibited field, or the original inverse-obstacle problem is promoted. No formal proof or Lean axiom audit is claimed.

## Sequential findings and computations

### Section 2: actual field

The source amplitudes k*c_j*exp(i*R_j^0) are
(-25+5i)/4, (9-3i)/2, (-25+5i)/4.
The distances at the specified point are (5,3,5), giving
w=((-5+i)/4,(3-i)/2,(-5+i)/4).

The field value is zero. The radial derivative law gives
u'=(-13i/10,5i/3,-13i/10).
Combining these values with distance gradients
(3/5,4/5),(1,0),(3/5,-4/5) yields
(U_rho,U_z)=(8i/75,i).
Thus the real differential has rank exactly one. Axial symmetry supplies the zero angular derivative. The fixed-k scaling of physical first and second coordinate derivatives is k and k^2, respectively.

Each monopole solves the Helmholtz equation away from its center and obeys the outgoing radiation law; the incident plane solves it for the original unit d. Coefficients are nonzero and the centers remain distinct for every allowed k.

### Section 3: exact meaning of the relaxation

The actual ratios have phase R_j-R_j^0-z. Their squared-modulus constants are
(325/8,45/2,325/8).
The real Cayley parametrization is locally bijective on each modulus circle and its components are Nash.

For actual ratios, the formal G columns equal e^(-iz) times the actual derivative columns. Therefore the zero equations and the rank determinant match the physical pointwise conditions. For a varying free phase lift, those G columns are prescribed outgoing first jets, not derivatives of the lifted function. This distinction is essential and is correctly made in the proof.

### Section 4: locally open feasible projection

The exact phase matrix is

    [-1/4          1/2        -1/4]
    [-5/4          3/2        -5/4]
    [-2509/3750    5/3        -3341/3750]

Its determinant is -104/1875. The Cayley matrix is twice this matrix and its determinant is -832/1875.

The analytic implicit function theorem yields a unique local analytic graph over an open meridional rectangle. Small semialgebraic boxes can be chosen inside its existence and uniqueness neighborhoods. The graph is the zero set of the Nash constraints there, hence semialgebraic; componentwise projection and the analytic semialgebraic graph criterion make the phase branch Nash. Composing with the local Nash spatial coordinates and leaving the angle free gives an open three-dimensional feasible projection. No locally nontrivial Nash hypersurface equation can be forced on that projection.

The graph criterion is exactly the relevant implication of [Ishikawa–Yamashita, Lemma 2.2](https://arxiv.org/pdf/1509.08261), printed page 4. Its semialgebraic-open-domain hypothesis is met by the small coordinate boxes.

### Section 5: actual local zero set

The equation Im U=0 is locally z=psi(rho), with psi'(3)=-8/75. Since Re grad U=0, its restricted second derivative has no acceleration term.

Independent full-Hessian recomputation gives

    Re Hess U = diag(-3/5,3/5)
    Im Hess U = diag(-4216/5625,4016/5625)

For T=(1,-8/75), the restricted real second derivative is -5561/9375.
Thus the restricted real part has a double isolated zero:
f(rho)=(rho-3)^2*q(rho), with q(3) nonzero.
The common zero is locally rho=3,z=0; axial symmetry gives the circle, or its arc in an ambient local chart. An embedded two-dimensional zero patch through that point would be locally open in the regular imaginary-zero surface, contradicting this isolated meridional zero.

### Section 6: physical transport and the exact discrepancy

Physical transport is
dv_j/v_j=(i-1/R_j)dR_j-i dz.
The physical Cayley derivatives along T are
(233/750,83/150,99/250).
The actual tangential derivative of the rank determinant is 5561/9375.

In addition to checking the supplied difference formula, the independent script holds the Cayley phases fixed and differentiates F directly, obtaining

    D_T^fixed F = (-1/5,8/75,-91363/703125).

Solving the implicit derivative equation gives

    D_T t_alg = (-320147/312000,83/150,180209/104000).

Subtracting this from the physical derivative gives exactly

    D_T t_act - D_T t_alg = (5561/4160,0,-5561/4160).

Every numbered identity (6.1)–(6.6) passes.

The first unsupported implication occurs immediately afterward, in the unqualified general equivalence sentence. Let tau be a feasible lift and p_T the physical phase velocity on a formal zero tangent. The chain rule gives

    J_t (p_T-D_T tau) = (0,0,D_T^phys F3).

When differentiated rank vanishes, only membership in ker J_t follows. Equality of physical and lifted velocities needs injectivity. That is proved at the displayed example, but is not proved for arbitrary singular branches.

This is classified as missing justification, not as a demonstrated false central theorem. A precise repair is:
"One must impose differentiated rank conditions and verify phase-transport compatibility. On a feasible lift with injective phase Jacobian, the differentiated zero and rank conditions imply phase transport; the displayed branch has this property."

### Section 7: finite-center exclusion of a Nash zero patch

The finite-sum exponential independence proof is valid independently of the numerical example:

1. For finitely many nonconstant phase differences and nonzero coefficients, a generic complex line can preserve all of them. One may choose a regular basepoint and a direction outside finitely many exceptional algebraic sets.
2. All restricted algebraic functions lie in a finite extension of C(t). Its connected compact normalization is a common curve on which they are meromorphic.
3. Choose a minimal nonzero relation and divide by its final term. Differentiation removes the constant term. Derivatives of algebraic functions remain algebraic, so minimality forces db_j/b_j=-dg_j.
4. These local differential identities extend as meromorphic identities. A pole of a nonconstant g_j makes dg_j have order at least two; db_j/b_j has at most a simple pole. This contradiction proves independence of distinct constant-difference phase classes.
5. A Nash surface chart complexifies locally, as do the positive nonzero distance branches and their reciprocals. A real-open vanishing identity extends holomorphically.
6. The incident phase class cannot be empty, since its coefficient is 1. It gives exactly r_j-z=b_j with real constants b_j and the coefficient relation in (7.2).
7. The resulting rational function of an independent variable tends to 1 at infinity. If z were nonconstant, its continuous real image on the connected chart would contain an interval, forcing that nonzero rational function to vanish identically.
8. Consequently z and at least one positive r_j are constant. For nonzero d, the resulting plane–sphere intersection has dimension at most one, contradicting an embedded two-dimensional chart.

The background [Huang–Yuan Lemma 2.2](https://arxiv.org/pdf/1410.3556), printed page 5, concerns a single exponential equal to a product of real powers of holomorphic Nash functions. The source uses algebraic continuation and Puiseux growth at a pole. It is not itself the finite-sum independence assertion. The packet's minimal-relation and logarithmic-differential argument supplies that assertion and has been independently checked.

### Section 8: boundary of evidence

The proof's stated mathematical scope limitations are correct. Past operational statements are not mathematical evidence and were not independently audited. No prior certificate or prior model verdict was used to establish an analytic conclusion.

## Dependencies

The accepted scoped deductions use exact rational arithmetic; elementary outgoing Helmholtz derivative formulas; the analytic implicit function theorem; semialgebraic projection and the Nash graph criterion; local Taylor factorization; the identity theorem; standard normalization of a one-variable algebraic function field; and elementary pole-order and plane–sphere dimension arguments.

All external paper citations were first queried with search_arxiv_theorems. Both exact lemmas matched. Their original PDFs were then read to verify definitions, hypotheses, and actual scope. Source matches do not replace the locally supplied finite-sum argument.

## First open arrow

General vanishing differentiated zero/rank constraints -> phase-transport equality on a possibly singular phase branch.

The missing step is eliminating the kernel of D_tF. The full-text repair may instead remove that general implication; no new mathematical result is needed to preserve the central scoped claims.

## Reproducibility and artifacts

Run from this verification workspace:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T170436Z_89dd6391325e/independent_exact_check.py'

The interpreter is the existing Python 3.12.14. Only the standard library is used. Raw successful output is INDEPENDENT_CERTIFICATE_OUTPUT.json. The script derives source values, modulus constants, first and second jets, phase matrices, and both phase velocities using exact fractions.

An initial auditor implementation omitted complex-by-rational division support. Its source and error are preserved as independent_exact_check_v1.py and INDEPENDENT_CERTIFICATE_ATTEMPT1.txt. The corrected script groups the rational scalar before multiplication. This was an implementation error in the auditor's new script, not a failed mathematical assertion in the submitted proof.

AUDIT_DETAILS.json contains the statement-by-statement records, reference checks, and the single failed check. Memory channels also retain these records. verification.json is the schema-validated final machine output. STATE_DELTA.json is a local proposed audit delta only; it does not edit authoritative control state.

No installs, runtime replacements, Device B actions, branch changes, publication, canonical-state edits, or Goal operations were performed.

