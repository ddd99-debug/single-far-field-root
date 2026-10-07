# Complete dependent repair proof: one added component, full physical responses

This proves exactly F1-F3. Complete S(A-E), its full proof and all its carrying dependencies follow as an appendix. We use its actual variational form and field-space convergence proof, not its verification status. No old C₀/A/B wall is erased. Temporary boundaries of the newly added balls are allowed to change during this specific connected replacement.

Throughout F1 the finite ball collection is nonempty: N>=1.

## 1. A finite embedded tree and its smooth thickening

Fix the finite balls in W. Their complement in W is connected: any path in W can be rerouted around each of the finitely many disjoint closed balls using a slightly larger spherical collar still inside W. Join P₁ to P₂ by a simple smooth arc whose endpoints lie in their interiors, which meets their boundaries transversely and is otherwise in this complement. Inductively join a new ball to the already connected collection by another arc. In three dimensions the finitely many preceding arcs can be avoided: choose a polygonal path in the open complement, perturb its finitely many vertices generically so the segments do not meet those arcs or each other, then smooth its corners in disjoint small neighborhoods. Intersections with a finite union of one-dimensional smooth arcs are avoided by arbitrarily small such perturbations, since the bad positions for a segment's free vertex have empty interior (a union of ruled two-dimensional sets). Choose endpoints/attachment patches on the balls distinct from all earlier ones. The resulting graph of balls and arcs is a tree, with no cycles. Its closure is a compact subset of W.

For small δ, inflate each ball by O(δ), take tubes of radius δ along the external arc pieces, and smooth the finitely many junctions in O(δ) neighborhoods. A smooth monotone blending of the two local radial boundary graphs in a transverse attachment chart does this without adding a handle or a separate cavity; it remains between constant-multiple δ neighborhoods of the union of the closed balls and arcs. Equivalently round the corners of the finite union of these smooth 0-handles and attached 1-handles using a smooth increasing interpolation of their local defining functions. All original balls are strictly contained, the construction stays in W, and the external arc segments away from junctions may retain exact circular tube cross sections. There are N ball 0-handles and N-1 1-handles, each joining two different components of the current union. The boundary starts as N spheres; each such attachment replaces two disks by an annulus and joins the two spheres, again a sphere. Induction gives a connected smooth boundary diffeomorphic to S². This also supplies explicit local one-sidedness.

Let the resulting solid be Tδ. Its closure lies in each connected old exterior G_(X∪C₀), for X=A,B, and in G_C₀. Removing cl Tδ keeps these exteriors connected. To prove this, use a thin exterior collar of its connected boundary inside the old exterior. Any old exterior path that enters Tδ can be rerouted between its entry and exit through that connected collar. An endpoint in the collar is joined to its outer side first. Thus the path remains in the old exterior and avoids cl Tδ. No inference about the complement of an arbitrary disconnected wall is needed. All finite new geometries are therefore allowed.

## 2. Explicit vanishing-energy cutoffs around the tube axes

Work in fixed length units and 0<δ<δ₀<1. A finite smooth arc of length L, with bounded curvature, has a finite tubular atlas. Away from its endpoints, write r for distance to the arc; the volume element is bounded by a constant times r dr dφ ds. Choose a smooth cutoff χδ that is zero for r≤c₁δ, one for r≥sqrt(δ), between0 and1, and in the intervening interval obeys

    |∂r χδ| ≤ C/[r |log δ|].

The constants c₁ and C accommodate the O(δ) junction smoothing. Integrating gives

    ∫ |∇χδ|² ≤ C L/|log δ|,
    ∫ |1-χδ|² ≤ C L δ.                                 (2.1)

At endpoints use a radial cutoff in a ball of radius O(sqrt δ), with gradient energy O(sqrt δ) and squared L² error O(δ^{3/2}). Patch finitely many such functions by their product; since all are in[0,1], the product gradient squared is bounded by a fixed finite multiple of the sum. Hence there is a global smooth cutoff, zero on a constant-multiple δ neighborhood of K, equal1 away from its sqrt δ neighborhood, for which

    ||1-χδ||_L²→0,  ||∇χδ||_L² ≤ C/√|log δ|.           (2.2)

Here 1-χδ has compact support in a fixed small neighborhood of K. This is the direct zero-H¹-capacity calculation for the finite arcs. It does not say any positive tube has zero capacity, or remove its physical wall source.

