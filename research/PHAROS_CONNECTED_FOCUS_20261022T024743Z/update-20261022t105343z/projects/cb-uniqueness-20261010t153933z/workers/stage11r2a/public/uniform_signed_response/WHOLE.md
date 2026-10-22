# Uniform signed response on an independently specified actual shape neighborhood

Worker stage11r2a, continuation R2A14. Execution backend: PHAROS.
AUTHOR_UNVERIFIED. This is one integrated candidate; no gate is assigned.
The frozen R2A13 and N37 packets are credited as strategies, not accepted
predecessors. The new uniform estimates are proved in P.md.

## Physical data and domains, specified before the realization

Fix k>0 and d in S², and keep p(x)=exp(ik d·x), with coefficient one.
A legal CB material is a nonempty bounded path-connected open subset of
R³, with connected compact C∞ embedded one-sided complete boundary and
connected complete own exterior. Fix ONE finite actual legal material
D_* and one transverse zero x_* of its actual material-normal conormal
q_*=∂νU_*, where U_*=p+s_* is its sound-soft total field. Such a fixed
body exists by fact_id 710f3a7e2925744b, parts B/E. In that fact the
actual conormal is called g; it is not that fact's adjoint q. Fix its
small parameters, including the strictly positive channel width, once.
There is no uniformity as these construction parameters degenerate.

Put Γ_*=∂D_*. Choose a smooth reference inverse coordinate
κ_*: {|z|<R_3}→Γ_* with q_*(κ_*(z))=z=z_1+i z_2 and κ_*(0)=x_*.
Choose 0<R_2<R_3, and radii

    0<a<a0<a1<b1<b0<b<R_2.

All closed disks used below have a strict margin inside the next larger
disk. Put A={a<|z|<b}, A0={a0<|z|<b0}, and
A1={a1≤|z|≤b1}. Choose a smooth nonnegative radial χ compactly
supported in (a,b) and equal to one near [a0,b0]. These are fixed
coordinate domains, not sets selected by the subsequent construction.
Write κ_*^*dS_*=μ_*(z) dz_1 dz_2, with μ_*>0.

Fix a legal CB observer B with closure(D_*) compactly contained in B
and connected shell B\closure(D_*). Put
γ_*=dist(closure(D_*),∂B)>0. Fix a complete smooth outward offset
Γ^dagger of Γ_* inside B. Choose a two-sided reference deformation
tube strictly inside Γ^dagger and a smaller positive tubular radius.
Fix a compact real collar K of the ENTIRE ∂B, outside Γ^dagger, and
η>0 with dist(K,Γ^dagger)>2η, with a strict remaining margin.
Fix σ>0 and the compact complex observation sets

    Q_σ={ζ∈C³: ζ·ζ=1, |Im ζ|≤σ},
    K_η^C={x+i y: x∈K, |y|≤η}.

The complex dot is bilinear. For an outgoing field v define

    ||v||_X=sup_(Q_σ)|F_v|+sup_(K_η^C)|v|,
    v(Rω)=exp(ikR)F_v(ω)/(4πR)+O(R^-2).

The second term is the holomorphic outgoing representation across a
fixed source-free region. A slightly smaller real collar is used for
Cauchy derivative estimates. The observer, these domains, and X do not
move. X controls both complete ∂B traces in every fixed spatial C^j norm.

Here is a conservative FINITE regularity budget. Fix a requested
integer m≥0. Let R_src be a fixed finite derivative count sufficient
for the order-minus-one localized oscillatory estimate in original
C127 candidate002 P §4, including its symbol/amplitude/phase/test
seminorms. That source leaves this count implicit. It is the sole
unnumbered source count below, independent of bodies and targets.
Set

    M=max{m,6},       Q=2M+3,       L=M+3,
    R=max{8,R_src},   T=M+2R+16,    S=12T+100.             (D1)

The large integers T,S are sufficient, not optimal. P §§1–3 gives the
finite derivative ledger; no hidden derivatives of a target above T
or of a base above S enter the uniform constants.

Use the fixed reference normal extension

    Ψ_f(y+sν_*(y))=y+[s+β(s)f(y)]ν_*(y)

in the reference tube and the identity elsewhere, with one fixed smooth
cutoff β=1 near zero. Let ι_f=Ψ_f|Γ_* and D_f=Ψ_f(D_*). For one
δ>0 chosen from the fixed reference data and (D1), define

    B_S(δ)={f∈C∞(Γ_*;R): ||f||_(C^S(Γ_*))<δ}.           (D2)

This is a full relative finite-regularity neighborhood among smooth
normal graphs. It is not the image of any realization map. All its
bodies are legal, lie inside Γ^dagger, have gap at least 3γ_*/4, and
have reach at least 2r0 for a fixed r0>0. Their complete forward
inverse is uniformly bounded, as proved from the reference inverse.

For f∈B_S(δ), let U_f be the actual same-p total field, ν_f its
material normal, q_f=∂ν_f U_f, H_f=div_Γf ν_f, and E_f,Λ_f the
complete outgoing exterior Dirichlet solution and material-normal DtN.
Define on the reference disk

    F_f(z)=q_f(ι_f(κ_*(z))),
    κ_f(z)=ι_f(κ_*(F_f^-1(z))),       |z|<R_2.           (D3)

After choosing δ sufficiently small, F_f^-1 in (D3) is the unique
inverse taking values in the reference disk. In particular
q_f(κ_f(z))=z exactly. Write κ_f^*dS_f=μ_f(z) dz_1 dz_2.
The positive metrics, μ_f, their inverses, and the needed derivatives
are uniformly bounded. On closure(A), |q_f|≥a and

    J_f=Im(conjugate(q_f)∇_Γf q_f),     |J_f|≥c_J>0.    (D4)

The chart has one transverse actual zero at κ_f(0); no assertion about
all zeros on the complete wall is made.

For a prescribed finite R0>0, the target domain is the independently
specified symmetric ball

    R_T(R0)={rhat∈C∞_c({|z|<R_2};R):
       supp(rhat)⊂A1, ∫rhat μ_* dz_1 dz_2=0,
       ||rhat||_C^T≤R0}.                                (D5)

Its transport to the actual wall is the AREA-DENSITY transport

    r_f(κ_f(z))=(μ_*(z)/μ_f(z))rhat(z),                 (D6)

extended by zero. Thus supp(r_f)⊂κ_f(A1) and ∫Γf r_f dS_f=0
exactly. The finite C^T norms in (D5) and the corresponding transported
norms are uniformly equivalent. In particular this covers a full
bounded functional ball in a zero-actual-area-mean annular class.
Plain scalar composition without the density factor is not used.

## Candidate uniform realization

There exist a fixed finite number P of carriers, fixed real covectors
ξ_1,…,ξ_P in the z-plane with fixed positive rescalings, a number
λ≥1, constants C,A_0,…,A_M, and ε0>0, depending only on the fixed data,
m,R_src,R0, with the following properties for ALL f∈B_S(δ),
rhat∈R_T(R0), and 0<ε≤ε0.

On each actual annulus set φ_(f,j)(κ_f(z))=ξ_j·z. There are real
amplitudes a_(f,rhat,j), smoothly supported inside κ_f(A), with
uniform C^T bounds. They are chosen by the explicit finite positive
coefficient formula in P §4, continuously in (f,rhat). Their tensor
identity is

    Σ_j a_j² |∇φ_j|^-1(I-e_j⊗e_j)
         =λ K_(0,f)+L_(f,rhat),                         (R1)
    e_j=∇φ_j/|∇φ_j|,
    div_Γf(K_(0,f)J_f)=0,
    div_Γf(L_(f,rhat)J_f)=r_f.

