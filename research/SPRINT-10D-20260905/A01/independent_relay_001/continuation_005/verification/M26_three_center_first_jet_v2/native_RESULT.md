# Independent verification result

Run: 20260908T172415Z_3cb625146bcf

Terminal verdict: **PROVED**, restricted to the supplied V2 statement.
Native verification verdict: **correct**.
Critical errors: **0**. Gaps: **0**.

RH_MODE = AUDIT_RH.
Allowed history visibility: the complete user-supplied V2 proof and certificate, this workspace's verification instructions and tools, and the two directly cited primary manuscripts. Earlier verdicts and project history are not premises.
Model policy: gpt-6-astra / ultra, as specified in the existing local configuration and inherited by bounded reviewers.

## The theorem being audited

For every original fixed k > 0 and unit d in S^2, the specified three distinct real collinear centers and fixed nonzero coefficients give an outgoing Helmholtz correction to the coefficient-one incident plane. The independent-phase algebraic system imposing zero value, real differential rank at most one, and fixed source moduli has a locally unique Nash phase lift over an open spatial neighborhood. It therefore imposes no nontrivial local Nash hypersurface constraint on that neighborhood. At the specified actual physical zero, the meridional common zero is isolated and the ambient local zero set is the circle or its local arc. The physical and feasible phase velocities differ exactly as stated. Separately, no finite real-center monopole sum with that incident plane vanishes on an embedded Nash two-dimensional patch away from its centers.

## Hypotheses, dependencies and evidence boundary

The local construction uses k > 0, |d| = |e| = 1, d dot e = 0, center heights (-4,0,4), and the exact prescribed coefficients. Positive distances and rho = 3 keep all coordinates and denominators regular. The finite-center proposition uses a finite number of real centers, nonzero incident coefficient, a nonzero direction, and an embedded Nash chart avoiding the centers. The stronger unit-direction condition also ensures the fixed incident field is Helmholtz at frequency k.

Proof dependencies are differentiation of the explicit field, real and analytic implicit function theorems, Nash closure and graph characterization, algebraic-function compactification in one variable, minimal-relation differentiation, meromorphic pole orders, and plane–sphere geometry. They are reconstructed below. The finite exponential-independence statement is proved in the packet; it is not imported as a stronger version of Huang–Yuan's single-exponential lemma.

The exact Fraction rerun and independent degree-two Taylor calculation both pass. They support arithmetic claims; the analytic and geometric conclusions are verified by their separate arguments. No numerical approximation, consensus, prior author-side acceptance, hidden axiom or global project claim is used.

## Sequential statement checks

### 1. Statement and Section 1: hypotheses and scope

1. The fixed target is k>0, d in S^2, coefficient-one incident plane and real centers; audit concerns the supplied V2 local certificate and finite-center Nash-patch exclusion only.
2. For Sections 2–6 centers are distinct collinear points parallel to d and coefficients are specified; Section 7 allows arbitrary finite real-center geometry.
3. Neither arbitrary-C1 patch extraction nor a global smooth zero-boundary theorem is a premise or a claimed conclusion. V1 and prior approvals are not used as evidence.

Finding: no critical error or gap.

### 2. Section 2, equations (2.1)–(2.5): field and base values

1. A unit e perpendicular to unit d exists. For k>0 the three centers -4d/k,0,4d/k are real and distinct, and x*=3e/k is away from all centers.
2. Physical distances equal R_j/k, so the dimensionless coefficients are k*c_j. Substitution cancels e^{-5i}, e^{-3i} against outgoing phases and gives w_1=w_3=(-5+i)/4, w_2=(3-i)/2.
3. The coefficients are nonzero. The plane solves (Delta+k^2)u=0 because |d|=1; each e^{ik|x-a|}/|x-a| solves it away from a and is outgoing for k>0.
4. The center alignment gives axial symmetry, with R=(5,3,5) at (rho,z)=(3,0).

Dependencies: k>0; |d|=|e|=1; d dot e=0.

Finding: no critical error or gap.

### 3. Section 2, equations (2.6)–(2.9): exact zero and rank

