# Independent proof verification

Terminal verdict: PROVED

Run_id: 20260908T152510Z_35e6d2995f16
RH_MODE: AUDIT_RH
Allowed history visibility: current user-supplied statement/proof, verifier instructions and required skills, and primary mathematical sources. No author audit history was used.
Model-backed supporting roles: gpt-6-astra with reasoning effort ultra, explicitly requested for both local reviewers. The root performed the complete sequential verification and primary-source audit.

## Theorem statement and hypotheses

The complete submitted statement is preserved in [input/statement.md](input/statement.md), and the submitted proof in [input/proof.md](input/proof.md). The five conclusions retain all original hypotheses and quantifiers.

Bounded, one-sided C-infinity obstacles have connected individual exteriors. Their physical sound-soft fields share the same real k>0, unit incident direction, outgoing radiation condition and full complex far field. Exposure is exactly membership in both boundaries and in the boundary of the unbounded common exterior. Boundary connectedness is imposed only in part 4.

## Audit conclusion

All seven lemmas and the main theorem pass sequential verification with no critical errors or gaps. The four-dimensional harmonic lift and odd reflection satisfy the exact hypotheses of Garofalo–Lin Theorem 1.2(i), including its L² definition of infinite-order vanishing; the theorem and its doubling-based proof were checked in the [primary paper](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf). Finite boundary order and compactness give M independently of D2. The harmonic-polynomial and flat-composition arguments correctly exclude opposing-side tangencies and force identical germs at exposed tangencies. The open-and-closed argument propagates coincidence across entire boundary components. Equality of boundary jets yields the common order m and rational-angle bound q≤m≤M. Local wedge connectivity and closedness of the exposed locus establish finitely many embedded closed transverse curves and exclude tangential or hidden accumulation. Connected boundaries then give D1=D2 when an exposed tangency exists. The planar nodal-paper results are not imported. This verifies only the stated five necessary conditions; unrestricted uniqueness remains unresolved.

## Sequential deductions

### 1. Statement and Scope, hypotheses, and dependencies

1. Frozen target is only five necessary conditions for physical equal-data sound-soft obstacles; no global uniqueness conclusion is assumed.
2. k>0 is real, d is a real unit direction; the bounded C-infinity one-sided obstacles have compact smooth boundaries and connected individual exteriors.
3. Outgoing scattered fields with identical full complex far fields give equality outside a common ball by Rellich, then U1=U2 on the unbounded common-exterior component E by interior unique continuation.
4. Smooth homogeneous Dirichlet boundary regularity supplies all ambient one-sided boundary derivatives. No analytic continuation across curved smooth boundaries is assumed.
5. The stated Garofalo-Lin theorem is a deferred external dependency to be checked after the sequential pass. arXiv:1909.10174 is explicitly motivational and is not an imported curved-boundary theorem.

Critical errors: none. Gaps: none.

### 2. lem:boundary_finite_order

1. If a nonzero complex solution had all jets zero at x0, choose a real or imaginary component w that is nonzero on the connected solution domain. Interior unique continuation prevents it vanishing on an open neighborhood inside the boundary patch.
2. The harmonic lift v(x,s)=exp(ks)w(x) satisfies Delta_(x,s)v=exp(ks)(Delta_x w+k^2 w)=0 in dimension four, has zero cylindrical boundary trace, and is flat at (x0,0).
3. Boundary normal coordinates give g_at=0, g_tt=1 and the divergence coefficient A=sqrt(det(g))*inverse(g), with tangential/normal blocks, real symmetry and local uniform ellipticity.
4. Even reflection of the smooth diagonal blocks is Lipschitz. Odd reflection of the zero-trace solution is H1. Splitting the full weak integral over the two halves gives the positive-half test phi(y,t)-phi(y,-t), which has zero boundary trace; its tangential and normal derivative signs exactly match the block reflection.
5. Flatness is preserved under the smooth chart and reflection. Pointwise estimates of every order imply every L2 vanishing order. Conditional on the stated SUCP dependency, the reflected solution must be zero, contradicting local nontriviality.
6. The first nonzero Taylor term has degree m>=1. For m>=2 the lowest degree in the PDE is Delta P_m; it vanishes. For m=1 harmonicity is automatic. Boundary jets may be computed with a smooth extension without asserting an extended PDE.
7. A physical field is nonzero since exterior unique continuation and U=e^(ikx.d)+O(1/|x|) contradict identically zero. Each boundary point has a nonzero finite-order derivative, continuous nearby; a finite cover of the compact boundary bounds all orders independently of D2.

