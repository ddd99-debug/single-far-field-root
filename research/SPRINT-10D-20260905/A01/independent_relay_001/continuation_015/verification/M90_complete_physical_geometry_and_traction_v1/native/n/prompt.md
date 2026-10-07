Run_id: 20260909T163953Z_1a83f32e0e8c. Statement: # Complete physical geometry and traction candidate

All four independent parts below retain the prescribed real k>0, d in S2
and coefficient-one exp(ik x dot d). They are scoped mathematical assertions,
not a proof of original unrestricted obstacle uniqueness or a physical pair.
No historical PASS or author confidence is a premise. Every whole proof is
included, including the local result needed by Part C's topology paragraph.

Part A is the fresh native spatial/stress lane. Its three numbered conclusions
are the objects of verification. Its repeated original terminal question and
explicitly OPEN implication are not asserted to be proved. Additional traction
data are not substituted for the single measured full complex far field.
Part B independently proves a normal-graph local theorem, a classical local
endpoint, and exact abstract countertests to global topological shortcuts.
Part C proves an unconditional data-only enclosing radius for all physical
competitors, limited volume and chain consequences, and a precisely nonphysical
perforated-domain countertest. Physical realizability is used only to establish
existence of the full-coefficient radius criterion; no size prior is inserted.
Part D is the independent smooth exposed-analytic-patch lemma and its exact
one-candidate versus two-candidate quantifiers. It does not claim an audit of
the unavailable HNS2013 journal final. All historical source discussions are
diagnostic provenance; the independent proofs are the mathematical inputs.

The source notes distinguish primary formulas actually read, established PDE
foundations, unavailable final versions, and conclusions not imported. No
new Lean formalization, numerical certificate, physical degeneration example,
or unrestricted inverse-obstacle endpoint is claimed by this packet.

## Part A: whole native spatial/traction candidate

# Current original target and scoped global traction result

RH_MODE=RETHLAS_ONLY. DEVICE=A. CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908.
History visibility: full current input, its three exact staged references after a saved independent preliminary judgment, public primary literature and fresh work in this lane. Required role policy: gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

The original fixed-incidence problem remains unresolved. The original complete mathematical statement is reproduced verbatim at the end of PROOF.md and blueprint.md. The following are scoped author results developed while attempting that target; they are not a replacement target and have not received final independent acceptance.

Fix the original k>0, d∈S² and incident p(x)=exp(ikd·x) with coefficient one. Every physical obstacle in the assertions below has exactly the original admissibility: bounded open, smooth one-sided boundary and connected exterior. Obstacle and boundary connectedness, nesting, convexity, analyticity, size, multiplicity and finite-parameter restrictions are not imposed. Put U_D=p+s_D, q_D=∂νU_D with outward obstacle normal ν, and s_D(rθ)=exp(ikr)F_D(θ)/r+O(r⁻²), using ordinary sphere area measure.

1. **Global traction-family sufficiency.** Define B_D(τ,ω)=∫∂D exp(τω·x)(ω·ν)|q_D|²dS for τ>0 and ω∈S². Equality of all these quantities for two original admissible obstacles implies D_1=D_2. More precisely, supp div(ν|q_D|²dS)=∂D, and the whole B family determines this compact distribution by its Laplace transform. This includes disconnected boundaries and possible zeros of q_D. The B family is not asserted to be measured or recovered from F_D.

2. **Exact physical momentum and weighted remainder.** Q_D=∫∂Dν|q_D|²dS equals 2k²∫S²(θ−d)|F_D(θ)|²dS. Its d component is negative for nonempty D. If two physical far fields agree, let V_j be the total field on G_j, extended by zero into closure(D_j). Then

\[
B_{D_1}(\tau,\omega)-B_{D_2}(\tau,\omega)
=-2\tau\int_{\mathbb R^3}\left(
|\partial_\omega(e^{\tau\omega\cdot x/2}V_1)|^2
-|\partial_\omega(e^{\tau\omega\cdot x/2}V_2)|^2\right)dx.
\]

The difference is taken before integration and is compactly supported. No mismatch regularity is assumed. This identity does not say its right-hand side vanishes.

3. **Exact adversarial tests.** The actual ball B_(1/k)(0) has sublinear exponential growth of its complex-observation far field, and a nonzero constant value along ζ=d+t(e_1+i e_2), for real orthonormal e_1,e_2⊥d. Thus a universal linear-rate support-function formula fails within the physical class. The physical balls of radii 1/k and 1/(2k) have different far fields but the same sole real singularity point {0} in their maximally continued scattered fields. Hence singularity locations also lose boundary information. Translation preserves |F|² and Q but changes the full complex far field. Nonzero bounded Dirichlet ball eigenfunctions satisfy the proposed positive weighted stress identities; they are auxiliary interior fields, not physical equal-data pairs.

The proof dependencies are elementary differential identities, explicit convergent spherical series, local Helmholtz regularity/unique continuation, exterior outgoing uniqueness, one-variable analytic continuation and Fourier inversion. No result from the old angular-operator candidates is used as authority. All external formulas and the scope of consulted primary literature are recorded in the proof and SOURCES.md.

The **one first open arrow** for the final route is:

\[
F_{D_1}=F_{D_2}\text{ at the original fixed }k,d
\Longrightarrow B_{D_1}(\tau,\omega)=B_{D_2}(\tau,\omega)
\quad\text{for every }\tau>0,\omega\in S^2.
\]

Its conclusion would imply the original alternative A by assertion 1. The exact weighted remainder does not establish this arrow. No distinct original equal-data obstacle pair has been constructed. No theorem verifier was called: the current input reserves full candidates for the separate controller, and no full original-terminal candidate exists here.


## Part B: whole local fibre candidate

# Fixed-data fibres: an explicit local geometric theorem and its limits

Status: independent analytic working proof, not fresh-native verified. The
local-uniqueness endpoint is classical, not a novelty claim. The original
fixed-plane inverse-obstacle uniqueness problem remains unresolved here.

Fix k>0, d in S^2, and the coefficient-one incident field exp(ik d·x).
An admissible obstacle is a nonempty bounded open one-sided C-infinity set
D in R^3 whose exterior R^3\closure(D) is connected. Neither D nor its
boundary is assumed connected. F(D) denotes its full complex far field at
this single prescribed k,d, with the sound-soft boundary condition and
outgoing scattered field.

## T1. Quantitative local uniqueness, including nonnested competitors

Fix an admissible reference D0, let Gamma=boundary(D0), and take rho>0 so
Phi(q,t)=q+t nu(q) is a one-to-one smooth tubular coordinate map on
Gamma x (-rho,rho). Here nu points out of D0. Let K be the supremum of
the absolute principal curvatures of Gamma. For a smooth real function f
with |f|<rho, define D_f to agree with D0 outside the tube and, in the
tube, to occupy t<f(q).

Let D1=D_f1 and D2=D_f2. Put

    a=max(||f1||_infinity,||f2||_infinity),
    eta=||f1-f2||_infinity.

Assume a<rho, a K<1 and

    k eta (1+a K)/(1-a K) < pi.                    (L)

If F(D1)=F(D2), then f1=f2 and D1=D2. The functions may change sign
relative to each other, their zero-difference set can be singular, and
the difference domains need not be Lipschitz or have finitely many
components. There is no gradient-size, nesting or small-obstacle-diameter
assumption. Being a global graph in this fixed tube is essential.

For example, with the convention 1/(2K)=infinity if K=0, set

    a0=min(rho/2, 1/(2K), pi/(12k)).

F is injective on the entire normal-graph neighbourhood ||f||_infinity<a0.
This is an actual nonlinear local theorem, not an inverse-function-theorem
consequence of the linearized map. The neighbourhood contains a C2-open
neighbourhood of D0 in the usual topology of smooth embedded boundaries.

## T2. Consequences for a fixed far-field fibre

In the geometric C2 topology on the original C-infinity obstacle class,
every fibre {D:F(D)=F0} is discrete and has no accumulation at another
admissible point. Its intersection with every compact subset of that
geometric space is finite. A continuous map from a connected parameter
space into one fibre is constant; in particular no nonconstant continuous
same-data path exists within the admissible class. These conclusions
also hold for its finer C-infinity topology.

No global compactness of the unrestricted class or of one fibre is
asserted. An infinite same-data sequence, if one existed, would have to
escape every compact subset of the admissible geometry space. We neither
construct such a physical sequence nor rule it out.

## T3. Injective shape derivatives alone do not supply T1

There is a C-infinity map on the real Hilbert space l2 with values in
l2 x l2 whose derivative is injective at every point, yet the zero fibre
has a sequence of distinct points converging to zero. One explicit map is

    A(x)_n = e^(-n^2)/n * (sin(n x_n), 1-cos(n x_n)), n>=1.

Its zero fibre contains (2pi/n)e_n. This is a logical counterexample to
an abstract infinite-dimensional implication, not a scattering field or
an admissible obstacle counterpair.

## T4. Local discreteness does not imply global uniqueness

Even a proper smooth locally injective map on a connected parameter
space can have a two-point fibre: B(t)=(t^2-1,t(t^2-1)) on R has an
everywhere injective derivative and B(-1)=B(1). Accordingly T1/T2, even
supplemented by fibre compactness, establish at most finiteness unless
another argument rules out separated components of the fibre.

The first open physical arrow is exclusion of distinct geometrically
separated equal-data obstacles in the original class. A proof that every
same-data fibre is connected would suffice together with T2, but no such
proof is supplied or assumed. A geometric interpolation of two obstacles
does not automatically preserve the measured far field.

## Provenance boundary

Stefanov--Uhlmann already proved single-frequency, single-incidence local
uniqueness for general C2 sound-soft obstacles using a small enclosing
difference region. Their author preprint was read completely. The present
normal-fibre estimate gives an explicit geometry-based sufficient radius
and spells out the nonnested energy argument; no priority is claimed for
it. Sources and precise reading limits are recorded separately.


## Part C: whole data-radius and geometry candidate

# A data-dependent outer radius for the complete fixed-far-field fibre

Status: independent analytic candidate. No new native verification, solver,
or model service has been run for this package. The original unrestricted
single-plane-wave uniqueness problem is not solved here.

Fix k>0 and d in S^2. An admissible obstacle D is nonempty, bounded, open,
one-sided C-infinity, with connected exterior G_D=R^3\closure(D). Neither
D nor its boundary is required to be connected. Its total field is
U_D(x)=exp(ik d·x)+s_D(x), with zero Dirichlet trace and outgoing s_D.
The far-field normalization throughout is

    s_D(r eta)=exp(ikr) F_D(eta)/r + O(r^(-2)).

The remainder is uniform in eta. Fix one physically realizable full
complex far field F. No prior size restriction is placed on competitors
in the fibre H(F)={D:F_D=F}.

## T1. A data-only radius certificate, with an existence theorem

Let Y_lm be the orthonormal complex spherical harmonics on S^2, and set

    f_lm = integral F conjugate(Y_lm),
    A_l = (sum_{m=-l}^l |f_lm|^2)^(1/2),
    C_l = sqrt((2l+1)/(4pi)),
    P_l(t) = sum_{j=0}^l (l+j)!/[j!(l-j)!] t^j,
    T_F(R) = (1/R) sum_{l=0}^infinity
                 (l+1) C_l A_l P_l(1/(2kR)).

The value +infinity is allowed. If T_F(R)<1, then the series

    s_F(r eta)=k sum_{l,m} i^(l+1) f_lm h_l^(1)(kr) Y_lm(eta)

defines a continuous field for r>=R, an analytic outgoing Helmholtz
field for r>R, and its far field is F. Moreover

    sup_{r>=R, eta in S^2} |s_F(r eta)| <= T_F(R)<1,
    closure(D) is a subset of B_R(0), for every D in H(F).

For each physically realizable F, T_F(R) is finite for every sufficiently
large R and tends to zero as R tends to infinity. In particular the
following exact-data rule defines a finite radius using F alone:

    n_F=min{n in {0,1,2,...}: T_F(2^n/k)<=1/2},
    R_F=2^(n_F)/k.

No norm, containing radius, or curvature of an unknown competitor is an
input to this rule. An arbitrary realizing obstacle is used only to prove
that the set in this minimum is nonempty.

The rule uses the full exact coefficient sequence. It is not claimed to
be a stable finite-sample reconstruction algorithm. PROOF.md gives an
explicit sufficient all-tail envelope and a closed-form tail bound that
make any proposed finite certificate independently checkable when that
envelope itself has been proved.

## T2. The exterior-component issue does not obstruct T1

More generally, suppose a field s_F with far field F is analytic and
outgoing on {|x|>R}, continuous on {|x|>=R}, and has modulus strictly
less than one there, uniformly. Then every D in H(F) has
max_{closure(D)}|x|<R. The proof only continues equality in the component
of G_D intersect {|x|>R} that reaches infinity. The whole intersection
need not be connected. At a maximum-radius boundary point, its outward
radial ray is in this component and gives the required boundary limit.

## T3. A genuine, but limited, finiteness consequence

