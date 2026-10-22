# Actual physical response test on proposal (ii)

P1 author derivation, C108/T013. This tests a specified small-radius subfamily of `SHARED_MODEL_001.md`; it does not introduce a third proposal. No acceptance, world novelty, new matching mechanism or CB/SC solution is claimed. C068 continuation_002 req2b is the nearest complete predecessor for the actual response estimate. Its full relevant proof and used outgoing foundation were read. The staged C068 main req2 is a different result.

## 1. Precise subfamily and old-source distinction

Freeze any admissible finite C095 geometry anchor H1=A, H2=B, C=union_l C_l: the selected analytic central bodies satisfy closure A subset B with positive gap, the N positive-radius torus nodes are disjoint and remote, and the original disconnected exteriors are connected. All finite radii/distances and the finite star-centerlines of model001 are fixed in this test. Constants are permitted to depend on the entire anchor and these paths. No uniformity as R, N or the paths change is asserted.

For j=1,2 put D_j^0=H_j union C and define U_j^0 as its actual coefficient-one original-plane field, by the complete exterior solve. This definition does NOT assume that C095's physical simultaneous root has been accepted. The local SECTION and its reconstructed assumptions give local data and the geometry class; the additional identity U_1^0=U_2^0 in the common exterior is a separate condition. Below there are two cases according as their old full far fields differ or agree. Thus the final subfamily exclusion does not need to presume that old physical matching has been established.

Use one dimensionless epsilon>0 in fixed length units. Thicken the fixed star curves by radii comparable to epsilon, retain all collars and buried caps as in model001, and use outward smoothing only. Enlarge every old torus node in device1 by normal offset 2epsilon and in device2 by epsilon. In torus coordinates this is the whole tube radius change h_l -> h_l+2epsilon or h_l+epsilon. Every open old torus patch moves; no common exposed remote wall is retained. Root joins may be chosen generically so no additional coincident wall patch is introduced. Retain H_j outside its root collars. The smoothed solids obey, for a fixed c,

    D_j^0 subset D_j,epsilon subset
       {dist(x,closure D_j^0)<c epsilon} union
       {dist(x,K_j)<c epsilon},                         (1)

where K_j is the finite curve union. On each chosen torus patch away from endpoints and all curves, the new walls are exactly the indicated normal offsets. These geometry choices are within the finite scales/profiles and whole-node variations already allowed by model001.

All positive sufficiently small members are smooth bounded CB materials, with connected complete exteriors and genus N; they are not SC. The A/B difference survives: a compact ball in B minus closure A can be chosen off the finite curves and remote nodes, so for small epsilon the two solids remain distinct. The reversed order of the central and node sizes can make them nonnested. No nested-field formula will be used.

Let U_j,epsilon=p+s_j,epsilon denote each actual whole-exterior field, with zero value on every new and old physical wall. All sources are determined by this p problem.

## 2. Exact root load and the apparent smallness conflict

Since D_j^0 subset D_j,epsilon, the old U_j^0 is defined on the entire new exterior. If P_D denotes the outgoing solution with its specified whole-boundary Dirichlet datum, then

    U_j,epsilon=U_j^0+P_(D_j,epsilon)[-Tr U_j^0].       (2)

The datum is on the complete new boundary, including every root, stem, collar and shifted node wall. On unchanged old patches it is zero. Formula (2) follows by subtracting the two true physical problems and exterior uniqueness. It is a forward response identity, not a real shape inverse.

At the fixed-length outward-normal root segments of ROOT_RESPONSE_002, this datum has a positive lower bound independent of epsilon. It cannot be uniformly sup-small on the whole root wall. This does not contradict the energy convergence proved next: a fixed one-dimensional curve has vanishing H1 capacity in three dimensions. The correction is allowed to stay large at its own shrinking new walls.

## 3. Actual complete-response estimate

### Claim and scope

For each fixed j and an enclosing ball B_T outside every finite member, extend the actual fields by zero through their own solids. There are C and epsilon0>0 such that

    ||U_j,epsilon-U_j^0||_(H1(B_T))
                       <= C/sqrt(|log epsilon|)       (3)