K_(0,f) is positive semidefinite, smooth and compactly supported in
κ_f(A), and positive definite on κ_f(A0). The same λ K_(0,f) works
for the entire signed target ball. The finite covectors are chosen
before f,rhat,ε, and every individual and mixed phase satisfies a
common noncritical lower bound on its relevant supports:

    |∇φ_j|≥c_φ,     |∇(φ_i±φ_j)|≥c_mix   (i≠j).        (R2)

Use the REAL carrier frequency and amplitude

    τ(ε)=ε^(-1/Q),       t(ε)=sqrt(ε τ(ε)),
    h=Σ_j a_j cos(τφ_j),
    g=H_f h²+2h Re[Λ_f(q_f h)/q_f],
    ρ_(ε,f,rhat)=t h+(t²/2)g.                           (R3)

There is no integer or periodic-angle condition on φ_j: each is a
single-valued linear function of the real coordinates of q_f.
All quotients occur on a fixed nonzero-q neighborhood of the support
and extend by zero after multiplication by h. In particular no division
is performed at the actual zero. g is the ONE TOTAL compensator of h.

The whole normal graph of ρ over Γ_f bounds a finite C∞ legal
material D_(ε,f,rhat), with the SAME coefficient-one plane. It is the
image of the entire D_f by a smooth ambient isotopy supported inside
Γ^dagger and fixing B. Material, entire boundary, own exterior, and
the shell in B retain their connectedness and topology. Uniformly,

    gap(D_(ε,f,rhat),∂B)≥γ_*/2,     reach(∂D_(ε,f,rhat))≥r0,

    ||U_(D_(ε,f,rhat))-U_f
              -ε(i/4)E_f[r_f/conjugate(q_f)]||_X
                            ≤C ε^(1+1/Q),              (R4)

    ||ρ_(ε,f,rhat)||_(C^j(Γ_f))
                   ≤A_j ε^((M-j+1)/Q),   0≤j≤M.        (R5)

The same estimates hold after pulling graph functions to Γ_* by ι_f,
with adjusted uniform constants. Taking rhat and -rhat gives BOTH
signs individually as increments from U_f. No subtraction of two
physical responses is used as a physical signed control.
If rhat≠0, the limiting direction is nonzero by complete outgoing
injectivity. No uniform lower response norm is asserted on (D5), which
contains zero and directions with arbitrarily small observation norm.
The target-radius dependence can be bounded explicitly:
λ=1+C_bal R0, C=C_* λ^(3/2), and A_j=C_(j,*)sqrt(λ)
are sufficient, after including
ε0≤λ^(-Q/(2(M-2))) among the geometric thresholds.
The starred constants and C_bal depend on the fixed reference data
and finite orders, not on R0 or on a particular target.

## Exact continuity range

Set ρ_(0,f,rhat)=0. The selection (R3), pulled to Γ_*, is jointly
continuous into C^M for

    [0,ε0] × B_S(δ) × R_T(R0)