1. Differentiating alpha*e^{iR}/R gives u'=(i-1/R)u.
2. The outer u' values are -13i/10 and the middle value is 5i/3. Distance gradients are (3/5,4/5),(1,0),(3/5,-4/5).
3. 1+2*(-5+i)/4+(3-i)/2=0. The radial derivative is 2*(3/5)*(-13i/10)+5i/3=8i/75; the two axial source derivatives cancel and the incident derivative is i.
4. Both derivatives are purely imaginary and U_z is nonzero, so real differential rank is exactly one. Azimuthal derivatives vanish. The spatial coordinate differential contributes a factor k.

Dependencies: Section 2 base values; rho=3>0.

Finding: no critical error or gap.

### 4. Section 3, equations (3.1)–(3.3): physical ratios and independent phase variables

1. Dividing actual source values by e^{iz} yields (R_j^0*w_j/R_j)*exp(i(R_j-R_j^0-z)).
2. Since |w_outer|^2=13/8 and |w_middle|^2=5/2, fixed numerator squared moduli are 25*(13/8)=325/8 and 9*(5/2)=45/2.
3. For real t, (1+it)/(1-it) has unit modulus, is regular at t=0, and equals exp(2i arctan t). It parametrizes the local phase circle exactly.
4. Positive square roots R_j and the rational real/imaginary Cayley components are analytic and semialgebraic near the base point, hence Nash.

Dependencies: Sections 2.4–2.5; R_j>0.

Finding: no critical error or gap.

### 5. Section 3, equations (3.4)–(3.5): first-jet relaxation

1. For the actual ratios the outgoing derivative law gives G_rho=e^{-iz}*U_rho and G_z=e^{-iz}*U_z at every point.
2. Multiplication by the nonzero incident phase is an invertible real map on C and preserves real rank. For two complex meridional columns, real rank <=1 is equivalent to Im(G_rho*conj(G_z))=0.
3. All ambient columns are generated by radial and axial columns because of axisymmetry. The zero equations and this one rank equation therefore capture the stated pointwise conditions.
4. G_z=i at the base point and remains nonzero after shrinking the neighborhood, giving feasible rank exactly one.
5. The proof explicitly treats G as prescribed jets. It never identifies them with derivatives of a spatially varying arbitrary feasible lift.

Dependencies: Section 2 rank values; axial symmetry; nonvanishing incident exponential.

Finding: no critical error or gap.

### 6. Section 4, equations (4.1)–(4.2): phase Jacobian

1. A phase derivative at the base point gives i*w_j; its real and imaginary parts give the first two rows (-1/4,1/2,-1/4) and (-5/4,3/2,-5/4).
2. For outer sources d_phi G=(39/50,+/-26/25); for the middle source it is (-5/3,0).
3. At G_rho=8i/75 and G_z=i, dF3=-Re(dG_rho)+(8/75)Re(dG_z), producing (-2509/3750,5/3,-3341/3750).
4. The exact determinant is -104/1875. Since dphi/dt=2 at t=0, J_t=2J_phi and its determinant is 8 times as large, namely -832/1875.

Dependencies: Section 2 derivatives; Section 3 F definition.

Finding: no critical error or gap.

### 7. Section 4: Nash implicit branch and open spatial projection

1. F(base,0)=0 and D_tF is invertible, so the analytic implicit function theorem gives a locally unique analytic t(rho,z) for every point of an open meridional neighborhood.
2. Choose sufficiently small semialgebraic product boxes within the implicit-function neighborhood with the branch taking values in the phase box. There the graph is exactly F^{-1}(0), so it is semialgebraic because F is Nash.
3. Analytic plus semialgebraic graph gives Nash components; the external graph criterion was independently confirmed in Ishikawa–Yamashita Lemma 2.2.
4. Near x*, rho>0, cylindrical coordinates are regular locally and theta is unconstrained. Thus the feasible projection includes an open ambient three-dimensional neighborhood.
5. Any Nash analytic expression H forced to vanish on all such feasible spatial points vanishes on that open neighborhood. Consequently it is locally the zero function and cannot define a nontrivial local hypersurface constraint.

Dependencies: invertibility in (4.2); analytic implicit function theorem; analytic-semialgebraic Nash criterion (source checked).

Finding: no critical error or gap.

### 8. Section 5, equations (5.1)–(5.2): imaginary zero surface and Hessian