for 0<epsilon<epsilon0. The same convergence holds for the entire far field in each fixed C^m angular norm. On a fixed smooth moving node patch separated from the root endpoints and curves, the pulled-back true fluid fields converge in C1, indeed every fixed C^m. No such boundary convergence is claimed at the new roots or cylinder sidewalls.

### 3a. Recovery functions with all material retained

For one smooth curve, in its fixed tubular charts the volume is bounded by C r dr dphi ds. Take a smooth cutoff chi_epsilon zero for r<=c epsilon, one for r>=sqrt(epsilon), between zero and one, with

    |partial_r chi_epsilon|<=C/(r |log epsilon|).

Then direct integration gives gradient energy O(1/|log epsilon|) and squared L2 error O(epsilon). Near each endpoint a ball cutoff of radius O(sqrt(epsilon)) has gradient energy O(sqrt(epsilon)). Products handle the finite collection, with constants depending on it. All rounding lies in the zero region by (1).

Near any fixed old smooth wall, use signed fluid distance t and a cutoff eta_epsilon zero for t<=c epsilon, one for t>=2c epsilon, with derivative O(1/epsilon). For a fixed smooth field u with zero old-wall trace, u=O(t); hence

    ||eta_epsilon u-u||_H1 <= C_u sqrt(epsilon).        (4)

The finite wall area is fixed. Multiplying by the curve cutoff and all old-wall collar cutoffs gives w_epsilon that is zero throughout D_j,epsilon and differs from that fixed u by at most C_u/sqrt(|log epsilon|). Product derivatives have no uncontrolled term: the cutoff factors are bounded by one, the old field is bounded near curves and vanishes linearly in the old collars. These cutoffs do not change the trace at S_T.

For arbitrary u in V_j^0={u in H1(B_T):u=0 a.e. on D_j^0}, approximate by functions smooth up to the fixed fluid wall with zero trace. Such density follows by flattening that fixed smooth wall, zero extension, inward support shift into fluid, mollification and a finite partition. Apply the cutoffs to each fixed approximant and diagonalize. Thus every u in V_j^0 has a strong H1 recovery sequence in V_j,epsilon. Conversely V_j,epsilon subset V_j^0 by the actual inclusion (1), so every weak limit belongs to V_j^0. The curves impose no extra limiting constraint; no physical positive tube has been replaced by its axis at finite epsilon.

### 3b. The full outgoing form and its inverse

On H=H1(B_T), use the fixed form

    a(u,v)=integral_(B_T)(grad u dot grad conjugate(v)-k^2 u conjugate(v))
               - <Lambda_out Tr u,Tr v>_(S_T),
    F_p(v)=<(partial_r-Lambda_out)p,Tr v>_(S_T).        (5)

The complete spherical multiplier of Lambda_out in degree l, for every m=-l,...,l, is k h_l^(1)'(kT)/h_l^(1)(kT). For positive real kT the denominators do not vanish, by the j_l,y_l Wronskian. Its imaginary part is 1/(k T^2 |h_l^(1)(kT)|^2)>0. Its difference from -(l+1)/T is O((l+1)^(-1)). These exact all-mode facts, including the finite low degrees and the large-degree recurrence proof, are in C068 req2b's full appended foundation, lines968-1008, read here. No finite-mode boundary condition is substituted.

The reference form a0 with the gradient and the negative Laplace exterior DtN is coercive on H: otherwise a normalized sequence has gradient tending to zero and outer trace tending to zero, so compactness gives a nonzero constant with zero trace, a contradiction. K=a-a0 is compact H->H*, from volume compactness and the decaying whole-sphere multiplier difference. Each restricted form on V_j^0 or V_j,epsilon is Fredholm index zero. The homogeneous kernel is zero: the imaginary flux forces every outgoing coefficient on S_T to vanish, and continuation in that domain's connected true exterior gives zero. This supplies actual finite-geometry existence as well as uniqueness; only the scattered remainder is outgoing.

