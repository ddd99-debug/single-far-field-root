# Scoped proof-verification result

Terminal verdict: PROVED

RH_MODE = AUDIT_RH
Model policy: gpt-6-astra / ultra
Run_id: 20260908T170607Z_df49c79058e2
Native verification verdict: correct

## Declared task and done_when

Verify the user-supplied complete markdown proof of the scoped global-structure statement (A)-(D), check every embedded mathematical item in textual order, verify cited external statements with theorem search first and primary-source fallback, persist findings and write a schema-valid native verification.json. All these conditions are met. This run does not adjudicate the original uniqueness/counterexample alternative.

## Frozen theorem statement

# Global structure of one original fixed-plane-wave far-field fiber

Fix k>0 and d in S^2. Let F be the family of all bounded one-sided C-infinity open obstacles in R^3 with connected individual exteriors and the same full complex far field as a fixed admissible obstacle D_0, for the SAME coefficient-one incident plane wave p(x)=exp(ik x dot d). Each member has the exact physical zero Dirichlet condition on its entire boundary and outgoing scattered field. Neither obstacles nor their boundaries are assumed connected.

There are R>0 and L>R such that every member's closure is in B_R. Put
M=#{n in N_+^3: pi^2|n|^2/(4L^2)<=k^2}, N=2^M and h=M+1.

(A) For every D in F, at most N unbounded common exteriors E(D,H) occur for H in F; at most N members contain D; every inclusion chain in F has at most h members. Finitely many members of F generate, by taking their filled union, a bounded regular-open set K containing all of F. Its exterior is connected, and the common physical field on that exterior vanishes continuously on all of partial K. K is not asserted smooth or admissible.

(B) For every integer m>=0, F_m={D in F: partial D has at most m connected components} is finite. More precisely, b_m=1 and b_j=h[1+(N-1)b_{j+1}] for j=m-1,...,0 give |F_m|<=b_0. Thus any infinite unrestricted F must have unbounded boundary-component counts. Finiteness or uniqueness of the unrestricted F is not asserted.

(C) For every D_1,D_2 in F, let E be their unbounded common exterior and P_all the union of the bounded components of their common exterior. If P_all is nonempty, its closure is at positive distance from closure E. Each bounded component has an open boundary patch on partial D_1 inside G_{D_2} and another on partial D_2 inside G_{D_1}. The difference U_1-U_2 has traces -U_2 and U_1 on these respective patches; no vanishing of these traces is asserted.

(D) The corresponding implication of equality inside pockets is false if the zero Dirichlet condition is removed, even retaining all the stated smooth connected-exterior geometry, the same fixed k,d and coefficient-one incident plane wave, Helmholtz equations, outgoing radiation, exact equality of full far fields, analytic continuation through the complete individual boundaries, and an exposed orthogonal closed crossing circle. For every fixed k,d there is an exact such auxiliary pair with exactly one bounded common-exterior pocket, whose fields agree on E but differ everywhere in that pocket, and whose individual boundary values have modulus at least 3/4. Hence this auxiliary pair is explicitly not an original physical counterexample.

None of (A)-(D) resolves the original alternative of full uniqueness or an exact distinct admissible physical pair.

## Hypotheses and authority

The user-supplied statement and proof are the mathematical task packet. Only that packet, the verifier instructions/runtime configuration, and explicitly referenced primary sources were used. Historical comments, origin hashes, helper agreement, and earlier workflow annotations were not used as mathematical evidence. The detailed proof was independently reconstructed.

Physical hypotheses used: bounded one-sided C-infinity obstacles; connected individual exteriors; common fixed k>0,d; exactly coefficient-one incident plane wave; homogeneous Dirichlet on every boundary component; outgoing scattered fields and equal full complex far fields. Disconnected obstacles and boundaries are permitted. Part D explicitly removes homogeneous Dirichlet.

