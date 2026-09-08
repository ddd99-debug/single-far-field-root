Run_id: 20260908T142621Z_c2d707f05cdd. Statement: # C003-LAYER: physical source compatibility and an exact sign obstruction

Fix any real k>0 and any d in S², and put p(x)=exp(ik x·d). Use the outgoing fundamental solution Φ_k(x,y)=exp(ik|x-y|)/(4π|x-y|), so an outgoing wave is e^{ikr}F(θ)/r+O(r^{-2}). For a finite union Σ of disjoint smooth closed surfaces and a smooth complex density σ, define

S_Σσ(x)=∫_Σ Φ_k(x,y)σ(y)ds_y,
F_Σσ(θ)=(4π)^{-1}∫_Σ exp(-ikθ·y)σ(y)ds_y,
Q_Σ(σ)=∫_Σ (S_Σσ) overline(σ)ds.

The layer has its common continuous trace in Q. The following assertions hold.

1. For every admissible obstacle D in the original problem, its physical zero extension W_D (equal to U_D outside D and zero in D) satisfies W_D=p+S_{∂D}ρ_D in all of R³, where ρ_D=-∂_ν U_D and ν points from D into its exterior. Conversely, a smooth density ρ on ∂D satisfies this physical zero-extension identity if and only if p+S_{∂D}ρ=0 throughout D. The boundary equation alone need not impose interior cancellation at an interior Dirichlet eigenfrequency.

2. Im Q_Σ(σ)=k||F_Σσ||²_{L²(S²)}. Nevertheless, on the single fixed surface system Σ=∂B_a∪∂B_b, a=3π/(4k), b=3π/(2k), the restriction of Re Q_Σ to ker F_Σ is indefinite and has an infinite-dimensional positive subspace consisting of smooth densities. A negative vector has layer potential v_0 with q(v_0)=-8πka², where q(v)=∫_{B_b}(|∇v|²-k²|v|²)dx. Positive vectors can be chosen with every angular degree ℓ≥5. All these potentials are continuous, compactly supported in closure(B_b), and solve (Δ+k²)v=0 off Σ. Thus their only Helmholtz sources are smooth surface densities, with no volume source.

3. For each of the negative radial mode and the positive zonal modes in assertion 2, the density can be split between ∂B_a and ∂B_b to give two nonzero outgoing fields w_1,w_2, solving Helmholtz in the respective complete ball exteriors, with the same nonzero far field F. There is an explicit nonzero scalar λ such that p+λw_1 and p+λw_2 have exactly the same coefficient-one incident plane wave, exactly equal complex far fields λF, and satisfy the scalar optical-theorem equality Im(λF(d))=k||λF||²/(4π). Their difference has negative, respectively positive, q. Neither field vanishes on its entire respective sphere boundary.

These are source-operator and auxiliary-field assertions. Assertion 3 is not a physical sound-soft pair. In particular, the theorem neither disproves a sign inequality restricted to actual same-data physical zero extensions nor resolves either alternative of the original uniqueness problem.
. Proof:
# Exact layer-source constraints and sign-indefinite nonradiating fields

RH_MODE = RETHLAS_ONLY. History visibility: original target, authorized staged references, saved native memory. This complete candidate concerns only the statement in statement.md. Its final theorem is deliberately scoped; the original full uniqueness/counterexample target is unchanged.

# Definitions and dependencies

Fix k>0 and d∈S². The incident plane wave is p(x)=e^{ikx·d}, with coefficient exactly one. Write L=-Δ-k² and Φ_k(x,y)=e^{ik|x-y|}/(4π|x-y|), so LΦ_k(·,y)=δ_y. Surface measure on S² is unnormalized (total area 4π). Every far field below uses u(rθ)=e^{ikr}F(θ)/r+O(r^{-2}). The single-layer potential S_Σ, its far-field map F_Σ, and its trace quadratic form Q_Σ are those in statement.md. Scalar products are linear in the first slot. Put q(v,w)=∫_{B_b}(∇v·∇overline(w)-k²v overline(w))dx and q(v)=q(v,v).

We use the following standard facts with the indicated exact scope. Smooth densities on smooth closed surfaces have continuous single-layer potentials, smooth up to either face, satisfying L S_Σσ=σδ_Σ distributionally and the outgoing condition. The distribution identity follows from LΦ=δ, and continuity follows from the locally integrable 1/|x-y| singularity on a smooth surface. Smooth-face regularity is the usual local regularity of this potential. A globally distributional Helmholtz solution is smooth by elliptic regularity. An entire outgoing Helmholtz solution for real k>0 is zero. One proof of the last fact is to apply Green's identity in a ball: the imaginary boundary flux is zero, while its outgoing limit is k times the squared far-field norm. Rellich's lemma (an outgoing Helmholtz solution outside a ball with zero far field vanishes there) and unique continuation then give zero everywhere. The same Rellich statement is used below only outside a ball. All potentials here have smooth far-field expansions from their explicit kernels.

