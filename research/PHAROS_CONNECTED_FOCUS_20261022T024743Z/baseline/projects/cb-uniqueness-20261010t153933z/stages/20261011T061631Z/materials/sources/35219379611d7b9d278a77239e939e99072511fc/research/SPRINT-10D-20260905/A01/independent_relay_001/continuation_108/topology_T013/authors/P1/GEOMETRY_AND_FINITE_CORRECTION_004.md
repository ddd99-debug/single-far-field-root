# P1: common-fluid checks and finite-stem correction test

Author research, proposal (ii) of SHARED_MODEL_001 only. This addendum supplies the independent geometry checks requested by the lead and records the finite, non-small correction attempt. It does not introduce another connection proposal. Read ACTUAL_STEM_TEST_003 for the actual small-surgery response proof.

## 1. Topology with every wall present

Start with the disjoint central ball-like body H_j and N solid tori. Attach the N tubes along the prescribed star tree, one at a time. Each attachment is a 1-handle joining two previously different connected components along boundary disks. The new boundary is their connected sum: remove the two disks and join their boundary circles by the tube annulus. Induction gives one boundary component of genus N. The material is a handlebody of genus N: the original N torus core loops survive, and the attaching tree creates no additional graph cycle. Thus its fundamental group is free of rank N, rather than trivial when N>0. All collar roundings are local isotopies inside the disjoint attachment neighborhoods, so they change neither assertion.

The buried endpoint hemispheres are interior material. They are not omitted exposed caps. All exposed tube sides and rounded attachment surfaces are physical zero walls. A connected smooth compact embedded boundary separates space into its bounded and unbounded sides. The constructed connected material occupies the bounded side and has no other boundary component; hence its whole exterior is connected. Knotting, if introduced by a different allowed embedding, would not by itself create a bounded complementary component; the current explicit azimuth construction needs no knotting. This proves CB, not SC. It is the same elementary tree attachment proof as C096, not a new topological mechanism.

## 2. A central witness of distinctness

At the fixed anchor, B minus closure(A) contains an open ball. The finite curve union K_1 has empty interior. Choose x in that shell outside K_1 and then a closed ball Q around x with strictly positive distance from closure(A), the remote tori C, K_1, and partial B. For all sufficiently small epsilon in (1) of ACTUAL_STEM_TEST_003, Q is disjoint from D_1,epsilon and lies inside B subset D_2,epsilon. The two materials therefore remain distinct.

This reasoning needs neither different nor separated K_1,K_2: even identical stems do not fill the open central gap. It survives additional deformations tending to the identity in C0 with a fixed small displacement budget, because a smaller concentric ball retains the same strict margins. It gives no such conclusion for unrestricted finite changes capable of filling that gap. A claim for the non-small family must separately retain distinctness; topology alone does not do so.

## 3. Common-fluid accessibility near a fixed remote patch

The union of the two old materials is B union C. Its exterior is connected. Fix a remote torus patch P' separated from all attaching points and from every remaining segment of both finite curve systems. Compact embedded curves meeting the torus only at their specified endpoints allow such a smaller open patch. For the moving-graph screen one must also require this positive separation; a bare graph sketch is insufficient.

Choose a fixed outward normal collar over P' of positive height s0 small enough to avoid all old materials except its own torus. Pick a point at a strictly positive height. In the connected old exterior there is a finite polygonal path from this point to a sphere enclosing the whole configuration. It can be perturbed inside that open exterior to avoid K_1 union K_2: finitely many smooth one-dimensional arcs have codimension two in three dimensions. More explicitly, finitely many small transverse displacements of polygon vertices can avoid their intersection sets, then short detours around any remaining transverse encounters stay inside the open fluid. A compact such path has positive clearance from both old solids and both compact curve systems. It survives the O(epsilon) neighborhoods and O(epsilon) node offsets for sufficiently small epsilon.

