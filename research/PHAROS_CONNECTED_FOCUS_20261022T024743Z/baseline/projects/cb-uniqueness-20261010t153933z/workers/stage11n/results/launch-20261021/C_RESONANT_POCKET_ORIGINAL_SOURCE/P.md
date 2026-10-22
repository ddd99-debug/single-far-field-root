# Proof of the selected singular-pocket failure

AUTHOR_UNVERIFIED, stage11n round25. This is one integrated author proof.
No part is promoted to the fact graph. The native entrance fact is
e069ec44db95bf21; native ccec61f8b1a236b2, proof §§0–1, supplies the checked
full outgoing/trace foundation, also reconstructed below in the forms used
here. The new topology and singular complement arguments are proved inside
this text. C049/C050 are historical source credit, not new native facts.

Until the rotation step in §6, U denotes the actual field for p_e in body
coordinates, and U∘T_B is its reference-coordinate pullback. They coincide
outside B_L. The important new arrow is exact: all complete resonant Cauchy columns are
odd under x↦-x, while a uniformly nonzero even part of the actual plane
load survives the closing aperture on the full enclosing wall. This is
not continuity of the resonant TOTAL field from a regular solid.

## 1. Actual material, all passages, and the two original CB candidates

Use all definitions of S.md. Put Δ=L-R and c_ε=4ε²/Δ². For
0<ε<Δ/256 one has c_ε<1/16384. Away from the six caps

    {1-ω_j²<1/16},  j=1,2,3, with both signs of ω_j,

all three factors of A are at least 1/16, so A≥1/4096>c_ε.
These six caps are disjoint. Near either pole of the j-th axis use the
other two coordinates u,v and t=u²+v². Exactly

    A=t(1-u²)(1-v²)=t-t²+βt³,
    β=(u²v²)/t²∈[0,1/4].

Along each ray in this chart β is constant. On 0≤t≤1/16,
∂_t A=1-2t+3βt²≥7/8. At t=1/16, A≥15/256>c_ε. Thus
{A≤c_ε} is exactly six disjoint smooth closed disks, each with a smooth
radial boundary in its pole chart. Their complement
Q_ε={A>c_ε} is a connected sphere with six disks removed.

For ω∈Q_ε the material radial interval is (r_-(ω),r_+(ω)), where

    r_±=(R+L)/2 ± sqrt(Δ²/4-ε²/A(ω)).

It follows that the material is nonempty and path connected: move each
point radially to (R+L)/2, and move on that connected angular section.
Its closure is compactly inside R<r<L. A radial critical point of the
defining level can occur only at the midpoint. There the angular level is
A=c_ε, whose gradient is nonzero by the preceding chart calculation.
Therefore the complete boundary is a smooth embedded regular level, with
material on exactly one side. It consists of the two radial graphs joined
along all six edge circles. Locally the radial square root is a smooth
fold, since A-c_ε is a transverse angular coordinate. Topologically this
is the double of the compact sphere with six open disks removed. Both
halves are connected and meet along nonempty circles, so the whole
boundary is connected. Its Euler characteristic is 2(2-6)=-8; hence its
genus is five. This audits the component conditions omitted in C050's
historical admissibility statement.

The own exterior is connected. At a fluid point in R<r<L the strict
inequality (r-R)(L-r)A<ε² holds. Move radially toward R when
r≤(R+L)/2, and toward L when r≥(R+L)/2. The product does not increase,
so this path stays in open fluid until it reaches the complete inner or
outer fluid region. Every point in B_R can reach a coordinate-axis
passage, where A=0 for its entire radial length, and thence infinity.
All paths can be taken through open collars at R and L. This includes
every part of the pocket and every passage; no fluid is deleted.

