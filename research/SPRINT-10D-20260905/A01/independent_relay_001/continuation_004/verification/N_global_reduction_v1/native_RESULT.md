# Verification report

Terminal verdict: PROVED

Verifier JSON verdict: correct

Run_id: 20260908T153713Z_caf382f86e51

RH_MODE: AUDIT_RH

## Theorem and scope

The submitted proof establishes A–D of “A global reduction and a no-rounding obstruction for the original pair problem,” including the incorporated exposed-boundary geometry prerequisites. It proves a reduction and a no-rounding obstruction, and constructs a nonphysical entire Helmholtz model. It does not resolve the original full uniqueness problem.

The native input is preserved in [prompt.md](prompt.md); the required output is [verification.json](verification.json).

## Hypotheses

Fix k>0 and one direction d in S². The incident field is exp(ikx·d) with coefficient one. Obstacles are bounded, one-sided C∞ open sets in R³, with connected individual exteriors and homogeneous Dirichlet data on their entire boundaries. Scattered fields are outgoing, and the complete complex far fields agree. No connectedness is assumed for G1∩G2, and no restrictions are placed on hidden intersections. Distinctness is retained wherever the theorem requires it.

## Decision and evidence

No critical errors or gaps were found. Every displayed prerequisite and extension item was checked in textual order. The exact series certificate independently reproduces the four printed fractions as S15 and S14 at t=3,4. The audit checked the mathematical deductions directly; an author's assertion of correctness and agreement between reviewers are not premises.

The following sequential record expands each proof item into its small deduction steps. The SUCP checks initially marked pending were subsequently discharged by the primary-source reference check below.

## Sequential checks

### 1. Scope, hypotheses, and dependencies

1. The frozen assumptions are k>0, fixed d∈S², coefficient-one incident plane wave, bounded one-sided C∞ open obstacles, connected individual exteriors, whole-boundary Dirichlet condition, outgoing scattering, and equality of the full complex far field.
2. Rellich is applied to the scattered-field difference outside a common ball. Analytic interior unique continuation gives equality only on the unbounded connected common exterior E; equality on bounded hidden components is not assumed.
3. Boundary regularity supplies one-sided C∞ jets, without analytic continuation across a merely smooth surface.

Finding: no critical error or gap.

### 2. lem:boundary_finite_order

1. If all complex jets vanish, a locally nonzero real or imaginary component w also has all jets zero; connected-domain interior unique continuation rules out a locally zero choice being the only component.
2. v(x,s)=exp(ks)w(x) satisfies Δ_(x,s)v=exp(ks)(Δw+k²w)=0 in dimension four, with zero cylindrical boundary trace.
3. Smooth boundary normal coordinates have g_at=0, so A=sqrt(det g)g^-1 is symmetric, smooth, uniformly elliptic and normal/tangential block diagonal on a small half-box.
4. Even reflection of the blocks makes A Lipschitz and elliptic; odd reflection of v is H¹ and weakly solves the reflected divergence equation. Testing on the positive half-box with ψ(y,t)-ψ(y,-t), whose trace vanishes, checks the signs and prevents an interface delta.
5. Flatness of the original jets implies infinite-order L² vanishing after the smooth coordinate change and reflection. The claimed SUCP dependency, if matched, forces local zero and yields the contradiction.
6. At finite order m, boundary limits of PDE derivatives give ΔP_m=0; k²u has no term of degree m-2. The case m=1 is automatic.
7. The physical field is nonzero by connectedness and coefficient-one incident-plus-O(1/r) asymptotics. Continuity of a nonzero ambient derivative near each boundary point, followed by a finite compact-boundary cover, bounds all boundary orders by one M.

Finding: no critical error or gap.

### 3. lem:polynomial_planes