If D and D' in H(F) satisfy D strictly contained in D', then

    volume(D'\closure(D)) >= v_k,
    v_k = 3pi^2/(2 sqrt(2) k^3).

This deliberately nonsharp constant has a short Fourier proof included
here. Thus every finite strict inclusion chain D_1<...<D_N in H(F)
satisfies

    N <= 1+floor(volume(B_R)/v_k)

for any radius R certified in T1. There are no infinite strict inclusion
chains. This does not bound the cardinality of a nonnested antichain.

For a general pair D_1,D_2 with the same data, let E be the unbounded
component of G_1 intersect G_2, and put C_j=G_j\closure(E). Every
nonempty connected component of either C_j has volume at least v_k.
There are at most floor(volume(B_R)/v_k) such components for each j.
For a distinct pair at least one C_j is nonempty; for a nonnested pair
both are nonempty. This is a filled-union difference, not necessarily a
subset of the other obstacle. Writing H for the union of the bounded
common-exterior components gives the precise relation

    |C_j|=|D_other\closure(D_j)|+|H|.

The common-exterior cavity volume therefore cannot be silently charged
to the symmetric difference. The filled-difference spectral argument
is classical; the complete restriction/zero-extension justification
and the nonsharp constant used here are supplied in PROOF.md.

The prior local-geometry theorem says the fibre is locally discrete,
has no accumulation at an admissible geometric limit, and has no
nonconstant continuous path. T1 eliminates escape to spatial infinity.
Together these results still do not prove that H(F) is finite or a
singleton. Same-data geometric degeneration within B_R is the remaining
compactness issue; no physical example of such degeneration is claimed.

## T4. Precise limitations of the proposed analytic-wall compactness route

For any prescribed k>0 there exist a bounded connected open set Omega,
one fixed nonzero real analytic solution u of (Delta+k^2)u=0 in Omega,
and infinitely many disjoint round spheres S_n contained in boundary
Omega, such that u is smooth up to each S_n, u=0 there, and its one-sided
normal derivative is everywhere nonzero there. Their radii tend to zero.
Thus even complete smooth zero walls and pointwise regularity do not
produce a uniform curvature or reach bound from one-sided analyticity
alone. A variational construction and all geometric details are proved
below. This is an auxiliary perforated-domain field, not a physical
counterpair: it is not a solution in the complete exterior of any one
of these individual balls, and has no asserted plane-wave/outgoing
decomposition.

Conversely, a nonempty physical fibre cannot be handled by assuming its
common total-field germ extends as a Helmholtz solution over a whole
neighbourhood of closure(B_R). Such an extension would give an entire
outgoing scattered field, hence zero; the remaining incident plane wave
has no zero boundary. This overly strong analytic extension assumption
is impossible, not an available compactness theorem.

The first open arrow toward fibre finiteness is a physical-data estimate
excluding all admissibility-destroying geometric accumulation within the
certified ball (or a different PDE argument excluding an infinite
nonnested fibre). Finiteness would still leave the separate arrow of
excluding two geometrically separated obstacles with the same F.


## Part D: whole independent analytic-patch lemma

# Independent smooth Helmholtz patch lemma and candidate quantifiers

This is an independent derivation for the original smooth sound-soft setting. It does not assert that the uninspected 2013 journal final contains these exact statements, and it is not a reconstruction algorithm or an unrestricted uniqueness proof.

Fix k > 0 and d in S². Let an admissible D be a nonempty bounded C∞ open subset of R³ whose exterior G_D = R³ \ closure(D) is connected. No connectedness assumption on D or its boundary is added. Its total field is U_D = exp(ik x·d) + u_D^s, with the scattered part outgoing and U_D zero on the boundary. Standard exterior Dirichlet well-posedness, smooth boundary regularity, Rellich uniqueness and interior unique continuation are used in the comparison below.

## 1. Analytic extension forces a dense open regular analytic part

Let M be a relatively open C∞ embedded hypersurface patch in a connected open set B. Suppose V is a complex-valued analytic Helmholtz solution throughout B, V is not identically zero there, and V|_M = 0. Then the points of M where ∂ν V is nonzero form a relatively open dense subset. At each such point M is a regular real analytic hypersurface near that point.

Proof of density. If ∂ν V vanished throughout a nonempty relatively open subpatch, choose a small ball meeting only that subpatch, which divides the ball into two smooth sides. Define w to equal V on one side and zero on the other. Both the Dirichlet trace and the normal-derivative trace are zero. Integration by parts against compactly supported smooth test functions therefore proves (Δ + k²)w = 0 as a distribution throughout the ball; there are neither surface-delta nor differentiated-delta terms. The bounded piecewise smooth w is locally integrable. Interior elliptic regularity and analytic regularity make w an analytic solution. It vanishes on one open side, so the identity theorem gives w = 0 in the ball, hence V = 0 on an open set. Analytic continuation in B contradicts the hypothesis. The continuous function ∂ν V thus has a zero set with no relative interior. Its nonzero set is open and dense.

Proof of analyticity at a regular point p. Tangential derivatives of both Re V and Im V vanish on M. At p at least one of the real gradients ∇Re V and ∇Im V is nonzero. Let h be the corresponding real component. The analytic implicit function theorem makes {h = 0} a regular analytic graph near p. M is already a smooth graph over the same tangent coordinates after shrinking the neighborhood. Since h vanishes on that graph, uniqueness in the implicit function theorem makes the two graphs coincide. No assumption that both real components are independent is required.

Consequently a hypersurface with **no nonempty relatively open analytic patch** cannot support such an extension. A statement that the hypersurface fails to be globally analytic is insufficient: its exposed patch might still be analytic.

## 2. A simple smooth distinction between the two boundary hypotheses

Choose a nonzero C∞ function ψ on S² supported in a proper spherical cap, and choose ε > 0 sufficiently small. The radial domain

    D = { rθ : θ in S², 0 ≤ r < 1 + ε ψ(θ) }

is bounded, smooth and star-shaped, and its exterior is connected. Outside the support cap its boundary has an open spherical, hence analytic, patch. Its whole boundary is not a real analytic hypersurface: if it were, transversality to radial lines and the analytic implicit function theorem would make its radius function real analytic on the connected sphere. That radius equals 1 on an open subset, so analytic continuation would force it to equal 1 everywhere, contradicting ψ ≠ 0. This example only separates regularity assumptions; it is not a scattering counterexample.

## 3. Exposed-patch topology without connected-obstacle assumptions

Let D1 and D2 be admissible. Write E for the unbounded connected component of G_D1 ∩ G_D2. If D1 is not a subset of D2, there exists a nonempty relatively open patch Γ of ∂D1 contained in G_D2 and having one adjacent exterior side in E.

Proof. A point of D1 outside D2 either already belongs to G_D2 or lies on ∂D2. In the latter case the local smooth boundary chart for D2, and the openness of D1, provide a nearby point x in D1 ∩ G_D2. Since G_D2 is connected and open, it is path connected. Join x to a point y outside a ball containing both obstacles by a piecewise smooth path in G_D2. Perturb and smooth the compact path in G_D2, fixing its endpoints, to be transverse to ∂D1. This standard perturbation can be justified by covering the path with finitely many balls compactly contained in G_D2 and applying the regular-value theorem to small smooth perturbations; smoothness of ∂D1 is sufficient. Its preimage of ∂D1 is then a compact discrete subset of the path parameter interval, hence finite. The last crossing, starting from x in D1 and ending at y outside closure(D1), is a transverse exit. The path after it lies in G_D1 ∩ G_D2 and reaches y, and y connects to infinity outside the containing ball. In a sufficiently small ball around the crossing, G_D2 contains the ball and the exterior side of ∂D1 is connected to that post-crossing segment. Shrinking the boundary patch gives Γ as claimed. This argument permits any number of components of the two obstacles and their boundaries.

## 4. Comparison theorem with the exact one-sided residual case

Suppose D1 and D2 have the same full complex far field for the fixed unit plane. Rellich and unique continuation give U_D1 = U_D2 in E. Suppose ∂D1 contains no nonempty relatively open analytic patch. Then D1 is a subset of D2.

Indeed, otherwise Section 3 gives Γ. In a small ball about Γ the field U_D2 is analytic on both sides because the ball lies in G_D2. On its side contained in E it equals U_D1, so the smooth exterior Dirichlet trace of U_D1 gives U_D2|_Γ = 0. The field U_D2 is not zero throughout that ball: if it were, unique continuation in connected G_D2 would imply U_D2 ≡ 0 in G_D2. That would make its scattered part equal to −exp(ik x·d) outside a large ball, contradicting the outgoing far-field decay. Section 1 now supplies a nonempty analytic subpatch of Γ, the desired contradiction.

If both ∂D1 and ∂D2 have no nonempty analytic patch, exchange the indices to obtain both inclusions, hence D1 = D2. If only ∂D1 has this property, the proof gives only D1 ⊆ D2. A strictly enclosing arbitrary D2 is not eliminated by the patch lemma: its exposed boundary would be ∂D2, which is allowed to have analytic patches. No equal-data enclosing competitor is constructed here, and none is asserted to exist. The missing exclusion is precisely why the local lemma must not be reported as unrestricted uniqueness for one non-analytic obstacle against every smooth competitor.

The nowhere-analytic hypothesis in the inspected 2008 definition implies the no-analytic-patch condition used here, since a regular analytic patch has a local analytic defining function. This implication suffices; equivalence of that source's analytic-set convention with every possible smooth-manifold convention is not assumed.
. Proof:
# Complete physical geometry and traction candidate

All four independent parts below retain the prescribed real k>0, d in S2
and coefficient-one exp(ik x dot d). They are scoped mathematical assertions,
not a proof of original unrestricted obstacle uniqueness or a physical pair.
No historical PASS or author confidence is a premise. Every whole proof is
included, including the local result needed by Part C's topology paragraph.

Part A is the fresh native spatial/stress lane. Its three numbered conclusions
are the objects of verification. Its repeated original terminal question and
explicitly OPEN implication are not asserted to be proved. Additional traction
data are not substituted for the single measured full complex far field.
Part B independently proves a normal-graph local theorem, a classical local
endpoint, and exact abstract countertests to global topological shortcuts.
Part C proves an unconditional data-only enclosing radius for all physical
competitors, limited volume and chain consequences, and a precisely nonphysical
perforated-domain countertest. Physical realizability is used only to establish
existence of the full-coefficient radius criterion; no size prior is inserted.
Part D is the independent smooth exposed-analytic-patch lemma and its exact
one-candidate versus two-candidate quantifiers. It does not claim an audit of
the unavailable HNS2013 journal final. All historical source discussions are
diagnostic provenance; the independent proofs are the mathematical inputs.

The source notes distinguish primary formulas actually read, established PDE
foundations, unavailable final versions, and conclusions not imported. No
new Lean formalization, numerical certificate, physical degeneration example,
or unrestricted inverse-obstacle endpoint is claimed by this packet.

## Part A: whole native spatial/traction candidate

# Author checkpoint: global stress and physical spatial continuation

This file is incomplete for the original terminal problem. No verifier acceptance is claimed.

# Part I: complete stress calculation

# Dependencies and conventions

All identities below are derived directly. The only standard PDE foundations used are: smooth exterior Dirichlet scattering solutions are smooth up to each original smooth boundary; outgoing solutions have the usual differentiable large-radius expansion; Helmholtz solutions are analytic on open sets and satisfy unique continuation on connected open sets. The particular zero-far-field consequence needed below is also justified by spherical harmonic projection. None requires an interior nonresonance hypothesis.

We use ordinary area measure dS on the unit sphere and the exact asymptotic s=e^{ikr}F/r+O(r^{-2}). A convention using F/(4πr) or F/(ikr) would change the displayed constants. The normal ν is outward from the obstacle, whereas the inner boundary normal of a truncated exterior is −ν.

Primary literature was retrieved and read for normalization and multiplier context. SOURCES.md records the exact relevant statements and applicability boundaries. The displayed proof does not import a cloaking, shape-uniqueness, or scattering-force theorem as a black box.

# Lemma 1: stress and current conservation

## Statement

If (Δ+k²)w=0 with real k, set

\[
T_{ab}[w]=\operatorname{Re}(\partial_aw\,\partial_b\bar w)
-\tfrac12\delta_{ab}(|\nabla w|^2-k^2|w|^2),
\qquad J[w]=\operatorname{Im}(\bar w\nabla w).
\]

Then div T=0 and div J=0. On a smooth Dirichlet boundary, Tν=ν|∂νw|²/2 and J·ν=0.

## Proof

Differentiate T, summing b. The Hessian terms
Re(∂ab w ∂b bar w) cancel one half of ∂a|∇w|²; the remaining terms are
Re(∂a w Δbar w)+k² Re(∂a w bar w)=0. Also div J=Im(|∇w|²+bar w Δw)=0. The Dirichlet trace has zero tangential derivatives, so ∇w=ν∂νw there. Substitution proves the boundary formulas.

Apply these formulas to U in B_R\closure(D), where R contains D. Its boundary is the outer sphere together with all components of the original obstacle boundary. Hence

\[
\frac12Q_D=\int_{S_R}T[U]\theta\,dS,
\qquad \int_{S_R}J[U]\cdot\theta\,dS=0.
\tag{6}
\]

No mismatch set occurs in this application of the divergence theorem.

# Lemma 2: the elementary spherical endpoint calculation

## Statement

For a smooth scalar or vector amplitude a on S², as ρ→+∞,

\[
\int_{S^2}a(\theta)e^{i\rho\theta\cdot d}\,dS(\theta)
=\frac{2\pi}{i\rho}\{e^{i\rho}a(d)-e^{-i\rho}a(-d)\}+O(\rho^{-2}).
\tag{7}
\]

The same estimate is uniform on sets of amplitudes with sufficiently many bounded smooth derivatives.

## Proof

Put t=θ·d and average a around each latitude circle. The latitude average A(t), using unnormalized azimuthal integration, is smooth on [−1,1], with A(±1)=2πa(±d). Smoothness at the endpoints follows by averaging a local Taylor expansion at each pole: odd transverse terms vanish and even terms are smooth functions of 1−t². The sphere integral is ∫_{−1}¹A(t)e^{iρt}dt. Integrate by parts twice. The first endpoint term is the one in (7); the second endpoint terms and remaining integral are O(ρ^{-2}), with bounds in terms of A and its first two derivatives. This also gives the uniform version.

# Lemma 3: remainder control for the mixed flux

## Statement

In the mixed plane-wave/outgoing integrals in (6), the limiting constants are determined by s=e^{ikr}F/r and ∇s=ikθe^{ikr}F/r. Terms beyond these leading terms make a vanishing contribution after sphere integration.

## Proof

This assertion needs more than a pointwise O(r^{-2}) remainder. Fix a sphere enclosing the obstacle and use the Green representation of s outside that sphere in terms of its smooth Cauchy data. For y on this fixed compact sphere, the kernel e^{ik|rθ−y|}/(4π|rθ−y|), its y-normal derivative and its x-gradient have expansions in 1/r with smooth angular coefficients, uniform with arbitrarily many angular derivatives. These follow by Taylor expansion of |rθ−y|=r−θ·y+O(r^{-1}); compactness makes the expansions uniform. Termwise integration over the fixed source sphere gives

\[
s(r\theta)=e^{ikr}\left(\frac{F(\theta)}r+\frac{A(\theta)}{r^2}+O_{C^2}(r^{-3})\right),
\]
\[
\nabla s(r\theta)=e^{ikr}\left(\frac{ik\theta F(\theta)}r+\frac{B(\theta)}{r^2}+O_{C^2}(r^{-3})\right).
\tag{8}
\]

Products with the plane wave or its gradient, after multiplying by r² for surface measure, have an order-r leading term, an order-one correction with smooth amplitude and phase ±kr(1−θ·d), and an O(r^{-1}) remainder. Formula (7) makes the order-one oscillatory correction O(r^{-1}); the final remainder is O(r^{-1}) even in absolute value. Thus all corrections vanish. This calculation does not assign a decaying spherical-wave approximation to the nondecaying incident plane wave.

# Lemma 4: exact outgoing and mixed flux constants

## Statement

Writing p=e^{ikd·x} and U=p+s, the stress flux terms on a large sphere have limits

\[
\int_{S_R}T[p]\theta=0,
\qquad
\lim_{R\to\infty}\int_{S_R}T[s]\theta
=k^2\int_{S^2}\theta|F(\theta)|^2\,dS,
\tag{9}
\]

\[
\lim_{R\to\infty}\int_{S_R}(T[U]-T[p]-T[s])\theta
=-4\pi k\,d\operatorname{Im}F(d).
\tag{10}
\]

The analogous current flux terms are 0, k∫|F|² and −4π Im F(d).

## Proof

For p, |∇p|²=k²|p|²=k² and T[p]=k²d⊗d, whose sphere flux is zero because ∫θ=0. Similarly J[p]=kd has zero sphere flux.

For s, expansion (8) gives T[s]θ=k²θ|F|²/R²+O(R^{-3}) and J[s]·θ=k|F|²/R²+O(R^{-3}), proving their limits.

For the stress cross term use

\[
T_c=\operatorname{Re}(\nabla p\otimes\nabla\bar s+\nabla s\otimes\nabla\bar p)
-\operatorname{Re}(\nabla p\cdot\nabla\bar s-k^2p\bar s)I.
\]

Put t=θ·d. Its leading traction is

\[
T_c\theta=\frac{k^2}{R}(d+\theta)
\operatorname{Re}\bigl(e^{ikR(t-1)}\overline{F(\theta)}\bigr)
+\text{corrections handled in Lemma 3}.
\tag{11}
\]

For transparency, the three traction pieces before taking real parts are k²d p bar s, k²tθ s bar p and k²(1−t)θ p bar s. Their real parts combine to (11). Apply (7) to a(θ)=(d+θ)bar F(θ). At −d this amplitude is zero; at d it is 2d bar F(d). After multiplying by k²R and e^{-ikR}, the limit is

\[
\operatorname{Re}\left(\frac{4\pi k}{i}d\overline{F(d)}\right)
=-4\pi k\,d\operatorname{Im}F(d).
\]

The minus sign follows from Re(−i bar z)=−Im z.

For the current cross term,

\[
J_c\cdot\theta=\operatorname{Im}(\bar p\partial_rs+\bar s\partial_rp)
=\frac{k}{R}(1+t)\operatorname{Re}\bigl(e^{ikR(t-1)}\bar F(\theta)\bigr)
+\text{vanishing corrections}.
\]

Use (7) with a=(1+t)bar F. Again the −d endpoint is killed and the d endpoint is 2bar F(d), giving −4π Im F(d).

# Proposition 5: the physical identity and its strict projection

## Proof

The zero current flux in (6) and Lemma 4 yield k∫|F|²−4π Im F(d)=0, which is (1). Stress conservation yields

\[
\frac12Q_D=k^2\int\theta|F|^2-4\pi k\,d\operatorname{Im}F(d)
=k^2\int(\theta-d)|F|^2,
\]

proving (2). Taking its d component gives (3) with a nonpositive right-hand side. To obtain strict negativity when D is nonempty, observe that F cannot vanish identically. Indeed, outside a containing sphere every spherical harmonic projection of an outgoing solution is a constant times h_l^(1)(kr); zero far field forces every constant to vanish. Harmonic completeness and unique continuation on the connected exterior imply s=0 there. The boundary equation would then be p=0 on ∂D, contradicting |p|=1. Thus F is nonzero at some point and, by continuity, on an open set. The weight 1−d·θ is positive except at the single point d. Its weighted integral is therefore strictly positive.

# Proposition 6: stress is not coercive for bounded Dirichlet fields

## Proof

For any bounded smooth Ω and smooth Dirichlet Helmholtz field v, apply Lemma 1 inside Ω. This gives ∫∂Ων|∂νv|²=0 for every such eigenfunction, not just a specially symmetric one.

More generally for a smooth real vector field X, div(TX)=T:∇X, since T is symmetric and divergence free. Consequently

\[
\frac12\int_{\partial\Omega}(X\cdot\nu)|\partial_\nu v|^2
=\int_\Omega T[v]:\nabla X.
\tag{12}
\]

For X=x, tr T=−|∇v|²/2+3k²|v|²/2. Green's identity with zero Dirichlet data gives ∫|∇v|²=k²∫|v|², and (12) becomes the second equality in (4). The dilation multiplier introduces a nonzero volume term; it does not preserve a zero right-hand side.

An explicit auxiliary model uses a=π/k and

\[
v(x)=j_0(k|x|)=\frac{\sin(k|x|)}{k|x|},\qquad v(0)=1.
\]

Its power series at zero proves smoothness and the radial equation proves (Δ+k²)v=0. On |x|=a its value is zero and ∂νv=−1/a. Hence

\[
\int_{\partial B_a}\nu|\partial_\nu v|^2=0,
\quad \int_{\partial B_a}|\partial_\nu v|^2=4\pi,
\quad \int_{B_a}|v|^2=\frac{2\pi a}{k^2}.
\]

The dilation identity gives 4πa on both sides. For a unit vector d, the two hemispheres have directional boundary stresses +π and −π, respectively. Their cancellation has nonzero contributions on both sides.

To remove constant complex phase as a possible explanation, fix an orthonormal basis e_1,e_2,e_3 (one may choose e_3=d without changing the given d), and let ρ be the unique root of tan ρ=ρ in (π,3π/2). Existence and uniqueness follow from continuity and strict monotonicity of tan t−t there, whose derivative is tan²t. Put a=ρ/k and

\[
w(x)=j_1(k|x|)\frac{x\cdot e_1+i x\cdot e_2}{|x|},
\qquad j_1(z)=\frac{\sin z}{z^2}-\frac{\cos z}{z}.
\]

The apparent singularity at zero is removable. Equivalently w=−k^{-1}(∂_{e_1}+i∂_{e_2})j_0(k|x|), so Helmholtz follows by differentiation. Since j_1(ρ)=0, w is Dirichlet on the ball. Direct differentiation gives j_1'(ρ)=cos ρ≠0, hence

\[
|\partial_\nu w|^2=k^2\cos^2\rho\,[1-(\theta\cdot e_3)^2].
\]

This is nonnegative, nonconstant and not identically zero. Its vector moment is zero by antipodal oddness. The field has nonconstant complex phase: at two interior points on the e_1 and e_2 axes where j_1 does not vanish its values are respectively nonzero real and nonzero purely imaginary numbers.

Neither auxiliary field is a physical coefficient-one plane-wave total field on an original exterior. Both extend to entire Helmholtz fields and are O(1/r) at infinity. If either agreed on a nonempty open subset with such a physical total field, unique continuation on the connected exterior would force agreement at infinity, impossible because the physical total field is p+O(1/r) with |p|=1. The examples refute a reduced eigenfunction/stress positivity implication, not the original uniqueness statement.

# Proposition 7: a physical test exposing information lost by stress

## Proof

Translate D by a. Define W(x)=e^{ikd·a}U_D(x−a) on G_{D+a}. Its incident term is exactly e^{ikd·a}e^{ikd·(x−a)}=e^{ikd·x}, with coefficient one. Its scattered term is outgoing, it solves Helmholtz and vanishes on ∂(D+a). Exterior uniqueness gives W=U_{D+a}. Since |rθ−a|=r−θ·a+O(r^{-1}), its far field is exactly the one in (5). A translation preserves surface area and normals, and the normal derivative acquires only the unit-modulus scalar e^{ikd·a}; hence Q_{D+a}=Q_D directly. This also follows from (2), since the far-field intensities coincide.

Take D to be any ball and a≠0. The resulting distinct admissible obstacles have the same stress vector. They do not have equal full complex far fields: if they did, wherever F_D is nonzero one would have e^{ik(d−θ)·a}=1. By continuity on a small open patch, (d−θ)·a would be constant there. A nonzero linear function θ↦θ·a cannot be constant on an open sphere patch, so a=0, a contradiction.

# Proposition 8: substantive exponential-multiplier repair

## Statement

For a smooth bounded domain Ω, a nonzero smooth Dirichlet Helmholtz field v, a unit vector ω and τ>0,

\[
\int_{\partial\Omega}e^{\tau\omega\cdot x}(\omega\cdot\nu)|\partial_\nu v|^2
=2\tau\int_\Omega|\partial_\omega(e^{\tau\omega\cdot x/2}v)|^2>0.
\tag{13}
\]

For the radial eigenfunction in Proposition 6, with a=π/k and s=τa, the exact boundary value is

\[
4\pi\,\frac{s\cosh s-\sinh s}{s^2},
\tag{14}
\]

which is positive for every s>0 and grows like 2πe^s/s as s→∞.

## Proof

Write h=e^{τω·x} and choose X=hω in (12). Since ∇X=τhω⊗ω,

\[
B_X=\tau\int_\Omega h(2|\partial_\omega v|^2-|\nabla v|^2+k^2|v|^2).
\tag{15}
\]

Multiply Helmholtz by h bar v, integrate and take real parts. The boundary terms vanish because v=0. Integration by parts in the term ∇h·∇|v|² then gives

\[
\int h|\nabla v|^2=(k^2+\tau^2/2)\int h|v|^2.
\tag{16}
\]

Here Δh=τ²h. Thus (15) equals 2τ[A−τ²C/4], where A=∫h|∂ωv|² and C=∫h|v|². A second elementary integration gives Re∫h∂ωv bar v=−τC/2, so

\[
A-\tau^2C/4=\int h|\partial_\omega v+\tau v/2|^2
=\int|\partial_\omega(e^{\tau\omega\cdot x/2}v)|^2.
\]

This proves (13) including nonnegativity. Equality would force z=e^{τω·x/2}v to be constant along almost every line parallel to ω. Extend z by zero outside Ω, which is legitimate because z has zero Dirichlet trace; its directional derivative remains zero. A compactly supported function constant along such lines is zero. Hence equality implies v=0, proving strict positivity for v≠0.

For the ball model |∂νv|²=1/a², choose t=ω·ν. Its boundary integral is 2π∫_{−1}¹t e^{st}dt. Differentiating ∫_{−1}¹e^{st}dt=2sinh(s)/s gives (14). Positivity follows because f(s)=s cosh s−sinh s has f(0)=0 and f'(s)=s sinh s>0. Expanding the hyperbolic functions gives

\[
4\pi\frac{s\cosh s-\sinh s}{s^2}
=2\pi\frac{e^s(s-1)+e^{-s}(s+1)}{s^2}
\sim\frac{2\pi e^s}{s}.
\]

Thus the adversarial nonzero field satisfies the strengthened positive identity at every τ, including arbitrarily large τ. The positive exponential factor does not remove the sign of ω·ν on the back hemisphere, and the resulting net positive boundary term is exactly balanced by the positive bulk term. The dilation repair already gives 2k²||v||²>0. Even on the ball, where (x−0)·ν=a is everywhere positive, that repair has no zero right-hand side.

# Proposition 9: exact subtraction for a hypothetical physical equal-data pair

## Statement

Suppose the physical far fields of D₁,D₂ agree. Let V_j equal U_j on G_j and zero on closure(D_j). Differences of their quadratic fields vanish outside a sufficiently large ball. For any smooth real vector field X,

\[
\int_{\partial D_1}(X\cdot\nu_1)|q_1|^2
-\int_{\partial D_2}(X\cdot\nu_2)|q_2|^2
=-2\int_{\mathbb R^3}(T[V_1]-T[V_2]):\nabla X.
\tag{17}
\]

All integrands on the right are interpreted as differences before integration; they have compact support. In particular, for X=e^{τω·x}ω,

\[
B_{X,1}-B_{X,2}
=-2\tau\int_{\mathbb R^3}
\left(|\partial_\omega(e^{\tau\omega\cdot x/2}V_1)|^2
-|\partial_\omega(e^{\tau\omega\cdot x/2}V_2)|^2\right).
\tag{18}
\]

For X=x−x₀ the corresponding identity is

\[
B_{X,1}-B_{X,2}=-2k^2\int_{\mathbb R^3}(|V_1|^2-|V_2|^2).
\tag{19}
\]

## Proof

Zero trace makes V_j locally H¹ with gradient equal to the exterior gradient and zero inside. This assertion uses each original smooth boundary separately. The piecewise tensor T[V_j] equals its exterior tensor and zero inside. Integrating by parts across that original boundary gives

\[
\operatorname{div}T[V_j]=\tfrac12\nu_j|q_j|^2\delta_{\partial D_j}.
\]

The sign is positive: the gradient of the exterior characteristic function is ν_j times boundary measure. Since equal far fields imply U₁=U₂ outside a sufficiently large sphere, T[V₁]−T[V₂] has compact support. Distributional integration by parts against X therefore gives (17), using a compact cutoff identically one on that support if desired.

For completeness, the weighted Green calculation for (18) can be performed without multiplying a distribution by a nonsmooth function. Apply Green's identity separately in the two smooth truncated exteriors with weight h=e^{τω·x}, and subtract. The outer boundary terms cancel because the total fields and their derivatives agree there. The inner boundary terms vanish by U_j=0. Completing the square as in (16) then yields (18). With h=1 the same subtraction gives the gradient-energy difference equal to k² times the mass difference, yielding (19).

Equations (18)–(19) show precisely where the proposed repair stops. Far-field equality cancels the outer contributions. It does not make the nonconstant-multiplier boundary terms equal; they are balanced by signed bulk differences. In a hypothetical strictly nested smooth case, V₁ is the shell eigenfunction and V₂ vanishes there, so (18) simply reproduces the positive cavity identity (13), with the expected orientation reversal. No contradiction results. In the unrestricted nonnested class the volume difference has no sign. No regularity of the mismatch boundary was assumed or used.

# Scope and first unsupported implication

Equal full complex far fields give Q_{D_1}=Q_{D_2}. The difference of the directional stress identities is zero, but neither the equality nor exterior field coincidence turns it into an integral with strictly positive mismatch density. The outward normals on the different original boundaries have no common sign relative to d. Even in the favorable case of a smooth bounded Dirichlet mismatch domain, a zero vector stress is the automatic identity in Proposition 6.

The possibly nonsmooth mismatch sets in the exact target require additional care even to state a classical boundary-stress integral. No such integral has been silently applied here. The smooth ball tests already disprove the suggested reduced positivity inference, so imposing extra mismatch regularity would not repair it.

The first unresolved original-target implication remains: equal full complex physical far fields plus both exact sound-soft boundary conditions rule out a nonempty mismatch. This proof neither supplies that implication nor constructs an admissible equal-data pair. It establishes the exact physical identities and the stated limits of the momentum method.


# Part II: physical spatial tests and global traction recovery

# Global spatial reconstruction attempts and their exact boundary

This is an author research derivation, not an accepted proof of either original alternative. The complete original target is reproduced at the end of the assembled PROOF.md. All k and d below are the prescribed ones, with incident coefficient exactly one.

## Conventions and foundational dependencies

Write p(x)=exp(ik d·x), U_D=p+s_D, q_D=∂νU_D, where ν points from D into its connected exterior. Normalize s_D(rθ)=exp(ikr)F_D(θ)/r+O(r⁻²). Ordinary surface area is used. Replacing this normalization by a common nonzero factor changes constants, not any equality assertion.

The foundational PDE facts used are the following. At real k>0, the outgoing exterior Dirichlet problem for a bounded smooth obstacle with connected exterior is uniquely solvable for smooth boundary data, including disconnected obstacle components; its solution is smooth up to each original boundary. A distributional solution of the constant-coefficient Helmholtz equation on an open set is smooth and real analytic there; a solution zero on an open subset of a connected open set is zero throughout. A zero far field for an outgoing solution outside a ball implies zero there: project onto spherical harmonics, whose outgoing radial factors are h_l^(1)(kr), and use their nonzero leading outgoing coefficients. These are standard foundations, not an imported obstacle-uniqueness theorem. The input itself prescribes the physical solution.

We also use the elementary Fourier inversion identity on Schwartz functions and the one-variable holomorphic identity theorem. Their particular compact-distribution application is proved below. No theorem from the staged angular constructions is a premise.

# lemma root:physical-ball-expansion

## statement

Let 0<x≤1 and a=x/k. For D=B_a(0), put t=k|y| and z=(y/|y|)·d. The exact physical expansion is

\[
U_a(y)=e^{ikd\cdot y}-\sum_{l=0}^{\infty}(2l+1)i^l
\frac{j_l(x)}{h_l^{(1)}(x)}h_l^{(1)}(t)P_l(z),\qquad |y|>a.
\tag{R1}
\]

The far field extends to the complex quadric Q={ζ∈C³:ζ·ζ=1} by

\[
F_a(\zeta)=\frac{i}{k}\sum_{l=0}^{\infty}(2l+1)
\frac{j_l(x)}{h_l^{(1)}(x)}P_l(\zeta\cdot d).
\tag{R2}
\]

The dot product in Q is bilinear. The functions in (R2) are entire functions of the scalar ζ·d. These are infinite identities, not finite-mode matching.

## proof

The regular radial functions have the convergent series

\[
j_l(t)=t^l\sum_{m=0}^{\infty}
\frac{(-t^2/2)^m}{m!(2l+2m+1)!!}.
\tag{R3}
\]

The second real radial solution is determined by y_0(t)=−cos(t)/t, y_1(t)=−cos(t)/t²−sin(t)/t and y_{l+1}=(2l+1)y_l/t−y_{l-1}; h_l^(1)=j_l+i y_l. These functions solve t²f''+2tf'+(t²−l(l+1))f=0. Substitution of the series, or induction using the recurrence, verifies the assertions. The exact finite outgoing formula is

\[
h_l^{(1)}(t)=(-i)^{l+1}\frac{e^{it}}{t}
\sum_{m=0}^{l}\frac{(l+m)!}{m!(l-m)!}\left(\frac{i}{2t}\right)^m.
\tag{R4}
\]

For completeness, after writing h=e^{it}Q_l(t), its ODE is Q_l''+2iQ_l'+2Q_l'/t+2iQ_l/t−l(l+1)Q_l/t²=0. Adjacent powers in (R4) cancel using the factorial coefficient ratio. Its leading large-t term is (−i)^(l+1)e^{it}/t, which fixes the outgoing normalization. The standard-library exact-arithmetic script checks these cancellations for degrees 0–16; the factorial-ratio argument proves every degree.

These displayed special-function identities agree with the official NIST DLMF formulas: paper_id=NIST_DLMF, theorem_id=10.53.1 (R3), theorem_id=10.49.1 and 10.49.6 (R4), theorem_id=10.51.1 (the three-term recurrence), arXiv id=not applicable. The complete identities and their domains are stated here, with derivations above. References: https://dlmf.nist.gov/10.53.E1, https://dlmf.nist.gov/10.49.E6, https://dlmf.nist.gov/10.51.E1. Web formula pages were read; direct local TeX retrieval failed with HTTP 403, which is recorded rather than described as a successful download.

Expanding e^{itz} in Legendre polynomials gives Σ(2l+1)i^l j_l(t)P_l(z). One derivation uses Rodrigues' formula for P_l and integrates ∫_{−1}¹e^{itz}P_l(z) dz by parts l times; expanding the exponential then gives the coefficient 2i^l j_l(t). Smooth harmonic convergence justifies the expansion. On t=x, each coefficient in (R1) cancels, so the trace is zero. Each scattered mode is outgoing. The estimates in the following lemma justify convergence on and outside the sphere and the extraction of its far field; alternatively apply the fixed enclosing-sphere representation after solving the convergent boundary series. Exterior uniqueness identifies (R1) with the physical field. Since −i^l(−i)^(l+1)=i, (R4) gives the sign in (R2).

For ζ on Q, the boundary representation gives F(ζ)=−(4π)⁻¹∫∂D e^(−ikζ·y)q_D(y)dS. This is holomorphic. Equality with (R2) for real ζ determines equality on Q: in a complex chart around a real sphere point, its real sphere is an open real two-dimensional slice, and the one-variable identity theorem applied in each coordinate proves local equality; connected analytic continuation on Q gives global equality. The estimates below also directly give an entire scalar series in (R2).

# lemma root:ball-growth-and-continuation

## statement

For the actual physical ball B_(1/k)(0), there is a constant C such that, for A=1+2|ζ·d|,

\[
|kF(\zeta)|\le C(1+A)e^{2\sqrt A}\quad(\zeta\in Q).
\tag{R5}
\]

For every 0<x≤1, the physical scattered field of B_(x/k)(0) has a single-valued real-analytic continuation to R³\{0}, and its only real nonremovable singular point is 0.

## proof

For 0<x≤1, the terms in (R3) alternate and strictly decrease in magnitude; the ratio is x²/[2(m+1)(2l+2m+3)]≤1/6. Thus 0<j_l(x)≤x^l/(2l+1)!!. Also y_0(x)<0 and y_1(x)<y_0(x)<0. If y_l,y_{l-1}<0 and |y_l|>|y_{l-1}|, the recurrence gives

\[
|y_{l+1}(x)|=\frac{2l+1}{x}|y_l(x)|-|y_{l-1}(x)|
>2l|y_l(x)|\quad(l\ge1).
\]

Therefore |y_l(x)|≥c_x 2^(l−1)(l−1)! for l≥1, where c_x=|y_1(x)|>0. In particular, the denominator in (R1) never vanishes.

The Legendre recurrence implies |P_l(z)|≤(1+2|z|)^l. Indeed with A=1+2|z|, 2|z|/A+1/A²≤1, and P_0=1, |P_1|≤A starts the induction. At x=1 we also have (2l+1)!!≥l!, so

\[
(2l+1)\left|\frac{j_l(1)}{h_l^{(1)}(1)}P_l(z)\right|
\le C\frac{(l+1)^2 A^l}{(l!)^2}.
\]

The l=0 term is absorbed in C. Let S(A)=Σ A^l/(l!)². Since binom(2l,l)≤4^l, S(A)≤exp(2√A). Also Σl²A^l/(l!)²=A S(A), and (l+1)²≤2(l²+1). Summing proves (R5), including uniform convergence on compact complex sets.

To continue the spatial field, reverse the finite sum in (R4). The ratio of the absolute coefficient with m=l−s to the one with m=l, including the t powers, is

\[
\frac{(2l-s)!l!}{(l-s)!s!(2l)!}(2t)^s\le\frac{(2t)^s}{s!}.
\]

It follows for t>0 that

\[
|h_l^{(1)}(t)|\le e^{2t}(2l-1)!!\,t^{-l-1}.
\tag{R6}
\]

For l=0 the same bound follows directly. Combining (R6) with the preceding bounds cancels (2l+1)(2l−1)!!/(2l+1)!! and bounds the absolute l-th term of the scattered series on a real annulus ε≤t≤M by

\[
\frac{C_x e^{2M}}{\epsilon}
\frac{(x/(2\epsilon))^l}{(l-1)!},\qquad l\ge1.
\tag{R7}
\]

On a real sphere |P_l(z)|≤1. Fixed-order angular derivatives grow at most polynomially in l; this follows either from the spherical harmonic eigenvalue equation or from the differentiated polynomial formulas in smooth sphere charts. Radial derivatives in (R4) introduce only polynomial factors in l and fixed powers of ε⁻¹, with a constant depending on the derivative order and annulus. Thus the series and all derivatives converge uniformly on each such annulus. It solves Helmholtz there and hence is real analytic. It agrees with the original exterior field by (R1), and defines its single-valued continuation on the entire punctured real space.

The spherical average of the continued scattered field is exactly

\[
-\frac{j_0(x)}{h_0^{(1)}(x)}h_0^{(1)}(t)
=\frac{i j_0(x)}{h_0^{(1)}(x)}\frac{e^{it}}{t}.
\]

Its coefficient is nonzero because 0<x≤1. The average is unbounded as t→0, so the center is not removable. There are no other real singular points by the annular convergence.

To justify the radiation limit and the far-field extraction used in (R1)–(R2), fix t_0>0. Formula (R4) gives, uniformly for t≥t_0, |t e^(−it)h_l^(1)(t)|≤Σ_(m=0)^l (l+m)!/[m!(l−m)!(2t_0)^m]≤e^(2t_0)(2l−1)!!t_0^(−l). The same coefficient bound as in (R7) is summable after multiplying by the scattered coefficients. Dominated convergence therefore permits the outgoing leading-term limit term by term. For the Sommerfeld derivative, differentiating the finite polynomial gives an extra factor at most l+1 and a factor 1/t; the corresponding dominating series is still summable. Thus the summed scattered field is outgoing with precisely (R2), independently of any finite truncation.

# proposition root:physical-adversarial-tests

## statement

Neither a linear exponential support indicator on the complex observation quadric nor the real singularity locus of the full continued physical scattered field determines an unrestricted physical obstacle. These failures occur within the actual smooth sound-soft class, with the original k,d and incident coefficient.

## proof

Choose real orthonormal e_1,e_2 perpendicular to the given d and set ζ_t=d+t(e_1+i e_2). Then ζ_t·ζ_t=1, Im ζ_t=t e_2 and ζ_t·d=1. For the ball B_(1/k), (R2) is constant on this entire line. The constant is nonzero since

\[
\operatorname{Im}F(d)=\frac1k\sum_{l=0}^{\infty}(2l+1)
\frac{j_l(1)^2}{j_l(1)^2+y_l(1)^2}>0.
\]

Consequently (kt)⁻¹log|F(ζ_t)|→0, while the support function of that ball in direction e_2 is 1/k. More generally (R5) gives sublinear exponential growth along every path with |ζ_t|=O(t). Thus changing the transverse direction or taking their supremum does not repair a linear-rate support formula.

This is not an artifact of the special complex line. On the usual path ζ_t=√(1+t²)d+i tω, ω⊥d, the Legendre argument is real ≥1. The identity P_l(1+s)=Σ_(m=0)^l binom(l,m)binom(l+m,m)(s/2)^m shows P_l≥1. Every real coefficient of i j_l/(j_l+i y_l) is negative, so the real part of F on this path has magnitude bounded below by its nonzero degree-zero term. Combining that lower bound with (R5) gives exactly lim t⁻¹log|F(ζ_t)|=0.

For the singularity-locus claim, take the two physical balls with radii 1/k and 1/(2k). The preceding lemma gives precisely the same real singularity locus {0} for both. Their far fields are different: their degree-zero Legendre coefficients have imaginary parts sin²(1)/k and sin²(1/2)/k, respectively, and sin is strictly increasing on [0,1]. Thus this is a counterexample to recovering a boundary from singularity locations, not an equal-far-field obstacle pair. The complete singular germ contains more information than its location.

No coordinate transformation of the target was used. Dimensionless x=ka and t=kr are notation for evaluating exact formulas at the prescribed k. The basis e_1,e_2,d is chosen at the already fixed direction, and the coefficient-one plane wave is unchanged.

# lemma root:nonvanishing-boundary-cauchy-data

## statement

For a nonempty original admissible obstacle, q_D cannot vanish identically on any nonempty relatively open subset of ∂D. In particular the set where |q_D|>0 is dense in ∂D.

## proof

If q_D=0 on a boundary patch, use a smaller ball meeting only that original smooth patch. Extend U_D by zero to the obstacle side inside the ball. Both its Dirichlet value and its normal derivative vanish there, so integration by parts against compactly supported test functions has no surface term. The extension solves Helmholtz distributionally throughout the ball. Elliptic regularity and unique continuation make it zero on both sides. Unique continuation on the connected original exterior then makes U_D identically zero there, contradicting U_D=p+O(1/r), |p|=1. This uses smoothness of the original boundary, not analyticity of that boundary. Continuity of q_D and the just-proved absence of an open zero patch imply density.

# lemma root:traction-support

## statement

Define the compactly supported vector measure and scalar distribution

\[
M_D=\nu|q_D|^2\,dS|_{\partial D},\qquad L_D=\operatorname{div}M_D.
\]

Then supp L_D=∂D. For the empty obstacle both supports are empty.

## proof

By definition ⟨L_D,φ⟩=−∫∂D |q_D|²∂νφ dS, so its support is contained in the boundary. Given any boundary point and any neighborhood, the preceding lemma provides a smaller patch in it where q_D is nonzero. In a tubular neighborhood of this patch use signed distance ρ increasing in the ν direction and take φ=ρ χ(ρ)ψ(s), where ψ≥0 is a nonzero smooth function compactly supported on the patch and χ=1 near 0 with small compact support. Then φ is a smooth compactly supported ambient test function, φ|∂D=0 and ∂νφ=ψ. Hence ⟨L_D,φ⟩=−∫|q_D|²ψ<0. Every neighborhood of every boundary point is detected, proving equality of supports. Possible isolated or complicated zero subsets of q_D do not remove boundary points from the support.

# proposition root:global-traction-family-recovery

## statement

For each original admissible D define

\[
B_D(\tau,\omega)=\int_{\partial D}
e^{\tau\omega\cdot x}(\omega\cdot\nu)|q_D|^2\,dS,
\quad \tau>0,\quad\omega\in S^2.
\tag{R8}
\]

If two such obstacles have identical B_D for all these parameters, then D_1=D_2. This proposition does not claim that (R8) is given by the original measurements.

## proof

The compact support of L_D makes H_D(z)=⟨L_D,e^(z·x)⟩ entire on C³: the exponential power series and its finite number of derivatives converge uniformly on compact x,z sets. At z=τω,

\[
H_D(\tau\omega)=-\tau B_D(\tau,\omega).
\]

Equality of B therefore gives equality of H on R³\{0}, and at 0 by continuity. Fixing two coordinates real and applying the one-variable identity theorem in the third, then repeating in the other coordinates, proves equality on C³. In particular the Fourier transforms of the two distributions agree on real frequencies.

Here is the needed injectivity in this particular setting. L=L_1−L_2 is the divergence of a compact finite vector measure and has order at most one. For φ∈C_c^∞(R³), Fourier inversion gives φ(x)=(2π)⁻³∫exp(iξ·x)φ̂(ξ)dξ. The integral and its first derivatives converge absolutely and uniformly on the compact support of L because φ̂ decays faster than every polynomial. Thus the distribution may act under the integral. If ⟨L,exp(iξ·x)⟩=0 for all ξ, then ⟨L,φ⟩=0 for all φ. Hence L_1=L_2.

The traction-support lemma yields ∂D_1=∂D_2=S. In R³\S, each exterior G_j is both open and relatively closed: its boundary is S, using the original one-sided smooth boundary. It is connected, contains all sufficiently distant points, and is therefore precisely the unbounded component of R³\S. Thus G_1=G_2, so closure(D_1)=closure(D_2). A smooth one-sided open obstacle is regular open, D_j=int closure(D_j); hence D_1=D_2. This also covers disconnected obstacles and boundaries. If either is empty, the empty-support conclusion forces the other boundary empty; boundedness then forces that obstacle empty as well.

# Original-target attempt: extracting the traction family from one far field

The preceding proposition would finish alternative A if the original equality F_1=F_2 implied equality of every B in (R8). Unlike a conditional statement with an added geometric hypothesis, it identifies a precise information-recovery step still required from the original measurements. The family B is not substituted for those measurements.

The unweighted stress derivation and the full weighted subtraction are given in the accompanying complete stress proof, incorporated into PROOF.md. Define V_j=U_j in G_j and zero in closure(D_j). For a hypothetical equal-data pair, differences of the following integrands have compact support. The exact identity is

\[
B_{D_1}(\tau,\omega)-B_{D_2}(\tau,\omega)
=-2\tau\int_{\mathbb R^3}
\left\{\left|\partial_\omega(e^{\tau\omega\cdot x/2}V_1)\right|^2
-\left|\partial_\omega(e^{\tau\omega\cdot x/2}V_2)\right|^2\right\}dx.
\tag{R9}
\]

The braces mean a pointwise difference before integration. This is valid in the full original class through the separate smooth original boundaries, with no smooth-mismatch assertion. Equality of the far fields cancels the outer terms, but does not establish that the right-hand side is zero.

We tested the suggested central shortcut 'equal outer fields plus Helmholtz and zero walls make that compact bulk term vanish' by taking a nonzero Dirichlet eigenfunction in a ball, zero-extending it, and comparing it with zero. The outer germs agree exactly. Yet the exponential stress equals 4π(s cosh s−sinh s)/s²>0, s=τπ/k. This is an exact countermodel to the reduced cancellation step. Its exterior field is zero, so it does not satisfy the coefficient-one plane-wave condition and is explicitly not an original counterexample. The helper also gives a smooth complex ball eigenfunction with nonconstant phase, ruling out a repair based merely on excluding constant-phase cavity fields.

A direct attempt to construct a radiation-preserving weighted adjoint also fails at an explicit equation. For a constant complex vector ζ and any Helmholtz solution W,

\[
(\Delta+k^2)(e^{\zeta\cdot x}W)
=e^{\zeta\cdot x}\{2\zeta\cdot\nabla W+(\zeta\cdot\zeta)W\}.
\tag{R10}
\]

Even when ζ·ζ=0 and ζ·d=0 so the incident part of W=bar U has zero error, its scattered part leaves 2e^(ζ·x)ζ·∇bar s. This is not an outgoing homogeneous solution supplied by the original data. Removing it requires a further PDE construction whose boundary values are not fixed by the one measured field. It cannot be silently replaced by the response to new complex incident waves or by a full Dirichlet-to-Neumann operator. No small-error or high-τ argument has been established: the error in (R10) grows with ζ.

Finally, retaining just singularity locations was already refuted by the two physical balls. Retaining a complete germ avoids that counterexample, but analytically continuing an exterior layer expression is not the same as using the literal interior layer integral. The primary-paper audit in SOURCES.md locates this precise obstruction in Ramm's equation-(4) continuation. No retrieved complete proof repairs (R9) or constructs a physical violation of the original statement.

The first open arrow for the final route is therefore exactly

\[
F_{D_1}=F_{D_2}\text{ for the original fixed }k,d
\quad\Longrightarrow\quad
B_{D_1}(\tau,\omega)=B_{D_2}(\tau,\omega)
\text{ for every }\tau>0,\omega\in S^2.
\tag{OPEN}
\]

All original smooth obstacles, including nonnested pairs and possibly disconnected common exterior, remain within this unresolved arrow. It has not been verified or disproved. The sufficiency of its conclusion is a global scoped result, not the original endpoint.


# theorem thm:original-target-unresolved

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No complete proof of alternative A and no exact construction for alternative B has been established. The precise first open arrow is equal original full complex far fields ⇒ equality of B_D(τ,ω) for every τ>0 and ω∈S². The global traction-family proposition proves the sufficiency of that conclusion, but (R9) retains an uncontrolled signed bulk difference. All preceding exact results are scoped author derivations and do not close this arrow.


## Part B: whole local fibre candidate

# Complete local geometric proof and exact logical countertests

This proof keeps the fixed k,d and coefficient-one plane wave. It does not
use a verdict from any earlier packet, any shape derivative inversion,
boundary analyticity, finite-order contact theorem or pair-dependent
collar. All local geometry below is supplied directly.

## 1. The standard PDE inputs actually needed

For each bounded one-sided smooth obstacle with connected exterior, use
the physical sound-soft solution U=p+s. It solves (Delta+k^2)U=0 on its
exterior, has zero trace on the entire original boundary, is smooth up
to that boundary on compact sets, and has outgoing s=O(1/|x|).

Rellich's zero-far-field theorem and interior unique continuation imply:
if two such far fields agree, their total fields agree on the unbounded
component of the common exterior. This statement does not initially
identify the fields in bounded components. Unique continuation also says
that U cannot vanish in an exterior open set, since its exterior is
connected and U=p+O(1/|x|) is nonzero at large distances.

The remaining standard tools are the smooth-boundary H1 trace theorem,
zero extension for a function of zero trace, density of smooth tests in
H1_0, one-dimensional Dirichlet Poincare, and the change-of-variables and
Sobolev chain rules for a smooth tubular chart. The potentially nonsmooth
difference domains are handled below without applying a smooth-boundary
trace theorem to them.

## 2. Geometry of the entire common exterior

Let Gamma, rho, Phi and D_f be as in T1. Compactness of the smooth
embedded Gamma supplies a common tubular radius even with several
boundary components. The tube identifies the D0 side with t<0 and its
exterior side with t>0. Values outside the tube are unchanged in D_f.

For any continuous f with |f|<rho, define the following map on each closed
normal interval, writing s for its original coordinate:

    H_f(q,s) = -rho + (s+rho)(rho+f(q))/rho,   -rho<=s<=0,
               f(q) + s(rho-f(q))/rho,         0<=s<=rho.

The two definitions agree at zero; they fix both endpoints, are strictly
increasing, and take zero to f(q). They and their inverses depend
continuously on q. Applied through Phi and extended by the identity
outside the tube, this is a global homeomorphism of R^3 taking D0 to D_f.
No differentiability at s=0 is needed for this topological conclusion.
For smooth f the boundary is the stated smooth graph. Thus D_f is
bounded, nonempty and has connected exterior, regardless of the number
of components of D0.

The union closure(D_f1) union closure(D_f2), within each normal fibre,
occupies precisely t<=g(q), where g=max(f1,f2). Outside the tube the two
sets coincide with closure(D0). The same homeomorphism construction
applies to this continuous g, so the complement of this union is
connected. It is unbounded and is therefore exactly the G_infinity
appearing in Rellich continuation. In particular there are no hidden
common-exterior components in this normal-graph configuration.

This is the missing accessibility check in a naive thin-difference proof.
For arbitrary pairs, connected individual exteriors do not by themselves
imply connected common exterior. Here it follows from a precise global
normal-graph property, not from closeness of a few local patches.

Consequently equal far fields give U1=U2 on the entire common exterior.
At a point of boundary(D2) outside closure(D1), take a limit from that
common exterior: U1=U2=0 there. Points common to the two boundaries also
have U1=0 by U1's own boundary condition. The analogous conclusions hold
with indices reversed.

## 3. A supported H1 function on a nonnested difference

Extend U1 by zero into closure(D1), calling the extension V1. On compact
sets this is continuous and H1, because U1 has zero boundary trace; its
weak gradient equals grad U1 on G1 and zero in D1. Put

    w1 = V1 in D2, and w1=0 outside D2.

The trace of V1 on boundary(D2) is zero everywhere. At its points inside
D1 this follows from the definition; at points outside closure(D1) it
follows from Section 2; at common-boundary points it follows from the
zero trace and continuity of U1. Since D2 itself is smooth, restriction
and zero extension therefore give w1 in H1(R^3), continuous with compact
support. Almost everywhere it is U1 on

    Omega1 = D2 \ closure(D1)

and zero elsewhere. Its trace on the smooth boundary of D1 is also zero.
In particular no jump across a crossing or a tangential meeting of the
two boundaries has been introduced. The construction with reversed
indices gives w2 supported in Omega2=D1\closure(D2).

For completeness, the usual assertion w1 in H1_0(Omega1) can be justified
without any regularity of boundary(Omega1). For epsilon>0 set

    w1,epsilon = (1-epsilon/|w1|)_+ w1,

with value zero where w1=0. The radial truncation is Lipschitz on C=R^2,
so it preserves H1. Its support is contained in the compact set
{|w1|>=epsilon}, which lies strictly inside Omega1 since w1 is continuous
and zero on its complement. Its weak gradients are bounded by a fixed
multiple of |grad w1| and converge almost everywhere to grad w1 off the
zero set. On that zero set grad w1=0 almost everywhere, by the Sobolev
level-set property for its two real components. Dominated convergence
gives w1,epsilon -> w1 in H1. Each truncated function can be mollified
inside its positive distance from the complement of Omega1. The resulting
compactly supported smooth approximants prove H1_0 membership. This also
works when the difference has cusps or infinitely many components.

## 4. The exact energy identity

Let nu1 point from D1 into G1 and q1=partial_nu1 U1. Green's identity on
the smooth original boundary, with compactly supported test functions,
gives the distributional identity

    (Delta+k^2)V1 = q1 delta_boundary(D1).

The sign can be checked from the normal of the exterior domain, which
is -nu1 on this inner boundary; the zero value of U1 removes the term
containing the derivative of the test. Equivalently,

    integral grad V1 · grad conjugate(phi) - k^2 V1 conjugate(phi)
       = - integral_boundary(D1) q1 conjugate(phi).

All integrals can be restricted to a fixed ball containing D2 and D1.
The smooth trace q1 and the H1 trace theorem extend this identity from
smooth compact tests to compactly supported H1 tests. Taking phi=w1
annuls the right side because its trace on boundary(D1) is zero.
On D2\closure(D1) the two functions V1 and w1 and their gradients agree;
off that set either the corresponding gradient/value is zero or grad w1
and w1 are zero. Thus

    integral_R3 |grad w1|^2 = k^2 integral_R3 |w1|^2.          (E)

The same identity holds for w2. This argument integrates only across
the smooth original walls. It does not assume Green's formula on a
piecewise-smooth or Lipschitz difference domain.

One can alternatively test the Helmholtz equation on Omega1 with the
H1_0 approximants just constructed. That gives the same identity.

## 5. The thin normal-fibre Poincare estimate

Write the eigenvalues of d nu on a tangent plane as kappa1,kappa2, so
|kappaj|<=K. The tubular volume element is

    dx=J(q,t) dS(q) dt,
    J(q,t)=(1+t kappa1(q))(1+t kappa2(q)).

For |t|<=a and aK<1 it is positive and satisfies

    m=(1-aK)^2 <= J(q,t) <= (1+aK)^2=M.

Almost every normal section of the H1 function w1 is an H1 function of t.
It is zero unless f1(q)<t<f2(q); if f2<=f1 it is identically zero. In the
nonempty interval it has zero endpoint values and interval length at
most eta=||f1-f2||_infinity. Applying the one-dimensional inequality

    integral_I |v|^2 <= (length(I)/pi)^2 integral_I |v'|^2,
    v in H1_0(I),

to real and imaginary parts and then integrating over Gamma gives

    ||w1||_L2^2
       <= (M/m) eta^2/pi^2 * ||partial_t(w1 composed with Phi)||_L2(dx)^2
       <= (M/m) eta^2/pi^2 * ||grad w1||_L2^2.              (P)

The last inequality follows from partial_t Phi=nu(q), a unit vector.
Tangential slopes of f1,f2 do not enter this estimate. Degenerate zero
length intervals contribute zero. The use of Fubini and the smooth
coordinate map is on the fixed full tube, not on a presumed regular
atlas of boundary(Omega1). The same estimate applies to w2.

This also gives a lower bound pi^2 m/(eta^2 M) for the variational first
Dirichlet eigenvalue of any nonempty open difference region in question,
using H1_0 as its definition. Such a lower bound concerns transverse
thickness, not its diameter, total area or number of connected pieces.

For reference, the one-dimensional constant follows by scaling I to
(0,pi) and expanding compactly supported smooth functions in the sine
basis, where each nonzero mode has squared frequency at least one;
density extends it to H1_0. No spectral nonresonance is imposed on either
original obstacle interior.

## 6. Completion of T1 and an explicit neighbourhood

Combine (E) and (P). Their right-side factor is

    C = k^2 eta^2/pi^2 * ((1+aK)/(1-aK))^2.

Condition (L) is exactly C<1. Hence both w1 and w2 are zero. If f1 and
f2 differed at a point, continuity would give a nonempty open subset of
one of Omega1,Omega2. Its corresponding physical total field would then
vanish on an exterior open set. Unique continuation in its connected
individual exterior contradicts its nonzero plane-wave behaviour at
infinity. Thus f1=f2. The eta=0 case already has this conclusion.

For a0 specified in T1, functions with sup norms below a0 satisfy
aK<=1/2, eta<2a0, and

    k eta (1+aK)/(1-aK) <= 6 k a0 <= pi/2 < pi.

They therefore all lie in a single injectivity neighbourhood, including
pairs with crossing graphs. The radius depends only on k and fixed
reference tubular geometry; it is not a uniform radius over all original
obstacles and does not derive from a pair-dependent separation constant.
It happens to be independent of the incident direction because no bound
on the field itself enters the energy contradiction.

In the usual geometric C2 topology, sufficiently close embedded smooth
boundaries are global normal graphs over Gamma and have small sup norm.
One way to verify this is to use the tubular projection: its derivative
on tangent planes is invertible for C1-close embeddings, hence it is a
local diffeomorphism; compactness and closeness to the identity fix its
degree on each reference component to one, making it a global graph.
Alternatively this is the defining local normal-graph chart of the
geometric shape topology. Small perturbations preserve the chosen inside
side and do not add unseen components. This establishes the asserted
C2-open neighbourhood within the original class. The finer C-infinity
topology has the same implication.

Hausdorff closeness of compact sets alone is a different topology: it
does not guarantee a one-sheet normal graph, preserve topology, or give
a common tubular radius. T1 has not silently replaced that weaker
notion by the normal-graph hypothesis.

## 7. Fibre topology, accumulation and continuous paths

Fix any far-field value F0. Every admissible D, whether or not it lies in
this fibre, has an open neighbourhood N_D on which F is injective by T1.
Thus N_D contains at most one member of the F0 fibre.

In particular each point of the fibre is isolated in its subspace
topology. No sequence of distinct members can converge in geometric C2
to an admissible D*: eventually they would all lie in N_D*, contradicting
the at-most-one property. This argument does not need a separate theorem
about continuity of the direct far-field map.

For any compact subset K of the admissible geometry space, finitely many
of the open sets N_D cover K. Each contains at most one point of the
F0 fibre, so their finite union contains only finitely many such points.
Consequently a hypothetical infinite sequence of distinct same-data
obstacles eventually leaves each such compact set.

Possible losses of compactness include translation to infinity,
unbounded extent, degenerating normal injectivity radius, unbounded
geometric norms, or a limit leaving the admissible smooth connected-
exterior class. These are illustrations of missing compactness estimates,
not constructions of physical equal-data sequences. No bound ruling
them all out follows from T1 or from injectivity of the linearized map.

If T is connected and t -> D(t) is a continuous map into one fibre, the
induced map to that discrete fibre is continuous. A connected subset
of a discrete space is a singleton, so D(t) is constant. For an interval
this can also be seen because T1 makes the map locally constant at every
parameter value. Differentiability, bounded speed and a choice of shape
derivative are unnecessary. A path through a nonsmooth or otherwise
inadmissible limit is not a continuous same-fibre path in the space stated
in the theorem.

## 8. What the shape derivative does and does not establish

Under the usual differentiability result for smooth domain perturbations,
the normal height h produces the outgoing linearized Helmholtz field w
with boundary data -h q, q=partial_nu U. If its full far field is zero,
Rellich and connected-exterior continuation imply w=0, so hq=0.

The continuous q cannot vanish on a relatively open boundary patch.
Otherwise both Dirichlet and Neumann data of U would be zero there;
zero extension across that patch has no distributional source, solves
the constant-coefficient Helmholtz equation locally, and vanishes on an
open set. Interior unique continuation would give U=0 on its connected
exterior, a contradiction. Thus q!=0 on a dense boundary subset, h=0
there, and continuity gives h=0 everywhere. This verifies the kernel
argument without dividing at zeros of q or assuming D connected.

This discussion assumes the standard shape-derivative formula only to
identify the linearized operator. Sections 1--7 do not need that formula.
Injectivity of a derivative alone neither supplies a bounded inverse
estimate nor controls the nonlinear remainder relative to the generally
smoothing, small singular values of this operator. T3 makes the logical
failure explicit even when every derivative is injective.

## 9. Full proof of the Hilbert-space counterexample T3

Let H=l2(N;R), and identify H x H with square-summable pairs. For all real
x the displayed A(x) is well defined, since each coordinate has norm at
most 3 e^(-n^2)/n. Its first derivative is

    (DA(x)h)_n = e^(-n^2) h_n (cos(n x_n), sin(n x_n)).

Its squared norm equals sum_n e^(-2n^2)|h_n|^2, so the derivative is
injective for every x. It is compact and is not bounded below on unit
vectors, since ||DA(x)e_n||=e^(-n^2).

Here is also a direct smoothness check, so coordinatewise differentiation
is not being mistaken for Frechet differentiability. The mth formal
derivative, for m>=1, has a uniformly bounded trigonometric pair times
the multiplier e^(-n^2)n^(m-1) product_j h^j_n. This multiplier has finite
supremum for each fixed m. The coordinate product has l2 norm at most
product_j ||h^j||_l2, using ||h||_infinity<=||h||_l2. The formal mth
derivative is therefore a bounded multilinear map. Its difference at x
and y is bounded in operator norm by a constant times ||x-y||_l2, using
the next multiplier e^(-n^2)n^m and the Lipschitz trigonometric functions.
The ordinary one-coordinate Taylor remainder has the same uniform
multilinear bound. Summing it proves Frechet differentiability and the
stated derivative recursively. Hence A is C-infinity as a Hilbert-space
map, with injective derivative everywhere.

For x^(n)=(2pi/n)e_n, the nth coordinate angle is 2pi and every other
angle is zero. Thus A(x^(n))=0=A(0), while x^(n) are distinct and
||x^(n)||=2pi/n ->0. This completely disproves the proposed abstract
implication from everywhere-injective derivatives to locally discrete
fibres in infinite dimension. It says nothing about realization of A
as a physical scattering map; T1 supplies the additional PDE mechanism
that this abstract example lacks.

## 10. Full proof of the global countertest T4 and first open arrow

For B(t)=(t^2-1,t(t^2-1)),

    B'(t)=(2t,3t^2-1).

The two components never simultaneously vanish. A nonzero component of
the derivative stays nonzero near each t, and that scalar component is
strictly monotone there, so B is locally injective everywhere. It is
proper because ||B(t)|| grows without bound as |t| -> infinity. Its
domain R is connected (indeed contractible). Nevertheless B(-1)=B(1)=0,
and solving its first component for zero shows that this fibre consists
of exactly those two points.

Thus even connected parameter space, local injectivity and properness do
not imply global injectivity. Compactness of a physical far-field fibre,
if established later, would combine with T2 to give finiteness, not by
itself a singleton. Connectedness of each physical fibre would give a
singleton, but it is an additional global assertion. Interpolating two
geometries in their ambient shape space provides no reason for F to
remain constant along the interpolation.

The remaining physical step is exclusion (or construction) of two
distinct equal-data obstacles outside every common neighbourhood covered
by the local thin-region argument. Nothing here promotes an auxiliary
Helmholtz field, an abstract map or a path that leaves the admissible class
to such a physical pair. The original fixed-k,d all-obstacle problem is
therefore still unresolved by this package.


## Part C: whole data-radius and geometry candidate

# Complete proof and attack on the compactness implication

## 1. Fixed conventions and basic PDE inputs

All coordinates and far-field phases use the same origin. The incident
coefficient is one, so |exp(ik d·x)|=1 for every real x. The scattered
field is outgoing, and its leading coefficient is defined by
s(r eta)=exp(ikr)F(eta)/r+O(r^(-2)), uniformly on the sphere.

We use the standard direct exterior Dirichlet problem for smooth bounded
obstacles, its boundary regularity, separation into spherical harmonics
outside a containing ball, Rellich uniqueness for outgoing fields with
zero far field, and unique continuation on connected open sets for
Delta+k^2. The last is applicable to a complex field by applying it to
its real and imaginary parts. No inverse-obstacle uniqueness result is
used in the radius proof.

The analytic facts behind these PDE inputs are constant-coefficient
elliptic regularity, the outgoing/incoming radial ordinary differential
equation, and the radiation condition. In particular a locally uniform
limit of Helmholtz solutions is a distributional solution (test against
a compactly supported smooth function), hence is a real analytic
classical solution by elliptic analytic regularity. This will avoid an
unjustified differentiation of an angular infinite series.

For the spherical-harmonic normalization, the addition theorem gives

    sum_{m=-l}^l |Y_lm(eta)|^2=(2l+1)/(4pi)=C_l^2.

Consequently, writing F_l=sum_m f_lm Y_lm,

    |F_l(eta)| <= A_l C_l.                                  (1)

The exact finite spherical-Hankel formula is

    h_l^(1)(z)=(-i)^(l+1) exp(iz)/z P_l(i/(2z)),             (2)

where P_l is defined in STATEMENT.md. For positive real z its absolute
value is at most P_l(1/(2z))/z. Formula (2) is consistent, in particular,
with h_0=-i exp(iz)/z and h_1=-exp(iz)(1+i/z)/z. This fixes the phase and
k factor in the proposed reconstruction. The formulas and their precise
primary-source locations are recorded in SOURCES_AND_SCOPE.md.

## 2. What the complete coefficient certificate proves

Assume T_F(R)<infinity. Formula (2) rewrites the reconstruction as

    s_F(r eta)= exp(ikr)/r
                  sum_{l=0}^infinity F_l(eta) P_l(i/(2kr)).  (3)

Each term in the sum is bounded by A_l C_l P_l(1/(2kR)) for r>=R.
The sum of these bounds is at most R T_F(R). Therefore (3) converges
absolutely and uniformly, after the displayed harmless factor 1/r,
on the entire closed exterior r>=R. It is continuous there. Its partial
sums solve the Helmholtz equation on r>0, so their locally uniform limit
is analytic and Helmholtz on r>R by the distributional argument in
Section 1.

The same positivity gives the pointwise bound

    |s_F(r eta)|
       <= (1/r) sum_l C_l A_l P_l(1/(2kr))
       <= T_F(R),                 r>=R.                    (4)

The extra factor l+1 in T_F was included to verify radiation without
assuming unproved derivative estimates. In differentiating an individual
term exp(ikr) r^(-j-1), applying partial_r-ik leaves
-(j+1) exp(ikr) r^(-j-2). Since j<=l, the differentiated series converges
uniformly on each closed interval of radii in [R,infinity), with

    |(partial_r-ik)s_F(r eta)|
       <= (1/r^2) sum_l (l+1) C_l A_l P_l(1/(2kR))
       = R T_F(R)/r^2.                                    (5)

This supplies both the legitimate radial differentiation and the
uniform Sommerfeld condition. As r tends to infinity, each P_l(i/(2kr))
tends to one. The summable majorant already given permits dominated
convergence uniformly in eta. Thus

    exp(-ikr) r s_F(r eta) -> sum_l F_l(eta)=F(eta).          (6)

Here the final equality follows from L2 completeness of spherical
harmonics and the uniform convergence of the right-hand series; the
given physical F is continuous. This establishes the correct far field.
There is also a uniform O(1/r) bound from (3). Nothing in this step
requires guessing where a competitor obstacle lies.

If T_F(R)<1, (4) proves the strict modulus gap needed in Section 4.

## 3. Why a physically realizable F has a finite certified radius

Choose one realizing obstacle only for this existence argument, and
choose b>0 with its closure strictly inside B_b. Let

    M=||s_D(b ·)||_{L2(S^2)}.

Outside B_b, projecting its Helmholtz equation onto Y_lm gives the radial
equation. Radiation removes the incoming solution. Comparison of its
leading coefficient at infinity with f_lm gives exactly
k i^(l+1) f_lm h_l^(1)(kr). In particular orthogonal projection of the
trace at r=b gives

    k A_l |h_l^(1)(kb)| <= M.                              (7)

For positive z, the exact positive sum-of-squares identity is

    |h_l^(1)(z)|^2
      =sum_{j=0}^l [(2j)!(l+j)!/(2^(2j)(j!)^2(l-j)!)]
                    z^(-2j-2).

Its j=l summand implies

    |h_l^(1)(z)| >= (2l)!/[2^l l!] z^(-l-1).

Thus (7) yields the all-degree envelope

    A_l <= M b (2kb)^l l!/(2l)!.                           (8)

This is a proof of the existence of a factorial envelope, not an input
requiring a known competitor size. It uses only a sphere where the
ordinary direct problem is already regular. M is finite by that direct
problem. If M=0, the same proof gives F=0; Section 4 below then precludes
a nonempty realizing obstacle, so there is no exceptional physical case.

For completeness, take any R>b and put q=b/R<1. Multiplying the factor
in (8) by P_l(1/(2kR)), and setting p=l-j in its finite sum, gives exactly

    [(2kb)^l l!/(2l)!] P_l(1/(2kR))
      = q^l sum_{p=0}^l
          [l!(2l-p)!/((2l)!(l-p)!)] (2kR)^p/p!.

For 0<=p<=l the bracket is

    product_{a=0}^{p-1} (l-a)/(2l-a) <= 2^(-p),             (9)

with the empty product equal to one. The inequality is valid also at
l=p=0. It follows that

    A_l P_l(1/(2kR)) <= M b exp(kR) q^l.                  (10)

The polynomial factor (l+1) C_l cannot defeat this geometric convergence.
Consequently T_F(R)<infinity for every R>b.

Fix any such R_0. Since each P_l has nonnegative coefficients, for R>=R_0

    T_F(R) <= (R_0/R) T_F(R_0).                            (11)

It follows that T_F(R) tends to zero. Therefore some member of the
dyadic sequence 2^n/k, n>=0, has T_F<=1/2; well-ordering gives the first
such n. This proves that the radius rule in T1 is finite. Its definition
contains only k and the actual measured full coefficient sequence.
b and M have disappeared from that definition.

### 3.1 An explicit all-tail condition for checking a proposed radius

Suppose, independently of a finite head computation, that numbers C>=0
and b>0 have been proved to satisfy

    A_l <= C (2kb)^l l!/(2l)! for every l>L.                (12)

For R>b, let q=b/R. The same calculation as (9)-(10), and the elementary
bound C_l<= (l+1)/sqrt(4pi), give the following bound on the omitted part
of T_F(R):

    Tail_L(R) <= C exp(kR)/(R sqrt(4pi)) * q^(L+1) *
       [ (L+2)^2/(1-q)
         + 2(L+2)q/(1-q)^2 + q(1+q)/(1-q)^3 ].             (13)

To verify the last expression directly, write l=L+1+n and sum
(n+L+2)^2 q^n, using the differentiated geometric series. The exact
finite head plus the right side of (13), if less than one, certifies R.
All finite arithmetic can be enclosed outwards. A bound of the form
(12) must itself be justified; checking finitely many coefficients is
not a proof of (12). Physical realizability proves existence of such an
envelope, but does not make its constants recoverable from a finite
sample without additional information. We make no algorithmic stability
or finite-oracle computability claim for the exact-data rule.

## 4. Maximum radius, disconnected intersections, and zero trace

This section proves T2 and applies to the field built above. Let D be
any competitor with far field F. As D is bounded, its closure is compact.
Its nonemptiness and openness imply that

    m=max_{x in closure(D)} |x| >0

exists. An attaining point x_0 cannot be in D: from a nonzero interior
point a sufficiently small movement in its outward radial direction
would remain in D and increase its radius. Thus x_0 lies on boundary D.
This also proves that the supremum over the boundary equals m. No
connectedness of the obstacle or its boundary is involved.

Assume for contradiction that m>=R, and set eta_0=x_0/m. For t>0, put
x_t=(m+t)eta_0. Every point of closure(D) has radius at most m, so

    distance(x_t,closure(D)) >= t >0.

The whole open ray t>0 therefore lies in G_D and, also, in {|x|>R}.
Let E=G_D intersect {|x|>R}. This open set can have bounded components.
Nevertheless all sufficiently large radii form a connected exterior
region contained in E; call its component E_infinity. Each x_t belongs
to E_infinity because the outward radial segment from x_t reaches that
large region while staying in E.

Choose a radius larger than both the containing radius of this particular
D and R. On its exterior, s_D and s_F are outgoing with the same F.
Rellich uniqueness makes them equal there. Unique continuation then
makes them equal on E_infinity. No equality on a bounded component of E
has been inferred. In particular s_D(x_t)=s_F(x_t) for every t>0.

Let t decrease to zero. Boundary regularity for the smooth exterior
Dirichlet problem makes s_D continuous at x_0 from G_D. The assumed
continuity of s_F on the closed exterior also covers the equality case
m=R. Hence

    s_D(x_0)=s_F(x_0).

But the zero total-field trace gives s_D(x_0)=-exp(ik d·x_0), of modulus
one, whereas (4) gives |s_F(x_0)|<=T_F(R)<1. This contradiction proves
m<R, and hence closure(D) subset B_R.

If only an open-exterior estimate had been given, without boundary
continuity at r=R, this argument would initially prove m<=R. The series
certificate here deliberately provides the missing closed-exterior
continuity, so the stated strict enclosure has no endpoint gap.

For F=0 the reconstruction is identically zero and any positive R
satisfies the certificate. The enclosure for every positive R is
incompatible with any nonempty open D. This is also a direct check that
the proof has not silently allowed an invisible nonempty sound-soft
obstacle.

## 5. A uniform volume gap for strictly nested equal-data obstacles

Let D strictly contained in D' belong to H(F). Smooth one-sided domains
are regular open (the interior of their closure equals the domain), so
Omega=D'\closure(D) is nonempty and open. It is bounded. It need not
have a regular boundary or finitely many components.

Because G_D' is connected and contained in G_D, Rellich followed by
unique continuation gives U_D=U_D' throughout G_D'. Extend U_D by zero
inside closure(D), obtaining V on R^3. Locally V is H1 and continuous:
U_D is smooth up to each smooth boundary and has zero trace, and its
zero extension across that boundary is H1. Compact pieces require only
finitely many boundary charts. Away from the boundary this is immediate.

V vanishes on boundary D'. Indeed a boundary point there either lies
on boundary D, where this is built in, or is in G_D, where the exterior
limit from G_D' and equality with U_D' give zero. It cannot be in the
interior of D, since D is a subset of D'. Therefore

    w = V on D', and w=0 outside D'

is a compactly supported continuous H1(R^3) function that is zero on
R^3\Omega. The zero extension across boundary D' is again justified by
the zero trace on that smooth boundary.

We spell out why w restricted to Omega belongs to H1_0(Omega), without
assuming that the difference domain is Lipschitz. For epsilon>0 take the
radial truncation

    w_epsilon=(1-epsilon/|w|)_+ w.

Its support is contained in the compact set {|w|>=epsilon} subset Omega.
It is H1 by the Lipschitz chain rule, and can be approximated by smooth
functions compactly supported in Omega. As epsilon tends to zero,
w_epsilon tends to w in H1: the truncation derivatives have uniformly
bounded norm and tend to the identity at w!=0, while the weak derivative
of w is zero almost everywhere on {w=0}. Dominated convergence proves
the assertion. Thus w is indeed an H1_0 test function on Omega.

On Omega, w=U_D and the latter solves (Delta+k^2)U_D=0. Testing first
with compactly supported smooth functions and then taking the H1_0
approximation to w gives

    integral_Omega |grad w|^2 = k^2 integral_Omega |w|^2.    (14)

The function is nonzero: otherwise U_D would vanish on the nonempty
open set Omega subset G_D, hence everywhere in the connected G_D by
unique continuation. That contradicts its incident-plane-wave plus
decaying-scattered-field asymptotics.

### 5.1 A self-contained volume bound

Normalize w so its L2 norm is one, and extend it by zero as above. Use
the unitary Fourier transform

    w_hat(xi)=(2pi)^(-3/2) integral exp(-ix·xi) w(x) dx.

Cauchy--Schwarz and its support give

    |w_hat(xi)|^2 <= (2pi)^(-3) volume(Omega).

Plancherel and (14) give integral |xi|^2 |w_hat|^2=k^2. The portion
with |xi|>sqrt(2)k has L2 mass at most 1/2. The complementary mass is
therefore at least 1/2, so

    1/2 <= volume(B_{sqrt(2)k}) (2pi)^(-3) volume(Omega).

Using volume(B_a)=4pi a^3/3 and rearranging proves

    volume(Omega) >= 3pi^2/(2 sqrt(2) k^3)=v_k.              (15)

This is intentionally a coarse constant; no spectral sharpness is
claimed. For a strict chain the successive difference domains are
pairwise disjoint and contained in B_R by T1. Summing (15) gives
(N-1)v_k<=volume(B_R), proving T3. An infinite increasing or decreasing
strict chain would have finite segments of unbounded length, which
violates the same inequality. The estimate does not assume that any
two arbitrary elements of the fibre are comparable by inclusion.

### 5.2 The exact filled-difference conclusion for a nonnested pair

Take any same-data pair D_1,D_2, and let E be the unbounded component of
G_1 intersect G_2. Define the OPEN filled differences

    C_j=G_j\closure(E),  j=1,2.

These are bounded open sets contained in B_R: outside B_R there are no
obstacles and every point belongs to E. The boundary of E is contained
in boundary D_1 union boundary D_2. To see this, a point outside these
two boundaries either has a neighbourhood inside one obstacle, which
cannot touch E, or has a ball in the common exterior; in the latter
case that ball lies in a single component and cannot be a boundary
neighbourhood of E unless it is already in E. This also verifies that
no unidentified interior interface has been omitted.

Rellich and continuation give U_1=U_2 in E. Let V_j be U_j extended
by zero across its own obstacle, as in Section 5. It is continuous and
H1 locally. At a point of boundary E lying on boundary D_j it is zero
by the physical trace. At another point of boundary E it is in G_j
and on boundary D_other; approaching along E and using equality gives
zero as well. Such a point cannot be interior to D_j, since it is
approached from E. Consequently V_j is zero on boundary E and on
boundary G_j, hence on boundary C_j.

Let Q be any nonempty connected component of C_j. Its boundary is a
subset of boundary C_j. Indeed if a boundary point of Q were in C_j,
a small connected ball in C_j around that point would intersect Q and
therefore belong to the same component, making the point interior to
Q. Thus V_j is zero on boundary Q.

Here the restriction step is justified without any smoothness of Q.
On a neighbourhood of closure(B_R) the function V_j is H1 and
continuous. The set

    {x in Q: |V_j(x)|>=epsilon}

is compactly contained in Q, because Q is bounded and V_j vanishes on
its boundary. Choose a smooth compactly supported cutoff in Q equal
to one on this set. Multiplying the cutoff by the radial truncation
(1-epsilon/|V_j|)_+ V_j gives exactly that truncation inside Q and zero
outside. Its gradient on Q is just the chain-rule gradient of the
truncation: the cutoff changes only where the truncation is zero.
It belongs to H1_0(Q). As epsilon decreases to zero, dominated
convergence, with the same zero-level-set derivative fact used in
Section 5, proves H1 convergence to

    w=U_j on Q, and w=0 outside Q.

Therefore w is H1_0(Q), its zero extension is H1(R^3), and it is nonzero
by unique continuation in connected G_j. Testing the Helmholtz
equation on Q with this w yields (14). The Plancherel proof gives
|Q|>=v_k. Distinct components are disjoint inside B_R, so each C_j
has at most floor(volume(B_R)/v_k) components; if there were more,
already a finite selection would contradict the volume bound.

The inclusion D_other\closure(D_j) subset C_j is immediate: an
interior point of the other obstacle has a ball disjoint from E. For
distinct regular-open obstacles at least one of these two differences
is nonempty, and for nonnested obstacles both are. This proves the
nonemptiness assertions, including all touching cases.

Finally let H be the union of all bounded components of G_1 intersect
G_2. Ignoring the smooth obstacle boundaries, which have volume zero,
every point of C_j is either inside D_other or in one of these bounded
components. Conversely both sets lie in C_j, and they are disjoint.
Thus the exact volume identity is

    |C_j|=|D_other\closure(D_j)|+|H|.                      (16)

The term H cannot be discarded. Even geometrically, individually open
channels through a shell can be blocked in the union of two obstacles,
creating a macroscopic bounded common-exterior cavity. No equal-data
claim about such geometric examples is needed for (16): the identity
itself identifies exactly the missing term in a proposed inference
to a symmetric-difference estimate. We neither prove nor disprove a
physical symmetric-difference lower bound by this argument.

This filled-difference conclusion agrees with the classical mechanism
of Stefanov--Uhlmann Proposition 1. It is not a new global uniqueness
theorem. In particular, for different competitors the corresponding
C_j need not be disjoint. A lower volume for each such set, and even a
bound on its number of components, does not by itself yield a packing
bound on the number of competitors in one bounded ball.

## 6. What the radius adds to the frozen local theorem

The previous local package establishes a nonlinear uniqueness
neighbourhood around each admissible smooth obstacle, including
nonnested normal-graph perturbations. Its explicit tubular estimate and
its complete proof are not altered here. The local conclusion is also
classical in the broader C2 setting; see Stefanov--Uhlmann as recorded
in the source note.

Taking that local conclusion as the named dependency, the fibre has no
accumulation at an admissible C2 geometric limit. Its intersection with
any compact subset of the admissible geometric space is finite, by a
finite subcover of uniqueness neighbourhoods. A continuous map from a
connected parameter space into a discrete fibre is constant. These are
topological deductions, not derivative-based inverse-function arguments.

The new information in this package is that any same-data sequence is
uniformly contained in a ball determined by F. Consequently an infinite
fibre, if one exists, cannot escape by translating or growing to spatial
infinity. It must still avoid every compact subset of the admissible
geometry space through internal geometric degeneration or loss of
admissibility of a limit. Radius control supplies no uniform reach,
curvature modulus, boundary atlas, or component-separation estimate.
Hausdorff compactness of bounded closed subsets is insufficient: its
limits can have touching components, zero thickness, or nonsmooth
boundary, and Hausdorff convergence does not imply the normal-graph
proximity required by the local theorem.

The inclusion-chain bound supplies an additional PDE restriction, but
an unbounded-cardinality family can be an antichain. No interpolation
between two equal-data obstacles is known here to preserve the data.
Thus path rigidity also does not imply that the fibre is connected.

## 7. An exact PDE test of the one-sided analytic compactness heuristic

We now construct T4's auxiliary example. This is not a mere collection
of arbitrary geometric surfaces: one fixed Helmholtz eigenfunction has
all of them as complete regular zero walls from their exterior side.
Its precise failure to be a physical counterpair is identified below.

Work first at an eigenfrequency to be determined. For n>=1 let

    c_n=(2^(-n),0,0),  a_n=2^(-n-4),
    K={0} union union_{n>=1} closure(B_{a_n}(c_n)),
    Omega_0=B_1(0)\K.

The closed balls are disjoint. For successive centres their distance is
2^(-n-1), larger than a_n+a_{n+1}=3*2^(-n-5); greater separation follows
for nonconsecutive indices. Every ball lies strictly inside B_1 and away
from the origin. Their only possible new limit point as n tends to
infinity is the origin, already included in K. Thus K is compact and
Omega_0 is open and bounded.

For an explicit connectedness check put epsilon_N=(3/4)2^(-N). The
central ball of radius epsilon_N contains every hole with n>=N+1 and
is disjoint from all holes with n<=N. The domains

    Omega_N=B_1\(closure(B_{epsilon_N}(0))
                   union union_{n=1}^N closure(B_{a_n}(c_n)))

are connected: the complement of finitely many pairwise disjoint closed
balls strictly inside a ball is path connected (a polygonal path can
be diverted along small outward sphere collars at each intersection).
They are increasing, nonempty, and their union is Omega_0. Any two
points of Omega_0 lie in some common Omega_N. Hence Omega_0 is connected.

Let lambda be the infimum of the Dirichlet Rayleigh quotient on
H1_0(Omega_0). It is finite because this open set contains a ball and
therefore nonzero compactly supported test functions. It is positive by
zero extension and the Poincare inequality on B_1. There is a minimizer:
normalize a minimizing sequence in L2, extend by zero to H1_0(B_1), use
weak H1 compactness and compactness into L2 on the ball, and use the weak
closedness of the zero-extension image of H1_0(Omega_0). The latter
image is a closed linear subspace because zero extension preserves the
H1 norm and H1_0(Omega_0) is complete. Thus the weak limit is in that
image and has L2 norm one. Lower semicontinuity gives the minimum.

Taking the absolute value does not increase the Rayleigh quotient, so
choose the minimizer u>=0. Its Euler equation is

    -Delta u=lambda u in Omega_0.

Interior elliptic regularity makes u real analytic. It is strictly
positive in the connected Omega_0: since Delta u=-lambda u<=0, the
strong minimum principle excludes an interior zero of a nonconstant
nonnegative solution. Normalization excludes the identically zero case.

Each individual hole sphere S_n=boundary B_{a_n}(c_n) is separated by a
positive distance from every other boundary component and from the
origin. In a fixed collar of this particular sphere, the boundary is
smooth and isolated. The H1_0 condition supplies zero local Dirichlet
trace. Local boundary elliptic regularity with the smooth homogeneous
boundary condition then bootstraps u to C-infinity up to the sphere.
The Hopf boundary lemma applies at every point of S_n, from Omega_0:
there is a local interior tangent ball, u is positive inside, and its
boundary value is zero. Therefore

    partial_{nu_Omega_0} u <0 everywhere on S_n.

No lower bound uniform in n is claimed. In particular each whole sphere
is a regular zero boundary, not merely a finite jet or a zero patch.

To obtain any prescribed frequency k>0, set alpha=sqrt(lambda)/k,
Omega=alpha Omega_0 and u_k(x)=u(x/alpha). Then

    (Delta+k^2)u_k=0 in Omega.

The spheres alpha S_n all lie in B_alpha, have zero trace and nonzero
one-sided normal derivative. Their radii alpha a_n tend to zero, their
principal-curvature magnitudes equal 1/(alpha a_n), and the reach of
each individual round sphere equals alpha a_n. This proves the stated
failure of any uniform curvature/reach inference from those hypotheses.

### 7.1 Exactly what this example does and does not attack

It has one fixed field, one fixed real k, complete compact smooth walls,
and pointwise nonvanishing boundary derivative. Analyticity is interior
analyticity on a common punctured domain, with no uniform analytic
neighbourhood across the accumulating holes. The ambient domain itself
has a nonsmooth accumulation point. These facts do not contradict the
claimed regularity of any individual wall.

The field is not asserted to solve Helmholtz in the full exterior of
any one individual ball: the other holes are excluded from its domain,
as is the region outside the enclosing ball. It has no prescribed
incident wave or outgoing radiation condition. Taking two of these
spheres as sound-soft obstacles does not establish their physical
far-field equality. Thus this is an exact counterexample only to the
intermediate analytic-wall compactness heuristic under its stated weak
assumptions. A compactness theorem using the complete physical exterior
and fixed far-field information remains logically possible and open in
this package.

## 8. Why a global analytic extension is not a missing free shortcut

Here is the opposite check. Suppose the total-field germ
U_F=exp(ik d·x)+s_F on r>R extends as a single-valued Helmholtz solution
W to a neighbourhood of closure(B_R), with agreement on a nonempty
outer annulus. Gluing gives an entire Helmholtz solution on R^3. Its
difference v=W-exp(ik d·x) is entire and is outgoing outside B_R.

An entire outgoing homogeneous Helmholtz solution is zero. One direct
proof projects onto each spherical harmonic: regularity at the origin
forces its radial coefficient to be a multiple of j_l(kr), while
radiation outside the ball forces a multiple of h_l^(1)(kr). The
Wronskian of these independent radial solutions is nonzero for r>0,
so the only coefficient satisfying both is zero. Completeness then
gives v=0 everywhere. Equivalently this is the standard no-source
outgoing uniqueness statement.

For any physical realizing obstacle, Rellich identifies s_D with this
zero field near infinity, and unique continuation on the connected G_D
identifies it with zero everywhere there. The total trace would be the
nonvanishing plane wave, contrary to the nonempty sound-soft boundary.
Thus this full-ball extension assumption is impossible for the present
physical data, even before one tries to count nodal components.

For a more modest analytic-set argument one would need to establish a
common single-valued continuation on an appropriate neighbourhood of
all candidate walls, together with control near its singular boundary.
Equality of two physical fields follows automatically only in the
unbounded component of their common exterior. Extending equality to
all bounded common-exterior components, or across a competitor's wall,
requires an additional argument. Nor does a C-infinity zero Dirichlet
wall alone make the exterior solution analytic through that wall with
a uniform neighbourhood. We assume none of these missing statements.

## 9. Exact endpoint and first open arrows

Proved here: a full-data finite outer radius for every competitor,
complete coefficient convergence and a verifiable tail criterion,
the maximum-point/component argument, a uniform volume gap for nested
competitors and a finite chain bound, the precise filled-difference
version for nonnested pairs, and the exact auxiliary PDE
limitations of the proposed analytic compactness shortcut.

With the separate local theorem, a hypothetical infinite fibre can
neither escape to infinity nor accumulate at an admissible geometric
limit, and cannot contain arbitrarily long nested chains. The remaining
finiteness arrow is to exclude an infinite family of nonnested obstacles
whose geometry degenerates within the same bounded ball. This package
does not establish the needed data-dependent reach/regularity estimate,
does not construct a physical degenerating fibre, and does not assert
that such an estimate is impossible.

Even compactness and hence finiteness would not by themselves prove
global uniqueness; exclusion of a separated two-point fibre is another
necessary step. The exact-data enclosure is an unconditional necessary
structure for the original class, not a solution of its inverse problem.


## Part D: whole independent analytic-patch lemma

# Independent smooth Helmholtz patch lemma and candidate quantifiers

This is an independent derivation for the original smooth sound-soft setting. It does not assert that the uninspected 2013 journal final contains these exact statements, and it is not a reconstruction algorithm or an unrestricted uniqueness proof.

Fix k > 0 and d in S². Let an admissible D be a nonempty bounded C∞ open subset of R³ whose exterior G_D = R³ \ closure(D) is connected. No connectedness assumption on D or its boundary is added. Its total field is U_D = exp(ik x·d) + u_D^s, with the scattered part outgoing and U_D zero on the boundary. Standard exterior Dirichlet well-posedness, smooth boundary regularity, Rellich uniqueness and interior unique continuation are used in the comparison below.

## 1. Analytic extension forces a dense open regular analytic part

Let M be a relatively open C∞ embedded hypersurface patch in a connected open set B. Suppose V is a complex-valued analytic Helmholtz solution throughout B, V is not identically zero there, and V|_M = 0. Then the points of M where ∂ν V is nonzero form a relatively open dense subset. At each such point M is a regular real analytic hypersurface near that point.

Proof of density. If ∂ν V vanished throughout a nonempty relatively open subpatch, choose a small ball meeting only that subpatch, which divides the ball into two smooth sides. Define w to equal V on one side and zero on the other. Both the Dirichlet trace and the normal-derivative trace are zero. Integration by parts against compactly supported smooth test functions therefore proves (Δ + k²)w = 0 as a distribution throughout the ball; there are neither surface-delta nor differentiated-delta terms. The bounded piecewise smooth w is locally integrable. Interior elliptic regularity and analytic regularity make w an analytic solution. It vanishes on one open side, so the identity theorem gives w = 0 in the ball, hence V = 0 on an open set. Analytic continuation in B contradicts the hypothesis. The continuous function ∂ν V thus has a zero set with no relative interior. Its nonzero set is open and dense.

Proof of analyticity at a regular point p. Tangential derivatives of both Re V and Im V vanish on M. At p at least one of the real gradients ∇Re V and ∇Im V is nonzero. Let h be the corresponding real component. The analytic implicit function theorem makes {h = 0} a regular analytic graph near p. M is already a smooth graph over the same tangent coordinates after shrinking the neighborhood. Since h vanishes on that graph, uniqueness in the implicit function theorem makes the two graphs coincide. No assumption that both real components are independent is required.

Consequently a hypersurface with **no nonempty relatively open analytic patch** cannot support such an extension. A statement that the hypersurface fails to be globally analytic is insufficient: its exposed patch might still be analytic.

## 2. A simple smooth distinction between the two boundary hypotheses

Choose a nonzero C∞ function ψ on S² supported in a proper spherical cap, and choose ε > 0 sufficiently small. The radial domain

    D = { rθ : θ in S², 0 ≤ r < 1 + ε ψ(θ) }

is bounded, smooth and star-shaped, and its exterior is connected. Outside the support cap its boundary has an open spherical, hence analytic, patch. Its whole boundary is not a real analytic hypersurface: if it were, transversality to radial lines and the analytic implicit function theorem would make its radius function real analytic on the connected sphere. That radius equals 1 on an open subset, so analytic continuation would force it to equal 1 everywhere, contradicting ψ ≠ 0. This example only separates regularity assumptions; it is not a scattering counterexample.

## 3. Exposed-patch topology without connected-obstacle assumptions

Let D1 and D2 be admissible. Write E for the unbounded connected component of G_D1 ∩ G_D2. If D1 is not a subset of D2, there exists a nonempty relatively open patch Γ of ∂D1 contained in G_D2 and having one adjacent exterior side in E.

Proof. A point of D1 outside D2 either already belongs to G_D2 or lies on ∂D2. In the latter case the local smooth boundary chart for D2, and the openness of D1, provide a nearby point x in D1 ∩ G_D2. Since G_D2 is connected and open, it is path connected. Join x to a point y outside a ball containing both obstacles by a piecewise smooth path in G_D2. Perturb and smooth the compact path in G_D2, fixing its endpoints, to be transverse to ∂D1. This standard perturbation can be justified by covering the path with finitely many balls compactly contained in G_D2 and applying the regular-value theorem to small smooth perturbations; smoothness of ∂D1 is sufficient. Its preimage of ∂D1 is then a compact discrete subset of the path parameter interval, hence finite. The last crossing, starting from x in D1 and ending at y outside closure(D1), is a transverse exit. The path after it lies in G_D1 ∩ G_D2 and reaches y, and y connects to infinity outside the containing ball. In a sufficiently small ball around the crossing, G_D2 contains the ball and the exterior side of ∂D1 is connected to that post-crossing segment. Shrinking the boundary patch gives Γ as claimed. This argument permits any number of components of the two obstacles and their boundaries.

## 4. Comparison theorem with the exact one-sided residual case

Suppose D1 and D2 have the same full complex far field for the fixed unit plane. Rellich and unique continuation give U_D1 = U_D2 in E. Suppose ∂D1 contains no nonempty relatively open analytic patch. Then D1 is a subset of D2.

Indeed, otherwise Section 3 gives Γ. In a small ball about Γ the field U_D2 is analytic on both sides because the ball lies in G_D2. On its side contained in E it equals U_D1, so the smooth exterior Dirichlet trace of U_D1 gives U_D2|_Γ = 0. The field U_D2 is not zero throughout that ball: if it were, unique continuation in connected G_D2 would imply U_D2 ≡ 0 in G_D2. That would make its scattered part equal to −exp(ik x·d) outside a large ball, contradicting the outgoing far-field decay. Section 1 now supplies a nonempty analytic subpatch of Γ, the desired contradiction.

If both ∂D1 and ∂D2 have no nonempty analytic patch, exchange the indices to obtain both inclusions, hence D1 = D2. If only ∂D1 has this property, the proof gives only D1 ⊆ D2. A strictly enclosing arbitrary D2 is not eliminated by the patch lemma: its exposed boundary would be ∂D2, which is allowed to have analytic patches. No equal-data enclosing competitor is constructed here, and none is asserted to exist. The missing exclusion is precisely why the local lemma must not be reported as unrestricted uniqueness for one non-analytic obstacle against every smooth competitor.

The nowhere-analytic hypothesis in the inspected 2008 definition implies the no-analytic-patch condition used here, since a regular analytic patch has a local analytic defining function. This implication suffices; equivalence of that source's analytic-set convention with every possible smooth-manifold convention is not assumed.


# Complete accompanying file: SOURCES.md

```text
# Public-source audit and exact dependency boundary

The local reference comparison occurred only after memory initialization and the timestamped preliminary judgment. CURRENT_NATIVE_STATEMENT.md, CURRENT_NATIVE_PROOF.md and UNVERIFIED_ROOT_CAYLEY_CANDIDATE.md in this task's refs were read in full. They are comparison context, not authority or premises of the new traction-support proof. No other private task histories were searched.

## Sources used for formulas or proof diagnostics

- **NIST Digital Library of Mathematical Functions**, paper_id=NIST_DLMF; arXiv id not applicable. Formula identifiers 10.53.1, 10.49.1, 10.49.6 and 10.51.1. Links: [power series](https://dlmf.nist.gov/10.53.E1), [finite outgoing formula](https://dlmf.nist.gov/10.49.E6), [recurrence](https://dlmf.nist.gov/10.51.E1). The complete formulas, integer-degree assumptions, nonzero radial variable for the outgoing formula, and direct recurrence/ODE checks appear in root:physical-ball-expansion. Official HTML formulas and explanatory derivation notes were inspected through web tools. Direct TeX download returned HTTP 403; logs retain the failures. No successful local download is claimed.

- **Masaru Ikehata, The Herglotz wave function, the Vekua transform and the enclosure method.** paper_id=Ikehata-2001.06947; arXiv id=2001.06947v1; Theorems 1.1/1.2, Definitions 1.1/1.2, Lemma 3.1 and proof §3 were inspected in the downloaded PDF and extracted text. The manuscript says “15 March 2005 Final”; the arXiv posting is 2020. [Primary PDF](https://arxiv.org/pdf/2001.06947). This is diagnostic only: the paper treats two-dimensional polygonal sound-hard obstacles. A regular direction has a unique support point. Its far-field enclosure limit recovers the support value, but the proof needs an earlier nonzero algebraic indicator asymptotic, equation (3.3). The Herglotz approximation controls the error around that lower bound. Neither smooth three-dimensional sound-soft geometry nor a universal noncancellation theorem follows from this proof. No theorem from the paper is imported into our propositions. Local files: continuation_015_boundary.refs/fresh_sources/ikehata_2001_06947.pdf and .txt.

- **Alexander G. Ramm, Uniqueness theorem for inverse obstacle scattering.** paper_id=Ramm-author-697; theorem_id=Theorem 1; arXiv id not established. [Author-hosted primary PDF](https://www.math.ksu.edu/~ramm/papers/697.pdf). The three-page paper and its proof were downloaded, extracted and read completely. Its displayed setup initially has nested bounded Dirichlet obstacles and a fixed plane incidence; Theorem 1 asserts equality of full angular amplitudes implies equal surfaces, and remarks claim broader cases. The first unsupported implication is the continuation after equation (4): a literal surface-layer integral is continued across its own source wall as though it were one analytic function there. The physical total-field germ may continue while that integral has a normal-derivative jump. This diagnoses a gap in this argument, not falsity of the theorem. The result is not used as a premise. Local files: continuation_015_boundary.refs/fresh_sources/ramm_697.pdf and .txt.

The helper independently downloaded and inspected primary papers by P. A. Martin and H.-M. Nguyen for stress/multiplier context; its complete identifiers, exact scoped statements and read locations are in helper_stress/SOURCES.md. Its momentum and weighted identities are proved directly, not imported from those papers. Their PDF/text copies and retrieval logs are preserved inside the helper's allowed lane paths.

## Retrieval failures and unused leads

The Lin–Hu sound-soft ellipse continuation PDF at the supplied Nankai author URL returned HTTP 403 to the local downloader. Web-accessible introductory text specifies a two-dimensional point source and special analytic curves. No theorem from it was used; no full local reading is claimed. The PDF for Genqian Liu arXiv:1610.03237 returned HTTP 404. Its abstract's claim was not promoted or refuted on that basis.

The theorem-search queries for complex support, spherical continuation, unrestricted fixed-incidence uniqueness and traction support returned chiefly different PDE systems, corner-restricted geometry, or full-operator/all-incidence results. They were not applicable. Native memory records the queries and findings. Retrieval failure is missing evidence, not a mathematical counterexample.

## Source and calculation provenance

Downloaded source hashes and exact errors are in logs/relay001/continuation_015_boundary/source_retrieval.json and dlmf_retrieval.json. The sources were fetched with the installed Python standard library and extracted with installed pdftotext. No package, runtime or environment was installed or changed. Exact Gaussian-rational polynomial checks and 100-digit Decimal diagnostics are in ball_diagnostics.json; the latter are explicitly not interval certificates.

```


# Complete accompanying file: SOURCES_AND_SCOPE.md

```text
# 来源、新颖性与实际覆盖

本包是独立解析推导，没有 numerical certificate、native/verifier 调用或数学最终接受。局部唯一结论已经存在于文献，不能当成本轮新颖性成果。完整证明中的法向管常数、非嵌套零延拓细节及两个抽象映射反测试是本次写出的论证文本，不宣称优先权。

## 完整读取的一手来源

Plamen Stefanov、Gunther Uhlmann，*Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*。出版元数据为 Proceedings of the American Mathematical Society 132 (2004), 1351–1354，DOI [10.1090/S0002-9939-03-07363-5](https://doi.org/10.1090/S0002-9939-03-07363-5)。本次实际完整读的是作者主页提供的三页 preprint，而非声称获得四页出版社终版。

- [作者 Purdue PDF](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)：完整三页、所有正文与证明和参考文献已读。原请求的 stefanov 路径实际重定向到 stefanop 路径。
- 私有原 PDF：`sources_private/stefanov_uhlmann_author.pdf`，87790 B，SHA `8d027c83aada9bc51b6819af120183555514df6285ddc206be6aaf6fa1c55f89`。该原文留私有，不纳入本包原创文本的公开许可或全文导出。
- [作者所在研究机构的出版记录](https://researchportal.hkust.edu.hk/en/publications/local-uniqueness-for-the-fixed-energy-fixed-angle-inverse-problem/)核对期刊年卷页和 DOI；该元数据不替代原证明阅读。

准确相关范围：原文处理 C2 紧障碍、连通补集、固定频率与固定入射方向的完整远场。其 Theorem 1 使用共同上下包围障碍之间的体积小性；随后明确给出任意固定障碍附近的单值法向图局部唯一。Proposition 1 把可能被困的公共外部区域纳入差异域，避免把个体外部连通误当公共外部连通。引言也明确指出导数注入不能直接推出所需隐函数结论。本包不复制该体积证明，而独立给出沿法线的一维谱估计及 H1 零延拓论证。

作者 preprint 的散射场展开和内外集合记号存在可辨识的书写不一致；本包始终采用 U=p+s，公共外部为明确的开集，差异域为 D2\closure(D1)，没有依赖这些记号的字面错误。论文引用的 Colton–Kress/GT 书中相关页本次未另读，因此没有把其差异域 H1_0 论证当未展开黑箱；本包 Section 3 单独证明所需近似。

## 只作定位或有限范围阅读

- [Sincich–Sini 2008 期刊页](https://www.aimsciences.org/article/doi/10.3934/ipi.2008.2.301)用于核对后续局部稳定性文献及 Stefanov–Uhlmann 书目信息。本次没有完整读该稳定性论文，不采用其定量稳定性或改进体积常数作为本稿定理。
- c011 `hidden_overlap/uniform_physical_collar/STATEMENT.md` 完整 13 行，1513 B，SHA `6c9289add177e2bb25a90b46d3d8cc86d9381acb092961393dfea0b65ffd6a07`；其 PROOF 27457 B，SHA `77e8257f2e09a07bfbce780d12aeac1f230b77147c2c7163fc15a192962607d2`，本次完整核对原创 deduction 前 40 行并查看了附带 M61 开头。第一次组合输出被截断，故不把它算作本轮重新完整审读整个 M61 附件。
- c011 的常数是一个给定 pair 的所有 hidden components 与 visible exterior 间的分离距离，不是同一参考障碍整个族的统一法向图半径。本包不使用 c011 或 M61 为证明前提。当前图邻域内无 hidden common exterior 由 Section 2 直接证明。

## 真实检索失败与未覆盖

AMS 的文章页在 web 工具返回不可安全打开，随后其 PDF 返回 HTTP 403；没有将失败页当证明来源，也没有声称读到出版社终版。作者主页 PDF 正常下载并校验。搜索页、研究社交站转载和博士论文仅用于定位，没有被当成核心定理的数学依据。

未检索穷尽所有局部唯一性文献，未确认本稿具体管半径常数的新颖性。未验证任何正在运行的 native 输出，未检查新作者的 complex-k 物理桥，未改历史材料。原问题的任意几何竞争者仍超出本局部谱隙论证；没有借源文中的局部结论声称完整 Schiffer 型单测量问题已解决。

```


# Complete accompanying file: SOURCES_AND_SCOPE.md

```text
# Sources, complete coverage, and dependencies

## Primary formula sources actually checked

- NIST Digital Library of Mathematical Functions, section 10.49,
  https://dlmf.nist.gov/10.49 . Equations 10.49.1 and 10.49.6 were read
  for the exact coefficient and phase convention of the terminating
  spherical-Hankel formula. Equations 10.49.17 and 10.49.18 were read
  for the positive sum of squares on the positive real axis. The
  displayed n=0,1,2 examples were also checked against the convention.
  The present majorant, factorial envelope, tail summation, and radius
  argument are derived explicitly in this package.
- NIST DLMF, section 14.30, https://dlmf.nist.gov/14.30 . Equation
  14.30.9 was read, including its conjugation convention. Its diagonal
  specialization is the precise addition identity used in (1).

The mathematical formula renderings were read through the web tool.
The complete HTML bytes are retained privately for source provenance;
that is not a claim to have checked every unrelated formula or linked
reference on those pages. No third-party raw page is an authored proof
or an independent verification verdict.

## Classical comparison actually read

Plamen Stefanov and Gunther Uhlmann, "Local Uniqueness for the Fixed
Energy Fixed Angle Inverse Problem in Obstacle Scattering."
Author-hosted preprint:
https://www.math.purdue.edu/~stefanop/publications/obst.pdf . The exact
3-page author PDF was already retained in the earlier local package;
its full 145-line web rendering was re-read for this task, including
Theorem 1, Lemma 1, Proposition 1 and their proofs. Proposition 1 uses
the region filled by bounded common-exterior components, and explains
the nonsmooth H1_0 issue by citing Colton--Kress. Here that issue is
proved explicitly by truncation, with a self-contained nonsharp volume
constant. No priority is claimed for the filled-difference or local
uniqueness mechanisms. The author PDF is retained privately unchanged;
we do not equate its three pages with the separate journal pagination.

The printed/extracted preliminary asymptotic line in that preprint is
not used to set our convention: this package fixes scattered versus
total field explicitly in Section 1 and checks the Hankel phase directly.
No independent complete audit of the books cited by that paper has been
performed in this task.

## Frozen local dependency

The related previous package is
`.runtime/c015_fiber_geometry/`. Its STATEMENT.md and PROOF.md are
read/hash-bound in SOURCE_RECEIPT.json and retained as exact private
input copies here. They establish the nonlinear normal-graph local
uniqueness theorem and its local-discreteness/path consequences.
Their original files remain frozen and untouched. The radius and
volume-gap proofs in the present package do not depend on their
local-uniqueness theorem; only the combined topological consequences
in Section 6 do. Neither package is represented as having a fresh
native acceptance merely because the other exists.

## Standard foundations explicitly used, without invented source audits

The argument is at the ordinary classical PDE level. It uses the direct
smooth exterior Dirichlet problem, boundary regularity, outgoing radial
separation, Rellich uniqueness, unique continuation/analytic elliptic
regularity, Sobolev trace and zero-extension facts for smooth boundaries,
the Sobolev Lipschitz chain rule and locality on a level set, Plancherel,
Poincare on a ball, Rellich compactness on a ball, local Dirichlet elliptic
regularity, and the strong minimum and Hopf boundary lemmas.

All new interfaces and nonregular-domain steps are supplied explicitly
in PROOF.md. The auxiliary eigenfunction is obtained variationally;
its existence is proved, not inferred from a numerical spectrum. The
exact ball arrangements, connectedness, positive ground state, scaling,
whole-wall trace and nonzero one-sided derivative are all covered.
These standard foundational theorems have not been formally reconstructed
from axioms or reverified in their textbook generality here.

## Coverage and limits

Fully covered: T1-T4 as stated; phase/k normalization; full-coefficient
convergence, radial radiation and closed-exterior continuity; existence
of a data-only finite radius; independently checkable tail envelope;
all competitors without a size prior; nonconnected obstacle/boundary;
disconnected overlap; maximum and boundary limit; arbitrary open nested
and filled-difference components; complex-valued H1_0 truncation;
Plancherel volume constant; finite inclusion chains/component counts;
the exact auxiliary reach example and its nonphysical limitation; the
impossibility of the proposed full-ball analytic extension shortcut.

Not covered: recovery of an infinite tail envelope from only finitely
many measured coefficients; measurement stability; uniform physical
reach/curvature estimates; full-fibre finiteness; global uniqueness;
physical symmetric-difference separation; a physical same-data
counterpair; a complete native verification. General source searches
were targeted, not an exhaustive novelty survey. No missing result is
represented by a prior PASS or by an omitted native run.

All raw external sources are private. The manifest records exact bytes;
hashes bind the retained inputs but are not evidence of reading by
themselves. Actual reading scope is stated above.

```


# Complete accompanying file: SOURCE_AUDIT.md

```text
# HNS source scope audit

Private supporting research only. No native verifier was started. No claim is made that the original unrestricted one-plane-wave obstacle problem is solved.

## Decisive source finding and version boundary

The publicly readable author-uploaded text is explicitly dated February 18, 2008. In its Definition 2.1, the decisive phrase is: **“non-analytic at every point in ∂D.”** Its preceding definition calls a hypersurface analytic at p when, locally at p, it equals the zero set of one real analytic function; it does not state a nonvanishing-gradient condition. Section 1, Results 1.A assumes a Lipschitz boundary with this property for Dirichlet reconstruction from one incident wave. Theorem 2.2 and Corollary 2.3 analyze the critical nodal set and dense regular analytic part; Corollary 2.4 excludes analytic extension through such a boundary. [Author-uploaded 2008 text](https://www.researchgate.net/publication/257340973_Analytic_extension_and_reconstruction_of_obstacles_from_few_measurements_for_elliptic_second_order_operators), printed pp. 1–5; definition p. 4, corollaries p. 5.

The publisher identifies the journal article as *Mathematische Annalen* 355 (2013), 401–427, DOI 10.1007/s00208-012-0786-0, first published online February 4, 2012. Its abstract supports a Dirichlet single-measurement result for a non-analytic hypersurface, but its full text is subscription content. **This audit has not read the final journal definition, exact theorem number, or complete proof.** The journal abstract and 2008 body have different general Neumann measurement statements. Therefore the author-uploaded body cannot be represented as the journal final. [Publisher](https://link.springer.com/article/10.1007/s00208-012-0786-0).

## Downstream shorthand requiring qualification

The PDF served at the requested version URL of Blåsten, Päivärinta and Sadique, *A single far-field uniquely determines the shape of a scattering screen*, says on printed p. 3 that HNS allows a Lipschitz boundary which is **“not an analytic manifold.”** Reference [19] cites the 2013 journal article. This is an introductory description, not the HNS theorem statement. By itself that wording does not distinguish absence of analyticity everywhere from failure at only some points. It must not replace the precise primary hypothesis. [Requested screen-paper version](https://arxiv.org/pdf/2006.06546v1).

## What can and cannot be concluded

The source-backed conclusion about the fully read version is a restricted-boundary-class result. It is not a license to assert uniqueness for an arbitrary smooth obstacle merely because its boundary is not globally analytic. Nor does the 2008 statement explicitly quantify an unrestricted second candidate. The safe mathematical interpretation used here compares candidates satisfying the non-analytic boundary condition. The exact final-journal scope remains an explicit source gap.

The independent smooth Helmholtz argument in LOCAL_LEMMA.md makes the quantifier issue concrete without relying on a journal theorem: a candidate whose boundary has no nonempty analytic patch cannot have a boundary piece exposed in an equal-data competitor's exterior. It follows that any equal-data competitor contains that candidate. If both boundaries have no analytic patch, applying this in both directions proves equality. If only the first boundary has this property, proper containment remains unexcluded by this argument. This is a limitation of the argument, not a construction of an equal-data pair or a claim that such a pair exists.

For general Lipschitz obstacles, this package does not promote the independent smooth proof to a complete replacement of the source's stratification argument. It also does not certify the 2008 reconstruction indicator implementation. The source reconstruction sections were inspected for their scope: the approximation theorem tests exterior sampling points, and the boundary detection step uses failure of analytic extension. They do not supply a justification here for deleting the boundary-class restriction on an arbitrary competing obstacle.

## Recommended exact wording for downstream reports

“HNS proves a single-measurement result under a non-analytic boundary hypothesis. In the fully inspected 2008 author version, non-analytic means non-analytic at every boundary point (Definition 2.1). This is stronger than merely not globally analytic. We use the independently proved smooth exposed-patch argument only within its stated scope; the complete 2013 journal theorem and any one-obstacle-versus-unrestricted-competitor strengthening have not been verified from the final text.”

## Reading and access record

- Read in full: the author-uploaded text's Section 1 setup and Results 1.A; Section 2.1 definition; Section 2.2 Theorem 2.2 proof and Corollary 2.3 proof, including analytic stratification, the noncharacteristic Cauchy argument and invariance of domain; Corollary 2.4. Read the relevant reconstruction setup, Theorem 2.9, Lemma 2.10 and Theorem 2.11 for the exterior-sampling/analytic-extension interface. This is the 2008 text, not a full read of the entire journal article.
- Read: publisher metadata and complete abstract; the page explicitly marks subscription preview. No login, purchase, or access restriction workaround was attempted.
- Read: the screen-paper introduction paragraph at printed p. 3 and reference [19] at printed p. 16. Its web extraction gives inconsistent cover date information relative to the v1 URL, so this audit identifies the requested served URL rather than certifying a particular archival byte version.
- Ordinary request to the exact RICAM report URL ended with RemoteDisconnected; RETRIEVAL.json preserves that outcome. Web requests to public RICAM host variants also returned tool errors and were not retried through another method. No institutional PDF was acquired or hashed.
- Focused public searches did not yield a readable final-journal author manuscript. The search was bounded rather than replacing missing final-source evidence with secondary claims.

```


# Fresh complete verification boundary

Freshly verify all complete scoped assertions in Parts A-D and their full proofs. The original terminal alternative reproduced as an unresolved question inside Part A is expressly NOT asserted to be proved; audit every scoped statement and identify all real errors or gaps without using old PASS or author conclusions. In Part A check every stress/current normalization, smooth angular endpoint expansion and remainder, signs of zero-extended distributions and the weighted signed bulk identity for arbitrary nonnested obstacles, the all-parameter exponential traction Laplace/Fourier injectivity and exact support including zeros of q and disconnected boundaries. Check complete physical ball series, all-degree factorial bounds, all-annulus/all-derivative continuation, sole real singularity, outgoing limit interchange, complex observation growth and the exact scope of the two physical countertests (their far fields are different). Reduced eigenfunction examples are explicitly not physical pairs. In Part B check the global normal-tube description, connectedness of the common exterior for these global graphs without silently using it in general, rough difference H1_0 construction, exact Jacobian/Poincare constants without a slope-smallness assumption, conversion to an admissible C2 neighbourhood, every local/discrete/compact/path statement, the Frechet differentiability and accumulation in the Hilbert countermodel, and the proper planar polynomial immersion example. In Part C check the full positive Hankel polynomial and sum-of-squares identity, all-degree coefficient envelope, full-tail criterion, closed-exterior convergence and radiation, actual data-only dyadic finite radius without knowing a competitor radius, maximum-boundary-point ray in only the unbounded overlap component (including m=R), all rough difference/component trace arguments, Plancherel volume constant, strict nested-chain and component counts, exact cavity-plus-difference volume relation, and why none gives antichain packing. Check the variational perforated-domain construction, connected exhaustion, minimizer on an arbitrary open set, positivity, isolated boundary regularity and Hopf on every whole shrinking sphere, rescaling to any fixed k, and its precise nonphysical domain limitation. The complete Part B proof is the only local theorem dependency needed by Part C; no historical verification is required. In Part D check density of regular analytic wall points, Cauchy zero extension, the non-globally-analytic smooth example, the exposed-patch topology using a last transverse exit with no obstacle/boundary connectedness assumption, and the one-sided conclusion D1 subset D2 versus equality when both boundaries have no analytic patch. Do not turn a source version gap into a mathematical assertion about an uninspected final journal theorem. Ordinary classical PDE foundations are explicitly named; inspect applicability where used and instantiate relevant primary formulas. No uniform curvature/reach, common exterior connectivity, nestedness, analyticity, size restriction, additional incident wave, extra frequency, or different data may be added to the original target. The infinite coefficient certificate is not a finite-sample or stable algorithm. The physical far-field-to-full-traction recovery and the exclusion of separated same-F obstacles are explicitly open. Neither a correct conditional sufficiency statement nor these necessary physical constraints completes the original Goal. Review the full candidate from scratch, not merely the final formulas.


Use AGENTS.md to verify the above proof for the statement.