Let C_χ=sup_r(|χ(r)|+r|χ'(r)|). If ||B||C_χ<1/2, the derivative of
T_B differs from the identity by less than 1/2. The displacement is a
globally Lipschitz map with constant <1/2. Thus injectivity follows from
|T_Bx-T_By|≥|x-y|/2; for each y, the contraction
x↦y-χ(|x|)Bx supplies a preimage. Smooth inverse follows from the
invertible derivative. The map is odd and is the identity near and
outside S_L. In particular it maps B_L onto itself. Rotations preserve
all the properties just established. Fix the final b_* small enough for
this and the inverse in §3.

The polynomial q in S.md is even, invariant under every signed coordinate
permutation, and ranges from -2/3 to 1. The graph Ψ_η is smooth, embedded,
centrally symmetric, and strictly star shaped for |η|≤η₀≤a/2. Its
interior and full boundary are connected, its exterior is connected by
radial outward paths, and it is one-sided. It contains B_L with gap
at least ρ-η₀-L>0. For η≠0 it is not an ellipsoid: a bounded ellipsoid
with this central symmetry has center zero; invariance under coordinate
sign changes forces its quadratic matrix diagonal, and invariance under
permutations makes it scalar. Such an ellipsoid would be a sphere,
whereas q is nonconstant. This proves all geometric assertions, for
every finite positive ε in the declared family.

## 2. Full spectral kernel and outgoing foundations

The numerator sin z-z cos z has derivative z sin z. It is positive on
(0,π], decreases on (π,3π/2), and is negative at 3π/2. Its first positive
zero x₁ is therefore simple and lies in (π,3π/2). At x₁,
j₀=cos x₁≠0. The exact recurrence gives

    j₂=-j₀,  j₃=-5j₀/x₁,  j₄=(1-35/x₁²)j₀.

All are nonzero because x₁<5. For every ℓ≥5 the radial energy identity
for a Dirichlet eigenfunction at k² gives

    ∫₀^R [r²|u'|²+ℓ(ℓ+1)|u|²]
       =k²∫₀^R r²|u|²,

which is impossible since ℓ(ℓ+1)≥30>x₁². The regular radial solution
in each degree is a multiple of j_ℓ; the singular second solution is
not H¹ at zero. Complete spherical harmonic expansion therefore proves
that the FULL k² kernel in B_R is precisely the three φ_j of S.md.
Every element of this kernel is inversion odd.

For completeness, the Dirichlet inverse of -Δ on H¹₀(B_R), followed by
inclusion in L², is compact and positive. Poincare's inequality follows
by zero extension to a cube and line integration. Compactness follows
by truncating the Fourier series on a fixed enclosing cube, with high
frequency L² tail bounded by N^-2 times the gradient norm squared.
Maximization of the compact inverse quadratic form on successive
orthogonal complements gives a complete eigenbasis with discrete
eigenvalues tending to infinity. This provides a positive full spectral
gap from k² to every other eigenvalue, not a radial-only gap.

Here are the outgoing analytic facts in the normalization used below.
On S_T, the full outgoing DtN Λ_k has multipliers

    λ_ℓ=k h_ℓ^(1)'(kT)/h_ℓ^(1)(kT),
    Im λ_ℓ=1/[kT²|h_ℓ^(1)(kT)|²]>0.

The second formula is the real j_ℓ,y_ℓ Wronskian. It also excludes every
real denominator zero. The exact finite formula

    h_ℓ(z)=-i(2ℓ-1)!! z^(-ℓ-1)e^{iz} B_ℓ(z),
    B_ℓ(z)=∑_{m=0}^ℓ (-iz)^m/m!
                    ∏_{h=0}^{m-1}2(ℓ-h)/(2ℓ-h)

shows B_ℓ(z)=e^{-iz}+O_M(1/ℓ) on |z|≤M: each product is in [0,1]
and differs from 1 by at most m(m-1)/(2ℓ); the omitted exponential
tail is bounded by the same sum of m²M^m/(ℓm!). Cauchy's formula gives
the derivative bound on a smaller fixed disk. Thus
λ_ℓ=-(ℓ+1)/T+O(1/(ℓ+1)), retaining every low degree separately.
Λ_k:H^{1/2}→H^{-1/2} is bounded and differs compactly from
Λ_0 with multipliers -(ℓ+1)/T.

The reference gradient form minus Λ_0 is coercive on the ENTIRE
H=H¹(B_T). Otherwise norm-one functions with gradient and outer trace
tending to zero have, by compactness, a constant L² limit with zero
outer trace; the limit is zero, contradicting the normalization. Trace
boundedness follows in a flat boundary chart by integration of
∂_t|û(ξ,t)|² and Cauchy--Schwarz, giving

    (1+|ξ|²)^{1/2}|û(ξ,0)|²
       ≤∫₀^∞(|∂_t û|²+(1+|ξ|²)|û|²)dt.

Smooth charts and a partition of unity give the claimed Sobolev trace
maps. The same construction with e^{-t(1+|ξ|²)^{1/2}} gives a bounded
lift; zero trace is equivalent to membership in H¹₀ on the smooth
bounded domains used here. These are also the precise checked inputs
in native fact ccec61f8b1a236b2, proof §§0.1 and 0.5.

The outgoing form is a compact perturbation of that coercive form. Its
restriction to any closed subspace is Fredholm index zero: identify by
the positive form and approximate the compact part by a finite rank
operator within norm <1; the remaining factor has a Neumann inverse,
leaving an identity plus finite rank operator of index zero. On a fixed
connected exterior a homogeneous outgoing Dirichlet solution is zero.
Indeed its imaginary Green identity makes all outer trace coefficients
zero by Im λ_ℓ>0, hence the complete outgoing extension is zero outside
S_T. Interior unique continuation then gives zero throughout its own
exterior. To obtain that continuation, exp(kt)u(x) is harmonic in one
additional real variable; harmonic mean-value derivative estimates
give analyticity and the identity principle.

Consequently the variational solution with the exterior plane load is
the unique actual total field. Fixed-fluid higher regularity follows by
cutoff Fourier elliptic estimates (or tangential difference quotients
at a smooth homogeneous Dirichlet wall). No uniform degenerating-wall
chart estimate is used. The full exterior harmonic extension has a
bounded map from its H^{1/2}(S_T) trace to C^m(S²) far field for every
fixed m, because 1/h_ℓ(kT) has a factorially decaying tail. Equivalently,
Green representation on S_T has smooth directional kernels and the
bounded normal trace. It gives the outgoing flux k∫|f|² and the Rellich
implication. These facts also justify the full series for V_e in S.md:
solve each spherical harmonic boundary equation and use the same
factorial tail and fixed-fluid elliptic estimates. The series and its
finite derivatives converge uniformly on compact sets r>L, uniformly
in e. In particular M in S.md is finite.

## 3. Actual spaces and an inverse after removing the whole kernel

Zero extension through material is only an H¹ convention. It does not
extend the homogeneous physical equation into solid. Define V_ε,W_ε
as in S.md and

    V₀={u∈H:u=0 a.e. on R<r<L},
    W₀=V₀∩⋂ker ℓ_j.

The zero trace property on the two smooth spheres gives the exact sum

    V₀=H¹₀(B_R) ⊕ {u∈H¹(B_T\cl B_L): u|S_L=0},

both summands extended by zero. V₀⊂V_ε for every positive ε. If ε_n→0
and u_n∈V_{ε_n} is H-bounded, a weak limit is zero on every compact
subset of R<r<L away from the six axes, since such subsets are
eventually material. The axes have volume zero. The limit is therefore
in V₀, with its GLOBAL H¹ property retained. If u_n∈W_{ε_n}, continuity
of the three moments puts the limit in W₀.

Set J_B=det DT_B and A_B=J_B DT_B^-1 DT_B^-T. On H define

    a_B(u,v)=∫_{B_T}(A_B∇u·∇conj(v)-k²J_Bu conj(v))
                         -<Λ_k γu,γv>,
    ℬ_B(u,v)=a_B(u,conj(v)).

A_B is real symmetric and uniformly positive for small real B. The
coefficients and any fixed finite number of B derivatives are uniformly
bounded independently of ε. The gradient form minus Λ_0 is uniformly
coercive on H, and the remainder K_B:H→H* is compact and norm continuous
in B. The bilinear form ℬ_B is symmetric, because Λ_k is diagonal in a
real spherical harmonic basis. This is reciprocity, not self-adjointness.

At ε=0,B=0 the restriction to W₀ has zero kernel. On the cavity,
the missing tests φ_j give zero by their eigenfunction identity, so a
restricted null vector is a full cavity k² eigenfunction. Its three
zero moments make it zero. The exterior part is zero by outgoing
uniqueness for the filled ball. Fredholm index zero supplies an inverse.

At B=0 the W_ε inverses are uniformly bounded for all sufficiently
small positive ε. Otherwise there are ε_n→0 and norm-one
u_n∈W_{ε_n} with restricted dual residuals tending to zero. A weak
subsequence has a limit in W₀. Every fixed W₀ test belongs to W_{ε_n},
so the limit is zero by the preceding inverse. Testing the approximate
equation with u_n gives a_0(u_n,u_n)→0. Compactness of K_0 makes its
contribution tend to zero, while coercivity forces ||u_n||_H→0,
a contradiction. Index zero then gives surjectivity.

The coefficient bound ||a_B-a_0||≤C||B|| permits one fixed small
closed matrix ball ||B||≤b_* on which a Neumann series preserves that
uniform inverse. Shrink b_* also for §1. The same bound on W₀ holds
for every B in this ball. Conjugation preserves these spaces, so the
bilinear inverses are equivalent. This is the complete complement
inverse; no estimate for the full resonant inverse is asserted.

## 4. Exact Schur, actual load, complete radiation, and full wall columns

For each i solve on the fixed space W_ε

    w_i=φ_i+z_i,  z_i∈W_ε,  ℬ_B(w_i,t)=0 (t∈W_ε).

The previous inverse gives unique lifts, bounded in H uniformly in
ε,B. Their first and second B derivatives have the same uniform bounds
by differentiation of this equation on W_ε. All derivative moments
are zero. Define Z as in S.md. Decomposing an arbitrary test by its
three moments gives the EXACT identity

    ℬ_B(w_i,t)=∑_j Z_ij ℓ_j(t)       (t∈V_ε).                 (4.1)

Thus, in physical coordinates, each lift is outgoing with zero trace
on all of T_B∂C_ε and volume force

    -(Δ+k²)w_i^phys=∑_j Z_ij J_B^-1 φ_j∘T_B^-1

supported in T_B B_R. This force is retained throughout the reduction.

On S_T let

    F_e(t)=∫_{S_T}(∂_r p_e-Λ_k p_e)γt,  p_e=exp(ik e·x).

Because T_B is the identity there, this is the exact original plane
load in pulled-back coordinates. The interior incident expression,
when needed, is p_e∘T_B, not a newly imposed plane in the reference
cavity. Let v_e∈W_ε solve ℬ_B(v_e,t)=F_e(t) on W_ε. Its H norm is
uniformly bounded for all e∈S². Decompose the actual solution by its
moments and test against w_j. Symmetry and the complement equation give

    U∘T_B=∑_i α_i w_i+v_e,  Zα=b(e),  b_j(e)=F_e(w_j).       (4.2)

If Zc=0, (4.1) makes ∑c_iw_i a homogeneous outgoing Dirichlet field
in the complete connected own exterior. Uniqueness makes it zero,
and its moment vector c is zero. Thus Z is invertible at every finite
positive ε. This proof does not discard a small eigenvalue of Z.

Let f_i be the complete outgoing far fields of the physical lifts.
Green representation outside S_T gives

    w_i(x)=∫_{S_T}[w_i(y)∂_{r_y}Φ_k(x,y)
                              -Φ_k(x,y)∂_r w_i(y)]dS_y,
    Φ_k(x,y)=exp(ik|x-y|)/(4π|x-y|).

The inner boundary normal of the exterior annulus is minus radial,
which fixes this sign. Expanding the kernel at infinity and using
the bilinear symmetry of Λ_k gives

    b_i(e)=∫_{S_T}(w_i∂_r p_e-p_e∂_r w_i)=4πf_i(-e).        (4.3)

This representation only uses the homogeneous equation outside S_T;
it does not drop the volume force inside the cavity. Since
ℓ_j(conj(w_i))=δ_ij, (4.1) also gives a_B(w_i,w_j)=Z_ij. The volume
coefficients are real. The full outgoing flux and polarization give

    (Z_ij-conj(Z_ji))/(2i)=-k∫_{S²} f_i conj(f_j).           (4.4)

The symmetry of Z forces this Gram to be real symmetric, but neither
the Gram nor b is freely assigned. In FF4 units (4.3) is b_i=𝓕_i(-e)
and the right side of (4.4) is -k/(16π²)∫𝓕_i conj(𝓕_j).

Let Iu(x)=u(-x). The domain C_ε, moments' common kernel, and form are
invariant: T_B is odd, A_B,J_B are even, and Λ_k commutes with I.
Also ℓ_j(Iu)=-ℓ_j(u). The function -Iw_i has the same moment vector
and complement equations as w_i. Uniqueness of the lift yields

    Iw_i=-w_i                                                (4.5)

for every permitted B, not merely at the symmetric scalar tuning.
Consequently f_i(-θ)=-f_i(θ), and all resonant amplitudes, including
arbitrarily large actual ones, cancel EXACTLY under the even projection.

Every Σ_η is centrally symmetric, Ψ_η(-ω)=-Ψ_η(ω), and its material
normal obeys ν_η(-x)=-ν_η(x). The gradient of an odd scalar field is
even. Therefore both full columns H_i^D,H_i^N of S.md are odd. In
the named whole-wall Cauchy space the exact equation is

    𝒞_η(U)=∑_i α_i(H_i^D,H_i^N)+𝒞_η(v_e),
    P_ev 𝒞_η(U)=P_ev 𝒞_η(v_e).                             (4.6)

Off-diagonal B destroys most rotational symmetry; (4.1)–(4.6) still
hold on the full H¹ space. They retain every azimuthal channel. The
projection is an exact observable of the one original field, not
an additional incident experiment or a finite angular truncation.

## 5. Uniform limit of the full complement, including outer Cauchy traces

Let v_e^0 denote V_e on B_T\cl B_L, extended by zero throughout B_L.
It is in W₀ and hence in every W_ε. For EVERY ||B||≤b_*, it solves
the limiting restricted equation on W₀: the cavity block is zero,
the exterior coefficients are unchanged, and the load acts only at
S_T. Uniqueness of the W₀ inverse identifies it as the only solution.

We claim

    sup_{||B||≤b_*,e∈S²}||v_{ε,B,e}-v_e^0||_H →0.           (5.1)

To prove the full uniform claim, take arbitrary sequences ε_n→0,
B_n in the closed matrix ball, and e_n∈S². Pass to B_n→B_∞,
e_n→e_∞. Uniform inverse bounds give a weakly convergent subsequence
of v_n. The weak membership argument of §3 and fixed W₀ tests identify
its limit with v^0_{e_∞}. Set z_n=v_n-v^0_{e_∞}; it belongs to W_{ε_n}
and tends weakly to zero. Test its exact equation with conj(z_n):

    a_{B_n}(z_n,z_n)
      =F_{e_n}(conj(z_n))-a_{B_n}(v^0_{e_∞},z_n) →0.

The convergence follows from norm continuity of the plane load and of
a_B and the weak convergence. Norm continuity of the compact family
K_B gives K_{B_n}(z_n,z_n)→0; uniform coercivity then gives strong
H convergence. The reference fields v_e^0 depend continuously on e
by the fixed exterior inverse (or their complete series), so (5.1)
follows by contradiction. This argument is valid for all B in one
fixed ball; it does not assume B=O(g_ε) or even B→0.

All candidate walls lie strictly inside the fixed fluid annulus

    A_out={ρ-a<|x|<ρ+a}⊂{r>L}.

On a slightly larger fixed annulus outside L, v_{ε,B,e}-V_e is a
homogeneous Helmholtz solution, since the lift volume forces lie
inside L. Iterated interior estimates therefore promote (5.1) to
every finite Sobolev norm on A_out. Trace and normal-trace maps to
Σ_η, pulled back by Ψ_η, have uniform bounds for |η|≤η₀ because
this is a compact smooth family with a fixed two-sided collar.
It follows that

    τ(ε):=sup_{0<t≤ε,||B||≤b_*,e∈S²,|η|≤η₀}
       ||𝒞_η(v_{t,B,e}-V_e)||_{H^{1/2}×H^{-1/2}} →0.        (5.2)

This is a proved whole-wall error modulus. No rate is claimed.
Unlike a normalized total-field limit, (5.2) controls the absolute
complement error. Equation (4.6) removes the entire possibly unbounded
resonant term without multiplying any o(1) by ||α||.

## 6. The actual enclosing-wall mismatch and a strict distance bound

Angular averaging commutes with the radial Helmholtz equation outside
the filled ball. The average of its incident plane is j₀(kr),
independently of e. Its scattered average is outgoing and its total
average is zero at r=L. Hence, EXACTLY,

    (4π)^-1∫_{S²}V_e(rω)dω
      =j₀(kr)-[j₀(kL)/h₀^(1)(kL)]h₀^(1)(kr)
      =e^{-ikL} sin(k(r-L))/(kr).                           (6.1)

The last equality follows from h₀^(1)(z)=-ie^{iz}/z. In particular
the mean at r=ρ has modulus m₀=1/(kρ)>0 for every e.
Define the complete-wall functional

    m_η(u)=(4π)^-1∫_{S²}u(Ψ_η(ω))dω.

By the radial fundamental theorem of calculus, ||q||_∞=1, and the
definition of M and η₀,

    |m_η(V_e)-e^{-ikL}/(kρ)|≤|η|M≤m₀/4.                   (6.2)

Because Ψ_η is odd, m_η annihilates every odd trace. Thus (4.2),(4.5)
give m_η(U)=m_η(v_e) exactly, with the TRUE α=Z^-1b. The functional
norm of spherical mean on L²(S²) is 1/√(4π). By (5.2), choose a
positive ε_* smaller than the previous geometric and inverse thresholds
so that τ(ε_*)/√(4π)≤m₀/4. Then (6.2) gives

    |m_η(U)|≥m₀-m₀/4-m₀/4=m₀/2.                          (6.3)

This choice is uniform over the fixed B ball, all incident body
directions, and all |η|≤η₀. Cauchy--Schwarz and the chosen H^{1/2}
norm imply the three lower bounds of S.md. For the stronger distance
form, if h is ANY odd L² trace, then

    ||Tr_η v_e+h||_{H^{1/2}}
       ≥||P_ev Tr_η v_e||_{L²}≥√(4π)m₀/2,                 (6.4)

whenever the left side is finite. The complete resonant trace range is
contained in this closed odd space. Thus (6.4) is a full source-space
gap, not merely a nonzero cavity coefficient or an interior mass bound.

For the prescribed fixed physical d choose e=O^T d. Coordinate rotation
gives p_d(Ox)=p_e(x) with coefficient one. All bounds are uniform in e,
so they hold for every physical rotation O, including C050's maximizing
choice. Suppose the actual complete FF4 data of the two selected
original bodies were equal. Their strict nesting makes the exterior
of D_+ the common unbounded exterior. Rellich and unique continuation
there identify the two actual fields (also native e069ec44db95bf21,
part 1). The larger obstacle field has zero trace on its full wall.
The smaller obstacle field is smooth through a neighborhood of that
wall, because the gap is positive, so its trace must be zero there too.
This contradicts (6.3). This proves the scoped failure.

## 7. Preservation of C050's actual positive excitation mechanism

This section reconstructs the pertinent historical success to ensure the
failure is not obtained by silently disabling resonance. It supplies
no new freedom to α. At B=σI the form, domain and moment frame commute
with signed coordinate permutations. The matrix Z commutes with the
ordinary vector representation, hence is z_ε(σ)I: sign flips eliminate
off-diagonal entries and permutations equalize the diagonal entries.

For ε_n→0 and σ_n→σ in a small fixed interval, the unique lifts tend
strongly in H to φ_j. Indeed the weak limit is determined by its
moments and the W₀ equation, since on the cavity

    ℬ_{σI}(φ_i,t)=k²[(1+σ)-(1+σ)³]ℓ_i(t),  t∈V₀.

Subtract φ_i, test the complement equation by the conjugate difference,
and apply the same compactness/coercivity argument as §5. The limiting
scalar z is k²[(1+σ)-(1+σ)³], uniformly on a small compact σ interval
by a subsequence argument. The real part has opposite endpoint signs
and its only limiting zero is zero. Continuity therefore gives
σ_ε→0 with Re z_ε(σ_ε)=0. Write B_ε^0=σ_ε I and

    Z(ε,B_ε^0)=-ig_εI.

The complete Gram (4.4) makes g_ε≥0. If g_ε=0, Z=0 contradicts
the finite-ε outgoing uniqueness argument after (4.2). Thus g_ε>0.
Strong lift convergence and the bounded full far-field map give
g_ε→0 and ∫f_i^0 conj(f_j^0)=g_εδ_ij/k. In particular

    ∫_{S²}|b^0(e)|²dω=48π²g_ε/k,
    max_e|b^0(e)|≥sqrt(12πg_ε/k).                           (7.1)

This is the original plane's linked evaluation vector, not a chosen
cavity source. Pick a maximizing direction e_ε.

We also need strong lift convergence along arbitrary B_n→0, not only
scalar B_n. The bounded lifts have a weak limit in V₀ with moment vector
the i-th coordinate vector. Fixed W₀ tests and coefficient convergence
make its complement equation the one at B=0; its unique solution with
those moments is φ_i. For z_n=w_i-φ_i∈W_{ε_n},
a_{B_n}(z_n,z_n)=-a_{B_n}(φ_i,z_n)→0. Compactness of K_{B_n} and
coercivity upgrade this to strong H convergence. Thus the assertion
holds for every joint sequence ε_n→0,B_n→0.

Differentiating Z and using the zero derivative moments removes both
lift-derivative terms. At ε→0,B→0 the remaining metric derivative
can be integrated by parts. For V(x)=χ(r)Hx the differentiated
integrand is the divergence of

    V(∇u·∇v-k²uv)-(V·∇u)∇v-(V·∇v)∇u.

Its boundary flux on S_R, where u=v=0, is
-(V·ν)∂_νu∂_νv. The normal derivatives are βω_i with
β=ckj₁'(kR)≠0. Using

    ∫ω_iω_jω_hω_l=(4π/15)
       (δ_ijδ_hl+δ_ihδ_jl+δ_ilδ_jh)

and the scalar derivative -2k²I, one obtains the full six-real-parameter
derivative

    D_B Re Z[H]→L(H)=-(2k²/5)(2H+tr(H)I),
    L^-1(Y)=-(5/(4k²))Y+tr(Y)I/(4k²).                     (7.2)

The differentiated complement inverse gives a uniform second derivative
bound. Therefore L_ε=D_B Re Z at B_ε^0 is invertible with uniformly
bounded inverse for small ε.

For any nonzero b^0 choose a scalar phase so its real and imaginary
parts are orthogonal, writing b'=av+icq with v,q orthonormal real
vectors and a≥c≥0. When c=0 take any unit q perpendicular to v.
Let t be perpendicular to both and H_ε=vt^T+tv^T. Its eigenvalues
are -1,0,1, and direct multiplication gives

    (H_ε-iI)^-1 b'=(a/2)t-cq+i(a/2)v.                     (7.3)

The two real columns on the right are orthogonal and each has length
at least |b^0|/(2sqrt2). Their combined norm is between
|b^0|/sqrt2 and |b^0|. Rotating back the scalar phase preserves the
two singular values.

Write Re Z(B_ε^0+Δ)=L_εΔ+R_ε(Δ), with
|R_ε(Δ)|≤C|Δ|² and |DR_ε(Δ)|≤C|Δ|. On a sufficiently large fixed
multiple of the radius g_ε ball, the map
Δ↦L_ε^-1(g_εH_ε-R_ε(Δ)) is an invariant contraction. It yields
real symmetric Δ=O(g_ε) and Re Z=g_εH_ε. The full lift far fields
change in both C⁰ and L² by O(g_ε). Their base L² norms are
sqrt(g_ε/k); hence their ACTUAL Gram changes by O(g_ε^{3/2})
and (4.4) gives

    Z=g_ε[H_ε-iI+O(sqrt(g_ε))],
    b(e_ε)=b^0(e_ε)+O(g_ε).

Neumann inversion, ||(H_ε-iI)^-1||≤1, and (7.1) now give

    α=g_ε^-1(H_ε-iI)^-1 b^0 + error,
    |error|≤C(|b^0|/sqrt(g_ε)+1)=o(|b^0|/g_ε).

Consequently ||α||→∞ and the least singular value of
[Re(α/||α||),Im(α/||α||)] is at least 1/8 for small ε. Rotating
with O_εe_ε=d preserves the SAME fixed original plane. Normalized
full-field convergence follows from the strong lifts and bounded v_e.
These are exactly the historical positive mechanisms; no new phase
control claim is made. All their shapes are in the family excluded
by §6. The large, two-phase odd response is physically real, but it
cannot cancel the surviving even load on the selected complete wall.

## 8. Endpoint audit, precise failure scope, and next mathematical need

C049 uses an inner ball plus a separated screen. Its actual plane
excitation is valid, but that union is not one CB material/boundary.
Its old complete-wall exclusion concerns an INTERNAL radial graph
near the first subshell node and a full second-eigenvalue gap. This
packet does not reuse that target or attach a common shield to both
original candidates.

C050's original internal affine target lies inside the fluid cavity.
Its selected matrix tuning splits the closed target cluster on the
g_ε scale; the full k² kernel there has dimension at most one.
The separately reviewed Extension E excludes every small affine
internal target for an arbitrary disjoint connected-exterior obstacle,
including all multiplicities. Those precise conclusions were read
with their carrying arguments and original correct/zero-gap receipts.
They do not cover our enclosing K_η: it contains the screen, and for
η≠0 is nonellipsoidal. Conversely our outer-wall estimate does not
strengthen either historical internal-wall theorem to general targets.

The present failure includes all six real B controls in a fixed ball,
all orientations, and positive apertures tending to zero. Its reason
is not an order-one source gap inherited by regular continuity of
the total field: that total field can diverge in H¹. It is the exact
annihilation (4.5) of every singular column by one physical symmetry
projection, followed by the independently proved uniform complement
limit and the explicit full-wall mean (6.1).

The proof requires central inversion for both the pocket and target.
It does not bound what an inversion-breaking deformation can do when
its even trace leakage is multiplied by a large α. Nor does it treat
a cavity whose complete k² kernel contains an even mode. A different
construction must pay one of those actual source channels, together
with its full complement inverse and complete outer trace equations.
For a small inversion-breaking parameter δ, a bound merely of the
form ||P_ev H^D||≤Cδ would leave Cδ||α|| uncontrolled; it cannot be
declared negligible or freely adjustable. The same whole-wall data
and the linked equation Zα=b must be retained in any proposed repair.

No equal-order L² right inverse, analytic-width iteration, extra
incident column, fictitious pressure, common exposed wall, or deleted
fluid enters the proof. The lower bound is in a whole-wall space;
there is no claimed quantitative lower bound on ||F_{D_-}-F_{D_+}||.
This completes one substantive scoped failure. General original N,
X, CB and SC remain unresolved.