1. After rotation write P=sum_a t^a P_a(y). Harmonicity gives (a+2)(a+1)P_(a+2)=-Δ_y P_a.
2. If t² divides P, P0=P1=0 and recurrence forces P=0, including for complex coefficients.
3. If P0=0, the same recurrence annihilates even normal powers, proving reflection oddness.
4. Oddness in two planes gives invariance under rotation through twice their acute unoriented angle around the intersection line.
5. The finite cylindrical angular expansion has frequencies |j|≤m; reflection oddness removes j=0. A nonzero frequency obeys exp(2ijα)=1, so α/π=p/q with q dividing |j|, 2≤q≤m.

Finding: no critical error or gap.

### 4. lem:flat_composition

1. Hadamard division is legitimate for a smooth complex F and a smooth real graph: F=(t-h1)a.
2. Since t-h1 has initial term t and F has finite initial term Pm, a has initial nonzero term Q_(m-1) and Pm=t Q_(m-1).
3. On the open set A, h2-h1 is nonzero, so b(y)=a(y,h2(y))=0. Every derivative of b vanishes at each point of A; continuity along A approaching 0 makes every derivative vanish at 0, independently of thickness or finite-order graph separation.
4. Because h2=O(|y|²), the degree m-1 jet of b is Q_(m-1)(y,0), also when m=1. Flatness therefore forces t to divide Q, giving the forbidden t² divisor of Pm.

Finding: no critical error or gap.

### 5. lem:physical_tangency

1. At same-side tangency the local common exterior is the connected graph epigraph H={t>max(h1,h2)}; exposure makes it meet E, so it lies entirely in E.
2. Where h2>h1, the second graph is inside G1. Continuity of the equal fields from H gives U1=0 on that graph. A smooth extension of U1 is used only for Taylor expansion and division, not as a PDE solution.
3. If either strict graph inequality accumulates at the contact, flat composition contradicts the finite harmonic jet of the corresponding physical field. Absence of both accumulations makes the graphs equal in a neighborhood.
4. For opposite exterior sides, the local common exterior consists of vertical intervals h1<t<h2. The base set A whose intervals belong to E is open, by openness of E and interval connectedness; exposure yields 0∈closure(A).
5. Each upper endpoint for y∈A belongs to G1∩Γ2 and has U1=0 by the boundary limit from its interval. Flat composition again applies and excludes the opposite-side case.

Finding: no critical error or gap.

### 6. lem:component_propagation

1. At an exposed equal-germ point, the connected common exterior half-neighborhood lies in E, making all nearby coincident boundary points exposed; hence C is relatively open.
2. At a limit of C in Γ1, closedness of Γ2 and ∂E gives an exposed contact, and continuous normals still agree. Physical tangency supplies equal germs, making C relatively closed.
3. An open-and-closed subset is a union of entire connected components. Interchanging indices proves the same on Γ2.
4. A Γ1 component so identified is connected and relatively open and closed in the Γ2 component it meets, using local same-germ equality and compactness, hence is a whole component of both.

Finding: no critical error or gap.

### 7. lem:transverse_angles

1. All derivatives of U1 and U2 agree on the open set E. Taking any E-sequence approaching an exposed contact equates all one-sided boundary jets.
2. The common finite leading polynomial has degree m≤M(D1,k,d) and is harmonic.
3. Restricting Uj to its boundary parametrization q+Ly+O(|y|²) shows Pm(Ly)=0, so Pm vanishes on both tangent planes.
4. The polynomial lemma bounds rational angle denominators by m and M. The acute angle is continuous and takes values in a finite set, hence is constant on each connected subset.

Finding: no critical error or gap.

### 8. lem:closed_crossing_curves

1. Independent signed boundary defining functions provide local coordinates at a transverse contact, and the simultaneous exterior is a connected wedge.
2. Exposure makes the entire local wedge a subset of E and persists along the transverse intersection curve, so T is a smooth embedded one-manifold without boundary.
3. Any limit of T remains in Γ1∩Γ2∩∂E. A tangent limit is impossible because tangency rigidity gives identical germs and excludes nearby transverse points; a transverse limit lies in T.
4. Thus T is closed in the compact boundaries, hence a compact smooth one-manifold. A finite cover by connected coordinate neighborhoods proves finiteness of components; each connected compact one-manifold without boundary is a circle.