The fixed normal collar is free of stems. Above the larger of its two small node graphs, vertical segments and a horizontal segment at a fixed positive height connect to that path. Every point used to approach the upper graph consequently belongs to the unbounded common fluid. The segment between the graphs is genuine fluid of the lower-wall device, without a cap, seam, extra material sheet or artificial source. No comparison is made in hidden common fluid or inside the opposing solid.

Coincidence or crossings of K_1,K_2 do not invalidate this construction. Their union is still finite and one-dimensional; positive clearance is chosen after that union is fixed. It is not uniform for moving or proliferating curve systems, vanishing patch clearance, or finite non-small material that closes the path. Those are outside the proved small-surgery screen.

## 4. Scope of the actual small-surgery exclusion

ACTUAL_STEM_TEST_003 proves the fixed-plane H1 response estimate by the exact C068 req2b cutoff/form argument, with the additional root-wall cutoff written out. Its C1 convergence is only on the fixed regular remote chart above. It makes no C1 claim at a shrinking stem wall.

For the explicit node offsets 2epsilon and epsilon, the actual lower-wall field on the upper wall has modulus at least c epsilon whenever the old far fields agree. If they do not agree, convergence itself preserves their nonzero far-field difference. Therefore the explicit family has unequal full far fields for sufficiently small positive epsilon without accepting a C095 physical matching root as a premise. This argument requires no common new wall and no application of C033.

For general uniformly smooth small node graphs with actual C1 convergence established, the lead's phase-integral screen forces the graphs to coincide on an open patch under hypothetical equal data. The accessibility argument above supplies the missing common-fluid condition. C033's complete exposed-component result then propagates that patch through each connected boundary. The ball Q proves the resulting identity impossible. This broader statement is conditional on exactly those graph regularity, convergence and clearance hypotheses. P2's response estimate and local-chart proof address them in its stated perturbation class; they are not automatic for every C-infinity perturbation or for finite non-small changes.

Nearest proof mechanisms are C068 continuation_002 req2b, C073 phase067 main proof, C033 and the C096 tree attachment argument. Classification: old methods/corollary, useful preparation. This is not a new full connected-material uniqueness theorem.

After the independent checks above were saved, P2's complete REMOTE_NODE_FOLLOWTHROUGH_004.md was read. Its sections 5–6 give the same access and central-ball argument. Its section 4 uses a further concrete property: before the ambient diffeomorphism, the reference node wall is exactly the old wall on the tested patch. That property holds for a pure-root reference with all rounding confined to attachment neighborhoods; it should be explicit in the hypotheses. Confinement of arbitrary wall changes to an O(epsilon) collar alone does not imply uniform chart regularity or this equality. P1's explicit whole-node offsets in 003 instead use the displayed uniformly translated normal charts. The broader screen is supported at these precise geometric scopes, not for uncontrolled oscillatory reference collars. This is an author-side applicability check, not final independent verification.

## 5. A finite non-small member: actual controls versus prescribed inputs

Freeze any positive legal radii and all finite coordinates of exactly the shared star construction, with its individually deformed whole nodes. Let Gamma_j be its complete physical wall and G_j its own connected exterior. Let U_j=p+s_j be the actual coefficient-one original-plane solution and b_j=partial_(nu_j) U_j, with nu_j pointing from material into fluid. Fix a common enclosing sphere S_* and define R=Tr_(S_*)(s_1-s_2). Neither this R nor b_j has been explicitly computed or proved favorable for a non-small member.

The full, physically legitimate infinitesimal control equation is

    D R[rho_1,rho_2]
      =Tr_(S_*) P_1[-b_1 rho_1]
         -Tr_(S_*) P_2[-b_2 rho_2],
    rho_j real on all of Gamma_j.                         (7)

