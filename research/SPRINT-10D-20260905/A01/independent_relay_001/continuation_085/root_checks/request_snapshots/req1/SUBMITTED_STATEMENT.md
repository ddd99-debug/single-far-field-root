# C085: actual two-field common-background and one-wall repair obstructions

Complete selected scoped theorem A-E. The initial pair is HYPOTHETICAL. This theorem neither constructs nor excludes the original isolated pair. Original full-class uniqueness/exact-counterpair alternative remains UNRESOLVED.

Fix the ORIGINAL k>0, d in S² and p(x)=exp(ik x·d), with coefficient one. Every physical obstacle below is bounded open with complete one-sided C∞ boundary and connected exterior. Its total field U_D=p+s_D is zero on EVERY wall; only s_D is outgoing. Normalize s_D(rθ)=exp(ikr)f_D(θ)/r+O(r⁻²). All far-field functions are complete complex functions on S².

Let D₁≠D₂ be such obstacles with f₁=f₂. Set G_j=R³\closure(D_j), let E be the unbounded component of G₁∩G₂, and write U=U₁=U₂ on E. No equality is imposed in hidden common-fluid components. For the COMPLETE D_j define its outgoing Dirichlet Green kernel G_j(x,z), with (Δ_x+k²)G_j=−δ_z, and

    Φ(x−z)=exp(ik|x−z|)/(4π|x−z|),
    H_j(x,z)=G_j(x,z)−Φ(x−z),    R_j(z)=H_j(z,z).

Green kernels are mathematical response operators; no active source or auxiliary incidence is added to any compared physical obstacle.

For A, C and D use the exact one-active configuration supplied by the separately proved C084 reduction:

    D_j=A_j∪C,    E=R³\(K∪closure(C)),

where K is the connected compact active filled component, A_j contains ALL material of D_j in K (including internal shared components), and C is the entire retained common material outside K, positively separated from K. C may be empty. The proof of that original-pair reduction is included in full; it is not a construction of the first same-data pair. K need not be smooth and opposite walls may have infinitely many intersections.

For each nonempty Ω_j=int(K)∩G_j put

    E_k(Ω_j)={v∈H¹₀(Ω_j;C):(Δ+k²)v=0 weakly},
    m_j=dim_C E_k(Ω_j).

At least one Ω_j is nonempty. These are the COMPLETE eigenspaces. Every bound stated with m holds for each such m=m_j, hence with their minimum. The homogeneous field restrictions concern these TRUE individual fluid defects, not the compact source-bearing difference on an artificial enclosure.

## A. Actual common-wall kernel budget

If C is nonempty, take any nonempty relatively open patch P⊂∂C. Let q_C be the common actual material-to-fluid normal derivative there. For real h∈C∞_c(P), let w_j[h] be the complete outgoing solution in G_j with trace −h q_C on P and zero on all remaining walls. These are the Eulerian derivatives for the SAME real deformation of C in both original problems. Define Lh=w₂[h]^∞−w₁[h]^∞, in the real Hilbert space underlying Y=L²(S²;C).

Then m≥2 and

    2 dim_R ker L + 2 ≤ m.

In particular L has infinite real rank. The extra two dimensions are supplied by the actual U_j and its conjugate with the original traveling plane, and each independent matching real velocity consumes two further dimensions.

For any finite smooth real normal-graph chart, the actual full response is C² with a quadratic Taylor remainder on a positive legal neighborhood, preserving C’s complete components and topology while including its ACTUAL changed response, with A_j and distinctness fixed. In particular if Lh≠0 then the actual difference F_h(t) obeys

    ||F_h(t)−tLh||_Y≤M_h t²/2,
    ||F_h(t)||_Y≥|t| ||Lh||_Y/2>0

for all sufficiently small nonzero t, with the second radius bounded by ||Lh||_Y/M_h when M_h>0. No robustness assumption on the hypothetical pair is added.

## B. Exact common-ball feedback separates even backscatter