Finding: no critical error or gap.

### 9. thm:exposed_geometry

1. Parts 1–3 and 5 follow from the preceding lemmas without adding assumptions.
2. If both boundaries are connected and a tangential exposed contact exists, propagation gives equality of the entire boundaries and their local inner sides.
3. The bounded regular open obstacles are then equal: each complementary component has constant membership, boundary crossings agree, and the unbounded component has zero membership.
4. No conclusion about the original full uniqueness problem or disjoint-boundary pairs is taken.

Finding: no critical error or gap.

### 10. Scope limitations and first open implication; Reproducibility (prerequisite)

1. The text expressly leaves the original full physical uniqueness implication open; this is outside the declared A–D goal and is not a gap in that scoped goal.
2. The proof does not claim the smooth Taylor extensions satisfy Helmholtz across a boundary and does not use floating-point computations as a premise.

Finding: no critical error or gap.

### 11. New global reduction proof — Dependencies and scope

1. The elementary boundary-containment assertion is valid: away from Γ1∪Γ2 a small ball is either outside one closed obstacle or in the open common exterior; if it intersects the component E it lies in E.
2. Compact smooth boundaries have finitely many connected components, because connected coordinate neighborhoods admit a finite subcover.
3. The boundary-and-inner-side determination of bounded one-sided regular open sets follows from constant membership on complementary components and matching jumps across the smooth boundary.

Finding: no critical error or gap.

### 12. lem:filled_union_reduction

1. E contains the exterior of a sufficiently large ball, so D*=R³\closure(E) is bounded and open. Every point of Dj has an open obstacle neighborhood disjoint from closure(E), hence Dj⊂D*.
2. If q∈∂E lies on Γ1 only, q cannot lie in D2 because E approaches it; since q∉Γ2 it lies in G2 and has a neighborhood disjoint from closure(D2).
3. The connected local G1 half-neighborhood meets E, so is wholly in E. At a common boundary point, absence of exposed transversality plus physical tangency gives the same conclusion from identical germs/sides.
4. Thus ∂E is compact, smooth and embedded and E has a local smooth one-sided half-neighborhood at every boundary point.
5. Local two-side occupancy gives ∂D*=∂E. Every point outside E either belongs to ∂E⊂closure(D*) or lies outside closure(E), in D*; openness of E excludes it from closure(D*). Hence R³\closure(D*)=E.
6. The common field on E inherits Helmholtz, incident coefficient one, outgoing radiation and zero traces from the appropriate physical field in each boundary patch. Exterior Dirichlet uniqueness identifies it as the physical field of D*.
7. D1≠D2 forces at least one strict inclusion Dj⊊D*. No hidden common-exterior equality or hidden-intersection assumption has been introduced.

Finding: no critical error or gap.

### 13. lem:whole_component_swallowing

1. At any D1–H boundary contact, containment and one-sided smoothness force tangent planes and exterior normals to agree.
2. GH⊂G1 and connectedness of GH make the unbounded common exterior exactly GH, so every such contact is exposed in the comparison pair.
3. Physical tangency and component propagation make any contacted component Γ of Γ1 an entire common boundary component of H with matching inner side.
4. At a transverse crossing r with Γ2, D2 has open points on both sides of Γ. One side is locally exterior to H, contradicting D2⊂H.
5. Therefore Γ avoids ∂H. Since Γ⊂closure(D1)⊂closure(H), it lies inside H, and its compactness implies positive distance from ∂H.
6. The argument uses exposure only for (D1,H), so it applies even when r was hidden for (D1,D2); the reversed indices give the other assertion.

Finding: no critical error or gap.

### 14. lem:extra_component_in_nested_pair