1. The imaginary gradient is (8/75,1), so the implicit function theorem gives a unique real analytic z=psi(rho), with psi(3)=0 and psi'(3)=-8/75.
2. Any embedded two-dimensional zero patch through x* lies in this regular imaginary zero surface and is locally open there: its tangent injection between equal dimensions is an isomorphism.
3. Differentiating u' gives u''=(-1-2i/R+2/R^2)u. The real parts are 5/4 for each outer source and -3/2 for the middle.
4. Each u' is purely imaginary at the base point, so u' Hess(R) contributes zero to the real Hessian. Summing Re(u'') grad(R) grad(R)^T and the incident diag(0,-1) gives diag(-3/5,3/5).

Dependencies: Section 2 gradients; rho>0 and away from centers.

Finding: no critical error or gap.

### 9. Section 5, equation (5.3): isolated meridional zero and local zero circle

1. For g(rho)=Re U(rho,psi(rho)), g(3)=g'(3)=0. The zero real gradient removes the acceleration term in the second derivative.
2. T=(1,-8/75) gives g''(3)=(-3/5)+(3/5)*(64/5625)=-5561/9375, which is nonzero.
3. Analyticity gives g(rho)=(rho-3)^2*h(rho) with h(3)=g''(3)/2 !=0, so rho=3 is its only sufficiently near zero.
4. The imaginary zero graph then forces z=0. Rotational symmetry makes the actual zero set in a small tubular neighborhood exactly the circle rho=3,z=0, or an arc in a local ambient neighborhood.
5. The corresponding physical second directional derivative scales by k^2. This excludes a surface through this point only; it asserts no global exclusion for the same field.

Dependencies: Section 5 IFT graph and real Hessian.

Finding: no critical error or gap.

### 10. Section 6, equations (6.1)–(6.6): exact physical/feasible mismatch

1. Logarithmic differentiation of the nonzero physical ratio gives dv=[(i-1/R)dR-i dz]v. Its relative phase increment is dR-dz, so t_act=tan((R-R0-z)/2).
2. At the base tangent T the Cayley velocities are (233/750,83/150,99/250).
3. The residual Im(U_rho*conj(U_z)) equals Im(G_rho*conj(G_z)), since the incident factor has modulus one. Its actual tangent derivative is -Re U_rhoT+(8/75)Re U_zT = -T^T Re Hess(U) T =5561/9375.
4. Along T, actual derivatives of both zero equations vanish because U=0 and D_TU=0. Subtracting the identity derivative on the feasible lift gives J_t*(D_Tt_act-D_Tt_alg)=(0,0,5561/9375).
5. The invertible rational system has solution (5561/4160,0,-5561/4160), verified by the antisymmetric outer columns. Thus the feasible lift fails actual phase transport even along the necessary zero tangent.

Dependencies: Section 4 invertibility; Section 5 Hessian; exact physical ratio (3.1).

Finding: no critical error or gap.

### 11. Section 6: corrected differentiated-feasibility kernel statement

1. For any differentiable feasible lift tau, the chain rule gives D_xF[T]+J*D_Ttau=0.
2. The prescribed physical Cayley velocity is p_T,j=(1+tau_j^2)*(D_TR_j-D_Tz)/2; this includes the Cayley derivative and the outgoing relative phase law.
3. Defining D_phys F=D_xF[T]+J*p_T yields exactly D_phys F=J*(p_T-D_Ttau).
4. Vanishing differentiated constraints therefore implies only membership in ker J in general. If J is injective, it is equivalent to p_T=D_Ttau, and the reverse implication needs no injectivity.
5. At the exhibited base point J is invertible by (4.2), and it remains invertible nearby by continuity. No unjustified equivalence is claimed at arbitrary singular branches.

Dependencies: chain rule; nonvanishing R; Cayley phase parametrization.

Finding: no critical error or gap.

### 12. Section 7: finite Nash-exponential independence, generic line and compact curve