This part applies to ANY distinct original same-data pair, without the one-active restriction. The function R₂−R₁ is real analytic on E and is not identically zero on any nonempty open subset. After relabeling if necessary, there is a strict exposed point x*∈∂D₂∩G₁, with its fluid half-neighborhood in E, such that

    lim_(z→x*, z in that half-neighborhood) Im(R₁(z)−R₂(z))
        = k ||G₁^∞(·,x*)||²_L²(S²) > 0.

For each compact Z⊂E, uniformly for z∈Z and sufficiently small a>0, the ACTUAL original-plane response of D_j∪B_a(z) satisfies

    f_(j,a,z)(−d)
      = f_j(−d) − a U(z)² + a²[ik+4πR_j(z)]U(z)² + O_Z(a³).

Consequently

    f_(2,a,z)(−d)−f_(1,a,z)(−d)
      =4πa² U(z)²[R₂(z)−R₁(z)] + O_Z(a³).

There is NO conjugation on U². The estimate comes from an exact all-mode sphere solve and its physical density, including every old-wall return. In every nonempty open O⊂E one can choose a fixed z and finite a₀,c>0 such that the two enlarged obstacles are admissible and distinct and

    |f_(2,a,z)(−d)−f_(1,a,z)(−d)|≥c a²>0,    0<a<a₀.

This changes the common background; it does not contradict the old a=0 equality.

## C. Actual full direction versus all real common-wall controls and its cost

Return to the one-active configuration. For nonempty C fix a compact K_P⊂P⊂∂C and let X be the real Hilbert space of H⁵(∂C) functions supported in K_P. Set X={0} for empty C. Define A:X→Y by the same complete outgoing boundary problems as in A, and

    b(z)=−4πU(z)[G₂^∞(·,z)−G₁^∞(·,z)].

The set

    Z_X={z∈E:U(z)≠0 and b(z)∈ran_R A}

has at most floor((m−2)/2) points. This concerns the ACTUAL leading ball-mismatch direction on the FULL sphere, not arbitrary worst-case data. Nodal centers are excluded only from this linear count.

Fix z∉Z_X with U(z)≠0. For smooth real h∈X small, let C_h be its complete common normal graph realized in a fixed collar disjoint from K, z and an enclosing sphere. There exist δ,a₀>0 and K₀<∞ such that the distinct legal pair

    D_j(h,a)=A_j∪C_h∪B_a(z)

has actual full far-field difference F(h,a) with

    ||F(h,a)−Ah−a b(z)||_Y
        ≤K₀(||h||²_X+a||h||_X+a²),
       ||h||_X<δ, 0<a<a₀.

For each finite M>0,

    δ_M=dist_Y(−b(z), A{h∈X:||h||_X≤M})>0.

For smooth ||h||_X≤Ma the actual residual is at least

    aδ_M−K₀a²(M²+M+1),

and hence at least aδ_M/2 for the legal radii, Ma<δ and a≤δ_M/[2K₀(M²+M+1)] (omit that restriction if K₀=0). Thus bounded H⁵ cost O(a) cannot repair this direction. Any exact repairs h_n→0, a_n↓0 would have ||h_n||_X/a_n→∞. Weak H⁵ limits are used only for linear compactness, never as asserted C∞ endpoints.

## D. Nonlinear complete-ball budget, with no repair-cost bound

Fix the one-active pair and a sufficiently small complete outward normal enlargement C^δ of C, produced by ONE ambient diffeomorphism that fixes a neighborhood of K. It contains closure(C) in its interior when C is nonempty. For empty C take C^δ empty. Thus

    E^δ=R³\(K∪closure(C^δ)),
    G_j^δ=R³\(closure(A_j)∪closure(C^δ))

are connected. This common safe access is proved by that diffeomorphism, not inferred from individual obstacle admissibility.

Let P_l=B_(a_l)(z_l), 1≤l≤N, have pairwise disjoint closures compactly contained in E^δ and 0<ka_l<π. Suppose there exist common smooth configurations C_n, n=1,...,N, with closure(C_n)⊂closure(C^δ), such that each of the following pairs is original-admissible and EXACTLY same-data for p, in either one of the two patterns:

    cumulative: D_(j,n)=A_j∪C_n∪P₁∪...∪P_n;
    separate:   D_(j,n)=A_j∪C_n∪P_n.