The root and both bounded independent helper roles used gpt-6-astra with ultra reasoning effort. Local configuration confirms that pair. No runtime, package, model, branch, canonical state, Goal status or external publication was changed.

## Verification report

The complete markdown proof was checked in textual order, including all embedded prerequisites, and establishes the stated scoped conclusions (A)-(D). No critical errors or gaps were found. The boundary finite-order argument correctly reduces to the real, symmetric Lipschitz, uniformly elliptic divergence equation covered by Garofalo-Lin Theorem 1.2(i); its assumptions and infinite-order definition were verified in the primary source: [Garofalo-Lin (1986)](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf). The reflected weak equation, harmonic-jet argument and exposed whole-component propagation are valid. For (A), the common-radius argument, nodal truncation energy identity, cube dimension bound, relative regular-open reconstruction, inclusion-chain bound and finite generated envelope are justified. For (B), each nontrivial envelope cell gains a new entire boundary component, while residual containment choices form a chain of length at most h, proving the stated recurrence. For (C), compactness of the exposed-boundary neighborhoods gives uniform positive separation of all pockets, and the two trace signs are correct. For (D), the explicit geometry, source supports, outgoing spherical-layer calculation and epsilon=1/1600 estimate give exactly one pocket, equal far fields, strictly nonzero pocket difference and own-boundary modulus at least 3/4. The other cited papers are diagnostic only. This verifies the supplied theorem; it neither proves unrestricted uniqueness nor constructs a distinct admissible physical pair.

Critical errors: none.
Gaps: none.
Repair hints: none required.

## Dependencies and source verification

1. Garofalo-Lin 1986, Theorem 1.2(i), assumptions (1.1)-(1.3), infinite-order definition (1.7). The first arXiv theorem retrieval returned no exact match. Web fallback found the exact primary paper. The supplied local PDF/text and rendered printed pages 245-246 were checked directly; section 3's proof context at pages 256-257 was read. The theorem's four-dimensional reflected divergence-equation application is valid.
2. KSS2023, arXiv:2301.04965v2, Theorem 1.2 and Definition 2.1. The theorem search matched the theorem; the primary PDF confirms the stated volume threshold and smooth-density Herglotz definition. It is diagnostic only and supplies no proof premise.
3. arXiv:1909.10174, Theorems 2.7/4.3 and Definition 1.1. The initial search did not match; the primary PDF confirms the interior flat-nodal-plane context. These theorems are motivation only, and are not applied to the one-sided curved boundaries.
4. The standard smooth-boundary elliptic regularity and interior analytic continuation facts are used with their stated local assumptions. The far-field uniqueness implication is also explicitly reconstructed by spherical harmonics within FE.
5. Every remaining mathematical implication is proved in the supplied embedded blocks and was checked below.