These inverses are uniformly bounded as epsilon decreases. Otherwise choose norm-one u_epsilon in V_j,epsilon with restricted residual tending to zero. A weak subsequence tends to u0 in V_j^0. For every test v0 in V_j^0 use the strong recovery v_epsilon from 3a; then a(u0,v0)=0, hence u0=0 by the old exterior uniqueness. Compactness gives Ku_epsilon->0 in H*. Testing the restricted residual against u_epsilon contradicts coercivity of a0. This proof does not assume an inverse bound for arbitrary shapes or for a shape-control map.

### 3c. Applying that inverse to the actual fixed plane

The old actual U_j^0 is smooth up to its fixed wall and in the curve neighborhoods on its fluid side. Applying 3a to its physical zero extension gives w_epsilon in V_j,epsilon with the displayed logarithmic error. Both actual solves have the identical fixed load F_p; since V_j,epsilon subset V_j^0,

    a(U_j,epsilon-w_epsilon,v)
                  =a(U_j^0-w_epsilon,v), v in V_j,epsilon.

The uniform inverse and triangle inequality prove (3). The fixed exterior sphere solution map yields convergence of every full angular far-field derivative. The right side of (5) never varies; there is no additional source control or physical amplitude normalization.

### 3d. Boundary convergence only on regular old-node patches

Choose a compact patch P of an old torus wall with a slightly larger patch P' positively separated from every curve endpoint and curve. Its exterior normal chart X(y,t) is smooth. The actual node surfaces there are X(y,a_j epsilon), a1=2,a2=1, and the true fluid collars are parameterized by

    F_j,epsilon(y,s)=X(y,s+a_j epsilon), 0<=s<=s0.

No stem/collar enters this chart. These maps and all fixed derivatives converge, and their pulled-back equations are uniformly elliptic with uniformly smooth coefficients. The actual pulled-back value is zero at s=0. Estimate (3) identifies the H1 limit as U_j^0 composed with F_j,0: composition is uniformly bounded, and after subtracting the small field difference only translation of one fixed H1 zero extension remains. No operator-norm continuity of translations on an H1 unit ball is asserted.

Tangential difference quotients of a cutoff homogeneous Dirichlet solution give uniform H2 estimates on smaller half-charts; solve the equation for its second normal derivative and iterate. The coefficient convergence, uniform higher local bounds and Sobolev compactness give C1 convergence on a smaller closed half-chart, with the limit identified by H1. The same proof gives every fixed C^m. This is precisely the local uniform-chart argument read in C073's complete main proof lines28-56. It applies here away from roots, whereas the whole varying root boundary has no uniform chart constants and receives no such assertion.

## 4. A definite actual original-p mismatch on the shifted node wall

If the old far fields differ, their positive fixed norm gap and (3)'s full far-field convergence already exclude equality for sufficiently small epsilon. It remains to examine the only prospective same-data anchor case f_1^0=f_2^0.

In that case actual Rellich and continuation identify U_1^0 and U_2^0 on the unbounded common exterior. Take a patch of an old remote torus away from all finitely many attaching points. It can be chosen exposed to that common exterior. Its common field U0 has nonzero normal derivative at some interior point: zero value and zero normal on an entire open patch would force U0=0 by local zero extension and continuation, contradicting p+O(1/r). Shrink the patch and choose a constant unit phase alpha with Re(alpha partial_t U0)>2c>0 throughout a fixed short outward collar.

By 3d, for all sufficiently small epsilon,

    Re(alpha partial_t U_2,epsilon(X(y,t)))>=c

for epsilon<=t<=2epsilon over the smaller patch. All these are actual fluid points of device2. Its own whole-wall condition gives U_2,epsilon(X(y,epsilon))=0, so the full actual response satisfies

    |U_2,epsilon(X(y,2epsilon))|
        >= Re(alpha U_2,epsilon(X(y,2epsilon)))
        >= c epsilon.                                (6)

The upper point is on device1's new node wall and in device2's fluid. This is a nonzero actual source-specific whole-wall mismatch, not just a port identity or a frozen-field calculation. Every root interaction is already included in U_2,epsilon by (5).