using C^S and C^T on the latter factors. For each fixed smooth f,rhat
it is smooth in ε>0. At zero it satisfies the uniform anchored bounds
(R5). For any fixed f,rhat, and uniformly over their entire domains,
one also has the pairwise estimates

    ||ρ_(ε,f,rhat)-ρ_(ε',f,rhat)||_C^j
       ≤C_j |ε-ε'|^((M-j+1)/(Q+1)),  0≤j≤M.            (R6)

At a fixed f, target dependence is uniformly Lipschitz:

    ||ρ_(ε,f,rhat)-ρ_(ε,f,shat)||_C^j
       ≤C_j ε^((M-j+1)/Q)||rhat-shat||_C^T.             (R7)

The realized full X increments are jointly continuous as well.
No derivative at ε=0 is claimed. This continuous choice is obtained
by proving the same estimates for every real τ≥1; it does not
interpolate two uncompensated physical fields at integer switches.

## Actual zero and transport at the next body; derivative loss

Let Θ be the ambient map realizing ρ, and put D'=Θ(D_f).
On the fixed disk the actual scalar pullback obeys

    ||q_(D')∘Θ∘κ_f-z||_C^1
                     ≤C ε^((M-5)/Q).                  (R8)

It has a unique transverse zero near z=0, displaced by at most the
right side. The chart with q_(D')=z persists on a slightly smaller
fixed disk still containing closure(A), with uniform first-order
invertibility and the same positive q/J margins there. If κ' is that
chart and κ'^*dS'=μ' dz_1 dz_2, the exact next-base transport is

    r'(κ'(z))=(μ_f(z)/μ'(z))r_f(κ_f(z))
             =(μ_*(z)/μ'(z))rhat(z).                   (R9)

It preserves the same support labels and zero actual area mean.
This transports the chosen class, not an arbitrary physical residual.

There is an explicit regularity LOSS in this one-step theorem:
inputs use C^S/C^T, while the uniformly small output is in C^M.
The new body always remains in a fixed independently specified C^6
shape neighborhood, with the stated inverse, zero, gap and reach
margins. The theorem DOES NOT assert that it remains in B_S(δ).
To apply the same high-order uniform constants at a later step, that
later actual base must again satisfy (D2), and its target must satisfy
(D5). No invariance of that high-order ball, cumulative iteration, or
C∞ limiting wall follows from (R5) or (R8). One may request any larger
finite m in advance, obtaining the corresponding larger T,S; this is
not a same-norm iteration theorem.
Indeed P §10 proves that, at the fixed reference base and a fixed
allowed target (even zero), this schedule has C^j graph norm bounded
below by c_j ε^((M+1-j)/Q) for every fixed j≥1 and all sufficiently
small ε. Its C^S norm diverges. Thus invariance
of (D2) is false for this particular selection, not merely omitted.

There is no target matching, closed-range result, full physical inverse,
second zero wall, or equal-FF4 pair. Fact_id c9b870abbc056ca4 still
excludes an automatic exact-root conclusion when B is a sphere or in
its stated strong analytic neighborhood. The original CB problem
remains open. This candidate's complete new proof has not been gated.
# Complete author proof of the uniform realization

R2A14; execution_backend: PHAROS; AUTHOR_UNVERIFIED. All notation is
defined in S.md. This is one proof, not a chain of unverified lemmas
used as accepted predecessors. Native facts used are
710f3a7e2925744b (fixed actual transverse-zero existence),
9c6765dbbdd8695f Part II (actual C^6→C^1 conormal map), and
c9b870abbc056ca4 (endpoint restriction only).

Historical C127 candidate002, P §§1–5,7, supplies the reviewed
fixed-body analytic framework and its stated classical oscillatory
rule. N37 supplies the strategy for the annular lift and finite
covariance; R2A13 supplies the prescribed-scale strategy. Their new
claims are not premises here: the carrying construction and estimates
needed for this enlarged assertion are given below. The new work is
uniformity on the independent infinite-dimensional domains, the finite
derivative accounting, actual transport, and continuous realization.

## 1. One actual neighborhood, complete inverse, and uniform Taylor ball

Fix the body from native 710 only AFTER its finite positive construction
parameters have been selected. On a sufficiently small reference tube,
the map Ψ_f in (D2) has derivative within 1/4 of the identity when
||f||_C^1 is small. Indeed the tube-coordinate formula and the fixed
cutoff give ||Ψ_f-I||_C^j≤C_j||f||_C^j for every fixed finite j.
Its compactly supported displacement is globally Lipschitz with
constant less than one. For a prescribed image x', solving
x=x'-(Ψ_f(x)-x) by contraction gives a global inverse. The paths Ψ_(sf),
0≤s≤1, give an ambient isotopy. All three CB connectedness conditions
are preserved because entire sets, not pieces of walls, are mapped.
The map is identity near B, Γ^dagger, and a large enclosing sphere
S_out. Thus it also maps the complete connected shell in B to the
new complete connected shell.

Choose a fixed outer sphere enclosing B. On
Ω_*=B_out\closure(D_*), let V consist of H^1 functions with zero
inner trace, using the full H^1 norm. With
F_f=DΨ_f, Jvol_f=det F_f, and C_f=Jvol_f F_f^-1 F_f^-T, the actual
pulled total field solves

    A_f u_f=ell_p,
    A_f[u,v]=∫Ω* C_f∇u·∇bar(v)-k²∫Ω* Jvol_f u bar(v)
                    -<Λ_out Tr u,Tr bar(v)>,
    ell_p(v)=< (∂n-Λ_out)p,Tr bar(v)>.                 (1.1)

Here the pairing before the displayed conjugation is bilinear, and
Λ_out is the full outgoing sphere DtN. There is no finite modal
projection. The complete mass and metric coefficients both remain.
ell_p is fixed: every ambient map is identity near the outer sphere.

For completeness A_0 is an isomorphism. The form with mass +1 and
the Laplace exterior sphere DtN is coercive. Its difference from A_0
is compact: the volume term uses H^1→L^2 compactness, and the
Helmholtz-minus-Laplace sphere DtN has order below one. The complete
spherical outgoing construction gives this latter assertion, without
removing any mode. A kernel vector extends to a complete outgoing
homogeneous exterior Dirichlet solution. The imaginary Green identity
annihilates its FF4 far field; Rellich uniqueness and continuation in
the connected own exterior force zero. Fredholm index zero gives a
finite M0=||A_0^-1||.

Matrix differentiation gives

    ||A_f-A_0||_(V→V*)≤C_A||f||_C^1.                 (1.2)

Take δ so M0 C_A δ<1/4. Then ||A_f^-1||≤2M0 for every base in (D2).
This is a proved FORWARD inverse bound, not an assumed shape inverse.
It excludes no interior Dirichlet resonance.

There is a common physical normal tube for all these bases. To verify
this with the needed strength, in reference normal coordinates write
the pulled outward normal of the graph as

    n_f=[ν_*-(I+f dν_*)^-T∇f]/
                    sqrt(1+|(I+f dν_*)^-T∇f|²).

It obeys ||n_f-ν_*||_C^1≤C||f||_C^2. Choose r0 so the reference
normal tube on |s|<8r0 is embedded and lies inside Γ^dagger.
Extend the displacement fν_*+s(n_f-ν_*) by a fixed cutoff in s.
It has small C^1 norm for small C^2 f, so its ambient addition to
identity is a global diffeomorphism by the same contraction argument.
On |s|≤2r0 it maps y+sν_* to y+fν_*+s n_f. Hence the actual normal
tubes are embedded there. A nearest point on a compact smooth surface
has a normal difference vector; two nearest points within 2r0 would
contradict tube injectivity. Therefore reach(Γ_f)≥2r0.
Take δ also so every base has gap at least 3γ_*/4.

For each base extend a graph ρ by its physical normal tube and a
fixed-width cutoff, obtaining Θ_(f,ρ). Tube coordinates, their
inverses, normals and the needed finite derivatives have uniform
bounds on (D2). In particular

    ||Θ_(f,ρ)-I||_C^1≤C||ρ||_C^1,
    ||Θ_(f,ρ)-I||_C^6≤C||ρ||_C^6.                  (1.3)

The second estimate uses the uniform higher base bounds, not C^2
control alone. Pull the combined map Θ_(f,ρ)∘Ψ_f to Ω_* in (1.1).
For ||ρ||_C^1<a_T with one a_T>0, its complexified coefficient
operator is within a fixed Neumann radius of A_f. Its inverse norm is
at most 4M0. The coefficient expressions are analytic in the complex
graph displacement; the transpose is not conjugated in this analytic
extension. The real restriction is exactly the physical problem.

The representation on fixed Γ^dagger bounds both components of X by
the H^1 solution norm. For complex observations the squared distance
to its source points has positive real part, from the fixed clearance
>2η. The principal square root in the outgoing fundamental solution
therefore has one holomorphic branch on a common neighborhood.
The full far-field representation on S_out is bounded on Q_σ because
exp(-ikζ·x) and its fixed source derivatives are uniformly bounded
there. Thus the analytic observation increment O_f(ρ)=U_(ΘDf)-U_f
has uniform bounds

    ||DO_f(0)ρ||_X≤B1||ρ||_C^1,
    ||D²O_f(0)[ρ,ψ]||_X≤B2||ρ||_C^1||ψ||_C^1,
    ||O_f(ρ)-DO_f(0)ρ-D²O_f(0)[ρ,ρ]/2||_X
                                      ≤B3||ρ||_C^1³.        (1.4)

Cauchy estimates in the graph ball give these constants uniformly
in f. Nothing is inferred from small far fields to near fields.

## 2. Finite regularity of actual sources, charts and complete kernels

We record why the uniform constants here require only finite norms.
This extends the finite-order argument in native 9c Part II; its
extension from order four to any of the finitely many orders used
below is carried out here for an entire bounded displacement ball.

On fixed flattened wall collars the coefficients in (1.1) are
uniformly elliptic, and their W^(s-1,infinity) norms are bounded by
the C^s norm of Ψ_f. For any fixed integer s≥2 the local Dirichlet
estimate on two nested collars is

    ||w||_H^s(smaller)≤C_s[
        ||div(C_f∇w)+k²Jvol_f w||_H^(s-2)(larger)
        +||w||_H^1(Ω*)],       w|Γ*=0.                (2.1)

The constant depends on the fixed charts, their strict separations,
the ellipticity lower bound, and coefficients through s-1.
Here is the derivative induction underlying that dependence.
Tangential difference quotients preserve the zero flat-boundary trace.
Testing against the opposite quotient gives an elliptic estimate for
the tangential derivative's first gradient; product-rule commutators
use only the stated coefficient derivatives and already controlled
derivatives of w. The strong equation, whose normal-normal coefficient
is bounded below, recovers the missing second normal derivative.
Repeat with tangential derivatives through s-2, then differentiate
the solved normal-normal equation to recover the remaining derivatives
with more normal indices. At the last stage coefficients are
differentiated at most s-1 times and forcing at most s-2 times.
Successively smaller cutoffs leave the original H^1 term. A finite
chart cover gives (2.1). This argument applies to weak solutions by
passing from difference quotients, so it does not assume the claimed
regularity in advance.

Apply (2.1) to u_f, whose local forcing is zero and whose global H^1
norm is bounded by (1.1). For a difference u_f-u_e the local forcing
is -(L_f-L_e)u_e. Leibniz gives its H^(s-2) norm bounded by
C||f-e||_C^(s+1)||u_e||_H^s on a larger collar. The latter norm was
just bounded uniformly. The resolvent identity controls the global
H^1 difference. With nested collars this proves the corresponding
uniform difference estimate. In particular, for 0≤ell≤S-4,

    ||q_f∘ι_f||_C^ell≤C_ell,
    ||q_f∘ι_f-q_e∘ι_e||_C^ell
                         ≤C_ell||f-e||_C^(ell+4).       (2.2)

To check the trace and normal in this assertion, set s=ell+3.
The normal trace of an H^s field is H^(ell+3/2) on the
two-dimensional wall, which embeds into C^ell. The exact physical
factor is

    q_f∘ι_f=|DΨ_f^-T ν_*| ∂ν_* u_f.                    (2.3)

It follows from zero tangential gradient of u_f and the transformed
unit normal. The finite multiplier norms in (2.3) are covered by
C^(ell+4). No surface Jacobian is inserted into this scalar trace.
This also reproduces the C^6→C^1 assertion used from native 9c.

Choose δ so F_f on the reference disk is within a small fixed
C^1 distance of the identity, using (2.2). For each |z|≤R_2,
the map w↦z-(F_f(w)-w) is a contraction on a fixed larger closed
disk inside {|w|<R_3}; the C^0 margin makes it map that disk into
itself. Its unique fixed point is F_f^-1(z). Derivative inversion
gives a uniformly invertible DF_f there. Differentiating
F_f(F_f^-1(z))=z finitely many times proves uniform inverse-chart
bounds through S-4, and continuity at the lower orders needed below.
Consequently κ_f is uniformly bounded in C^(S-4); its metric and
μ_f are bounded through S-5, with inverse-metric and density lower
bounds. Since q_f=z on this chart,

    J_f^flat=z_1 dz_2-z_2 dz_1=R² dθ.                (2.4)

Metric equivalence on closure(A) proves (D4). The zero at z=0 is
actual and transverse for every f in the independently chosen ball.

The same estimates apply to full outgoing solutions with supplied
smooth Dirichlet data. Subtract a fixed-chart Sobolev lifting of that
trace, apply the inverse to the residual H^-1 forcing, and apply
(2.1) near the wall. Interpolation between successive integer bounds
gives, at every order used here, the uniform complete maps

    Λ_f:H^(j+3)(Γ_f)→H^(j+2)(Γ_f),      0≤j≤M.       (2.5)

For the finite auxiliary orders in §3 the identical argument is
used with those orders in place of j. Negative orders follow by
bilinear reciprocity and duality. The constants use only the
bounded finite geometry and the already proved forward inverse.
Differences of the lifted equations give continuity in f at these
orders. No uncontrolled high-order norm of a particular smooth base
is used.

Finally the complete kernels of E_f for K_η^C and of its FF4 map for
Q_σ have uniform source derivatives through all the FINITE orders
needed in this proof. One can see this without an analytic wall.
For a real observation outside Γ^dagger use the complete Green
solution with boundary data equal to the fundamental solution; its
normal trace is the Poisson kernel. For a complex observation continue
that boundary datum on the previously specified holomorphic branch.
Its boundary derivatives are uniformly bounded because of the
strict complex clearance. For far fields the corresponding datum is
exp(-ikζ·x), with ζ in the compact Q_σ. These are mathematical tests
used to express kernels, not changes in the physical incident plane.
The lifting, uniform inverse and (2.1) give the uniform kernel
derivatives and their continuity in f. The largest source order
needed below is finite and below 6T+50, hence is covered by (2.2)
and S=12T+100. All source-area measures are the actual ones.

## 3. Uniform finite symbol estimates: the derivative ledger

This is the step that cannot be replaced by taking a supremum of
pointwise C127 constants on a noncompact smooth family.

In a finite fixed atlas, the full single- and double-layer trace
operators satisfy the exact exterior trace identity

    S_(+,f) Λ_f=-I/2+K_(+,f).                         (3.1)

S_(+,f) has principal symbol (2|ξ|_f)^-1 and order -1;
K_(+,f) has order -1. These statements are local: no inverse of
S_(+,f), and no interior nonresonance, is assumed. The finite
uniformity required here follows by the following finite construction.

Localize the kernel at its diagonal. Write the difference of two
chart embeddings as its injective first differential times the
coordinate difference plus a Taylor remainder. Taylor-expand the
factors in exp(ik|x-y|)/|x-y|, the normal and the area density to
3T+20 orders. Integral Taylor remainders use the corresponding
finite embedding derivatives and the uniform metric lower bound.
Differentiating the resulting coefficients and remainders through
2T+16 total source/covariable orders, and doing the finite integrations
by parts defining their symbols, uses fewer than 10T+80 embedding
derivatives. One conservative allocation is two blocks of 3T+20
derivatives for the kernel expansion and finite inverse recursion,
two blocks of 2T+16 for symbol differentiation and integration by
parts, and four for normal/area factors: their sum is 10T+76.
Fixed cutoff derivatives cost constants, not extra base derivatives.
Off-diagonal kernel pieces have
the same bound directly: fixed atlas separations remain positive
under our C^1-small ambient maps. These bounds are available because
κ_f has C^(S-4) bounds and 10T+80<S-4.

The symbol inverse of S_(+,f) is constructed to this same finite
order. Its leading coefficient is 2|ξ|_f. At each later homogeneous
order, multiply by that leading inverse and subtract the already
known symbol products at that order. The composition sum at that
order has only finitely many multi-indices, whose total derivative
order is at most the order already counted. Thus the same derivative
allowance bounds every coefficient and the finite composition
remainder, uniformly in f. If P_f is this finite parametrix,

    P_f S_(+,f)=I+R_f,
    Λ_f=P_f(-I/2+K_(+,f))-R_f Λ_f.                   (3.2)

Choose the truncation deep enough within 3T+20 that R_f has order
at most -(3T+12). The last term is controlled using the complete
Λ_f, not an assumed layer inverse. In fact the dual estimate of §2
maps H^(-T-4) by Λ_f to H^(-T-5); R_f maps the latter to
H^(2T+2). This weaker smoothing bound already follows by
differentiating its kernel: the order -(3T+12) remainder has
bounded kernel derivatives through the required combined order
(T+5)+(2T+2)=3T+7, with strict integrability margin in the
two-dimensional covariable. Duality in the input variable and
the output derivatives give the asserted map.
This bounds its kernel and the required source derivatives through
T+2 in both variables, by applying it to derivatives of point masses
and using the two-dimensional Sobolev embedding. The same finite
layer estimates bound that smoothing map. All auxiliary positive
Sobolev estimates needed for the duality lie below the derivative
allowance in §2.

Consequently the real part L_f of Λ_f is an order-one operator with
principal symbol -|ξ|_f, with uniformly bounded finite symbol
seminorms required for the C127 oscillatory rule. Its remainders
after the two commutators below have uniform order-minus-two
seminorms. This conclusion uses a finite kernel expansion and a
uniform weak inverse, not C∞ compactness of the set (D2).

There is a useful direct check on the full radiative part. Bilinear
outgoing reciprocity makes Λ_f symmetric under transpose. Green's
identity on the complete own exterior, with FF4 normalization, gives

    Im∫Γf bar(v)Λ_f v
                  =k/(16π²) ∫S² |T_f v|².           (3.3)

Polarization identifies its anti-Hermitian part with
k T_f^*T_f/(16π²). Since Λ_f is transpose symmetric, this is the
entrywise imaginary part K_f in Λ_f=L_f+iK_f; both L_f and K_f
are real and symmetric. The far-field kernels of §2 therefore give
uniform finite smooth-kernel bounds for K_f. In particular we do
not discard radiation when replacing its TESTED oscillations by a
small remainder.

For clarity, R_src in (D1) is used only in the following source rule:
for an order-minus-one operator P with principal p_-1, a supported
amplitude a, and a real phase φ with |dφ| bounded below,

    P(a exp(±iτφ))
       =τ^-1 exp(±iτφ)p_-1(x,±dφ)a+O_L²(τ^-2).       (3.4)

The constant is bounded by finitely many symbol, amplitude, phase
and test seminorms, of order at most R_src after increasing this
one source integer if necessary. Original C127 §4 states exactly
this finite-seminorm dependence but does not give its numerical
index. We do not introduce another implicit derivative count.
Our T=M+2R+16 and the preceding finite symbol construction supply
all those seminorms, with spare orders for the integrations by parts
and coordinate transformations. The proof of (3.4) localizes the
oscillatory kernel near the diagonal, expands around ±τdφ, and
integrates by parts off it. Each denominator is a power of τ or
of the fixed noncritical lower bound. This proof works for EVERY
real τ≥1: it contains no use of integrality.

Here is the entire finite budget used later:

| Operation | Required finite control |
|---|---|
| Forward inverse and C^1-cubic Taylor bound | Reference inverse, C^1-small ambient coefficients |
| Reach, common tubes | C^2-small base/output, with finite higher base bounds for tube extensions |
| Actual conormal C^ell | Base C^(ell+4), by (2.1)–(2.3) |
| μ_f, J_f and tensor coefficients through T | κ_f through T+1; base C^(T+5) suffices |
| Target lift and amplitudes through T | rhat through T; no derivative gain assumed |
| Linear decay τ^-L, L=M+3 | Amplitude/test through L and phase through L+1 |
| g in C^j, j≤M | h,q through j+3 and the full map (2.5) |
| Two-commutator oscillatory remainder | R_src from (3.4); uniformly bounded symbols from (3.2) |
| Finite layer and kernel remainder bounds | Embedding through 10T+80, supplied by S-4 |
| Actual next conormal C^1 | Ambient C^6, via native 9c and (1.3) |

T≥M+4 and T≥2R_src+16. Every target order in this table is at most T.
Every base order is at most S. The constants depend on these fixed
finite bounds and the positive margins, not on unbounded remaining
derivatives of the smooth inputs. This is the promised finite
regularity uniformity; no claim of an optimal order is made.

## 4. Exact transported divergence lift and one common positive covariance

Use polar coordinates z=R exp(iθ) only to write integrals; θ is
periodic, not a globally single-valued phase. On every actual chart
dS_f=μ_f R dR dθ, and (2.4) holds. Put

    b_f=μ_f^-1 ∂θ,
    P_J=I-J_f⊗J_f/|J_f|²,
    S_(0,f)=(b_f⊗b_f)/(b_f·J_f)+P_J,
    K_(0,f)=χ² S_(0,f).                              (4.1)

Here vectors and dyads are interpreted with the actual metric.
b_f·J_f=R²/μ_f>0. For any tangent vector v,

    v·S_(0,f)v=(v·b_f)²/(b_f·J_f)+|P_Jv|².

Vanishing forces v parallel to J_f and orthogonal to b_f, hence v=0.
The fixed compact annulus and the uniform metric bounds give a
uniform positive eigenvalue for S_(0,f), including on a neighborhood
of supp χ. Also S_(0,f)J_f=b_f. Therefore

    div_Γf(K_(0,f)J_f)
      =(μ_f R)^-1 ∂θ(Rχ²)=0.                        (4.2)

All tensors extend smoothly by zero because χ is supported away
from both ends of A. The positive circulation is not asserted to
be an integral curve field of J_f.

The area-density transport simplifies the divergence solution:

    F(R,θ)=μ_f R r_f=μ_* R rhat,
    A_r(θ)=∫_(a0)^(b0) F(s,θ)ds.                    (4.3)

Thus F and A_r do not depend on the moving base. Their circle
integral is zero by (D5). Choose once η0∈C∞_c((a1,b1);R)
with ∫η0=1, and put

    B_r(θ)=∫_0^θ A_r(t)dt,
    V_r^R=(μ_f R)^-1∫_(a0)^R[F(s,θ)-η0(s)A_r(θ)]ds,
    V_r^θ=(μ_f R)^-1η0(R) B_r(θ).                  (4.4)

B_r is a smooth periodic function: equality of its endpoint values
uses precisely the zero integral, and equality of all higher jets
uses periodicity of A_r. The actual coordinate divergence gives

    div_Γf V_r=(μ_f R)^-1[
       ∂R(μ_f R V_r^R)+∂θ(μ_f R V_r^θ)]=r_f.        (4.5)

For R<a1 both components vanish. For R>b1 the radial integral is
A_r-A_r=0 and η0=0. The target is a globally smooth function
supported in the closed annulus, so its edge jets vanish. These
formulas consequently have smooth zero extensions supported in A1,
with no angular cut or boundary flux. Differentiating the finite
integrals gives

    ||V_r||_C^j≤C_j||rhat||_C^j,     0≤j≤T.         (4.6)

A radial derivative evaluates an integrand; angular derivatives
pass under the integrals. There is no loss, and no gain, of a
target derivative. The coordinate metric equivalences are uniform.

Define

    L_(f,rhat)=(V_r⊗J_f+J_f⊗V_r)/|J_f|²
                 -(V_r·J_f)J_f⊗J_f/|J_f|⁴.         (4.7)

Multiplication by J_f cancels the two parallel terms and gives V_r.
This proves its divergence equation in (R1). Its finite norms are
bounded by C_j||rhat||_C^j because |J_f| is uniformly positive on
A1. The map is real-linear in rhat and supported where χ=1.
Conversely a compactly supported divergence has zero actual area
mean; this is the sole compatibility used for this target class.

We now choose coefficients uniformly, rather than using a
target-dependent baseline size. At a point of the reference annulus,
take three unit vectors t_α with angles 0,2π/3,4π/3 in a reference
orthonormal frame. Their dyads form a basis of symmetric tangent
endomorphisms and sum to 3I/2. If v_α=S_(0,*)^(1/2)t_α, then
S_(0,*)=(2/3)Σ v_α⊗v_α. Choose constant z-covectors whose metric
gradients at this point are perpendicular to the v_α and have
length |v_α|. For such a phase ψ,

    Q_f(ψ)=|∇ψ|^-1(I-e_ψ⊗e_ψ)

equals v_α⊗v_α/|v_α|³ at the chosen reference point.
On a small z-neighborhood those three Q_* tensors remain a basis,
and S_(0,*) has strictly positive coefficients in that basis.
A finite cover of supp χ, with compactly supported squared
partition ζ_l satisfying Σ_l ζ_l²=1 there, gives finitely many
such bases and positive coefficient margins.

By (2.2)–(2.4), after a single further decrease of δ, the same
bases for the metric of EVERY f∈B_S(δ) remain invertible and
represent S_(0,f) with coefficients at least c0>0. This uses
continuity and explicit finite-dimensional inversion on the finite
cover, not compactness of the infinite-dimensional base ball.
The inverse matrices have uniform bounds. Choose ONE λ≥1 large
enough that, for every ||rhat||_C^T≤R0, adding
λ^-1 L_(f,rhat) changes each coefficient by at most c0/2.
The C^0 bound in (4.6)–(4.7) supplies this choice.
More explicitly, if C_bal is a fixed constant large enough for
these coefficient bounds and the margin c0, take
λ=1+C_bal R0. Then the normalized target rhat/λ is bounded
in C^T by a fixed constant independent even of R0.

Let c_(l,α)(f,rhat) be the coefficients of
S_(0,f)+λ^-1 L_(f,rhat) in each basis. They are at least c0/2.
They are smooth in z, continuous in f and rhat in the indicated
norms, and affine in rhat before taking square roots. Their C^T
bounds and their C^T Lipschitz constants in rhat are uniform.
The preliminary amplitudes

    sqrt(λ) χ ζ_l sqrt(c_(l,α)(f,rhat))

have C^T norms at most C sqrt(λ), with C depending only on the
fixed reference data and T. This construction factors out the fixed χ;
it never takes a square root of an arbitrary vanishing PSD tensor.
Since L is supported where χ=1, the sum of their squared Q_f
tensors is exactly λK_(0,f)+L_(f,rhat).

Enumerate all the finitely many preliminary covectors. Uniform
metric equivalence gives a positive lower and finite upper bound
for the length of each corresponding gradient on the full compact
annulus, simultaneously for every base. Rescale them successively
by fixed positive constants s_j so that the minimum length of the
j-th rescaled gradient exceeds four times the largest previous
maximum. Multiply its amplitude by sqrt(s_j), since
Q_f(s_jψ)=Q_f(ψ)/s_j. This preserves the tensor identity.
The reverse triangle inequality proves (R2), for both signs of
every pair and for every base. The phase list and all its
constants are now fixed. Its length does not grow with the target
or ε, although its envelopes retain the entire functional target.

For rhat and -rhat the same λK_(0,f), same phases and same positive
coefficient margins apply. This proves the signed covariance
assertion, including rhat=0, without subtracting physical fields.

## 5. All mixed phases and the strong full-observation limit

Suppress f,rhat in this section; all constants remain uniform on
their domains. Let τ≥1 be real and h_τ=Σ a_j cos(τφ_j). Write
q=u+i v, with u,v real, and Λ=L+iK as in §3. On real inputs,

    A_q h:=Im(bar(q)Λ(qh))=(C+Rop)h,
    C=M_u L M_v-M_v L M_u,
    Rop=M_u K M_u+M_v K M_v.                        (5.1)

C is skew-transpose on the actual real L²(dS), and Rop has the
uniform finite smooth kernel established in (3.3). The two
order-one terms in C cancel. With D=-i∂ the order-zero principal
symbol is i ξhat·J. For a real smooth b the EXACT identity is

    ∫ b h C h=(1/2)∫h P_b h,       P_b=[M_b,C],
    p_(b,-1)(x,ξ)
       =-|ξ|^-1 ∇b·(I-ξhat⊗ξhat)J.                 (5.2)

The latter is even in ξ. Derive it by differentiating i ξhat·J
in ξ in the principal commutator formula; all lower symbols
lose an additional order in this commutator. Actual area-density
corrections are included in those lower symbols. Equivalently
one can conjugate to half densities. The finite symbol estimates
of §3 and the uniform q/metric bounds pay all their seminorms.

Apply (3.4) separately to each input carrier h_j=a_j cos(τφ_j)
in the full sum Σ_(i,j)∫h_i P_b h_j. For a diagonal term its two
equal-sign products have phases ±2τφ_j and are nonstationary.
The even symbol and the two remaining products give

    ∫h_j P_b h_j
       =(1/(2τ))∫a_j² p_(b,-1)(x,dφ_j)+O_b(τ^-2).   (5.3)

For i≠j, the leading products have ALL phases
τ(±φ_i±φ_j). Every such gradient has the uniform lower bound
in (R2). One integration by parts therefore gains a factor τ^-1
in addition to the leading τ^-1. The L² remainder from (3.4),
paired with uniformly bounded h_i, is also O_b(τ^-2).
Terms from kernels off the diagonal obey the same estimate by
integration by parts in the oscillating input. There are only
finitely many pairs. Two integrations by parts in the smooth
Rop kernel likewise give O_b(τ^-2) after testing against b h.
No radiative term is set to zero before this estimate.

Combining (5.1)–(5.3), the exact tensor identity and integration by
parts on the complete supported annulus yields

    τ∫ b h_τ A_q h_τ
       =-(1/4)∫∇b·(λK0+L_r)J+O_b(τ^-1)
       =(1/4)∫b r_f+O_b(τ^-1).                     (5.4)

The first half is from transposition and the second from the real
cosine average. Complex b are handled by their real and imaginary
parts. The error is uniform on sets bounded in the finite test
seminorms specified in §3.

For later use define the complete first and compensated second
Eulerian derivatives W_τ,Z_τ by their boundary data

    W_τ=-E_f[q h_τ],
    Z_τ|Γ_f=2i h_τ A_q h_τ/bar(q).                  (5.5)

These are actual derivatives; §6 derives their physical identity.
For either full observation kernel P_f(o,y) from §2 use the tests
b_o(y)=ζ(y)P_f(o,y)/bar(q(y)), where ζ=1 on supp χ and is
supported in a slightly larger fixed nonzero-q annulus. Their finite
seminorms are uniformly bounded in f and over the ENTIRE complex
observation sets. Formula (5.4) gives

    ||τ Z_τ-(i/2)E_f[r_f/bar(q_f)]||_X≤C/τ.          (5.6)

This is a strong complete X estimate, not weak wall convergence
or a finite-angle statement.

The linear response is small at the single finite order L=M+3.
For each carrier use X_j=∇φ_j/|∇φ_j|² on its support; then
X_j exp(±iτφ_j)=±iτ exp(±iτφ_j). Integrating by parts L times
against the complete kernel replaces its amplitude P_f q_f a_j
by (X_j^*)^L(P_f q_f a_j)/(±iτ)^L, where
X_j^*a=-div_Γf(a X_j). There are no boundary terms.
The amplitude/test derivatives through L and phase derivatives
through L+1 are uniformly bounded by the ledger. Hence

    ||W_τ||_X≤C_L τ^-L.                             (5.7)

Only this finite order is used. No superalgebraic estimate uniform
in all orders, no positive lower bound, and no monotonicity of the
linear norm are needed. Every calculation in this section applies
to real τ≥1. The angle θ in §4 was used for integration, whereas
the carrier phases are single-valued linear functions of z. Thus
there is no hidden periodic gluing condition requiring an integer.

## 6. The one physical graph and its complete nonlinear remainder

For fixed τ let

    g_τ=H_f h_τ²+2h_τ Re[Λ_f(q_f h_τ)/q_f],
    ρ(t,τ)=t h_τ+t²g_τ/2.                            (6.1)

All divisions are inside the fixed nonzero-q annulus. Multiplication
by the supported h makes smooth zero extension possible even though
Λ_f(q_f h) is a function on the complete wall.

Differentiate the exact zero trace on the moving normal graph.
The full Eulerian derivatives satisfy

    W|Γ_f=-h q_f,
    Z|Γ_f=-2h∂ν_f W-h²∂ν_f²U_f-g q_f.

Zero Dirichlet trace and the Helmholtz equation give
∂ν_f² U_f=-H_f q_f. The full outgoing derivative of W is
-Λ_f(q_f h). Inserting (6.1) leaves exactly (5.5).
This is differentiation of the fixed-domain physical problem (1.1);
it does not evaluate an unknown field inside material. In particular
normal rotation, metric, mass, and actual source response have been
retained. The compensator is computed from the TOTAL h. Both Hh²
and hΛ(qh) contain every distinct-carrier product.

Uniform differentiation and (2.5) give, for 0≤j≤M,

    ||h_τ||_C^j≤C_j τ^j,
    ||g_τ||_C^j≤C_j τ^(j+3).                        (6.2)

For the second bound, a term with l derivatives on h and j-l on
Λ(qh) is bounded by
τ^l τ^(j-l+3)=τ^(j+3), using H^(j-l+3)→H^(j-l+2)→C^(j-l)
on the two-dimensional surface. The bounded H,q,1/q factors
consume only the finite derivatives in §3. Counting both factors
as τ^j would give an unnecessary incorrect loss here.

Insert (6.1) into the actual Taylor estimate (1.4). Its terms
through t² are tW_τ+t²Z_τ/2. The other Hessian terms are
t³D²O[h,g]/2 and t⁴D²O[g,g]/8. Together with the cubic remainder,

    ||O_f(ρ(t,τ))-tW_τ-t²Z_τ/2||_X
      ≤C[|t|³τ^5+|t|⁴τ^8+(|t|τ+|t|²τ^4)³]
      ≤C'|t|³τ^5,                |t|τ³≤1,          (6.3)

provided ||ρ||_C^1<a_T. Constants are uniform over bases/targets
because every norm entering (1.4) and (6.2) has been bounded on
the independent domains. This is the complete original-p nonlinear
remainder, not a fixed-frequency little-o term.

The same estimates hold for τ derivatives:

    ||∂τ h_τ||_C^j≤C_j τ^j,
    ||∂τ g_τ||_C^j≤C_j τ^(j+3).                     (6.4)

For h this follows by differentiating cos(τφ), giving the bounded
factor φ times sin(τφ). For g, differentiate its three products:
2Hh∂τh, 2∂τh Re[Λ(qh)/q], and
2h Re[Λ(q∂τh)/q]. Apply the same estimates to each. At a fixed
base, replacing h by a difference of target profiles and using
the C^T Lipschitz amplitudes of §4 similarly proves

    ||h_τ(rhat)-h_τ(shat)||_C^j
                              ≤C_j τ^j||rhat-shat||_C^T,
    ||g_τ(rhat)-g_τ(shat)||_C^j
                              ≤C_j τ^(j+3)||rhat-shat||_C^T.
                                                               (6.5)

The target ball is bounded, so these quadratic difference estimates
have uniform constants.

The dependence on its radius can also be displayed. Write
h=sqrt(λ) htilde, where htilde uses the normalized target rhat/λ.
Its C^T bounds are independent of R0. The definitions give exactly
g(h)=λ g(htilde), W(h)=sqrt(λ) W(htilde), and
Z(h,g(h))=λ Z(htilde,g(htilde)). Thus the constants in (5.7),
(5.6), and the g bound in (6.2) may be taken respectively as
C sqrt(λ), C λ, and C_j λ. Applying (6.3) with effective
amplitude t sqrt(λ) gives a remainder
C λ^(3/2)|t|³τ^5 under the slightly stronger sufficient condition
t sqrt(λ) τ³≤1. All constants C here are independent of the
particular target and of R0 after this displayed λ factor.

## 7. Prescribed amplitude, uniform geometry, and the actual two signs

Choose τ=ε^-1/Q and t=sqrt(ετ)=ε^((M+1)/Q). The covariance
normalization is EXACT: t²/τ=ε. By (5.6), (5.7), and (6.3),

    ||O_f(ρ)-ε(i/4)E_f[r_f/bar(q_f)]||_X
       ≤C[ε^(1/2)τ^(1/2-L)+ε/τ+ε^(3/2)τ^(13/2)].
                                                               (7.1)

The three powers of ε are

    1+1/Q,        1+1/Q,        1+(M-5)/Q.

Since M≥6, all are at least 1+1/Q. This proves (R4) as soon
as admissibility is paid. The geometry bound is

    ||ρ||_C^j≤C_j[tτ^j+t²τ^(j+3)]
       =C_j[ε^((M-j+1)/Q)+ε^((2M-j-1)/Q)].           (7.2)

The second exponent exceeds the first by (M-2)/Q>0.
This proves (R5). In particular tτ³=ε^((M-2)/Q)≤1 for
ε≤1. All graph norms through M tend to zero uniformly.

Choose one ε0≤1 paying the following finite list: the C^1 radius
a_T in §1; the C^1 ambient-diffeomorphism radius; the C^2 radius
giving reach at least r0 from the common 2r0 tube; displacement at
most γ_*/4; and the C^6 radius in §9 below. Each condition is of
the form C_j ε^((M-j+1)/Q)<b_j with a fixed positive b_j, so one
positive minimum of thresholds works for all inputs. If the
finite symbol estimates were stated only for τ≥τ0, also impose
ε0≤τ0^-Q. This pays the same ε,τ,t for every estimate.
One may additionally impose
sqrt(λ) ε0^((M-2)/Q)≤1. The preceding homogeneity then gives
the explicit choices C=C_* λ^(3/2) in (R4) and
A_j=C_(j,*) sqrt(λ) in (R5), with fixed starred constants.
For example the additional amplitude threshold is
ε0≤λ^(-Q/(2(M-2))). Other geometric thresholds retain their
explicit form C_(j,*)sqrt(λ) ε0^((M-j+1)/Q)<b_j.

The ambient contraction and tube argument of §1 now apply to
Θ_(f,ρ) on every base. Its displacement is supported strictly inside
Γ^dagger and fixes the observer. It maps the entire material,
boundary, own exterior, and shell in B. The new gap is at least
3γ_*/4-γ_*/4=γ_*/2, and the separate normal-tube argument gives
reach at least r0. Every individual graph is C∞ because each
supplied input is smooth and τ is finite. Finite derivative bounds
are used only for the uniform estimates, not to replace the legal
smooth class by finite-regularity obstacles.

The original load remains ell_p in (1.1), hence the physical
incident coefficient is still one. rhat may have either sign.
The same fixed positive baseline and its exact divergence-zero
property give the appropriate signed limit individually. At no
point was a difference between two deformed physical fields
declared to be one physical response from the base.

If rhat≠0, its transported datum r_f/bar(q_f) is smooth, supported
and nonzero. If its outgoing field had zero far field, Rellich
uniqueness and continuation would force that field to vanish in
the connected own exterior, contradicting its boundary datum.
Thus the leading direction is nonzero for each such input.
On the full symmetric target ball there is no common positive
lower bound for this norm. In particular ε0 is selected for the
absolute error estimate (R4), not for a uniform relative-response
comparison on arbitrarily small targets.

## 8. Continuous selection and its exact finite-order strength

All definitions of κ_f, μ_f, the lift, the positive coefficient
roots, and the full DtN are continuous in the finite input norms
used above. For every fixed finite τ this makes h,g,ρ continuous
in (f,rhat), after pulling to the fixed reference surface. Operator
continuity follows from the differences of the complete lifted
equations in §2. Smooth dependence on positive ε for fixed smooth
inputs follows by differentiating the elementary real-frequency
functions and the fixed linear DtN. The full forward map is
continuous into X by §1.

There is no frequency switch in τ(ε)=ε^-1/Q. This is not an
unproved interpolation of an integer construction: §§3,5 prove
all the needed estimates uniformly for real τ≥1. Nor is θ used
as a phase. A noninteger cosine of ξ·z is a well-defined smooth
function throughout each amplitude support, with smooth zero
extension at its edges. Consequently no additional cross-frequency
terms are introduced. The mixed-carrier terms are exactly those
already controlled in §5.

Set ρ_0=0. The uniform C^M estimate in (R5) proves joint
continuity also at ε=0, even when f and rhat vary in their domains.
It proves the anchored rate ε^β_j with

    α=1/Q,      β_j=(M-j+1)/Q.

For a pairwise modulus, (6.2)–(6.4) and differentiation of t,τ give

    ||∂ε ρ_ε||_C^j≤C_j ε^(β_j-1-α),    ε>0.         (8.1)

The acceleration has exponent (2M-j-1)/Q before differentiation,
which is larger than β_j, so it is bounded by the same right side
for ε≤1. For 0<u<v≤ε0 let h=v-u. If h≥u/2, the anchored bound
gives C h^β_j≤C' h^(β_j/(1+α)). If h<u/2, both parameters are
comparable and

    ||ρ_v-ρ_u||_C^j≤C min{u^β_j,h u^(β_j-1-α)}.

Split at u=h^(1/(1+α)). The first bound applies below that
threshold; the second applies above it. In both cases the result
is C h^(β_j/(1+α)). The case u=0 uses the anchored bound.
Since β_j/(1+α)=(M-j+1)/(Q+1), this proves (R6).
The constants are uniform over the bounded base/target domains.
Applying (6.5) at the same τ,t proves (R7).

These are continuity and Hölder estimates in finite spatial norms.
They do not assert a derivative at ε=0. In particular the positive
balanced baseline remains when rhat=0, so the map is not required
to give the identity graph at positive ε for a zero target. Its
full X increment then is O(ε^(1+1/Q)), exactly as (R4) states.

## 9. The next actual transverse zero and exact support transport

Use the accepted scalar conormal map of fact_id 9c6765dbbdd8695f
at the FIXED reference body D_*, with one fixed compact ambient
support containing all deformation tubes:

    Q_*(V)=q_((I+V)D*)∘(I+V):
          a C^6 displacement ball → C^1(Γ_*).

It has a continuously Fréchet differentiable extension. On a
smaller ball its derivative is bounded, by continuity at zero.
The mean-value formula on line segments then gives a uniform
Lipschitz estimate there.

Take V_f=Ψ_f-I and V'=(Θ_(f,ρ)∘Ψ_f)-I. Our choice of δ puts
every V_f in half that smaller ball. The uniform C^6 extension
and composition estimates from (1.3) give

    ||V'-V_f||_C^6≤C||ρ||_C^6.

The final threshold in §7 keeps V' and the joining segment inside
the ball. Hence, after composing with κ_*∘F_f^-1, whose C^1
norm is uniformly bounded,

    ||q_(D')∘Θ_(f,ρ)∘κ_f-z||_C^1
          ≤C||ρ||_C^6≤C ε^((M-5)/Q).               (9.1)

This is the actual source of D', including its globally changed
scattered field. Although ρ vanishes on a whole neighborhood of
the base zero, the conormal is not artificially held fixed there.

Choose once R_1 with b<R_1<R_2. Let
G_ρ(z)=q_(D')(Θ_(f,ρ)(κ_f(z))). By (9.1), G_ρ is C^1-close
to the identity. The maps w↦z-(G_ρ(w)-w), for |z|<R_1,
are contractions into a fixed slightly larger disk inside R_2.
Thus define

    κ'(z)=Θ_(f,ρ)(κ_f(G_ρ^-1(z))),      |z|<R_1.     (9.2)

Then q_(D')∘κ'=z. The unique zero is at the image of
w_0=G_ρ^-1(0), with |w_0|≤C ε^((M-5)/Q).
The differential of G_ρ is uniformly invertible, proving actual
transversality. The C^1 bound for κ'-κ_f follows from (9.1),
the uniform C^2 base chart, and ||ρ||_C^1. Consequently its
metric and area density have positive uniform lower bounds, and
(2.4) holds with primes. This gives the same positive q/J
margins on closure(A), after decreasing constants once.

For any supplied rhat define r' on this new chart by
μ' r'∘κ'=μ_* rhat, where κ'^*dS'=μ' dz_1 dz_2.
This is exactly (R9). Its support is the SAME labeled A1 and
its actual area integral is zero. Between any two eligible bases
the transports compose, since their density ratios cancel.
It is therefore a preassigned coordinate-and-density transport
of a functional class, not a class defined by reachable outputs.

The combined embedding of Γ_* is uniformly C^6-close to its
reference embedding. Nearest-point projection to Γ_*, followed
by its C^6 inverse reparameterization, gives a normal height f'
with

    ||f'||_C^6≤C(||f||_C^6+||ρ||_C^6).              (9.3)

Choose an independent C^6 neighborhood V_6 of D_* small enough
for the reference inverse, zero-chart, positive gap and reach
arguments, and choose δ,ε0 so (9.3) lies inside it. All new bodies
then belong to V_6. High derivatives of μ' and r' are not claimed
uniform from (9.1): those would require the high-order base
condition again. If D' happens also to satisfy (D2), the new chart
agrees on A with the chart defined by (D3), by the uniqueness of
the local inverse of the same actual q_(D'). The theorem then
applies with the same constants and the transported target domain.
No membership of an actual residual in that domain has been proved.

## 10. Why this is not an invariant high-norm neighborhood or an iteration

There is a concrete cost obstruction to promoting THIS schedule
to a self-map of the high-order input ball. Fix f=0 and any
fixed smooth rhat in the target ball, including rhat=0. The
positive covariance on A0 ensures that at least one amplitude
is nonzero on an open set. Choose a smooth tangent vector field
X, supported in that set, for which Xφ_j is nonzero for one
such amplitude on a smaller set. For any fixed integer j≥1,
Leibniz differentiation gives

    X^j h_τ=τ^j Σ_i a_i(Xφ_i)^j
                   cos(τφ_i+jπ/2)+O_L²(τ^(j-1)).

The lower-order term has a fixed-data bound, since f and rhat
are now fixed smooth inputs. All mixed phases are noncritical.
The same integration by parts used in §5 therefore gives

    τ^(-2j)||X^j h_τ||_L²²
          →(1/2)Σ_i∫a_i²(Xφ_i)^(2j)>0.             (10.1)

At these fixed smooth inputs, the C127 bound for g holds at
every fixed order j, with a constant allowed to depend on j.
Thus

    ||X^j g_τ||_L²≤C_j τ^(j+3),
    ||ρ_ε||_C^j≥c_j tτ^j
               =c_j ε^((M+1-j)/Q)                 (10.2)

for sufficiently small ε, because tτ³→0 absorbs the acceleration.
At f=0, ρ itself is the new normal height over Γ_*.
For j=S>M+1, (10.2) diverges. These lawful C∞ bodies, despite
being C^6-small, eventually leave every fixed C^S ball about D_*.

This is a lower bound for the displayed construction, not an
inference from an insufficient upper estimate. It refutes an
invariant-B_S interpretation of (R3). It does not prove that a
different, additionally controlled realization or iteration is
impossible. The primary uniform statement has different input
and output orders, explicitly shown in (D1), and does not claim
that invariance.

Likewise C^M smallness for one fixed M is not C∞ convergence.
For the fixed profile above, order M+1 has a nonvanishing lower
bound, and higher orders diverge. Choosing a larger M provides
a different finite-order theorem with a higher input budget;
it does not produce a single all-orders limiting wall.

Two other endpoint distinctions remain. The map
r_f↦(i/4)E_f[r_f/bar(q_f)] is a specified real functional
class, not the whole target space or a bounded physical inverse.
Continuity of our realization and its signed supply say nothing
about closed range or about an actual mismatch lying in that
class. If B moves, the full additional trace-transport term at
first order is retained; our B is fixed.

Finally choose an allowed enclosing B that is a sphere. Native
fact c9b870abbc056ca4 excludes a distinct legal equal-FF4 partner
there (and in its precisely specified strong analytic neighborhood).
If a separated D' had U_(D')=0 on the entire ∂B, exterior
uniqueness would identify its full far field with B's and force
D'=B, contradicting separation. The response candidate is
compatible with that fact. It cannot imply an automatic full-wall
root, even with the continuous selection proved here.

This completes the one-step uniform candidate, its continuity
range, actual-zero transport, finite derivative budget, and its
explicit high-norm limitation. Native verification remains unpaid;
the current task authorizes publication only as a proof attempt.