1. Consider finitely many representatives of distinct classes modulo constant differences and a nontrivial algebraic-coefficient relation. A generic complex affine line can preserve every finitely many nonconstant difference and nonzero coefficient germ, as well as nontriviality of their algebraic defining relations.
2. After restriction all relevant functions are algebraic over C(s). Their finitely many algebraic extensions have a common finite extension, whose connected normalized projective curve is compact and realizes all as meromorphic functions.
3. Choose a minimal number of nonzero terms. A one-term relation is impossible. Shrink away from coefficient zeros, divide by the last term, and obtain 1+sum b_j exp(g_j)=0 with nonzero algebraic b_j and nonconstant g_j.
4. Differentiation in the line coordinate produces a relation among at most m-1 exponentials with algebraic derivative coefficients. Minimality forces each db_j+b_j dg_j=0.
5. These identities continue as meromorphic differential identities on the common curve. At a pole of order n>=1 of a nonconstant g_j, dg_j has order n+1>=2. For any meromorphic nonzero b_j, db_j/b_j has at most simple poles. This contradicts db_j/b_j=-dg_j.
6. A nonconstant meromorphic function on a compact curve has a pole. Hence the supposed minimal relation is impossible, proving independence. The cited Huang–Yuan lemma is a related single-exponential mechanism; the finite-sum argument is proved here rather than inferred from an unquoted stronger external theorem.

Dependencies: generic restriction of finitely many algebraic germs; compact normalization of a finite algebraic extension of C(s); minimal-term differentiation; orders of meromorphic differentials.

Finding: no critical error or gap.

### 13. Section 7, equation (7.1): applying independence on a Nash surface

1. A Nash chart has algebraic real analytic coordinate functions. Since it avoids all centers, each positive distance sqrt(sum (x_l-a_jl)^2) is a well-defined Nash function after shrinking, and its reciprocal is Nash.
2. The chart functions admit local holomorphic algebraic extensions. The positive square-root branches extend holomorphically near a real base point; the field identity on a real-open parameter patch extends holomorphically.
3. The phases ikz and ikr_j and coefficients 1,c_j/r_j therefore satisfy the preceding independence hypotheses.
4. Group phases modulo constant differences and absorb their constant exponential factors into coefficients. Each group's coefficient sum must separately vanish. The incident group cannot be a singleton with coefficient 1.

Dependencies: embedded Nash chart away from centers; k !=0; finite independence statement.

Finding: no critical error or gap.

### 14. Section 7, equation (7.2): rational incident class and geometric contradiction

1. For every source in the incident phase class, ik(r_j-z) is constant, hence r_j-z=b_j is constant and real on the real chart. Its amplitude identity becomes 1+sum c_j exp(ikb_j)/(z+b_j)=0.
2. The corresponding rational function Q(xi) tends to 1 at infinity and is not identically zero even with repeated b_j or coefficient cancellations.
3. All actual denominators z+b_j=r_j are positive. If real analytic z is nonconstant on a connected chart, its continuous image is a nondegenerate interval. Q(z)=0 would then give infinitely many distinct roots of a nonzero rational function, a contradiction.
4. Thus z is constant; at least one source in the nonempty incident class has constant positive r_j. Since d is unit, d dot x=z0 is a genuine plane. Its intersection with a real sphere has dimension at most one and cannot contain an embedded two-dimensional chart.
5. Finite source count and real centers are used essentially in the class/rational and geometric arguments. Distinct centers and nonzero source coefficients are not needed for this contradiction once the incident coefficient is 1; allowing coincident or zero source terms merely makes the proposition stronger.

Dependencies: finite independence; real centers; unit d; away from centers; incident coefficient one.

Finding: no critical error or gap.

### 15. Section 8 and complete packet: reproducibility and remaining scope

1. The supplied Fraction program is exact rational arithmetic, not numerical evidence, and its claimed quantities correspond to the dimensionless derivative formulas in Sections 2–6. Independent execution and added checks passed; see the final certificate execution record and raw logs.
2. The broader arrow from an arbitrary C1 zero surface to a Nash two-dimensional subpatch is explicitly left unproved. It is outside the declared theorem and is not counted as a gap in this scoped proof.
3. Claims about prior packet operations, preserved V1 and earlier output are contextual provenance statements, not premises for any mathematical deduction; this audit independently reconstructs the current argument.

Dependencies: Sections 2–7.

Finding: no critical error or gap.

### 16. Accompanying exact certificate: independent execution and additional checks