The O(δ) inflated ball collars also need treatment. A smooth function u zero on a ball boundary is O(t) at exterior distance t from that boundary. Multiply by a collar cutoff ηδ which is zero for t≤c₂δ, one for t≥2c₂δ and has |∇ηδ|≤C/δ. For a fixed smooth u,

    ||ηδ u-u||_H¹ ≤ C_u sqrt δ.                         (2.3)

Indeed on the collar its volume is O(δ), its ordinary first derivatives are bounded, and u∇ηδ is O(1). A product of these finitely many collar cutoffs and χδ annihilates Tδ and differs from u in H¹ by at most C_u/√|log δ|. It leaves the outer enclosing sphere and every old B/C₀ boundary unchanged, since all cutoffs are supported in W near the added balls and arcs.

## 3. Actual zero-extension spaces and a uniform inverse for each fixed finite prefix

For X=A or B choose an enclosing sphere S_T outside W. Let H=H¹(B_T) and V₀ be the space of H functions zero a.e. on X∪C₀∪P. Let Vδ be the analogous space for X∪C₀∪Tδ. Since Tδ contains P, Vδ⊂V₀, so every weak limit from Vδ lies in V₀.

Every u∈V₀ has strong recovery in Vδ. First approximate u in H¹ by smooth functions up to the fixed fluid boundary with zero trace on all old walls. The standard smooth-domain density argument is the one in the appended foundations: flatten a boundary chart, extend the zero-trace function by zero, shift into the fluid and mollify, then patch finitely many charts. Such functions are smooth near K outside the balls, and zero on each ball surface. For each fixed approximant use the cutoffs of section2 and let δ→0. Diagonal approximation gives recovery for every u∈V₀. The zero-capacity curves have therefore not added a hidden limiting constraint.

Use the exact outgoing form a=a₀+K and original plane load ℓ from section5.3 of the appended proof. The finite-prefix exterior is connected and smooth; its restricted form on V₀ is invertible by the complete outgoing uniqueness argument. The forms on Vδ are uniformly invertible as δ→0. For clarity, suppose normalized uδ∈Vδ has restricted residual tending0. A weak subsequence tends to u∈V₀. Recovery tests wδ→w for every w∈V₀ give a(u,w)=0, hence u=0. Compactness of K and testing with uδ contradict coercivity of a₀. This proves the asserted inverse bound for this fixed finite tree, with no uniformity as N varies.

Let u₀ be the ACTUAL zero-extended total field for X∪C₀∪P. It is smooth near the finite arcs in the fluid and up to all fixed ball boundaries. Sections2 and3 supply wδ∈Vδ with

    ||wδ-u₀||_H¹ ≤ C_X/√|log δ|.

The actual uδ solves a(uδ,w)=ℓ(w) on Vδ; u₀ solves the same equation on V₀, which contains Vδ. Hence

    a(uδ-wδ,w)=a(u₀-wδ,w),  w∈Vδ.

The just-proved uniform inverse bounds ||uδ-wδ|| by a fixed multiple of ||u₀-wδ||. The triangle inequality proves (F1). For any prescribed larger enclosing ball repeat the same argument, or continue the outgoing difference from the fixed outer sphere. Near Γ_B there is a fixed fluid collar, with zero boundary trace for both B problems, so boundary elliptic estimates give convergence of the entire B normal trace in every C^m norm with the same logarithmic order. The fixed-sphere far-field map gives the same for both complete far fields. This proves F1 using actual solutions, not independent cavity forcing or free boundary loading.

## 4. Applying the repair to the annular packing: proof of F2

Use the nonresonant R₁,R₂ and finite-prefix balls from S(C). For each n apply F1 to P₁,...,P_n inside the SAME W, leaving C₀ untouched. Choose δ_n so small that the two physical field errors in an enclosing H¹ norm and all B-normal/far-field C^m errors with m≤n are at most1/n. This is possible at each finite n, although its threshold may deteriorate arbitrarily with n. Also choose δ_n≤1/n and, for n≥2, retain a straight middle portion of one connecting arc with an exact circular tube of radius δ_n, separated from the other portions. Such an arc can be chosen during section1 by including a small straight segment in an otherwise free ball in W; its distance to the rest of the finite tree is positive. Reduce δ_n again if necessary so the cylindrical region is unchanged by junction smoothing.