We also use the spectral description of the sphere: -Δ_{S²} has eigenspaces of degree ℓ with eigenvalue ℓ(ℓ+1); distinct degrees are L²-orthogonal and their angular gradients are orthogonal. The real zonal degree-ℓ harmonic about d is a nonzero normalization of P_ℓ(ω·d), and P_ℓ(1)=1. Rotation-invariant kernels preserve these eigenspaces and preserve the one-dimensional subspace fixed by rotations around d. These statements follow by separation of variables for the spherical Laplacian (equivalently, the Legendre equation). Only these elementary harmonic facts are needed, not a scattering inverse theorem.

Source grounding, not a hidden hypothesis: Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305, DOI 10.1017/S0962492912000037; paper_id=ChandlerWildeEtAl2012_ActaNumerica; arXiv id not used. Theorem 2.19 states Green's second formula for a Lipschitz open set and u,v∈H¹(D;Δ): ∫_{∂D}(γv ∂_n u-γu ∂_n v)=∫_D(vΔu-uΔv). Theorem 2.20 (equation 2.47) states that, for bounded Lipschitz Ω_- with connected complement and u∈H¹(Ω_-)∩C²(Ω_-) solving (Δ+k²)u=0, S_k∂_n^-u-D_kγ^-u equals u inside and zero outside. Its proof applies Green's second formula, removing a small ball around the evaluation point when needed. These statements and that proof were read in the existing local text downloads/relay001/high_frequency_acoustic_scattering.txt, section 2.4. We do not apply its connected-complement version to an annulus: our distribution calculation below works directly there and accounts for both boundary faces. No newly searched paper theorem is required.

# lemma C003-L1: exact physical cancellation and the interior gauge

## statement
Let D be any admissible smooth bounded obstacle, with connected exterior, allowing disconnected D and boundary. Let U_D be its physical solution and W_D its zero extension. With ν pointing out of D, set ρ_D=-∂_ν U_D. Then W_D=p+S_{∂D}ρ_D globally. Conversely, for any smooth ρ, p+S_{∂D}ρ equals W_D globally if and only if it is identically zero in D. A density satisfying only the boundary equation can differ from ρ_D by the normal derivative of an interior Dirichlet eigenfunction; more precisely the space of these density differences is exactly {∂_ν h: h∈C∞(closure(D)), (Δ+k²)h=0 in D, h=0 on ∂D}.

## proof
The homogeneous Dirichlet trace makes W_D locally H¹. In Green's formula on the exterior, the normal on its inner boundary is -ν. Since U_D has zero trace, integration by parts against a compactly supported test function gives LW_D=-∂_ν U_D δ_{∂D}. Thus L(W_D-p)=ρ_D δ_{∂D}. Its difference from Sρ_D is a global distributional Helmholtz solution. Outside a ball containing D this difference is outgoing. Entire outgoing uniqueness, stated above, gives W_D-p=Sρ_D. This argument also proves the claimed sign of ρ_D and handles all boundary components.

If p+Sρ is zero in D, continuity gives zero trace on ∂D. Its restriction to the exterior is a physical solution with incident p and an outgoing scattered part, so exterior Dirichlet uniqueness identifies it with U_D. Its interior is zero, hence it is W_D. The converse is immediate. Comparing distributional sources also shows that the density giving whole interior cancellation is uniquely ρ_D.

Now assume only p+Sρ=0 on ∂D. Exterior uniqueness identifies its exterior with U_D. Its interior h=p+Sρ solves Helmholtz with zero Dirichlet trace. Therefore S(ρ-ρ_D) is h inside and zero outside. For the zero extension h_ext of h, integration by parts on D gives Lh_ext=∂_ν h δ_{∂D}. Equality of the distributions gives ρ-ρ_D=∂_ν h. Conversely, any such h has h_ext=S∂_ν h by the same distribution identity and entire outgoing uniqueness; adding ∂_ν h preserves the boundary equation. Smooth boundary elliptic regularity gives h∈C∞(closure(D)). At frequencies where this eigenspace is nonzero, the boundary equation therefore allows nonzero interior fields. This is an exact gauge description, not an assumption excluding resonances.

# lemma C003-L2: the radiation quadratic identity

## statement
For any finite disjoint smooth surface system Σ and smooth complex σ,
Im Q_Σ(σ)=k||F_Σσ||²_{L²(S²)}.