1. The exact user-supplied Fraction script was saved and run using C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe (Python 3.12.14). All assertions passed; its stdout matches the submitted mathematical constants.
2. A separately written degree-two Taylor-polynomial computation reconstructs distances by the square-root series and outgoing terms by exponential/reciprocal series. It does not import the submitted derivative computation.
3. The independent computation checks scaled coefficient constants, base distances, source values, all B_j, first and second radial derivatives, full phase Jacobian, both determinants, full complex Hessian, physical Cayley velocities and implicit feasible Cayley velocities.
4. The independently computed spatial partial vector is D_xF[T]=(-1/5,8/75,-91363/703125); solving J_t D_Tt_alg=-D_xF[T] gives (-320147/312000,83/150,180209/104000). Its difference from the physical derivative is (5561/4160,0,-5561/4160), exactly as asserted.
5. The independent verifier script's first development attempt raised a local scalar/polynomial TypeError. That source and raw failure log are preserved; the explicit polynomial coercion was corrected and the final computation passes. This was a verifier implementation error, not a mathematical proof defect.

Finding: no critical error or gap.

## External reference checks

Both references were queried with search_arxiv_theorems before reading their primary manuscripts with the built-in web tool. The exact source lemmas were found in that first search, so a fallback search was not needed. Context and applicability were checked directly.

### G. Ishikawa and T. Yamashita, Lemma 2.2, manuscript page 4; Nash definition page 1

For analytic f on a semialgebraic open U in R^n, f satisfies a nonzero polynomial P(x,f(x))=0 if and only if its graph is semialgebraic.

Nash means real analytic and algebraic over the real polynomial ring, with arbitrary real coefficients. The lemma requires a semialgebraic open domain; the proof chooses small such coordinate boxes. Analyticity comes from the ordinary implicit function theorem. F is Nash and its unique local zero graph is semialgebraic. Each component graph is a coordinate projection of that graph, hence semialgebraic. All hypotheses are met. [Primary manuscript](https://arxiv.org/pdf/1509.08261).

Finding: no critical error or gap.

### Xiaojun Huang and Yuan Yuan, Definition preceding Lemma 2.1, manuscript page 3; Lemma 2.2 and proof, manuscript page 5

If H and H_1,...,H_K are holomorphic Nash algebraic functions on a connected open V in C^kappa and exp(H)=product H_j^{mu_j} for real constants mu_j (with local branches defining the identity), then H is constant.

The source defines holomorphic Nash algebraic by a polynomial relation P(eta,H(eta))=0, agreeing with the proof's complexified algebraic chart functions. Lemma 2.2 treats a product of fixed real powers, not finite additive exponential independence. Its proof reduces to one variable and uses analytic continuation and a pole/Puiseux growth contradiction. Section 7 does not misapply the product statement to a sum: it supplies a separate minimal-relation differentiation argument, validly upgrading the common algebraic-pole mechanism to finite additive independence. [Primary manuscript](https://arxiv.org/pdf/1410.3556).

Finding: no critical error or gap.

The complete search responses and structured applicability checks are in arxiv_theorem_search_results.json and reference_checks.json.

## Scope limitations and first open arrow

There is no first unproved or false line in the audited scoped proof. Its declared verification conditions are met.

Exactly one broader open arrow remains outside this result:

**An arbitrary C1 two-dimensional zero surface -> existence of an embedded Nash two-dimensional zero subpatch.**

The proof does not assert that arrow. It does not exclude all zero surfaces elsewhere for the exhibited field, all complete smooth zero boundaries for arbitrary three-center fields, or solve the original inverse-obstacle problem. No canonical claim state is promoted.

## Reproducibility

From this isolated verification workspace, run the existing interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T172415Z_3cb625146bcf/supplied_check_three_center_certificate.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T172415Z_3cb625146bcf/independent_twojet_certificate.py'
```

The first stdout is saved in supplied_certificate_rerun.txt; the independent reconstruction is saved in independent_twojet_rerun.txt. Both use only the existing Python standard library. The original supplied script is preserved. The independent verifier's development TypeError, arising from scalar/polynomial coercion, and the corresponding pre-fix source are preserved in files containing development_v1. That implementation failure is not a mathematical proof defect.

The final verification.json is written using the required native write_verification_output tool after schema validation. Detailed ordered findings are also persisted in memory/20260908T172415Z_3cb625146bcf/ channels. CHECKSUMS.sha256 covers the completed immutable audit artifacts, including the final verification JSON and the memory records; live harness-owned prompt.md and log.md are excluded.

No runtime was installed or replaced; no B-side workspace, frozen source, branch, canonical control file, Goal state or publication was changed.