Here P_j is the outgoing homogeneous solution with its specified whole-wall datum on its own exterior. To derive (7), differentiate U_j(x+delta rho_j nu_j)=0 on the moving wall: its Eulerian derivative has trace -b_j rho_j. The incident p is fixed, so that derivative is outgoing. Exterior uniqueness determines P_j; restriction to the common sphere is always legal. All modes and all root/collar/node terms remain in (7). A Newton trial would have to solve (7)=-R in a real space with an admissible geometric budget and a nonlinear remainder estimate. This is a diagnostic equation, not an assumption that every nonlinear solution must be accessible by Newton from the frozen member.

There is no q in (7). In particular an opposing-field normal q on a comparison wall cannot replace the own-field normal b_j. No opposing field is evaluated on a wall segment contained in its solid. The outer-sphere residual avoids this problem in the nonnested geometry.

Three potential inputs were tested:

1. **Outgoing local-section correction as a physical control.** If w is homogeneous and outgoing on all of G_D with legal trace, exterior uniqueness gives S_D[w]=-w. Consequently p+w+S_D[p+w]=p+S_D[p]. This proposed degree of freedom disappears exactly after the complete material, including stems, scatters. If the old w is not defined on all of G_D, the expression is not a legal physical input in the first place. Thus this route supplies no finite-stem control.

2. **Keeping the old actual axisymmetric target field.** At a finite star stem with an exposed straight side patch, X=e3 cross x has X dot nu nonzero somewhere. A globally axisymmetric Helmholtz target vanishing on that patch would have both zero trace and zero normal derivative there, since XU=(X dot nu)partial_nu U. Local Cauchy continuation would make it identically zero, inconsistent with the original p. Thus a finite positive star stem cannot preserve that old field unchanged. This is independent of how small a first perturbation is. It excludes that prescribed target, not a new nonaxisymmetric common physical field.

3. **Treating cut traces as attainable illumination.** On Sigma_j the complete trace and conormal are determined by the two true subdomain equations and their matching, including every resonant compatibility. For fixed geometry and p they are unique because the whole exterior solution is unique. Changing a trace independently changes the physical problem. The old X_L input requires a regular axisymmetric homogeneous field on a whole controlled ball; roots enter that ball and the fluid-cut zero extension has material disks. No old inverse supplies the needed full-mode attainable trace class on this different domain. P2's complete feedback system retains this obligation but does not solve its real control equation.

An additional precise single-device diagnostic is available without assuming surjectivity. In an outward-containing variant, suppose the desired infinitesimal correction is the outgoing difference U_old-U_D on G_D. Equality of its full far field with that of P_D[-b rho] is equivalent by uniqueness to their equality throughout G_D, hence to

    -b rho = Tr U_old on Gamma_D.                       (8)

Where b is nonzero, a real rho can satisfy this only if Im(Tr U_old conjugate(b))=0; where b vanishes it requires Tr U_old=0. Equation (8) is a necessary and sufficient boundary condition for this prescribed first-order response, with regularity of the quotient still required. We do not know that the actual finite-stem b meets it, and cannot replace b by the old normal or by a free complex density. The two-device problem is more flexible than (8), so failure to obtain it is not a proof of two-device nonattainment.

None of these three attempted inputs provides a concrete attainable non-small correction. Forward wellposedness supplies P_j, not a right inverse of the real map (7); resonance or extra finite channels do not repair that implication. No quantitative residual, attained near-root, source-specific inverse, or complete connected local SECTION was obtained. The nearest C069 full-residual obstruction cannot be promoted to failure for this particular source, and C072/C073 finite resonance constructions do not close this source-dependent matching equation.

## 6. Research boundary

Exactly one first open arrow remains for this P1 model: **from the actual finite connected star's fixed-plane whole-wall response to an attainable real all-mode correction closing the joint exterior matching, with nonlinear and geometry bounds.** The small-surgery inheritance route fails in the proved class; the non-small route has no concrete input beyond its complete equations. This is a bounded author checkpoint, not a claim that all replacements are impossible. No third proposal, verifier or final theorem submission is warranted by the current evidence.

Reproduction is analytic: check the finite separation margins, the handle attachments, the fixed-p differentiation on each own wall, and the uniqueness arguments above. No numerical calculation was performed.