1. For D⊊H the unbounded common exterior is GH. A component Σ of ∂H touching ∂D becomes an entire common component with the same inner side by containment contact and propagation.
2. If Σ is disjoint from ∂D, it also avoids the open set D⊂H because Σ⊂∂H. Thus Σ⊂R³\closure(D)=GD, and compactness yields positive distance.
3. UD=UH on GH. Continuity of UD in a neighborhood of Σ and zero boundary values of UH give UD=0 at every Σ point.
4. If every ∂H component were common, ∂H⊂∂D. Any additional ∂D component Γ would be disjoint from ∂H and lie in closure(D)⊂closure(H), hence inside H.
5. A nearby exterior-side point of Γ then lies in GD∩H. The connected open set GD is path connected, giving a path to a point outside a large ball. Such a path must cross ∂H⊂∂D, impossible in GD.
6. Thus no additional ∂D component exists; identical boundaries and local inner sides imply D=H, contradicting strict inclusion. At least one disjoint whole zero component exists.
7. No assertion is made that the filled bounded side of that component lies in GD; it may contain obstacle material.

Finding: no critical error or gap.

### 15. lem:exact_closed_crossing_model

1. The factorial series converges locally uniformly with all derivatives and has nonzero linear coefficient. Coefficient recurrence verifies t²J1''+tJ1'+(t²−1)J1=0.
2. For t=3,4 the positive term magnitudes decrease from n=14 onward with ratio t²/[4(n+1)(n+2)], so the alternating remainder puts J1 between S15 and S14. Independent exact-arithmetic output verifies all four displayed fractions and their signs.
3. Continuity yields a zero t0∈(3,4); ordinary ODE uniqueness at t0>0 excludes a simultaneous zero derivative, since that would force the nonzero analytic solution to vanish identically.
4. J1(bρ)(x+iy)/ρ=(x+iy) times an everywhere convergent power series in x²+y², providing the claimed entire extension through the axis.
5. For ρ>0 the radial ODE with angular frequency one gives (Δxy+b²)f=0. Multiplication by sin(az), with a²+b²=k², gives Helmholtz; continuity extends the identity to ρ=0.
6. The plane z=0 and cylinder ρ=R have independent perpendicular normals and meet in a regular embedded circle.
7. The local initial term is ab J1'(t0) exp(iφ0) st, with nonzero coefficient; every circle point has exact order two, V=0 and ∇V=0. This is a regular geometric curve, not a regular-value zero of the complex field.
8. For sufficiently small nonzero s,t the radial/vertical real multiplier is nonzero and fixed along the circle, so V has winding +1 under increasing φ.
9. V vanishes on the unbounded axis. A coefficient-one incident plane wave plus an outgoing scattered field equals exp(ikx·d)+O(1/|x|), so it cannot vanish along an unbounded ray. Thus the auxiliary field is outside the original physical class.

Finding: no critical error or gap.

### 16. thm:global_reduction

1. The four preceding lemmas prove exactly A–D with the original quantifiers, physical normalization, connected-exterior hypotheses and scope limitations.
2. The auxiliary entire model tests insufficiency of local geometry and PDE alone; it is not substituted for a physical scattering solution.

Finding: no critical error or gap.

### 17. Attempted full-goal continuation and first open line; final Reproducibility

1. The original full uniqueness implication remains expressly open: physical incident and radiation constraints must exclude (or realize) the surviving nested zero-component or rational-crossing alternatives.
2. This open implication is outside A–D, so it does not prevent acceptance of a proof of A–D.
3. Fresh verification is independent of the author's assertion that there is no open scoped line; all preceding items and exact series have been checked directly.

Finding: no critical error or gap.

### 18. Whole-proof hypothesis and quantifier audit