Critical errors: none. Gaps: none.

### 3. lem:polynomial_planes

1. After an orthogonal rotation and rescaling the real linear factor is t. For a harmonic polynomial sum t^a P_a(y), the exact recurrence is (a+2)(a+1)P_(a+2)=-Delta_y P_a.
2. Divisibility by t^2 gives P_0=P_1=0 and hence every P_a=0, contradicting P nonzero.
3. Vanishing on t=0 gives P_0=0, hence all even coefficients vanish and P changes sign under plane reflection.
4. The product of two plane reflections is a rotation about their line of intersection, with angle plus or minus twice the acute unoriented plane angle modulo 2pi. Two odd symmetries give invariance under this rotation.
5. The cylindrical angular Fourier expansion is finite with integer frequencies |j|<=m. Oddness under the first reflection kills the zero mode, so some nonzero j occurs.
6. Rotation invariance implies exp(2ij alpha)=1. Thus alpha/pi=p/q in lowest terms with q dividing |j|, 2<=q<=m. The reasoning is valid over complex coefficients.

Critical errors: none. Gaps: none.

### 4. lem:flat_composition

1. Hadamard division by t-h1(y) is valid for the smooth complex F with F(y,h1(y))=0; the integral formula gives a smooth quotient a.
2. Since h1 has zero value and gradient, t-h1 has linear term t. Nonzero finite order m for F forces finite order m-1 for a and P_m=t Q_(m-1).
3. For y in the open set A, h2-h1>0 and F(y,h2(y))=0 imply b(y)=a(y,h2(y))=0.
4. Every derivative of b vanishes at each point of A. A sequence in A tending to zero and continuity of each derivative imply that all derivatives of b vanish at zero; no thickness or analyticity assumption on A is used.
5. Since h2=O(|y|^2), the term of degree m-1 in b is Q_(m-1)(y,0). Flatness makes it identically zero, so t divides Q_(m-1), making t^2 divide the nonzero harmonic P_m, impossible by the previous lemma.

Critical errors: none. Gaps: none.

### 5. lem:physical_tangency

1. Rellich plus continuation supplies U1=U2 precisely on E. One-sided smoothness and coincident tangent planes permit graph descriptions over the same plane after shrinking a common box.
2. For equal exterior sides the common upper graph region H={t>max(h1,h2)} is connected by vertical paths to a fixed high slice. Since exposure supplies E points arbitrarily close to zero, H meets E and lies wholly in its component.
3. If h2>h1, the point (y,h2(y)) is interior to G1 and is approached from H; equality of fields and the Dirichlet trace of U2 make U1 zero there. A smooth extension of U1 and flat_composition rule out accumulation of this strict-inequality set. Interchanging indices excludes the other strict inequality.
4. If neither strict inequality accumulates at zero, both are absent in a neighborhood, so h1=h2 and the inner sides agree.
5. For opposing exterior sides the common region consists exactly of vertical intervals h1<t<h2. The base set A whose intervals lie in E is open: positivity of the gap and openness of E make a nearby interior point remain in E, and each whole interval lies in that same component.
6. Exposure gives points in such intervals tending to zero, hence zero lies in closure(A). Their upper endpoints lie in G1 and on Gamma2, and have U1=0. Flat_composition gives a contradiction. Thus opposing normals are impossible.

Critical errors: none. Gaps: none.

