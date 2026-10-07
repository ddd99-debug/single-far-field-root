# Independent verification result

Run ID: 20260908T173221Z_3ff9ba35b1d0

RH_MODE = AUDIT_RH

Terminal verdict: PROVED

Native JSON verdict: correct

## Theorem statement

For every real k>0, unit real direction d, finite N>=0, distinct real centers a_j, and nonzero complex coefficients c_j, the exact field U=exp(ik d dot x)+sum_j c_j exp(ik|x-a_j|)/|x-a_j| has no nonempty embedded C1 two-dimensional zero patch away from the centers. Consequently it cannot vanish on the entire boundary of a nonempty bounded smooth obstacle whose boundary avoids the centers.

## Hypotheses and dependency boundary

The coefficient-one incident plane, exact finite outgoing monopoles, real distinct centers, positive real distances, nonzero coefficients, and embedded real two-dimensional C1 patch are preserved. There is no axial, collinearity, convexity, size, coefficient-realness, generic phase-rank, or approximation hypothesis.

The only cited non-elementary external theorem used for the transcendence bound is Ax SF on normalized one-variable formal power series. Elementary analytic identity and inverse-function theorems, algebraic field facts, and the compact nonsingular model of a one-variable complex algebraic function field are used with the scopes stated in Section 2. Section 9 proves the needed algebraic-exponential independence.

## Summary

All eleven sections were checked in textual order; no critical error or proof gap was found. Section 3 validly extracts an analytic zero surface from a C^1 patch even at singular zeros. Sections 4-5 preserve a nonzero degree-N polynomial under every slice specialization, justify the rational conjugate identity and transcendence-degree bounds, and correctly normalize the one-variable Ax application. Ax SF, including the bound >= m+1 and its established status, was independently verified on printed page 483 of the [original IMU proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf). Section 6 correctly fixes one rational vector: the first countability argument retains all slice points, analytic continuation extends each selected relation to the whole graph, and the second countability argument supplies two distinct slopes for the same vector. Sections 7-9 correctly establish ambient nontriviality, a nonzero polynomial constraint, a Nash subpatch, algebraic-exponential independence, and the final plane-sphere contradiction. Section 10 covers N=0,1 and the obstacle-boundary consequence. Section 11 contributes no proof premise; its historical assertions were not independently authenticated. The proof establishes exactly the stated finite real-monopole theorem for arbitrary distinct centers and nonzero complex coefficients. It does not resolve the original physical inverse-obstacle problem.

## Sequential proof reconstruction

### Section 1. Statement and scope

1. The target is an embedded real C^1 surface patch of dimension two in Omega, for a finite exact monopole sum plus the coefficient-one incident plane.
2. No geometry, collinearity, coefficient-realness or physical scattering representation assumption is introduced.
3. The obstacle consequence will follow by taking an interior coordinate patch of its nonempty smooth boundary; a boundary patch avoids all centers by hypothesis.

Critical errors: none.
Gaps: none.

### Section 2. Exact external theorem and analytic conventions

1. SF is stated for formal zero-constant power series over C and Q-linear independence, with absolute transcendence degree over C at least m+1.
2. The one-variable holomorphic germs used later embed in C[[t]], so the declared ambient field is compatible with formal SF after subtracting constants.
3. Connected-domain real-analytic identity, analytic/C^1 inverse-function theorems, finite algebraic extensions and compact nonsingular models of complex one-variable algebraic function fields have their usual stated scope.
4. Source authenticity and whether SF is proved are reserved for the required external-reference phase, not inferred from the author's claimed page inspection.

Critical errors: none.
Gaps: none.

### Section 3. Regular analytic zero surface at singular zeros