### Accessibility check

The patch is outside B and all other old nodes. In the old connected common exterior choose a path from a point in its outward collar to infinity avoiding the finite union of both curve systems. Such a path is obtained by finite polygonal perturbation away from one-dimensional curves, and has positive clearance after a compact initial portion is fixed. It survives all sufficiently small enlargements in (1). The small common fluid above both node graphs is connected to this path within the unchanged local collar. Therefore the upper wall point is approached from the unbounded common fluid E_epsilon. Hidden fluid has not been equated.

If the new full far fields agreed, U_1,epsilon=U_2,epsilon on E_epsilon. Approach the upper wall from there: U_1,epsilon=0 gives U_2,epsilon=0, contradicting (6). This proves inequality of their actual full complex far fields for every sufficiently small positive epsilon in this specified subfamily.

There is no claimed lower bound of order epsilon on the far-field norm. Analytic continuation from far-field data is not being inverted with a uniform estimate. Formula (6) is the trace lower bound actually proved.

## 5. Real corrections and scope of this failure

The offsets are real whole-boundary controls. Their smaller-versus-larger value produces the signed actual trace (6). Reducing the offset gap decreases that trace, but equalizing it creates a common exposed patch. For more general small real smooth node graph controls in a uniformly smooth class, the same actual collar convergence and the lead's conditional screening argument force equality of the graphs on a patch under hypothetical same data. C033 then identifies complete connected boundary components, hence the two whole CB materials. Distinctness survives in the fixed central gap. This extended statement needs precisely those uniform graph and accessibility hypotheses; (6) itself is already complete for the two explicit offsets.

Thus small-radius stem connection plus a small independent displacement of the old common node walls does not supply a same-data physical return in this subfamily. This is stronger than the earlier root-load lower bound, because the new physical feedback was solved and estimated, and stronger than merely writing the external Cauchy relations. It is still a small-surgery exclusion by old tools. A nonperturbative connected replacement, a moving centerline/length regime without these uniform bounds, or a genuinely different new local section is not excluded.

## 6. Provenance, novelty and reproducibility

Nearest complete predecessor: C068 continuation_002 req2b, indexed commit e9a39390b2ae859ecd8c63a39ee5e94dc10c8d3b, proof blob ee387c97ce5e4b202142b8331765d58909c66359, SHA256 da25a76780d913b7aa3f0f02ff477bd3b2aa9af07c8a296981c3dbc31432ade9. Main proof lines1-86, especially cutoffs15-37 and actual form38-54; used foundation968-1008 and full-form section259-302 were read. Its F1 literal theorem connects new remote balls, with the original A/B/C0 unchanged. Here the same proof is explicitly adapted to roots attached to old central/torus walls, using (4) on their fixed smooth collars; it is not a blind substitution into F1's statement. Its method and rate are old.

C073 complete proof blob ff65ca8edae9a25441544307e80f6258cd8582d1, indexed commit 7a2a32e819927914a20de23757bb9a962529282c: lines28-82 supply the moving-patch convergence and phase-integration pattern; lines164-185 supply its stronger finite-eigenspace collar test. C033 supplies complete exposed-component propagation only for the optional broader graph-control statement. The lead's NEAR_COMMON_WALL_SCREEN_001 is an old-corollary summary, not a premise asserting convergence.

Correctness: complete author derivation in the exact stated subfamily; no current nonauthor review or verifier. Novelty: OLD_METHOD_AND_COROLLARY at mechanism level; exact-family firstness NOVELTY_UNRESOLVED. Contribution: M/preparation exclusion, no positive P1 matching bridge. Reproduce by reading the bound source ranges, checking finite geometry inclusion (1), the cutoff integrals, exact outgoing form, local patch separation and the sign integration (6). There are no numerical outputs to rerun.

First open arrow beyond this researched boundary: construct a source-specific real all-mode correction for a finite connected replacement outside this small-surgery class, with complete new-wall/source feedback and a controlled same-data endpoint. No such correction is provided here.