### 6. lem:component_propagation

1. The exposed same-germ set C is open in Gamma1: local coincident graph boundaries have a connected common exterior half-neighborhood meeting E, and all points of the coincident patch lie in its boundary.
2. If points of C converge in Gamma1, closedness of Gamma2 and boundary(E) gives a common exposed limit. Continuous outward normals on both smooth boundaries have equal limits.
3. The exposed tangency lemma forces equality of germs at the limit, making C closed in Gamma1. An open and closed subset of a manifold is a union of its connected components.
4. The identical argument holds in Gamma2. A component S of Gamma1 contained in C is locally open in Gamma2, and is compact and hence closed there. Its connectedness makes it exactly one component of Gamma2.
5. Every point of that component is exposed by the definition of C, establishing all of target part 2 without boundary connectedness assumptions.

Critical errors: none. Gaps: none.

### 7. lem:transverse_angles

1. At any exposed common point choose a sequence in E approaching it. Equality on the open set E implies equality of each ambient derivative there; one-sided smooth boundary continuity gives equality of every boundary derivative at the limit.
2. The finite-order lemma supplies the same nonzero leading harmonic polynomial and common vanishing order m for both fields, with m<=M(D1,k,d).
3. Restricting the Taylor expansion to each boundary chart q+Ly+O(|y|^2) gives P_m(Ly)=0 for the entire tangent plane. The quadratic chart error does not affect degree m.
4. Distinct tangent planes invoke polynomial_planes and give alpha/pi=p/qden with reduced denominator 2<=qden<=m<=M.
5. The set of allowed reduced fractions is finite. The acute angle arccos(|nu1.nu2|) is continuous; its image on every connected subset of exposed transverse points must be one element of that finite set.

Critical errors: none. Gaps: none.

### 8. lem:closed_crossing_curves

1. At a transverse point, smooth signed defining functions for the two surfaces have independent differentials. Together with a coordinate along their intersection they form a local diffeomorphism onto a small box.
2. The simultaneous exterior occupies one connected quadrant times an interval in that box. Exposure makes this region meet E, so all of it lies in E and every nearby point of the local intersection curve is exposed.
3. Thus T is locally the entire smooth embedded transverse intersection curve, a one-dimensional manifold without boundary.
4. A limit of points of T belongs to both compact boundaries and to the closed set boundary(E). If its tangent planes coincide, physical_tangency gives a neighborhood of equal germs with no transverse intersections, contradicting the sequence. If its tangent planes differ, it belongs to T by definition.
5. T is therefore closed in a compact boundary and is compact. Its connected coordinate neighborhoods give a finite subcover; each lies in one connected component, so only finitely many components exist.
6. A connected compact one-dimensional manifold without boundary is a circle. Local transverse intersection provides embeddedness, and transverse_angles makes its angle constant.
7. Closedness of boundary(E) separately excludes accumulation at a hidden common-boundary point; equal germs exclude tangential accumulation, and the manifold construction excludes endpoints.

Critical errors: none. Gaps: none.

### 9. thm:exposed_geometry

1. Parts 1, 2 and 3 follow respectively from physical_tangency, component_propagation and transverse_angles with the exact original hypotheses and quantifiers.
2. If both boundaries are connected and there is an exposed tangency, equal germs give a nonempty exposed common patch; component propagation then gives Gamma1=Gamma2.
3. A compact connected smooth embedded closed surface separates R3 into bounded and unbounded sides. A bounded one-sided obstacle with that exact boundary occupies the bounded side; local same-side equality is consistent with this identification. Thus D1=D2.
4. Part 5 follows from closed_crossing_curves and the finite angle set. The empty transverse locus is allowed as a finite union with zero components.

Critical errors: none. Gaps: none.

### 10. Scope limitations, first open implication, and reproducibility