1. k>0 is retained in the physical scattering and in a=b=k/√2>0. One fixed incident direction and coefficient one are preserved whenever a comparison obstacle is constructed.
2. Full complex far-field equality, rather than intensity equality, is necessary for Rellich equality of scattered fields; no additional incident directions or frequencies are introduced.
3. C∞ one-sidedness supplies actual domain-side graphs, reflection coefficients and compact boundary jets. It is not silently replaced by analyticity.
4. Connected individual exteriors are used for physical continuation, exposure of nested contacts and the path-to-infinity contradiction in C. The common exterior need not be connected.
5. Whole-boundary Dirichlet data supplies every zero surface and trace. Radiation and incident normalization ensure nontriviality and exclude the auxiliary V from the physical class.
6. Distinctness is used precisely for a proper inclusion in A and for existence of an additional ∂H component in C.
7. No theorem about the bounded filled interior of Σ is asserted, and no rational-angle test is applied to an auxiliary field as if it were a physical scattering solution.
8. All 17 preceding sequential items and all referenced-dependency checks have no detected critical errors or gaps. The explicit original full-goal open arrow is outside the A–D statement.

Finding: no critical error or gap.

## External dependencies

### Scope, hypotheses, and dependencies; lem:boundary_finite_order

A is a real symmetric matrix with coefficientwise Lipschitz bounds and two-sided uniform ellipticity. The equation has divergence form and no lower-order terms. H_loc^(1,2) means the usual real H¹_loc weak solution space. Infinite order in (1.7) is integral_Br u²=O(r^N) for every N, the same definition used in the proof. No positivity assumption on u is required.