Include the given baseline D_(j,0)=A_j∪C. Data need NOT agree between different n. No smallness, smooth parameter dependence, derivative estimate, cost bound or topology agreement is assumed for C_n beyond the stated confinement and each complete pair's admissibility. Then

    2(N+1)≤m.

Specifically the 2(N+1) restrictions U_(j,n)|Ω_j and their conjugates are complex-linearly independent in the SAME E_k(Ω_j). Their independence uses a combination of OTHER physical fields genuinely defined through a unique probe ball, its WHOLE Dirichlet trace and nonresonance; no individual field is continued through its own solid without proof.

Consequently, among ANY floor(m/2) prescribed disjoint nonresonant balls in E^δ, at least one admits NO exact same-data repair by ANY legal C' confined to C^δ, with A₁,A₂ fixed.

More precisely define Z_δ to be the centers z∈E^δ such that arbitrarily small positive radii a admit some legal common C' with closure(C')⊂closure(C^δ) and equal complete far fields for A_j∪C'∪B_a(z). Then

    |Z_δ|≤floor((m−2)/2).

For every z outside this finite set there is a₀(z)>0 such that NO such C' repairs ANY 0<a<a₀(z). This nonlinear count INCLUDES nodal centers and allows arbitrary cost and arbitrary stage-dependent common geometry inside the envelope. It does not count all possible overlapping finite-radius probes without the arbitrarily-small-radius property.

As a direct consequence, centers admitting exact repairs by common smooth graphs tending to C in C¹ while a→0 also number at most floor((m−2)/2) in all of E. The envelope for a finite selection of centers is chosen to avoid them before applying the bound.

## E. A whole real normal fiber excludes every nearby one-active-wall repair

For any distinct original same-data pair written D_j=A_j∪C with separated retained common components (including the reduced pair), after relabeling there is a strict exposed patch P₀⊂∂A₁∩G₂ with its fluid half-collar in E, and x₀∈P₀ with q₀=∂ν₁U₁(x₀)≠0. Put n=ν₁(x₀). The other ACTUAL field is smooth through x₀ and satisfies U₂(x₀)=0, ∇U₂(x₀)=q₀n.

The real-analytic scalar

    B(z)=Im[U(z)G₂(x₀,z)conjugate(q₀)], z∈E,

has open dense nonzero set. For every fixed good center z there are positive δ_z,a_z,ε_z such that the ACTUAL field U_(D₂∪B_a(z)) has no zero anywhere on

    {x₀+s n:|s|<δ_z},    0<a<a_z.

It follows that for EVERY smooth REAL complete normal graph ρ over ∂A₁ with ||ρ||_C¹<ε_z, the admissible distinct obstacles

    A_(1,ρ)∪C∪B_a(z),       A₂∪C∪B_a(z)

have DIFFERENT complete complex far fields. C is fixed in both members; equivalently extend ρ by zero on ∂C. No finite chart, rate ||ρ||/a, continuity in a, or uniform higher-derivative bound is assumed.

The proof uses the actual local estimate on a compact W⊂G₂ around x₀, separated from z,

    ||U_(D₂∪B_a(z))−U₂+4πaU(z)G₂(·,z)||_C²(W)≤M_z a²,

and an explicit fixed-path argument placing the moved graph point on the boundary of the UNBOUNDED perturbed common exterior. It does not infer near-field control from a far-field estimate or assume inaccessible pockets become accessible.

## Exact terminal boundary

A-D retain fixed active materials; E fixes the second old obstacle and all common C while allowing the first active wall to move. These are different, precisely stated repair tests. They do not cover arbitrary simultaneous movement of both active materials and common background, remote replacements, uncontrolled centers, or all original isolated ambiguities. No path or stability under background changes is part of the original conjecture. The first original open arrow is still exclusion or exact realization of a single active equal-data configuration with its arbitrary physical background at the UNCHANGED geometry.