1. R^3 minus finitely many points is connected. Each positive distance and its reciprocal are real analytic there; hence Re U is real analytic.
2. Choose a real unit e perpendicular to d. For x=te and sufficiently large positive t, z=0 and |te-a_j| grows like t, so each source is O(t^-1), and Re U tends to 1. Therefore Re U is not identically zero.
3. At any point an infinite vanishing order would force the analytic Taylor series and a neighborhood to vanish; connected analytic continuation contradicts the preceding nonzero limit.
4. The finite positive orders on S have an attained minimum m by well-ordering of the integers. Every derivative of total order less than m is zero at every point of S.
5. For a nonzero order-m derivative at the selected point, removing one factor of differentiation produces g whose order-(m-1) derivative value vanishes throughout S and one gradient component is nonzero at the selected point.
6. Implicit-function theory gives a regular analytic surface g=0 near that point. Differentiating g along the C^1 inclusion shows TS lies in its tangent plane; dimensions and embeddedness make this inclusion an isomorphism on tangent spaces.
7. The C^1 inverse-function theorem on two-dimensional charts makes S locally open in g=0. Thus U really vanishes on an analytic surface patch even at singular zeros of both real and imaginary parts.
8. An orthonormal coordinate graph exists after shrinking. A connected rectangle can be chosen to avoid the finitely many centers; positive distance branches and h_j=ik(r_j-z) are then real analytic.

Critical errors: none.
Gaps: none.

### Section 4. Two independent algebraic zero equations

1. On real points h_j is purely imaginary, so b_j/v_j=(|c_j|^2/r_j^2)(r_j/c_j)exp(-h_j)=conjugate(v_j). Dividing U by its nowhere-zero incident exponential gives sum v_j=-1, and real conjugation gives sum b_j/v_j=-1.
2. All r_j and c_j are nonzero, hence v_j and b_j are nonzero. On a complexified slice, r_j has its positive real branch near the basepoint; the rational b_j/v_j is holomorphic after shrinking and equals the real conjugate only on the real locus.
3. Eliminating v_N from the first identity and multiplying the second by the nonzero product of all v_j yields exactly the displayed P, with the sign of each summand as written.
4. In independent variables over K, the degree-N term is -(T_1+...+T_(N-1)) product T_i. Its monomials are distinct, with coefficients -1 in characteristic zero. The b_N term has degree N-1; every other b term has degree at most N-1.
5. Thus P is nonzero even when its b coefficients are specialized to arbitrary actual elements of the field K. Dependence of b on the same curve variable does not change the indeterminate polynomial's leading term.
6. A nonzero polynomial relation among N-1 generators bounds their transcendence degree over K by N-2; v_N is already their affine-linear expression. This includes N=2, where the polynomial is quadratic with leading coefficient -1.

Critical errors: none.
Gaps: none.

### Section 5. Each fixed planar slice has a rational phase relation

1. For |s|,|b|<a/4 and |lambda|<1, |lambda s+b|<a/2<a; therefore every stated slice and its common basepoint lie in O. Its first graph coordinate is s and has derivative one.
2. For fixed real lambda,b, all spatial coordinates are affine-linear in s and F(s,lambda s+b), with complex constants; z is likewise in K_0=C(s,F).
3. Each r_j is algebraic over K_0 via r_j^2=sum coordinate differences squared; choosing the positive nonzero branch yields a holomorphic germ. Finitely many such adjunctions give a finite algebraic extension K, so trdeg_C K<=2.
4. Both zero identities continue from the real interval to germs at s=0. The field tower yields trdeg_C K(v)<=trdeg_C K+trdeg_K K(v)<=2+N-2=N.
5. h_j=ik(r_j-z) lies in K and exp(h_j)=r_j v_j/c_j lies in K(v). Constants lie in C, so f_j=h_j-h_j(0) and exp(f_j) generate a subfield of the same bounded-transcendence-degree field.
6. Each f_j belongs to s C[[s]]. Conditional on independently verified SF, Q-linear independence of all N would imply trdeg_C C(f,exp f)>=N+1, impossible.
7. Therefore one nonzero vector q in Q^N satisfies sum q_j(h_j-h_j(0))=0 as a formal series and holomorphic germ. Differentiation gives (5.4), which extends to all connected I by real-analytic identity.
8. No transcendence-degree bound is asserted for all meromorphic germs. The bound applies only to the finitely generated field K(v); no algebraicity of F is assumed at this stage.

