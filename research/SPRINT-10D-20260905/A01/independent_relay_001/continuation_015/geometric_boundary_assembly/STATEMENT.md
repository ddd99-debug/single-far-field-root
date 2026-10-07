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