## proof
The real and imaginary parts of the kernel Φ are real symmetric kernels. Consequently their quadratic forms on complex densities are real; hence the imaginary part of Q is the quadratic form with kernel Im Φ. The elementary spherical integral gives
sin(k|x-y|)/(4π|x-y|) = k/(16π²)∫_{S²}e^{ikθ·(x-y)}dS_θ.
This equality includes its continuous value at x=y. Substituting in the double surface integral and using Fubini gives k/(16π²) times ∫_{S²}|∫_Σ e^{-ikθ·y}σ(y)ds_y|²dS_θ, as claimed.

# lemma C003-L3: compact piecewise solutions are exact surface layers

## statement
Let 0<a<b. Suppose v∈H¹_0(B_b), extended by zero outside B_b, is continuous and smooth up to the faces of ∂B_a and ∂B_b, and solves (Δ+k²)v=0 in B_a and B_b\closure(B_a). Define
σ_a=∂_r v(a-)-∂_r v(a+),  σ_b=∂_r v(b-),  Σ=∂B_a∪∂B_b.
Then v=S_Σ(σ_a,σ_b), F_Σ(σ_a,σ_b)=0, and Q_Σ(σ_a,σ_b)=q(v)∈R.

## proof
Piecewise integration by parts gives Lv=σ_aδ_{∂B_a}+σ_bδ_{∂B_b}. Continuity removes every derivative-of-delta term. In particular there is no volume source. The outward normal from the annulus at its inner face is -∂_r, giving exactly the displayed jump. Subtracting the single layer gives an entire outgoing Helmholtz solution; v is identically zero outside B_b and so is outgoing there. Entire outgoing uniqueness yields v=S_Σσ. Its far field is zero. Finally integration by parts in the ball and annulus, using v=0 on ∂B_b, gives
q(v)=∫_{∂B_a}σ_a overline(v)ds+∫_{∂B_b}σ_b overline(v)ds.
The left side is real, so taking conjugates proves Q_Σ(σ)=q(v). All identities are exact and apply to finite complex linear combinations of such fields.

# lemma C003-L4: one negative and infinitely many positive directions

## statement
For a=3π/(4k) and b=2a the surface system of C003-L3 has a smooth nonradiating density with q=-8πka², and an infinite-dimensional complex subspace of smooth nonradiating densities on which q is positive definite.

## proof
For the negative direction use the radial field
v_0(r)=a sin(kr)/(r sin(ka)) for 0≤r≤a;
v_0(r)=a sin(k(b-r))/(r sin(k(b-a))) for a≤r≤b;
v_0(r)=0 for r≥b.
At r=0 take the removable limit. This is smooth at the origin, has v_0(a)=1 and v_0(b)=0, and solves Helmholtz in each region. Its radial derivatives at a have difference
k[cot(ka)+cot(k(b-a))]=-2k.
Therefore C003-L3 yields q(v_0)=4πa²(-2k)=-8πka²<0. The corresponding densities are smooth constants on the two spheres.