Critical errors: none.
Gaps: none.

### Section 6. Synchronization of all slice relations

1. Fix lambda first. Each B_q requires the same q to annihilate the directional derivative for every s in the common I. Section 5 supplies such a q for each b, so the countable family covers B.
2. A countable union of countable sets is countable, whereas B is uncountable. Thus some B_q is uncountable. A compact exhaustion of B yields an interior accumulation point for this same set.
3. For any fixed s, the b-dependent derivative is real analytic on B and vanishes on the previously selected B_q. The one-variable identity theorem forces vanishing on all B, for every s; no s-dependent q is selected.
4. The map (s,b)->(s,lambda s+b) is an invertible linear shear on an open rectangle; its image is nonempty and open in O. The directional derivative is real analytic on connected O, so its vanishing extends to all O.
5. Define implicitly L_q={lambda in Lambda: D_lambda H_q=0 on O}. The preceding argument says the countably many L_q cover uncountable Lambda. Hence a single nonzero rational q works for at least two distinct slopes.
6. Subtracting D_lambda1 H_q=0 and D_lambda2 H_q=0 gives (lambda1-lambda2) partial_v H_q=0. Consequently both partial derivatives vanish, and connected O makes H_q constant.
7. Since k is a fixed nonzero real number and each r_j-z is real on O, dividing by ik gives one real constant B_0 in (6.2). This has exactly the claimed global-on-the-patch quantifiers.

Critical errors: none.
Gaps: none.

### Section 7. Genuinely nontrivial ambient spatial relation

1. Equation (6.2) defines A as a global real-analytic function on connected Omega and forces A=0 on the entire connected analytic graph.
2. Choose an index with q_j!=0. Distinctness permits a ball around a_j containing no other center. The other positive distances and the affine-linear term are real analytic through a_j.
3. If A vanished identically, q_j|x-a_j| would equal that analytic remainder on the punctured ball, and continuity would extend equality to the center. Its directional restrictions q_j|t| are not differentiable at zero, which contradicts analyticity.
4. Each distance is algebraic over R(x_1,x_2,x_3), hence A lies in a finite algebraic extension inside the field of fractions of real-analytic functions on Omega. This is a field since analytic functions on a connected domain have no zero divisors.
5. For nonzero A, its monic irreducible minimal polynomial cannot have zero constant coefficient: that would make it divisible by the variable and force the polynomial to be that variable, meaning A=0.
6. Clear all rational-function coefficient denominators by a nonzero real polynomial. The resulting constant coefficient P_0 is a nonzero polynomial.
7. The cleared relation is an analytic identity on a nonempty open subset and therefore on all Omega. At A=0 all positive-degree terms vanish, giving P_0=0 at every graph point, including points where the original coefficient denominators vanished.

Critical errors: none.
Gaps: none.

### Section 8. Nash subpatch from a possibly singular polynomial zero set

1. A nonzero polynomial has finite Taylor vanishing order at every point; on its zero surface those orders are positive integers with an attained minimum.
2. Every derivative below that minimum vanishes on the entire surface. Removing one differentiation from a nonzero minimal-order derivative gives a polynomial Q zero on the surface with nonzero gradient at a selected point.
3. The analytic implicit-function theorem gives a local graph of Q=0 over two coordinate variables, and the displayed polynomial Q is a nonzero algebraic relation for its dependent coordinate.
4. After shrinking to a local connected graph, it is an analytic algebraic (Nash) surface. No regularity of the original polynomial P_0 along the surface is required.
5. The C^1 inclusion into this graph has full rank two, so its image contains an open graph neighborhood. It is therefore a Nash patch on which the actual U is zero, not merely a replacement zero set unrelated to U.