Primary source links: [Garofalo-Lin](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf), [KSS2023](https://arxiv.org/pdf/2301.04965v2), [nodal planes](https://arxiv.org/pdf/1909.10174).

## Ordered deduction checks

Input usability and frozen-assumption extraction are recorded as statement_checks item 1. The following items preserve the proof's textual order.

### 2. CP: scope and stated continuation dependencies

1. Rellich is invoked for radiating differences with exactly equal full complex far fields outside a common obstacle-containing ball; it supplies equality only on the unbounded common exterior after connected unique continuation.
2. Boundary regularity is local C-infinity regularity with homogeneous smooth Dirichlet data, not analytic extension across a C-infinity surface.
3. Garofalo-Lin is the only non-elementary imported proof dependency; its external statement match remains to be checked in the reference stage. The local reduction demands real, Lipschitz, symmetric, uniformly elliptic divergence coefficients in four dimensions.

Finding: no critical error or gap.

### 3. lem:boundary_finite_order

1. If all complex jets vanish, choose a locally nonzero real or imaginary component w; local identically-zero components on every patch would contradict connected interior unique continuation.
2. The lift v(x,s)=exp(ks)w(x) is harmonic since Delta_x w=-k^2 w and partial_s^2 exp(ks)=k^2 exp(ks); it vanishes on the cylindrical Dirichlet patch.
3. Boundary normal coordinates make the normal/tangential metric blocks orthogonal. A=sqrt(det g)g^{-1} is real symmetric smooth and uniformly elliptic on a small half-box.
4. Even reflection of the diagonal blocks preserves ellipticity and gives Lipschitz coefficients. Odd zero-trace reflection of v lies in H^1 and solves the divergence equation weakly: the paired test function vanishes at t=0 and mixed blocks are zero.
5. Infinite Taylor vanishing gives every power pointwise bound, hence every L2 order after coordinate change and reflection. Applicable interior SUCP would force the chosen nonzero local component to vanish.
6. The first finite degree m>=1 term is harmonic by comparing degree m-2 in the boundary limit of the PDE; no exterior PDE for a smooth auxiliary extension is asserted.
7. For a physical total field, connected unique continuation and p+O(1/r) prohibit local zero. Compactness of the smooth boundary and continuity of a chosen nonzero finite derivative at each point give a finite uniform bound for that fixed field.

Finding: no critical error or gap.

### 4. lem:polynomial_planes

1. Rotating a real linear form to t, harmonic coefficient recurrence (a+2)(a+1)P_(a+2)=-Delta_y P_a proves t^2 cannot divide a nonzero harmonic P.
2. Vanishing on t=0 eliminates all even t powers, hence reflection is odd.
3. Two odd reflections yield invariance under twice the angle about the intersection line. Finite polynomial angular frequencies satisfy |j|<=m; the j=0 part vanishes by oddness.
4. A nonzero frequency therefore satisfies exp(2ij alpha)=1, giving alpha/pi=p/q, q divides |j| and 2<=q<=m for an acute distinct-plane angle.

Finding: no critical error or gap.

### 5. lem:flat_composition

1. Hadamard division holds for smooth real or complex F: F=(t-h1)a. As h1 has vanishing value and gradient, the first nonzero term is P_m=t Q_(m-1).
2. On the open strict-inequality set A, the second zero relation makes b(y)=a(y,h2(y)) identically zero. All b derivatives vanish on A and at the accumulation point 0 by continuity, without any thickness assumption on A.
3. Because h2=O(|y|^2), the degree m-1 term of b is Q_(m-1)(y,0). Its vanishing implies t divides Q, hence t^2 divides P, contradicting the preceding lemma, including m=1.

Finding: no critical error or gap.

### 6. lem:physical_tangency

1. Same exterior sides give a connected local epigraph above max(h1,h2). Exposure at q ensures it meets E, so that entire local common exterior lies in E.
2. On h2>h1, the second graph is an interior zero surface for U1 by equality on E and the zero U2 trace. Flat composition excludes accumulation at q; interchange indices for h1>h2. Absence of either accumulation yields equal germs.
3. Opposing sides give intervals h1<t<h2. The base set of intervals in E is open and accumulates at 0 by exposure. Their upper endpoints are zero points of U1 inside G1, again violating flat composition.
4. Thus the exterior normals agree and the obstacle germs agree; no hypothesis of boundary analyticity was substituted.

Finding: no critical error or gap.

### 7. lem:component_propagation

1. The exposed same-germ set C is relatively open in each boundary using the connected coincident exterior half-neighborhood.
2. For a convergent sequence in C, closedness of the other boundary and partial E preserves common exposure; continuity of outward normals preserves agreement. Physical tangency gives the limiting same germ, proving relative closedness.
3. C is therefore a union of connected components of each boundary. An entire component identified in one boundary is both open and closed within the component of the other boundary that it meets, so it is an entire component there as well.

Finding: no critical error or gap.

### 8. lem:transverse_angles

1. Equality on the open E gives equality of every ambient derivative there. Smooth one-sided extensions to each own boundary allow passing along a sequence in E to q, proving identical boundary jets.
2. The common first nonzero finite harmonic jet restricts to zero on each tangent plane by the leading Taylor term of a smooth boundary parametrization.
3. The polynomial-plane bound supplies the rational angles, with denominator bounded by the fixed reference field's order bound. Continuity into the finite angle set makes the angle constant on connected exposed transverse subsets.

Finding: no critical error or gap.

### 9. lem:closed_crossing_curves

1. Independent defining differentials supply a local coordinate wedge whose simultaneous exterior quadrant is connected. Exposure persists along the local transverse intersection curve.
2. Any limit of exposed transverse points remains in both boundaries and partial E. A tangential limit would have equal obstacle germs on a neighborhood, contradicting nearby transverse points.
3. The locus is consequently a closed subset of a compact boundary and a smooth one-dimensional embedded manifold without boundary. A finite cover by connected coordinate neighborhoods gives finitely many components; each compact connected component is a circle.

Finding: no critical error or gap.

### 10. thm:exposed_geometry

1. Parts 1-3 and 5 use exactly the preceding local statements with no new obstacle assumptions.
2. For part 4 an exposed tangency gives one full shared component; connected boundaries make the entire boundaries equal. Boundedness and agreeing one-sided interiors then determine the same obstacle, consistent also with the later boundary-determination lemma.
3. The CP conclusion is scoped to exposed geometry; it makes no assertion that equality propagates into a bounded common-exterior component or that all obstacles coincide.

Finding: no critical error or gap.

### 11. FE: definitions and physical dependency boundary

1. One-sided C-infinity obstacles and their exteriors are regular open; boundedness gives compact boundary. Local regularity and exterior analyticity are exactly the physical background stated.
2. The scattered field normalization is consistent for all members. The diagnostic KSS Herglotz construction is expressly unused and cannot replace the coefficient-one incident wave.

Finding: no critical error or gap.

### 12. FE Lemma 1: exterior matching and a common containing ball

1. For each spherical-harmonic coefficient the Helmholtz radial ODE is a_lm''+2a_lm'/r+(k^2-l(l+1)/r^2)a_lm=0. Radiation selects h_l^(1); its leading coefficient (-i)^(l+1)/k is nonzero.
2. Zero full far field makes every outgoing coefficient zero; spherical-harmonic completeness and connected analytic continuation give equality on E(D,H) only.
3. Choose a beyond the fixed obstacle and where |u_D0^s|<1/2. If a comparison obstacle has a maximal-radius point q with |q|>=a, the ray tq, t>1, lies in the common unbounded exterior.
4. As t decreases to 1, U_H tends to its zero boundary value, whereas |U_D0(q)|>1/2, a contradiction. Empty obstacles are harmless. Taking R>a supplies a common strict containing ball.

Finding: no critical error or gap.

### 13. FE Lemma 2: a fixed-cube bound for localized nodal domains

1. A real nonzero v has one strict sign on each nodal component O. Its zero extension through smooth zero-Dirichlet patches is continuous and locally Lipschitz; its gradient is bounded on a compact neighborhood of closure B_R.
2. Every boundary point of O either has v=0 inside G_D or zero boundary trace on partial D. Thus w_epsilon=(v-epsilon)_+ restricted to a positive O has compact support inside O, since closure O is compact in Q.
3. Local Lipschitz composition inside O and local zero values near partial O give a compactly supported H^1 function. Convolution within O approximates it by test functions, establishing H_0^1(O).
4. Dominated convergence of w_epsilon and its gradients gives w_O in H_0^1(Q) and H_0^1(O), with gradient 1_O grad v. Testing the weak equation and passing epsilon to zero gives exactly integral |grad w_O|^2=k^2 integral |w_O|^2.
5. Negative nodal components use -v. Distinct components give disjoint a.e. function and gradient supports, hence both orthogonalities.
6. The cube sines have normalization L^(-3/2) and eigenvalues pi^2|n|^2/(4L^2). Parseval and H_0^1 density give both series identities.
7. Any nonzero function orthogonal to all M modes with lambda<=k^2 has strictly larger Rayleigh quotient. M+1 nodal restrictions would yield a nonzero linear combination orthogonal to those modes but with quotient exactly k^2, a contradiction. No regularity of partial O is assumed.

Finding: no critical error or gap.

### 14. FE Lemma 3: nodal-domain encoding of the entire common exterior

1. v=Re U_D is nontrivial along x=rd with kr in 2pi Z, where v=1+O(1/r). Its analytic zero set has empty interior in the connected exterior.
2. A relative boundary point of E in G_D must lie on partial H, by excluding both an interior G_H ball and an interior H neighborhood. Equality on E and the zero H trace make U_D, hence v, zero there.
3. A path in a nodal domain cannot cross that relative boundary. Every nodal domain is wholly inside or wholly outside E; the latter must lie in B_R, giving a finite excluded-index set.
4. At a relative boundary point, a smooth one-sided H chart inside G_D has its connected exterior half in E and a nonempty obstacle-side open piece outside closure E. Thus E=int_GD closure_GD E.
5. The retained nodal domains are exactly E intersect {v!=0}, dense in E. Relative regular-openness therefore reconstructs E uniquely from the excluded finite subset, including hidden-pocket exclusion without equality in pockets.

Finding: no critical error or gap.

### 15. FE Lemma 4: filled finite unions and finite generation

1. The finite closed union C of obstacle closures has a unique unbounded complementary component O because it contains the common exterior of a ball.
2. Any boundary q of O lies on at least one obstacle boundary and on no obstacle interior. The open obstacle side near q is disjoint from closure O, proving O is regular open.
3. The regular complement K=R^3 minus closure O is regular open, bounded, has exterior O and the same boundary. Every open A_j disjoint from O lies in K.
4. O is connected and unbounded inside each pairwise common exterior, so all fields agree there. At any boundary point one fixed touching obstacle supplies a smooth exterior zero trace for every approach within O.
5. Choose one representative per attained E(D0,H), at most 2^M, and include D0. Their joint O is contained in each representative exterior E(D0,Dj). Equality of a comparison H's relative envelope to one representative makes H disjoint from O, hence H subset K.

Finding: no critical error or gap.

### 16. FE theorem: finite common exteriors and finite generating envelope

1. The common R,L and cube count work uniformly for every reference D. At most 2^M excluded-index sets prove the envelope bound.
2. For D subset H, connectedness of G_H gives E(D,H)=G_H. One-sided regular openness recovers H=R^3 minus closure G_H, proving the superset cardinal bound.
3. In a strictly increasing finite chain, exteriors strictly decrease and their excluded-index sets strictly increase, by the reconstruction formula. At most M indices permit at most M strict steps.
4. Any total order with M+2 distinct elements contains such a forbidden finite chain; no least element of an infinite family is needed.
5. The finite generated envelope has precisely the asserted regular-open and field properties. Smoothness or admissibility of K is not claimed.

Finding: no critical error or gap.

### 17. Finite strata: dependency boundary and lem:boundary_determines_connected_exterior_obstacle

1. The imported FE constants are N=2^M and h=M+1, uniform in reference choice; CP is imported only as exposed same-side germ propagation to a full connected component.
2. For a common complete boundary Sigma, each connected exterior lies in the unbounded component X of R^3 minus Sigma and is both relatively open and closed there, since its boundary lies in Sigma.
3. Each exterior therefore equals X; regular openness recovers the same obstacle. Sharing m prescribed distinct entire components in F_m exhausts the boundary and permits at most one member.
4. For m=0, a bounded open subset of connected R^3 with empty boundary is empty; whether it is admitted or not, cardinality is at most one.

Finding: no critical error or gap.

### 18. lem:one_envelope_adds_a_new_common_component

1. A nontrivial envelope E proper in the connected G_D has a nonempty relative boundary. Select q there, so q is in G_D.
2. For every H in the cell q lies on partial H. A local one-sided H chart within G_D has its exterior half exactly equal to E locally because that half is connected and meets E.
3. All H in the cell have identical same-side boundary germs at q. For H and H*, the fixed connected unbounded E lies in E(H,H*) and approaches q, so the germ is exposed for this pair.
4. CP consequently propagates it to an entire common connected boundary component. The new component contains q in G_D, whereas all prescribed old components lie in partial D, so it is distinct.

Finding: no critical error or gap.

### 19. lem:the_trivial_cell_is_a_strict_containment_cell

1. E(D,H)=G_D implies G_D subset G_H. Complements give closure H subset closure D, and openness of H plus regular openness of D gives H subset D.
2. Deleting the reference D makes this inclusion strict for every remaining member in the trivial cell.

Finding: no critical error or gap.

### 20. lem:finite_stratum_induction

1. Descending induction on shared-component count starts with b_m=1. For a reference D in the j-component subfamily, its self-envelope G_D consumes one of at most N possible envelope values.
2. Each of at most N-1 nontrivial cells gains a new entire component and has cardinality at most b_(j+1); adding the removed reference accounts for at most 1+(N-1)b_(j+1).
3. The sole residual trivial cell consists of strict subsets of that reference. Repeating only inside that cell gives one strict descending reference chain.
4. Uniform chain height h ensures at most h stages, because a nonempty residual after h chosen references would give h+1 comparable distinct members.
5. Counted cells are removed and disjoint, and the final residual is empty; this proves b_j=h[1+(N-1)b_(j+1)] even when the initial subfamily is not assumed finite.

Finding: no critical error or gap.

### 21. Finite strata: qualitative reconstruction, scope checks and thm:finite_boundary_component_strata

1. The infinite-subfamily formulation is the same finite-cell argument; any repeated trivial-cell choices form a prohibited long inclusion chain, while nontrivial cells add distinct full boundary components.
2. The listed checks use q in G_D and E subset E(H,H*) and do not assume equality on bounded common-exterior components.
3. Taking j=0 yields |F_m|<=b_0. If F had a bounded boundary-component count it would be contained in one finite F_m. The conclusion does not set b_0=1, nor bound component counts across F.
4. For m=1 the recurrence gives b_0=hN=(M+1)2^M, including the M=0 edge case.

Finding: no critical error or gap.

### 22. Pocket block: hypotheses and dependency boundary

1. P_all is the pocket block's F=C minus E; it is not the physical fiber denoted F elsewhere. All components other than the unique unbounded E are bounded because C contains the complement of a large ball.
2. Physical separation uses exactly equality on E and CP's tangency rigidity. The auxiliary cap-shell construction deliberately removes zero Dirichlet data, retaining fixed k,d and the coefficient-one incident field.

Finding: no critical error or gap.

### 23. lem:uniform_pocket_separation

1. A boundary point of E must lie in Gamma1 union Gamma2, since outside those boundaries each obstacle membership is locally fixed.
2. At a single-boundary point, approach from E forces the point into the other exterior; the common exterior is locally a connected half-box. At transverse double points, defining functions give a connected quadrant times an interval.
3. At a tangential exposed double point CP identifies germs and exterior sides, again giving one half-box. Each connected local common exterior meets E and therefore lies wholly in E.
4. A finite open cover of compact partial E excludes every pocket. A positive tubular neighborhood of partial E lies within that cover, giving one distance bound for their entire union.
5. For x outside E, distance to E equals distance to partial E by the segment first-entry argument and approximation from E. Passing to closures preserves the positive lower bound.

Finding: no critical error or gap.

### 24. lem:two_boundary_colors

1. A path in connected open G1 from x in bounded P to a far exterior point has a first exit q from P. It stays in G1, and q is on Gamma2: if q remained in the open common exterior a connected small ball would put it in P.
2. A one-sided Gamma2 chart wholly inside G1 has its exterior half connected and meeting P, giving a nonempty relatively open pocket-boundary patch. Swapping indices gives the other color.
3. Taking own-boundary Dirichlet traces yields W=-U2 on Gamma1 inside G2 and W=U1 on Gamma2 inside G1. No zero trace of the other analytic field is inferred.

Finding: no critical error or gap.

### 25. lem:explicit_cap_shell_geometry

1. R=pi/k>0, a=R/10, b=11R^2/50 satisfy a^2+b=23R^2/100<R^2 and a^2/b=1/22. The annular closure bounds keep each obstacle away from r=0 and bounded.
2. The radial and tangential gradient parts of f_+/- are perpendicular. Simultaneous gradient zero would require r=R and t=+/-1, where f cannot vanish since b is not a^2. Thus complete boundaries are smooth regular levels and one-sided.
3. The angular base cap t>-1/22 for D+ is connected; radial segments to r=R prove connectedness. Reflection proves it for D-.
4. In each exterior, radial motion away from R increases f. Inner points reach the central ball and the opposite-axis opening; outer points reach a large sphere. These explicit paths prove connected individual exteriors.
5. The common-exterior inequality (r-R)^2>a^2+b|t| gives exactly one star-shaped inner pocket P and one radially connected outer E.
6. All closure P radii are <=R-a and closure E radii >=R+a, with equality along equatorial rays, proving distance exactly 2a.
7. Subtracting the two zero-level equations yields exactly t=0, r=R+/-a. Both crossings are transverse. The outer gradients have dot product 4a^2-(b/(R+a))^2=0 because b/(R+a)=2a. Only the outer circle belongs to partial E.

Finding: no critical error or gap.

### 26. Pocket block: additional global topology

1. The intersection of the two obstacle closures, equivalently the closure of their open intersection, has coordinates u=r-R, t and azimuth with u^2+b|t|<=a^2.
2. These points satisfy r>0 and |t|<=1/22, avoiding the axis, so the azimuth coordinate on S^1 is valid and the coordinate map is injective.
3. The planar factor is compact convex with nonempty interior, hence a closed disk; its product with S^1 is a closed solid torus. This is explanatory topology, not a hidden PDE-gluing premise.

Finding: no critical error or gap.

### 27. lem:exact_global_helmholtz_continuation_test

1. The outgoing kernel solves Helmholtz away from x=y by radial differentiation; its uniform compact-source far-field expansion and radial derivative give radiation and the stated normalization.
2. The denominator defining chi is positive for every t. Flat H makes chi smooth, between zero and one, with support cutoff thresholds +/-eta, eta=1/44.
3. On S, support f+ has t>=-1/44>-1/22, compactly inside D+; support f- is compactly inside D-. Consequently A+ and A- solve Helmholtz throughout their respective exterior neighborhoods and extend real analytically across the entire own boundary.
4. The definition A-=-integral Phi f- makes A+-A- the constant density lambda=-1/R single layer. Polar integration gives R/(2ikr)[exp(ik(r+R))-exp(ik|r-R|)].
5. Since kR=pi, multiplying by lambda gives sin(kr)/(kr) for 0<r<R and zero for r>R. At r=0 the integral equals 1, consistent with the analytic sinc limit.
6. The positive source-to-boundary distance delta_* yields |A_+/-|<=R/delta_* on own boundaries. The distance-defined epsilon=delta_*/(4R) therefore works.
7. For the requested universal choice, at each source-support point g_+/-<=-R^2/200. A segment shorter than R/2 from that point to a boundary remains in R/2<r<3R/2, where |grad g|<2R. The mean-value bound gives length >=R/400; longer segments already satisfy it.
8. Thus delta_*>=R/400, |A_+/-|<=400 on each own boundary and epsilon=1/1600 gives perturbation <=1/4 and |V_+/-|>=3/4.
9. The exact coefficient-one p remains unchanged. The fields agree on E where r>R+a, and the difference far-field coefficient is epsilon lambda R^2 sin(kR)/(kR)=0 for every direction.
10. In P every radius is <R-a<R, so epsilon sinc(kr) is strictly positive and nonzero, including at r=0. This explicitly rules out physical homogeneous Dirichlet admissibility of the auxiliary pair.

Finding: no critical error or gap.

### 28. Pocket block: continuation discussion, failed route and thm:global_pocket_diagnostic

1. Connected individual exterior paths through the two opposite-axis openings continue the common outer germ separately and arrive at values differing by epsilon at the origin.
2. Equality on one component of an overlap does not glue values on all overlap components. No common connected continuation domain with pre-agreed values in P has been established or used.
3. The false generic continuation route is refuted only after dropping Dirichlet. For the actual physical class equality inside pockets remains unproved here, while the opposite-field trace calculation blocks an unsupported homogeneous-Dirichlet premise.

Finding: no critical error or gap.

### 29. Final theorem: global structure of the original fiber, parts (A)-(D)

1. Part A follows from the full FE proof with its common R,L and cube count M, including supersets, chain height and finite generated regular-open hull.
2. Part B composes FE with CP component propagation and the finite-strata induction, using N=2^M and h=M+1 exactly and no connected-boundary restriction.
3. Part C uses CP tangency only at exposed points to exclude all pockets from one collar; individual connected exteriors supply the two boundary patches and exact signs of traces.
4. Part D specializes the explicit construction to epsilon=1/1600, retaining every claimed auxiliary hypothesis while expressly failing Dirichlet. No numerical approximation or physical counterexample is substituted.
5. All conclusion quantifiers match the user statement. The final first open arrow concerns distinct admissible physical fillings and is outside the scoped A-D conclusion.

Finding: no critical error or gap.

## Independent helper review

Two bounded helpers independently audited FE plus finite strata, and the pocket block plus final C/D. Both reconstructed the assigned deductions and found no critical errors or gaps. Their findings were conditional on the exact CP interface. The root independently audited CP, verified its SUCP source, and reconstructed all assigned blocks before synthesis. Helper agreement is corroboration, not the mathematical proof.

## Scope limitations and first open arrow

There is no unproved or false line in the scoped A-D proof detected by this audit. The result is an explicitly scoped mathematical audit, not Lean formalization or a numerical certificate.

Exactly one first open arrow remains for the original problem: exclude or construct two distinct admissible physical sound-soft fillings in the same fixed-plane-wave far-field fiber.

In particular, finite F_m need not be a singleton; no uniform component-count bound is proved for F. K need not be smooth or admissible. Physical equality inside pockets is not proved. The auxiliary pair has nonzero own-boundary values and is not an original physical counterexample.

## Reproducibility

Read the supplied markdown in the same order as the recorded checks. Compare the Garofalo-Lin hypotheses and definition on printed pages 245-246 with the real four-dimensional lift and reflected weak equation. Recompute the cube sine identities symbolically, then check relative regular-openness and the component-gain induction. For D, check the exact shell inequalities, constant-density layer integral and source-distance bound R/400 with epsilon=1/1600.

All conclusions are symbolic; there is no floating-point or executable mathematical computation premise. Native raw theorem retrieval responses, full ordered checks and source-check details are preserved in audit_logs. verification.json was written by write_verification_output after native schema validation. CHECKSUMS.sha256 covers the stable run artifacts and prompt.md, excluding itself and the runtime-managed log.md, which is still open and being appended to by the harness. Frozen source hashes are recorded separately in SOURCE_MANIFEST.json.