Then T_n=T_(n,δ_n) is connected with sphere boundary and lies in W. The field and output convergence in S(C), plus these actual response error bounds, proves the stated H¹, trace, far-field and mass limits. Applying L:H¹_loc→H^{-1}_loc gives exactly the same full limiting normal source. Every original old wall remains a zero-trace wall of its own actual problem throughout.

There is also a useful independent check of the limit. T_n contains the first n packing balls and is contained in W. The limiting space V∞ from S(C) is therefore contained in each new space. Any weak limit from those spaces vanishes on every fixed packing ball, hence on W a.e. The same fixed compact-form argument directly gives the limiting fields and uniform variational inverse along this diagonal family, without an assumed uniform estimate in the two parameters n,δ. This is an inverse bound for the specific degenerating variational family, not for arbitrary whole-wall shape correction.

Because cl T_n contains the finite ball prefix and lies in cl W, its Hausdorff limit is cl W. The exact cylindrical segment has points on its axis with multiple equally nearest boundary points at distance δ_n, so the boundary reach is at most δ_n. It tends to zero even though the added component count is one and every added boundary is a sphere topologically. The limiting annulus disconnects the exterior; filling bounded cavities yields the same outer ball. No zero-residual finite n is asserted. This proves F2.

## 5. Actual control cost and hostile scope check

For a fixed finite prefix, (F1) permits an H¹ error τ by a sufficient choice |log δ|≥(C_X/τ)², after the fixed threshold; thus an exponentially small tube thickness may be needed. This estimate is a sufficient local approximation cost, not a lower bound or an optimized rate. It explicitly destroys a uniform reach condition as τ→0. A component-count cap alone is therefore not the missing endpoint compactness input.

Joining balls changes some temporary sphere patches and adds genuine positive-thickness walls. Their signed normal sources are retained by L of the actual zero extension. Only the LIMIT axis has zero capacity; it is never substituted for an admissible positive-radius component. Original C₀ is outside W and its whole boundary is not modified. No auxiliary incidence, arbitrary loading or suppressed old response occurs.

Targeted theorem search returned fractional-capacity and two-dimensional domain results, which were not imported. Public thin-channel papers concern fluid dumbbells or waveguides and do not by themselves prove this solid-tube scattering result. The logarithmic cutoff and the actual outgoing compact-form argument above supply the complete necessary proof. Daners2003 is contextual as in the preceding submission, with its exact operator-scope limitation retained.

## 6. Antecedent obstruction applied to the actual repaired sequence

Set a=1/k, b=(1+π)/k. In the spherical shell a<r<b, decompose the COMPLETE Dirichlet space into spherical harmonics and put w_lm(r)=r φ_lm(r). Its Rayleigh numerator is ∫_a^b(|w'|²+l(l+1)|w|²/r²)dr and denominator ∫|w|²dr. The interval first eigenvalue is (π/(b-a))²=k², simple, with w=sin(k(r-a)). For l≥1 the centrifugal term is strictly positive; for the higher l=0 interval modes the eigenvalue is at least4k². Thus the full E at k² is precisely the complex span of the real φ=sin(k(r-a))/r. This is the old ground-shell fact already fully carried in the parent phase062 proof.

If J(C)=0 for any allowed C, the exact complete shell matching interface gives a field equal to U_(B∪C) outside B and to some α φ in the shell, with value and normal matching on B, zero on A and all C walls, and the original unit plane at infinity. Exterior uniqueness identifies it with the actual U_(A∪C). If α=0, unique continuation from the shell contradicts that plane. If α≠0, e^{-i arg α}U_(A∪C) is real on the open shell. Its imaginary part solves the real Helmholtz equation on the connected ACTUAL exterior of A∪C, so it is zero everywhere there. But along x=td for sufficiently large positive t,

    e^{-i arg α}U_(A∪C)(td)=exp(i(kt-arg α))+O(1/t).

Choosing two sequences of t with phase respectively0 and π/2 contradicts its being real. Therefore J(C)>0 for every allowed C. No common component was deleted in this proof; C's zero trace was included in the matching and in the connected actual exterior. The same old exact matching interface plus Rellich implies that the actual two far fields cannot be equal at any finite n.

Applying F2 with C₀ empty now gives an explicit construction class of genuine finite physical geometries with infimum zero and no admissible exact zero. The construction still lacks uniform reach and closes the exterior at its limit; fixing component count/topology did not cure that defect. F3 is this combination, not a new spherical uniqueness mechanism. Original full-class alternative remains UNRESOLVED.