Critical errors: none.
Gaps: none.

### Section 9. Algebraic-exponential independence and exclusion

1. A local Nash graph gives algebraic analytic coordinate functions in two free real coordinates. The squared distances are polynomial in these, and r_j>0 allows holomorphic algebraic branches near a real basepoint.
2. Any proposed finite exponential relation can be restricted to a complex affine line that preserves all nonzero coefficients and all nonconstant phase differences. For a phase difference use the first nonzero positive-degree Taylor term after subtracting its value at the basepoint; finitely many such nonzero homogeneous polynomials have a common avoiding direction.
3. For each algebraic germ, choose a nonzero polynomial relation in the parameters and the germ. A direction preserving at least one nonzero coefficient Taylor jet keeps that specialized polynomial nonzero, so the restricted germ is algebraic over C(t). These are finitely many additional proper direction exclusions.
4. All resulting one-variable algebraic germs lie in a finite extension of C(t). Its compact nonsingular connected model makes them meromorphic. Their initial germ identities hold in a local chart on this curve.
5. Take a nontrivial relation with the fewest nonzero terms over this common meromorphic function field. A one-term relation is impossible. Dividing by one term normalizes one summand to 1 and leaves a_l exp(g_l), where a_l is nonzero meromorphic and g_l is nonconstant.
6. Differentiate with respect to a nonconstant meromorphic coordinate t, locally away from its ramification. The normalized constant disappears. If any coefficient D a_l+a_l D g_l were nonzero, this would be a relation with strictly fewer nonzero terms, contradicting minimality.
7. Hence each coefficient vanishes and da_l/a_l=-dg_l as a meromorphic differential identity. Locally a_l=w^n u gives da_l/a_l=n dw/w+du/u, with at most a simple pole.
8. A nonconstant meromorphic g_l on a compact curve must have a pole. If its pole has order p>=1, its differential has pole order p+1>=2 in characteristic zero. This contradicts the logarithmic differential equality and proves the independence fact.
9. The real identity for U extends holomorphically by power-series uniqueness on the real parameter domain. Grouping exponentials by constant differences and applying the proved independence forces each combined algebraic coefficient to vanish.
10. The incident group cannot be a singleton because its coefficient is 1. For each source in that group, ik(r_j-z) is a complex constant; evaluating on real points and dividing by ik makes r_j-z a real constant beta_j.
11. The resulting incident coefficient is R(z)=1+sum c_j exp(ik beta_j)/(z+beta_j). Even if beta values coincide and some residues cancel, R tends to 1 at infinity and is not the zero rational function.
12. At actual real points denominators are positive distances, hence nonzero. A continuous nonconstant real z on a connected smaller patch has interval range, which would give infinitely many roots of R. Thus z is constant and any source distance in the incident group is constant.
13. A plane d dot x=constant with d!=0 intersects a sphere of positive radius in at most a circle, a point or the empty set. Such a set has no embedded two-dimensional open patch; the contradiction excludes the Nash zero patch.

Critical errors: none.
Gaps: none.

### Section 10. N=0, N=1, obstacle consequence and scope

1. For N=0 the complex exponential has no zeros.
2. For N=1, taking moduli in the two-term zero equation gives r_1=|c_1|>0 throughout the patch. The right side -c_1 exp(ik r_1)/r_1 is then a fixed nonzero constant, so exp(ikz) is constant.
3. The real solution set for z of this fixed exponential value is discrete because k!=0. Continuity on a connected smaller patch forces z to be constant, again contradicting plane-sphere dimension.
4. Sections 3-9 cover every N>=2, with no extra geometry or coefficient condition. Together with N=0,1 this exhausts the exact statement.
5. A smooth obstacle boundary has a nonempty local embedded C^1 surface patch; disjointness from centers places it in Omega, so vanishing on the whole boundary contradicts the established no-patch assertion.
6. The discussion of infinite expansions or boundary sources is scope commentary, not an imported theorem or proof premise. The only logical conclusion used is that no limiting or representation argument in this submission extends the finite-monopole theorem to arbitrary physical scattered fields.