- [Primary source](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf): printed pp. 245–246: (1.1)–(1.3), (1.7), Theorem 1.2(i); pp. 256–257: doubling/SUCP proof (3.5)–(3.7).
- [Primary source](https://iumj.org/article/3224/): authors, title, volume/issue and pp. 245–268; direct page open returned Internal Error but primary PDF was available.

- The exponential lift removes the Helmholtz zero-order term, yielding a genuinely divergence-form homogeneous equation in n=4≥3.
- On a sufficiently small connected reflected box the extended A is real symmetric uniformly elliptic and globally Lipschitz; the original smooth coordinate matrix has exactly zero mixed normal/tangential entries.
- The odd extension is a real H¹ weak solution. The reflected weak-test identity is valid because the positive-half test is a difference with zero boundary trace.
- Flat one-sided jets yield arbitrarily high pointwise powers after the smooth coordinate change; integration over four-dimensional balls gives (1.7).
- The paper's temporary normalization that the domain contain closure(B2) is obtained by translation and scaling of a smaller ball; it imposes no restriction on this local application.
- Theorem 1.2(i) gives local zero and the ordinary interior continuation gives the required contradiction. Theorem 1.3 and §2 are source-internal proof dependencies, not additional hypotheses on this field.

Finding: no wrong citation, mismatched definition, or unsupported specialization. The arXiv-first query records and web fallback are preserved under raw/ for the explicitly cited paper references.

### Scope, hypotheses, and dependencies — arXiv:1909.10174 (motivation only)

The paper's nodal planes are flat cells contained in the interior of an open Helmholtz solution domain, extended in the plane by analytic continuation. They are not one-sided curved obstacle-boundary patches. The two cited theorem numbers do address nodal-plane intersections and rational/irrational angles. Its Definition 1.4 uses scaled integrals of |u|, whereas this proof uses the first nonzero Taylor jet; these definitions are not silently identified. The submitted proof explicitly declines to import these theorems and independently proves its harmonic tangent-polynomial facts.

- [Primary source](https://arxiv.org/pdf/1909.10174): Definition 1.1, Definition 1.2, Definition 1.4; Theorems 2.7 and 4.3; Remark 4.4.

- No step of A–D depends on applying the arXiv theorem to a curved boundary.
- The first nonzero homogeneous polynomial and reflection/Fourier proof were checked directly, rather than inferred from the cited article.

Finding: no wrong citation, mismatched definition, or unsupported specialization. The arXiv-first query records and web fallback are preserved under raw/ for the explicitly cited paper references.

### Standard named dependencies: Rellich/exterior uniqueness, interior continuation, and local smooth Dirichlet regularity

Two outgoing Helmholtz fields with equal full complex far fields agree outside a common ball and hence throughout any connected common exterior component meeting that ball. A homogeneous outgoing exterior Dirichlet solution is unique. A Helmholtz solution with smooth Dirichlet trace on a C∞ boundary is locally C∞ up to that boundary.

- [Primary source](https://library.slmath.org/books/Book47/files/colton.pdf): Theorem 3.1 (Rellich's lemma), printed p.80; spherical-harmonic proof; common-unbounded-component continuation in proof of Theorem 3.5.
- [Primary source](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf): Theorem 4.31 and Corollary 4.32, printed p.116; boundary-flattening proof of Theorem 4.30, printed pp.115–116.

- Use the scattered-field difference, which is outgoing with zero far field, on the complement of a common ball. Rellich plus analytic continuation applies to E, not hidden components.
- For exterior Dirichlet uniqueness, apply Green's identity to a truncated exterior. Zero boundary trace makes the imaginary boundary flux there zero; outgoing asymptotics give k times the squared far-field norm on the far sphere. Thus the far field vanishes and Rellich and connectedness give zero throughout the exterior.
- Constant-coefficient Helmholtz solutions are real analytic at interior points; hence the interior continuation used here needs no continuation through a smooth boundary.
- Local flattening and the boundary H^(m+2) estimates bootstrap Δu=-k²u to all Sobolev orders on each compact smooth Dirichlet patch, then Sobolev embedding gives one-sided C∞. The unbounded global domain is irrelevant to these localized estimates.
- For complex fields, apply the real regularity and continuation statements to real and imaginary components; k is real and positive.

Finding: no wrong citation, mismatched definition, or unsupported specialization. The arXiv-first query records and web fallback are preserved under raw/ for the explicitly cited paper references.

## Exact computation

[exact_series_certificate.py](series_audit/exact_series_certificate.py) uses only Fraction and integer factorial arithmetic. [raw_output.txt](series_audit/raw_output.txt) records all four exact interval endpoints and successful assertions. At t=3, the tail ratio beginning at n=14 is 3/320; at t=4 it is 1/60. The ratios subsequently decrease. Thus S15≤J1(t)≤S14. The t=3 lower bound is positive and the t=4 upper bound is negative. This is an exact series sign certificate, not a scattering computation.

The series-derived ODE, ordinary ODE uniqueness at the positive zero, the cylindrical Helmholtz identity, the nonzero quadratic st term, and the angular factor exp(iφ) justify the rest of part D analytically. The zero axis contradicts coefficient-one incident-plus-outgoing asymptotics along an unbounded ray.

## First unsupported or open implication

Within the declared A–D theorem: none detected.

Exactly one first open arrow toward the original full goal remains:

> Full coefficient-one plane-wave boundary and radiation constraints ⇒ exclusion of every surviving distinct equal-data pair, including the nested zero-component and rational-crossing alternatives.

This arrow is outside the current theorem. No global claim or canonical state was promoted.

## Reproducibility and execution boundaries

Read the input and the 18 numbered checks above, then compare Garofalo–Lin printed pp.245–246 and pp.256–257 in sources/garofalo_lin_1986.pdf. Its two statement pages were rendered and inspected; no boundary analyticity or analytic continuation through a smooth surface was presumed.

Run the exact certificate from this verification workspace:

~~~powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T153713Z_caf382f86e51/series_audit/exact_series_certificate.py'
~~~

All model-backed mathematical roles used the configured or explicitly selected gpt-6-astra / ultra pair. Visibility was restricted to the supplied proof/statement, cited sources and the relevant series certificate. No prior verdict was consulted. All new outputs are within this isolated verification workspace. No installation, runtime replacement, B modification, Git branch change, publication, merge, canonical control edit, or Goal manipulation was performed. This is an informal independent proof audit, with no Lean/formal-proof claim.