1. The proof confines its conclusion to the five stated necessary conditions and does not claim that every distinct pair has an exposed contact.
2. The unresolved implication toward unrestricted uniqueness is exclusion of all remaining distinct physical equal-data pairs allowed by the classification; disjoint/nested boundaries and allowed rational-angle crossings are not eliminated by the scoped result.
3. Boundedness supplies a common far-field ball, compact boundary and bounded-side identification. Connected individual exteriors propagate nontriviality to every local boundary patch. Smoothness and one-sidedness support boundary regularity, charts, normal continuity and the reflection construction.
4. Equal full complex far fields and outgoing radiation are used for equality on E; homogeneous sound-soft trace is used in all boundary arguments. Direction normalization makes the incident plane wave a nonvanishing Helmholtz solution.
5. Connectedness of both boundaries is used only for part 4. No analyticity, spectral condition, numerical evidence or formal proof is smuggled into any deduction.
6. Stored source paths require verification in the reference phase; the missing verifier-relative source location has been recorded as an artifact observation, not as a false theorem.

Critical errors: none. Gaps: none.

## External dependencies and exact instantiations

### 1. Scope dependencies; lem:boundary_finite_order

The original uses connected open Omega in R^n with n>=3; real symmetric entrywise Lipschitz A and uniform ellipticity; real H^{1,2}_loc weak solutions of div(A grad u)=0. Its definition (1.7) is exactly integral over the Euclidean ball of u^2=O(R^N) for every N in N. H^{1,2}_loc is the same Sobolev space as H^1_loc. No positivity or analyticity is required.

The reflected 4D lift is real and zero-trace odd, lies in H^1, and solves the homogeneous divergence equation with even block coefficients that are real symmetric, Lipschitz and uniformly elliptic on a connected full box. Its pointwise flatness implies definition (1.7). The paper's B2 normalization is local and obtained by translation/dilation; it is not an extra domain restriction. All source hypotheses therefore hold.

SUCP makes the reflected lift zero on that connected neighborhood, contradicting the nonzero real Helmholtz component via interior unique continuation. This proves finite Taylor order; it does not analytically continue the original field through its curved boundary.

Theorem 1.2(i) is proved in Section 3 by iterating the doubling estimate as claimed. Theorem 1.3 follows from the Section 2 almost-monotonicity theorem.

[Primary source](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf).

Source locations: printed p.245, assumptions (1.1)-(1.3); printed p.246, definition (1.7), Theorems 1.2(i) and 1.3; printed pp.255-257, Theorem 2.2 and proofs of Theorems 1.3 and 1.2(i).

### 2. Scope dependencies: arXiv:1909.10174 (motivation only)

The paper considers solutions of -Delta u=lambda u inside an open subset of R3. Its nodal cells and extended nodal planes lie inside that open solution domain, and its edge-corner neighborhoods are contained there. Theorem 2.7 ties excluded rational dihedral angles to vanishing, and Theorem 4.3 concerns irrational intersections of two such nodal planes.

The paper has its own integral-based Vani convention; no identification with the submitted proof's lowest nonzero Taylor degree is used. The submitted proof establishes q<=m directly for homogeneous harmonic polynomials. It also does not identify a curved one-sided obstacle boundary with an interior nodal plane.

The source context matches the proof's warning. There is no imported implication from Theorems 2.7/4.3 to the current curved-boundary theorem.