Critical errors: none.
Gaps: none.

### Section 11. Provenance and verification boundary

1. Historical development, abandoned routes, and claimed earlier independent observations are not needed by any deduction in Sections 1-10 and are not accepted as mathematical evidence.
2. The proof's effective dependency path uses only one-variable SF externally, elementary analytic/algebraic facts, the explicit synchronization, and the self-contained exponential independence argument.
3. No arithmetic experiment, prior verdict, multiderivation Ax statement, hidden geometry condition or formal build is a premise.
4. The original physical inverse-obstacle goal is expressly outside the claimed result. This audit does not change that goal or canonical project state.

Critical errors: none.
Gaps: none.

## External reference verification

The full SF statement was queried through search_arxiv_theorems first. Related multivariable/rank statements were returned and were not substituted for the cited dependency. Built-in web search was then used. Its PDF viewer rejected the 47 MB source; the original IMU proceedings were downloaded afresh in this directory and printed pages 483-485 were extracted and visually inspected with installed Poppler.

[Ax, Transcendence and differential algebraic geometry, ICM 1970, volume 1, pp. 483-485](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf)

See ax_source_metadata.json, ax_pages_483_485.txt, the rendered page PNGs, and audit_reference_checks.jsonl for the actual source and hypothesis comparison.

## Assumption-use audit

- Finiteness controls the far-field O(1/t) sum, the finitely generated fields, polynomial elimination and finite phase grouping.
- Real k and real centers make the normalized phases imaginary on real points and validate the rational conjugate-zero equation; k!=0 permits normalization and phase comparison.
- Distinctness is essential to isolate one uncancelled distance cusp in Section 7.
- Centers outside the patch provide positive analytic distance branches and nonzero denominators.
- Nonzero c_j permit phase recovery and division. Zero coefficients could instead be removed; they are excluded by the statement.
- The nonzero incident coefficient is responsible for the affine constant in the elimination and the nonzero rational limit in Section 9.
- The nonzero real direction gives the final plane, and embeddedness and dimension two justify both local openness arguments. Boundedness of the obstacle is not needed by the stronger local result.

## Scope limitations and first unsupported line

No unproved or false implication was found in the theorem dependency chain; there is no first open arrow for this submitted exact finite-monopole theorem.

This is an independent paper-proof audit. No Lean proof, numerical certificate, original physical inverse-obstacle uniqueness conclusion, or canonical claim promotion is supplied. Historical assertions in Section 11 are not authenticated and are not proof premises. The broad phrase "Every scattering representation" in Section 10 is unnecessary scope commentary; "General obstacle-scattered fields may require infinite expansions or continuous source representations" is more precise. This editorial note creates no missing implication in the submitted theorem.

## Reproducibility and output integrity

1. Read the unchanged prompt.md and the eleven sequential records in audit_statement_checks.jsonl.
2. Inspect the full SF search query and raw responses in arxiv_search.json and web_reference_search.txt.
3. Verify the IMU source SHA-256 in ax_source_metadata.json. Inspect printed page 483 for SF and its proved status, and pages 484-485 for context.
4. Reconstruct the field bound, common-domain quantifiers, two synchronization steps and Section 9 pole argument from the sequential records and DEPENDENCY_GRAPH.mmd.
5. Validate verification.json against its zero-errors/zero-gaps rule. The required MCP writer was used.
6. CHECKSUMS.sha256 covers the frozen review packet. The live driver log.md and CHECKSUMS.sha256 itself are deliberately excluded; mutable memory is represented by the frozen audit_*.jsonl copies.

The included Python scripts only retrieve primary literature and package/check the review records. They perform no numerical or symbolic computation offered as a theorem proof. No runtime or package was installed or changed.