For every integer ℓ≥5 choose a real zonal degree-ℓ spherical harmonic Y_ℓ about d with ||Y_ℓ||_{L²(S²)}=1. For a degree-ℓ field R(r)Y_ℓ(ω) with zero trace at b, its form is
q(RY_ℓ)=∫_0^b [r²|R'|²+(ℓ(ℓ+1)-k²r²)|R|²]dr.
Since (kb)²=9π²/4<30≤ℓ(ℓ+1), this is positive for nonzero fields and coercive in the H¹_0(B_b) degree-ℓ subspace. Indeed ∫|v|²≤b²/[ℓ(ℓ+1)]∫|∇v|², so q(v)≥[1-(kb)²/(ℓ(ℓ+1))]||∇v||². The strict inequality uses only, for example, π²<10. The Poincaré inequality then gives H¹ coercivity.

In that Hilbert subspace consider the closed affine set of fields with trace Y_ℓ on ∂B_a. It is nonempty (use a smooth radial cutoff equal to one near a and zero near 0,b). The coercive strictly positive quadratic form has a unique minimizer v_ℓ by Hilbert-space orthogonal projection. Variations with zero trace at a give the weak radial Helmholtz equation separately on (0,a) and (a,b). The angular eigenfunction equation shows that this is also the full weak Helmholtz equation in each region. Elliptic regularity and smooth Dirichlet data yield smoothness up to each face and at the origin. Thus v_ℓ=R_ℓY_ℓ is admissible for C003-L3, with R_ℓ(a)=1 and R_ℓ(b)=0, and q(v_ℓ)>0.

Distinct angular degrees are orthogonal for q. Consequently every nonzero finite sum ∑_{ℓ≥5}c_ℓv_ℓ has q=∑|c_ℓ|²q(v_ℓ)>0. C003-L3 maps their associated smooth surface densities injectively to these fields: if a finite density sum is zero, its potential is zero, and angular orthogonality forces all coefficients zero. This gives an infinite-dimensional positive subspace within ker F_Σ. The radial v_0 is q-orthogonal to all these positive modes, proving indefiniteness.

# lemma C003-L5: equal-data auxiliary exteriors and the exact boundary failure

## statement
Each mode v from C003-L4 splits into two outgoing fields w_1,w_2 on the respective ball exteriors, with common nonzero far field F and F(d)≠0. A nonzero scaling realizes the scalar optical theorem while preserving the sign of q(v). Adding the prescribed plane wave fails the complete boundary condition on both spheres, for every scaling.

## proof
Let (σ_a,σ_b) be the density of v. Define w_1=S_{∂B_a}σ_a and w_2=-S_{∂B_b}σ_b. They are outgoing and solve Helmholtz everywhere outside their own sphere. Their difference is v, so their far fields agree. Both layer potentials belong to the angular degree of v, and are zonal about d, because their kernels commute with rotations and the spherical Laplacian.

For ℓ≥5, σ_b=R_ℓ'(b)Y_ℓ is nonzero: if both R_ℓ(b) and R_ℓ'(b) were zero, uniqueness of the regular second-order radial ODE on [a,b] would contradict R_ℓ(a)=1. If w_2 had zero far field, Rellich would give zero outside B_b. Continuity gives zero boundary trace. Its interior field has degree ℓ and solves Helmholtz with zero Dirichlet data, so the same coercivity inequality on B_b forces it to vanish inside too. Its distributional source -σ_bδ_{∂B_b} would then be zero, a contradiction. Thus F≠0. It is a scalar multiple of Y_ℓ by the rotation/eigenspace facts above, so F(d)≠0 since Y_ℓ(d)≠0.

For the radial mode, σ_b=v_0'(b-)=-ak/[b sin(k(b-a))]≠0 is constant. Direct integration on the sphere yields the constant far field of w_2:
F=-σ_b b² sin(kb)/(kb)≠0,
since kb=3π/2. Thus again F(d)≠0.

Put N=||F||² and A=F(d), and choose
λ=4πi overline(A)/(kN).
Then Im(λA)=4π|A|²/(kN)=k|λ|²N/(4π). The two total fields p+λw_i therefore have incident coefficient exactly one, common far field λF, and the stated scalar optical-theorem equality. Their difference is λv, with q(λv)=|λ|²q(v), preserving either sign.

It remains essential to test the full boundary condition. On its own sphere of radius R=a or b, w_i is a scalar multiple of the chosen zonal degree-ℓ harmonic (degree zero for the radial mode). If p+λw_i vanished on that entire sphere, then the nonzero function e^{ikRμ}, μ=ω·d, would itself be a degree-ℓ spherical harmonic. But
Δ_{S²} e^{itμ}=[-t²(1-μ²)-2itμ]e^{itμ}, t=kR>0.
This is not -ℓ(ℓ+1)e^{itμ}, since its coefficient has nonzero imaginary part for μ≠0. This contradiction applies to every complex scaling, including the optical-theorem choice. Both complete sphere boundary conditions fail. The obstacle balls themselves are distinct and admissible; the fields are not their physical solutions.

# theorem C003-LAYER

## statement
All three assertions of statement.md hold for every fixed k>0 and d∈S², with the exact normalization and all scope limitations given there: physical zero extensions satisfy whole interior single-layer cancellation; the actual single-layer radiation identity does not enforce a nonpositive real form on its nonradiating kernel, even with only smooth boundary sources on two fixed spheres; and the constructed equal-data, scalar-optical-theorem auxiliary fields fail the full physical boundary condition.

## proof
C003-L1 establishes the exact physical compatibility and all interior-eigenfunction exceptions. C003-L2 establishes the radiation identity. C003-L3 and C003-L4 give exact smooth nonradiating densities with both signs and an infinite-dimensional positive subspace. C003-L5 gives the equal-data auxiliary fields, optical-theorem scaling and exact boundary failure. These arguments use the already fixed k and d directly and require no change of the prescribed incidence.

## scope limitations and first unproved line
There is no unproved step claimed in this scoped theorem. The unproved original-problem bridge is whether the stronger constraints p+S_{∂D_j}ρ_j=0 throughout D_j, together with equal far fields, force D_1=D_2 (or permit an exact distinct admissible pair). Neither sign-indefiniteness for arbitrary source densities nor scalar optical-theorem equality decides that implication. In particular q(v) for these auxiliary potentials is not silently identified with the form on a span of physical zero extensions.

## reproducibility
All constructions and inequalities above are exact; no numerical computation, package, or fitted residual is used. Reproduce by differentiating the displayed radial formulas, minimizing the explicitly coercive angular form, and applying the displayed surface-source identity. Submit the complete statement.md and this blueprint.md together to the native verification service. Preserve the exact request and actual returned report separately. A scoped favorable report is author-side evidence, not final nonauthor audit or a solution to the original target.


Use AGENTS.md to verify the above proof for the statement.