[Primary source](https://arxiv.org/pdf/1909.10174).

Source locations: Definition 1.1 and the equation (1.1), printed p.2; Definitions 1.2, 1.4-1.5, printed pp.2-3; Theorem 2.7, printed p.6; Theorem 4.3 and Remark 4.4, printed p.21.

### 3. Standard dependency: Rellich, interior continuation, and physical nontriviality

Radiating Helmholtz fields have an outgoing O(1/r) far-field expansion; a zero far-field pattern gives the zero radiating solution. Apply this to the difference of the two scattered fields outside a ball containing both bounded obstacles. Interior analyticity gives continuation in connected E. It applies only inside the solution domain, not through a smooth boundary.



The equal incident plane waves cancel in the difference; equal full complex far fields give a zero difference far field. Connected individual exteriors and |exp(ikx.d)|=1 rule out an identically zero total field. These are exactly the uses made in the submitted proof.



[Primary source](https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/colton-kress-2009.pdf).

Source locations: Section 2.1, Helmholtz interior analyticity; Theorem 2.1, far-field asymptotic; Lemma 2.2, Rellich's lemma.

### 4. Standard dependency: local smooth Dirichlet boundary regularity

Local elliptic regularity at a smooth boundary with smooth homogeneous Dirichlet data gives regularity of all orders up to a smaller boundary patch for a smooth uniformly elliptic differential operator. For Delta+k^2, the principal part is the Laplacian, the zeroth-order coefficient is smooth, and the right-hand side is zero.



The local regularity theorem, applied to the physical solution on its own smooth exterior side, gives the one-sided smooth derivatives required by the proof. It does not require absence of interior eigenvalues or analyticity of the boundary, and makes no PDE claim about an arbitrary smooth extension across it.



[Primary source](https://math.stanford.edu/~lms/lecs-on-pde.pdf).

Source locations: Lectures on PDE, Lecture 12 boundary estimates and supplement on smoothness up to the boundary.

## Scope limitations and first open arrow

No unproved or false line remains in the scoped submitted argument after the cited SUCP dependency is checked. This is an independent mathematical text audit, not a proof-assistant certificate.

Exactly one first open arrow toward the original unrestricted problem remains: the full physical equal-data constraints, together with this geometric classification, imply that no remaining distinct obstacle pair exists.

That arrow is outside this theorem. The audit does not exclude disjoint or strictly nested boundaries, or every configuration with allowed constant rational-angle crossings.

## Reproducibility and evidence

1. Read input/statement.md and input/proof.md in their preserved order.
2. Reconstruct each small deduction against the sequential checks above and the snapshot in audit_memory/statement_checks.jsonl.
3. Check sources/garofalo_lin_1986.pdf, printed pp.245-246 and 255-257: assumptions (1.1)-(1.3), definition (1.7), Theorem 1.2(i), and its doubling-based proof. sources/gl_page-02.png and gl_page-03.png are inspected images of printed pp.245-246.
4. Check the named planar-paper definitions and theorem locations in sources/cao_diao_liu_zou_2019.pdf; they are contextual evidence only, and there is no dependence arrow from that paper to the scoped theorem.
5. Inspect retrieval_log.json and audit_memory/reference_checks.jsonl. Both explicit paper checks queried the required arXiv-theorem search before the built-in web fallback. Retrieval non-matches were not treated as refutations.
6. Check verification.json against the strict zero-errors/zero-gaps rule. Validate artifact hashes using CHECKSUMS.sha256 with SHA-256.

The original proof-relative source path did not exist when evaluated from the verifier cwd. Fresh primary PDFs and text were downloaded into this result directory; the relative path in the preserved input proof now resolves to this audited source copy. No missing mathematical evidence remains on that account.

Only existing PowerShell, pdftotext and pdftoppm were used for retrieval, extraction, rendering and file integrity. No runtime, package, environment, browser or tool was installed or upgraded. The renderer emitted a Symbol-font warning, but the scanned theorem-page images rendered and were visually read successfully.

There are no numerical or computational mathematical claims and no Lean/formalization artifacts in this lane. No other workspace, frozen source, branch, canonical control, Goal status or publication was modified.

## Completion

The required JSON verdict is generated by write_verification_output after schema validation. RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd, raw retrieval evidence, audit-memory snapshots and checksums accompany it.

CHECKSUMS.sha256 covers the finalized package files and audit-memory snapshot. The native process still holds log.md open for writing, so that live log is explicitly excluded. CHECKSUMS.initial-unusable.txt preserves an initial manifest attempt that failed on the locked log; it is diagnostic evidence only and must not be used as an integrity manifest. The final manifest is recomputed and checked with terminating file-access errors.
