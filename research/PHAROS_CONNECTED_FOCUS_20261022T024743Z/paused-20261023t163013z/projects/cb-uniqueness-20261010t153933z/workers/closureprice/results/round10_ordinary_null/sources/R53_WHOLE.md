# R53 complete global phase/source author object

AUTHOR_UNVERIFIED. No gate. All new steps are internal to this one whole consumer.


---

# BEGIN S.md

# Global phase rigidity of a physical residual and an occupied strict-gap class

execution_backend: PHAROS. Worker stage11r2b, R53, 2026-10-23 UTC.
Status: AUTHOR_UNVERIFIED. This is one whole proposition and proof attempt.
No fact_submit, verifier verdict or new fact is claimed or authorized.
The new internal arguments are not separately usable verified lemmas.

## Definitions and physical hypotheses

Fix the preassigned k>0 and d in S² and the sole incident field
p(x)=exp(ik d·x), with coefficient one. A legal CB material E is a
nonempty bounded path-connected open subset of R³, with compact connected
embedded one-sided C∞ complete boundary Γ_E and connected own exterior
G_E=R³\closure(E). Its actual total field U_E=p+s_E solves
(Δ+k²)U_E=0 on all G_E, U_E=0 on all Γ_E, with s_E outgoing. The material
normal ν_E points into G_E. Put q_E=∂ν_E U_E. FF4 means
s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Let D and B be legal materials with closure(D) compactly contained in B,
and closure(B) contained in {|x|<44/k}. Write Γ=Γ_D, Σ=Γ_B and
Ω=B\closure(D). Neither wall is omitted, and Ω is fluid for D only.
Use the unchanged complete observation space

 A={50/k<|x|<52/k}, Aplus={46/k<|x|<54/k},
 X=H²(A;C)⊕H²(S²;C), Yplus=H²(Aplus;C)⊕H²(S²;C).

In the volume norm every Cartesian multiindex of order ≤2 occurs once.
The sphere norm is the sum of the squared function, covariant-gradient
and covariant-Hessian norms with ordinary surface area. The second
component is the full complex FF4 coefficient. Inner products are
conjugate-linear in the first argument. Obs v=(v|A,F_v). Set

 S_E=Obs s_E, R=S_B-S_D, e=||R||_X>0,
 F_R=F_B-F_D, P=||F_R||²_L²(S²), γ=k/(16π²).                (S1)

Thus 0<P≤e². Positivity uses complete outgoing uniqueness.
S_E denotes an observed scattered field, not an operator.

Let E_E^+ be the complete outgoing Dirichlet solver on G_E,
O_E=Obs E_E^+, and ℱ_E g=F_(E_E^+g). Let Λ_E^+=∂ν_E E_E^+ and
Λ_E^- be the complete incoming exterior Dirichlet-to-Neumann map,
with the same material normal. Both act on the entire wall. Put

 C_E=(Λ_E^++Λ_E^-)/2, T_E=(Λ_E^+-Λ_E^-)/(2i)
     =γ ℱ_E^*ℱ_E.                                       (S2)

Here C_E and T_E have real symmetric physical-area kernels; T_E is
smooth. No real-part positivity of Λ_E^+ is assumed.

The actual residual dual and both of its densities are

 λ_C(V)=<R,V>_X, λ(V)=Re λ_C(V), a_E=O_E^*R,
 <R,O_Eg>_X=∫Γ_E g conjugate(a_E)dS.                       (S3)

For the physical-area Poisson column P_E,y and its FF4 Q_E(ω,y),

 a_E(y)=Σ_|α|≤2 ∫A ∂αR(x) conjugate(∂αP_E,y(x))dx
       +Σ_j=0² ∫S² ∇^jF_R:conjugate(∇^jQ_E(ω,y))dω.       (S4)

All densities in this statement are determined by this same R.
Set σ_D=-1, σ_B=1, H_E=divΓ_E ν_E. For real smooth complete normal
velocities f=(f_D,f_B), write

 Lf=-Σ_E σ_E O_E(q_E f_E), J(D,B)=e²/2.

The full first and second physical variations, for additive current
normal graphs, are

 DJ[f]=-Σ_E σ_E∫Γ_E f_E Re(q_E conjugate(a_E)),
 Q_J[f]=||Lf||²_X+Σ_E σ_E Re∫Γ_E conjugate(a_E)
       [2f_EΛ_E^+(q_Ef_E)+H_Eq_E f_E²]dS.                 (S5)

In particular an unrestricted physical stationary point satisfies
Re(q_E conjugate(a_E))=0 on each entire wall. If its physical Hessian
is nonnegative for all real smooth velocities, then

 -σ_E Re[(∂_v conjugate(a_E))(∂_v q_E)]≥0
               for every tangent v on every Γ_E.          (S6)

P proves (S5) and (S6) internally using native full shape/Green inputs.
One may instead assume the undivided stationarity equations and (S6)
directly. In that version all subsequent conclusions are conditional
on those explicit equations. A constrained Hessian with reactions is
not the physical Hessian (S5).

A phase entry on Γ_E means either (i) q_E has a transverse zero,
namely the real derivative of (Re q_E,Im q_E) is invertible there; or
(ii) an embedded smooth closed loop in {q_E≠0}, oriented so that the
globally defined form α_E=Im(dq_E/q_E) has α_E(γ_loop')>0 everywhere.
A nonzero period without this strict sign is not condition (ii).

## I. The global consequence of an inner phase entry

Assume inner physical stationarity and its all-tangent sign (S6),
and an inner phase entry. These assumptions alone imply a single
real constant b with

 a_D=i b q_D on ALL Γ,
 <R,O_Bg>_X=b[-i F_(E_B^+g)(d)
             -2γ∫S² F_(E_B^+g) conjugate(F_D)]
                       for every smooth complex g on Σ.   (S7)

The proof first obtains constancy on an open punctured disk or annulus,
including its radial direction, and then uses a physical Green lift
to propagate it across all of the complete wall. No global argument,
logarithm, analytic-wall assumption or deletion of another zero occurs.
Complex g in (S7) are mathematical tests, not physical shape actuators.

The actual residual fixes the sign and value of the constant:

 b=e²/(γP)>0,
 Re F_R(d)+2γ Im∫S² F_R conjugate(F_D)=0.                  (S8)

The second equation is an additional full complex angular condition.
More generally (S7) holds for every outgoing smooth field on G_B,
not just for its real part or finitely many angular components.
Testing with the actual outgoing scattered field s_D gives

 <R,S_D>_X=-(e²/P)||F_D||²_2
                 -i(e²/(γP))Re F_D(d),
 e≥(e²/P)ρ_D≥ρ_D,  ρ_D=||F_D||²_2/||S_D||_X>0.           (S9)

Equivalently P≥eρ_D. Thus e<ρ_D excludes such a positive residual
candidate. A joint physical second-order stationary point is excluded
under this inner test, without an additional outer phase entry.

## II. Complete residual sources, the outer restriction, and two walls

Let τ=U_D|Σ, η=a_B and t=T_Bτ=-γℱ_B^*F_R. Under I,

 R=-O_Bτ, η=i b q_B-2b t, <τ,t>_L²(Σ)=γP>0.              (S10)

With G_D^+ normalized by (Δ+k²)G_D^+(x,y)=-δ_y, the actual
transmission field

 z(x)=∫Σ G_D^+(x,y) conjugate(η(y))dS_y                  (S11)

is outgoing, has zero Dirichlet trace on Γ, is continuous at Σ, and
has same-normal jump [∂ν_B z]_(out-in)=-conjugate(η).
Its full source and its far field satisfy

 (Δ+k²)z=-conjugate(η)δ_Σ in G_D,
 ∂ν_D z=conjugate(a_D), F_z(-d)=-e²,
 z=-i b conjugate(U_D) in Ω,
 z=-i b E_B^+(conjugate(τ)) in G_B.                       (S12)

Incoming and outgoing exterior maps both enter the jump in (S12).
There is no radiation condition falsely imposed on conjugate(U_D)
through infinity. Its use is on the bounded shell only.

If outer stationarity and its sign (S6) also hold, their necessary
source conditions are, on the ENTIRE Σ including q_B=0,

 Re(q_B conjugate(t))=0,
 Re[(∂_v conjugate(t))(∂_v q_B)]≥0 for all tangent v.       (S13)

Off its zeros write t=i c q_B with c real. Then b_B=b(1-2c)
in η=i b_Bq_B, and dc(v)(j_B·v)≥0, where
j_B=Im(conjugate(q_B)∇Γ_Bq_B). Where j_B≠0 this is equivalent
to dc=μ j_B^flat with μ≥0. At a zero use (S13), not a quotient.
These are necessary source restrictions, not sufficient Hessian tests.

The complete inner-only Hessian at the constant b is

 Q_J[(f,0)]=||O_D(q_Df)||²_X-2bγ||ℱ_D(q_Df)||²_2.         (S14)

Hence nonnegativity requires the corresponding ratio to be at least
2e²/P for every real smooth test with nonzero far field. Full radiation
and the Gauss–Newton term remain after the principal cancellation.

If an outer phase entry is ALSO present, (S6) makes a_B=i b_Bq_B
globally and yields, on all outgoing outer observations,

 λ_C=b_D ℓ_D,C=b_B ℓ_B,C,
 ℓ_E,C(V)=-iF_V(d)-2γ∫F_V conjugate(F_E),
 b_D=e²/(γP), b_B=-e²/(γP).                               (S15)

Complete angular tests force b_D=b_B, contradicting (S15). Thus
two phase entries exclude EVERY positive residual physical
second-order stationary candidate, without the smallness test (S9).
No actual outer phase entry is asserted for the frozen ac6 output
or for the new class in III.

## III. A genuinely occupied strict-gap class, by a NEW initial choice

This part does NOT qualify the already frozen R51/R52 first output.
It performs one new INITIAL parameter selection inside the accepted
ac6edaca56e3ddfa construction and then freezes that finite design and
strictly positive channel scale. No old geometry or source is changed.

Keep the accepted fixed torus B0 of major radius 32/k and minor radius
8/k, axis d, and its actual unit-plane field. Before microscopic
parameters define

 m0=||F_B0||_2>0, M0=||Obs s_B0||_X,
 Ecap=min{1/4,m0/8,m0²/[32(M0+1)]}>0.                    (S16)

Use the actual profile, small housing gap δ, and constants L, ell=||L||_X,
η,e_* of native ac6 at their stated scope. Its accepted proof §8 permits
all sufficiently large even n followed by all sufficiently small positive
h at that fixed finite design. Add, BEFORE selecting n, just

 s²ell<Ecap/64, s=2π/n.                                 (S17)

Retain every original n restriction, the entire source/Gram/load,
all three coefficients, all routes, six real root equations and all
positive-h transfer restrictions. They have a simultaneous solution.
For that NEW selected inner body D† and the accepted finite first-use
outer output B†, the unchanged rule gives

 0<e†=||Obs(U_B†-U_D†)||_X
     ≤e_seed≤(17/16)s²ell<Ecap/32,
 ||Obs s_D†-Obs s_B0||_X=e_seed<Ecap/32.                  (S18)

The reference inner conormal has actual transverse zeros. All channels,
reaches, wall separation, original inverse norms and fixed-order smooth
costs are finite and positive as appropriate. B† is the actual moved
outer wall, not the old torus. This uses the native finite first use;
it does not establish a new H step or renew the old frozen member.

There are explicit positive C6 graph radii r_D,r_B about this new pair,
chosen AFTER its full inverse and actual zero-chart constants are fixed,
such that every pair of smooth independent complete normal graphs in
these radii remains legal, nested, in |x|<44/k, with at least half its
reference channel/reach/gap reserves, full inverse bounds ≤2 times the
reference bounds, and a persistent actual inner transverse zero.
The radii also guarantee

 ||F_D||_2≥m_D=m0/2, ||S_D||_X≤M_D=M0+1.                 (S19)

P specifies the radii from the full coefficient/inverse, observation,
conormal and geometry costs. They may be extremely small in the chosen
h, but no such inverse cost enters the predesign threshold Ecap.

Define the independent open geometric/source class

 C_gap={such smooth independent graphs with 0<e<Ecap}.    (S20)

The NEW pair is an actual member, and an open neighborhood of it is
also contained in this class. Membership does not refer to a successful
future update, physical stationarity or the existence of a minimizer.
Every member satisfies

 e<Ecap≤m0²/[32(M0+1)]
       =(1/8)(m_D²/M_D)≤ρ_D/8.                          (S21)

Consequently C_gap contains no positive-residual physical inner
second-order stationary point, and in particular no unrestricted
physical local minimum of J. This is an occupied class of physical
states, not an occupied class of stationary points.

## Scope, old-state test, and remaining obligations

For the previously frozen first output the exact additional test is
e_old ||S_Dold||_X<||F_Dold||²_2, or the stronger complex tests (S7)–(S9).
No supplied numerical/analytic comparison certifies it here. Its known
strict outer descent already makes that particular state nonstationary.
The new selection (S17) is not a reinterpretation of its old n or h.

R52's independent/shared Sobolev-cap minima carry their artificial
multipliers. Their constrained stationarity/second variations cannot
be replaced by (S5)–(S6). No R52 author claim is a predecessor here.
There is no compactness, minimizer existence, inner regularization,
boundary escape, uniform descent price, fixed-factor new update,
invariant renewal, exact root or general CB uniqueness assertion.
The zero residual case is not excluded by this argument. A limiting
candidate must still satisfy the original smoothness and full physical
conditions. All new conclusions await independent whole verification.

# END S.md


---

# BEGIN P.md

# Complete proof attempt: physical phase circles, optical source, occupied gap

execution_backend: PHAROS. AUTHOR_UNVERIFIED, R53.
All new steps below are internal to this one object. The direct native
inputs are fact_id 9c6765dbbdd8695f, edce6d1507222d53 and
ac6edaca56e3ddfa at the scopes identified below. R51, R52 and helper
advice are not predecessors. No mathematical computation is used.

## 1. Complete operators, observations and source conventions

Native 9c6765dbbdd8695f, Part I §§0–4, supplies the full real-frequency
outgoing exterior inverse, smooth boundary regularity, reciprocal
Dirichlet Green kernel, physical-area Poisson representation, complete
FF4 kernel and outgoing DtN symbol. Its Part II supplies the fixed-space
pullback, original load and finite C6 forward/conormal estimates. These
statements concern each complete exterior, including all its fluid
branches. We never invert a Dirichlet operator on the shell Ω or remove
a shell eigenspace. Every use is on a smooth legal material in S.

For clarity, the weak realization on K_E=B_(45/k)\closure(E) has
V_E={u in H¹(K_E):u|Γ_E=0} and the exact outgoing sphere map Λ_45.
For an ambient map Φ equal to the identity outside |x|<44/k, put
F=DΦ, j=det F and A_Φ=jF^-1F^-T. The full pulled form is

 B_Φ(u,v)=∫K_E[A_Φ∇u·∇conjugate(v)-k²j u conjugate(v)]
           -<Λ_45 Tr u,Tr v>,
 ell_p(v)=<∂r p-Λ_45p,Tr v>.                              (P1)

The load is fixed. The total pulled field is B_Φ^-1 ell_p. No incident
derivative or additional physical experiment is introduced. Λ_45 retains
all spherical harmonics; its inverse argument does not assume an
interior or shell nonresonance condition. The annular and FF4 observation
of an outgoing difference is a bounded map of its S_45 trace. Its
angular derivatives through order two are obtained by differentiating
the separated free-space representation outside S_45. The constants
are finite because Aplus is separated from S_45 by 1/k.

The same native Green convention is

 G_E^+(x,y)=G_E^+(y,x), L G_E^+(.,y)=-δ_y,
 E_E^+g(x)=∫Γ_E ∂ν_yG_E^+(x,y)g(y)dS_y.                  (P2)

In its source variable the kernel has zero Dirichlet trace. Its full
FF4 in the observation variable is U_E(y;-ω); differentiating gives
Q_E(ω,y)=∂ν_yU_E(y;-ω). This is an indexed mathematical kernel,
not additional measured incidence. The smooth family of original
weak inverses proves all finite source/observation derivatives used
in (S4). In particular a_E is smooth on the complete wall, with

 ||a_E||C^j≤K_E,j e,
 K_E,j=sup of the corresponding differentiated column X norms,          (P3)

up to fixed finite atlas constants. The norms in (P3) include both
components of the master X. Equation (S4) follows by interchanging
the smooth separated kernels and the Hilbert products.

Native edce6d1507222d53, one-obstacle part 1, in the uncentered FF4
convention gives for every smooth outgoing Dirichlet field v=E_E^+g

 ∫Γ_E g conjugate(q_E)=F_v(d)-2iγ∫S² F_v conjugate(F_E),
 ∫Γ_E[conjugate(f)Λ_E^+g-g conjugate(Λ_E^+f)]
                         =2iγ∫S² F_g conjugate(F_f).       (P4)

Its actual original optical law is Im F_E(d)=γ||F_E||²_2.
The source identity is F_E(ω)=-∫Γ_E exp(-ikω·y)q_E(y)dS_y,
with the whole material-zero extension satisfying L U_tilde=q_EδΓ_E.
The material, boundary and exterior in S satisfy precisely the native
one-obstacle hypotheses. No two-obstacle same-data premise is imported.

Transpose reciprocity ∫fΛ^+g=∫gΛ^+f and (P4) imply that
(Λ^+-Λ^{+*})/(2i)=γℱ_E^*ℱ_E. Reciprocity also identifies Λ^{+*}
with the incoming map Λ^-: both have the conjugate of the symmetric
outgoing kernel. Thus its entrywise real and imaginary kernels are
real symmetric. The imaginary kernel is the full smooth radiation Gram,
proving (S2). The real part is an order-one operator with principal
symbol -|ξ|_g by native 9c I.4. Its proof uses a local left parametrix,
not invertibility of a possibly resonant single layer. These distinctions
will matter in the second variation.

If F_E vanished identically, outgoing uniqueness would give s_E=0 on
G_E, and then p would vanish on its nonempty wall, although |p|=1.
Thus ||F_E||_2>0 and ||S_E||_X>0. Similarly F_R=0 would make the
outgoing difference vanish on G_B and hence R=0. This proves
0<P≤e² and all nonzero denominators used below.

## 2. The physical Hessian and the undivided sign, reconstructed

For smooth independent normal graphs y+t f_E(y)ν_E(y), differentiating
the zero boundary trace gives U'_E=-E_E^+(q_Ef_E). Because the original
incident load is fixed, the Eulerian derivative is outgoing. A mixed
second differentiation of the same trace gives

 U''_E;f,g|Γ_E=-f_E∂ν U'_E;g-g_E∂ν U'_E;f
                         -f_Eg_E∂νν U_E
 =f_EΛ_E^+(q_Eg_E)+g_EΛ_E^+(q_Ef_E)+H_Eq_E f_Eg_E.         (P5)

Here Δ=∂νν+H_E∂ν+ΔΓ at the wall and the entire wall trace of U_E is
zero, so ∂ννU_E=-H_Eq_E. Normal transport is
dotν=-∇Γg; its scalar product with ∇U_E=q_Eν is zero. Therefore
dot q_E=-Λ_E^+(q_Eg_E)-H_Eq_Eg_E.

These differentiations are justified by (P1): matrix products,
determinants and inverses are smooth on a small C1 coefficient ball,
the complete inverse is given locally by a convergent Neumann series,
and smooth data admit the fixed-order boundary estimates of native9c.
For each pair of smooth velocities the same argument applies twice
with finitely many higher norms. We need no regularity claim for a
relaxed nonsmooth minimizer.

There is a useful check on the physical area and adjoint. If g_E is the
current normal velocity and a boundary test v is held fixed after
pullback, the solution with that trace has Eulerian derivative
-E_E^+(g_EΛ_E^+v). Differentiate
<R_t,O_E,t v_t>_X=∫Γ_E conjugate(a_E,t∘X_t)v J_t dS.
The area derivative is dot J=H_Eg_E. Complex duality gives

 dot a_E=O_E^*Lg-Λ_E^{+*}(g_Ea_E)-H_Eg_Ea_E.               (P6)

Lg contains both physical walls. This check retains the area transport
and the cross-wall residual variation. Combining (P5) with J=e²/2
gives precisely (S5), and polarization gives its full bilinear form.
At a stationary point the second derivative in any other smooth chart
differs only by a first-variation acceleration term, which vanishes.
Thus these normal tests are legitimate physical tests.

Here is the necessary sign without relying on R52. On one wall write
q=u+iv, a=s+it and c=su+tv=Re(q conjugate(a)); u,v,s,t are real.
Write C for the real part of Λ, T for its full radiation part, and M_b
for multiplication by a real function. Direct multiplication gives

 M_s C M_u+M_u C M_s+M_t C M_v+M_v C M_t
 =M_c C+C M_c+[M_s,[C,M_u]]+[M_t,[C,M_v]].                (P7)

This is an exact identity of operators on smooth real functions.
If c=0 everywhere, the whole first pair on the right vanishes.
The curvature term Hc in (S5) vanishes too. Consequently the order
one and real order zero terms both cancel, including any real
subprincipal symbol. Radiation has not been discarded: its exact
quadratic contribution before multiplication by σ_E is

 2∫ f[t T(uf)-s T(vf)]dS.                                (P8)

The other retained term is ||Lf||²_X. Both (P8) and this term have
smooth kernels for tests on one wall, by the complete separated
Poisson/FF4 representations. They are small at high tangential
frequency, but are present at every finite frequency.

To identify the remaining sign, use the local symbol convention
Op(p)f(x)=(2π)^-2∫exp(i(x-y)·ξ)p(x,ξ)f(y)dy dξ.
For an order-one symbol p with principal part p_1=-|ξ|_g,
Taylor expansion of u(y) at x in the composition with multiplication
gives [C,M_u] with leading symbol (1/i)∂ξp_1·du.
The next commutator with M_s has leading symbol
Σ_ij(∂ξ_iξ_j p_1)(∂_i s)(∂_j u). The signs can be checked
directly from its kernel factor (s(x)-s(y))(u(y)-u(x)).
Each multiplication difference reduces the order by one. The
order-zero remainder of C therefore contributes order at most -2.
For a smooth chart all differentiated Taylor remainders have the
symbol bounds needed here. These facts also follow from the finite
layer expansion established in native9c I.4, and introduce no new
global inverse or exterior sign assumption.

Let Π_ξ project tangent vectors perpendicular to ξ^sharp. The real
stationary diagonal operator, including the wall sign, has symbol

 h_-1(x,ξ)=-σ_E |ξ|_g^-1
       [∇s·Π_ξ∇u+∇t·Π_ξ∇v].                            (P9)

For f_N=χ cos(Nψ) supported in one smooth chart with dψ≠0, substitution
of the two exponentials in the local Fourier representation gives

 Q_J[f_N on E]=(2N)^-1∫χ² h_-1(x,dψ)dS+o(N^-1).           (P10)

The order ≤-2 remainder contributes o(N^-1); the mixed exponential
terms have nonstationary phase 2Nψ and are integrated by parts.
Smooth off-diagonal, radiation and observation kernels give the same
smaller remainder. Every field/source in the exact formula survives;
only this necessary high-frequency test takes a limit. A negative
symbol at a point remains negative on a sufficiently small chart,
and then (P10) is negative for sufficiently large finite N. Each such
test has a sufficiently small legal deformation interval of its own.

On a two-dimensional wall every tangent line is perpendicular to some
ξ^sharp. Nonnegative physical Hessian for all real smooth tests therefore
implies (S6) at every point, including q=0. No estimate is obtained by
dividing by q at its zeros, and there is no elliptic lower bound.

## 3. The circle argument, including the radial direction

On q≠0, stationarity gives a=i bq with
b=Im(a conjugate(q))/|q|², a single-valued smooth real function.
Expanding its derivative in real and imaginary parts yields

 Re[(∂_v conjugate(a))(∂_v q)]
                    =db(v) Im(conjugate(q)dq(v)).          (P11)

Thus (S6) is -σ db(v)j^flat(v)≥0 for all tangent v,
j^flat=Im(conjugate(q)dq)=|q|²α and α=Im(dq/q).
This one-form is globally defined on q≠0. Locally it is the derivative
of a local argument; it is closed, and its integral on a closed loop
is 2π times the winding of the actual nonzero function q along that
loop. This asserts no global argument.

For nonzero covectors B,J, if -σ B(v)J(v)≥0 for every v, then
B=μJ with -σμ≥0. To prove it, take v0 in ker J and v1 with
J(v1)≠0. If B(v0)≠0, the products at v0+t v1 have opposite
signs for small positive and negative t. Hence B annihilates ker J,
which proves proportionality; evaluation at v1 gives its sign.
The conclusion includes B=0. Applying this at j≠0 gives

 db=μ |q|²α, -σμ≥0.                                    (P12)

At a transverse zero, the actual map q to C is a real local
diffeomorphism. Restrict it to the inverse image of a small round
disk and write q=r exp(iθ) on its puncture. On each circle r>0,
α(∂θ)=1 and j^flat(∂θ)=r². Hence -σ∂θb≥0.
The function b is single-valued and periodic, so its integral
derivative is zero; continuity and the one sign force ∂θb=0
at every point of that circle. Equation (P12), with r²>0, now forces
μ=0 and therefore db=0 there in BOTH tangent directions. All circles
fill the punctured disk, which is connected, so b is one constant.
This step removes a possible radial b(r); angular monotonicity alone
would not do so. Continuity gives a=i bq also at the central zero.

For the alternative phase entry, orient a smooth embedded closed loop
so α(γ')>0. Since a material wall is orientable, a small tubular
neighborhood of that loop is an annulus. Its parallel closed curves
retain the strict inequality by compactness and C1 continuity. Along
each curve (P12) again gives a one-sign derivative of a periodic b.
It vanishes, then μ=0 and db=0. Thus b is constant on the entire open
annulus. Merely knowing a nonzero integral of α without this strict
sign would not justify this argument.

## 4. Actual Green lift and complete-wall propagation

For any bounded complex-linear functional λ_C on X define in the
source-free region G_E∩{|x|<45/k}

 Z_E,λ(x)=conjugate(λ_C(Obs_y G_E^+(y,x))).                (P13)

The observation is separated from this region. Both the annular
derivatives and the entire FF4 part of Obs_y remain in (P13).
Boundedness of λ_C and the smooth kernel family justify every local
derivative in x. Reciprocity and (P2) imply LZ=0 there, zero Dirichlet
trace on all Γ_E, and ∂ν_E Z=a_E when λ_C=<R,.>_X.
The field may have sources in the observation region and incoming
behavior outside it. No outgoing condition on Z through those sources
is asserted or needed.

If the phase argument gives a=i bq on a wall patch, then
Z_E,λ-i bU_E has zero Dirichlet and conormal Cauchy data there.
Extend it by zero through a smaller patch. For a compact smooth test
the distributional boundary terms are its trace and normal derivative;
both vanish. The extension is a weak homogeneous constant-coefficient
Helmholtz solution in a ball. Local regularity and analyticity, in the
precise continuation scope of native edce/9c, make it zero in that
ball, since it vanishes on its interior-side open subset.

The truncated exterior is connected. Indeed closure(E) lies strictly
inside |x|<44/k. A path in its connected full exterior from any point
to infinity, stopped at its first crossing of a sphere between 44/k
and 45/k, stays inside the larger ball. The free enclosing annulus
connects all such crossings. Analytic interior continuation therefore
propagates Z_E,λ=i bU_E throughout the truncated exterior. Its complete
wall conormal gives a_E=i bq_E on all Γ_E, including every other zero,
handle and boundary region. This is physical continuation, not
analytic continuation of a possibly nonanalytic boundary quotient.

We will also use connectedness of Ω. For any point of Ω, a path in
G_D to infinity must first exit B through Σ. Just before exit it is
in the inward collar of Σ. Positive wall separation makes that whole
collar disjoint from D; connected Σ makes the collar connected.
Every point of Ω connects to it, proving the claim without deleting
any bounded part of the physical fluid.

## 5. Optical identification on every outer observation and the source gap

For any outgoing observation V define

 ℓ_E,C(V)=-iF_V(d)-2γ∫S² F_V conjugate(F_E),
 ℓ_E(V)=Re ℓ_E,C(V).                                     (P14)

Point evaluation is bounded in H²(S²): for example, in the full
spherical-harmonic expansion Cauchy–Schwarz pairs the H² weights with
the convergent sum Σ_l(2l+1)(1+l(l+1))^-2. The specified covariant
norm is equivalent to these weights on the fixed unit sphere.
Consequently ||ℓ_E||≤C_ev+2γ||F_E||_2 in the unchanged X. Multiplying
the first identity (P4) by -i gives

 ℓ_E,C(O_Eg)=∫Γ_E g conjugate(iq_E),
                       O_E^*ℓ_E=i q_E.                  (P15)

In particular the globally constant a_D from §4 implies that the
bounded functional δλ_C=λ_C-bℓ_D,C has zero inner adjoint.
We must still prove it vanishes on every outer observation, rather
than assuming inner controllability or a free complex actuator.

For smooth inner trace g, put T_DB g=(E_D^+g)|Σ. Complete outgoing
uniqueness on G_B gives O_D=O_B T_DB. The corresponding adjoint
relation is

 a_D(y)=∫Σ conjugate(P_D,y(x)) a_B(x)dS_x.                 (P16)

Let δη be the outer adjoint of δλ_C and construct
z_δ(x)=∫Σ G_D^+(x,y)conjugate(δη(y))dS_y. This field is outgoing,
has zero trace on Γ, and its inner normal derivative is the conjugate
of the zero inner adjoint by (P16). It is homogeneous throughout Ω.
The zero-Cauchy continuation just used, and connectedness of Ω, give
z_δ=0 there. The surface layer is continuous, so its complete outer
Dirichlet trace is zero. Outgoing uniqueness on G_B gives z_δ=0 in
the entire outer exterior as well. Its exact jump is
[∂ν_Bz_δ]_(out-in)=-conjugate(δη), so δη=0. This proves (S7)
for every smooth complex outer trace. Smoothness of all adjoint
densities follows from their separated column formulas (P3).

On G_B the actual two total fields satisfy
U_D=U_B+E_B^+τ, τ=U_D|Σ. Thus R=-O_Bτ is an allowed test.
Let C_R=∫S²F_R conjugate(F_D). The two original optical laws give

 Re ℓ_D,C(R)=Im F_R(d)-2γ Re C_R
 =γ(||F_B||²-||F_D||²-2Re C_R)=γP.                       (P17)

Because λ_C(R)=<R,R>=e² is real and positive, (S7) gives
b=e²/(γP)>0. The imaginary part is
0=-b[Re F_R(d)+2γ Im C_R], proving the full condition (S8).
This condition is additional to the two real optical laws; taking
only a real dual pairing would miss it.

The complete field s_D is outgoing and smooth on G_B, because D is
strictly inside B. It is E_B^+(s_D|Σ), so it is another legitimate
test in (S7). Its optical functional is

 ℓ_D,C(S_D)=-γ||F_D||²_2-i Re F_D(d).                     (P18)

Equations (P17)–(P18) prove the entire complex equality (S9).
Writing A_D=||F_D||²_2 and M=||S_D||_X, Cauchy–Schwarz gives
eM≥(e²/P)A_D. Since e,M>0 this is P≥e A_D/M=eρ_D.
Combined with P≤e² it gives e≥ρ_D and, more sharply,
e≥(e²/P)ρ_D. Positivity of ρ_D was proved in §1. The norms in this
comparison are the actual complete observed scattered field and
the full angular L² norm; no boundary source-mass surrogate enters.

Only inner physical stationarity, its full all-tangent sign and the
inner phase entry were used. All conclusions therefore apply to any
joint physical second-order stationary candidate with those properties.

## 6. Actual transmission, incoming radiation and the remaining outer cone

Take η=O_B^*R and z in (S11). The physical Green source equation gives
Lz=-conjugate(η)δΣ on G_D, zero Γ trace, continuity at Σ and jump
-conjugate(η). It is a smooth layer on each side and locally H¹ across
Σ. Its inner conormal is conjugate(a_D) by (P16).

The full Green FF4 kernel in (P2), evaluated at observation -d,
is precisely the original U_D(y;d). Therefore

 F_z(-d)=∫Σ U_D(y)conjugate(η(y))dS_y
         =∫Στ conjugate(η)=-λ_C(R)=-e².                  (P19)

This is a complex identity for the actual residual, not only a real
source inequality. It needs no first-order stationarity. In particular
this source has not been set to zero by a homogeneous-energy or trace
argument.

Under the inner constant, ∂ν_Dz=-i b conjugate(q_D). The two
homogeneous shell fields z and -i b conjugate(U_D) have identical
zero Dirichlet and conormal traces at Γ. Connected-shell continuation
gives the shell part of (S12). Continuity gives z|Σ=-i b conjugate(τ),
and outgoing uniqueness gives the stated exterior field.

The outgoing conormal of U_D at Σ is q_B+Λ_B^+τ. Its conjugate uses
the incoming map: ∂ν_B conjugate(U_D)=conjugate(q_B)+Λ_B^-conjugate(τ).
Hence the exterior-minus-interior derivative of z is

 -i b(Λ_B^+-Λ_B^-)conjugate(τ)+i b conjugate(q_B)
   =2b T_B conjugate(τ)+i b conjugate(q_B)
   =-conjugate(η).                                      (P20)

The last conjugation uses the real kernel of T_B. Thus
η=i b q_B-2bT_Bτ. Since F_(E_B^+τ)=-F_R, the full radiation identity
gives t=T_Bτ=-γℱ_B^*F_R and <τ,t>=γP. These are (S10).
One can check the same sign without jumps: ℓ_D,C-ℓ_B,C is
2γ∫F_V conjugate(F_R), so O_B^*ℓ_D=i q_B+2γℱ_B^*F_R.
Multiplication by b reproduces (P20).

If the outer ordinary equation holds, substitution of η and b>0
gives Re(q_B conjugate(t))=0. In its undivided symbol the constant
i b q_B term has zero real derivative product, while

 -Re[(∂_v conjugate(η))(∂_v q_B)]
           =2b Re[(∂_v conjugate(t))(∂_v q_B)].            (P21)

This proves (S13) even at every outer zero. Off zeros set t=i c q_B.
The derivative product is dc(v)j_B^flat(v), by the same calculation
as (P11). The sign and proportionality in S follow from §3.
At j_B=0 there is no new gradient control from this quotient test;
at arbitrary q_B=0 the original undivided tensor remains the test.
No real source-density selection is available: t is fixed by (S10).

Finally, for an inner-only real f, write u=q_Df. At a_D=i bq_D,
the curvature term is zero and
Re∫conjugate(a_D)fΛ_D^+(q_Df)=b Im∫conjugate(u)Λ_D^+u
=bγ||ℱ_Du||². The inner sign σ_D=-1 gives (S14), including its
factor two and both complete terms. For example, the real translation
speed f=d·ν_D gives E_D^+(q_Df)=-(ik-d·∇)U_D, with full FF4
-ik(1-d·ω)F_D, which is nonzero. This is a concrete test direction
at a smooth unrestricted state. It is not automatically feasible
through an active auxiliary cap. Neither its ratio nor the full
mixed-wall Hessian is claimed positive just from (S13).

## 7. Two complete constants give an exact contradiction

If the outer phase entry also holds, §§3–4 give a single real b_B
with a_B=i b_Bq_B on the complete Σ. Directly from (P15),
λ_C(V)=b_Bℓ_B,C(V) on every outgoing outer observation.
The outer optical law similarly gives Re ℓ_B,C(R)=-γP.
Consequently b_B=-e²/(γP), while b_D=b=e²/(γP)>0.

Subtract the two complex functional identities. For every smooth
outgoing field V on G_B,

 -i(b_D-b_B)F_V(d)
 -2γ∫S²F_V[b_D conjugate(F_D)-b_B conjugate(F_B)]=0.        (P22)

Choose a point x0 strictly in the material B. Outgoing finite
spherical multipoles about x0 have their only singularity inside B,
and hence are smooth legitimate homogeneous exterior tests. Their
FF4 functions are nonzero degree-dependent constants times
exp(-ikω·x0)Y_lm(ω). All finite complex combinations are allowed.
The constants can be divided out in a mathematical test. Complete
spherical-harmonic approximation is dense in H²(S²); multiplication
by the displayed smooth nonvanishing plane factor is a bounded
invertible map there. Thus their far fields are dense in H².

Both terms of (P22) are continuous in H², so (P22) holds for every
smooth sphere function F. Take a smooth bump F_ε with F_ε(d)=1,
supported in a geodesic disk of radius ε, bounded by one. Its L² norm
tends to zero. The integral in (P22) tends to zero by Cauchy–Schwarz,
and the point evaluation stays one. Therefore b_D=b_B, a contradiction.
The H² norms of the bumps may diverge; this is harmless because the
identity is exact for each bump. No uniform control norm or physical
realization of these complex tests is being inferred.

This proof uses all angular modes. A finite angular truncation would
not distinguish a point evaluation from a smooth angular density.
It supplies no outer phase-entry occupancy; that remains a separate
actual geometry/source test.

## 8. Paying the source gap at a NEW initial finite physical instance

We now distinguish a construction from a condition. The previously
fixed R51/R52 member has no recorded strict comparison e_old<ρ_Dold.
The following selection is new initial data, not a subsequent operation
on that member. The use of native ac6 is its actual parameter-selection
proof §8 and its finite first-use rule, not a claim of arbitrary renewal.

Fix the original k,d and its torus B0. Its smooth full scattered field
has finite M0, and §1 gives m0>0. Thus Ecap in (S16) is positive and
depends only on that macroscopic reference and the original master norm.
In particular it is fixed before n, route clearances, h or the inner
inverse norm. This independence is the reason the selection below is
a genuine simultaneous qualification rather than a circular accuracy
request whose threshold shrinks with a later microscopic inverse.

Retain the initial construction of native ac6: its actual original
phase point θ*, real finite T-odd Fourier profile f, small fixed
continuation gap δ, housing Cδ, and complete original continuation
gδ=W0|Γδ. Its three physical trace columns are
(Re gδ,Im gδ,cosφ), with c0=(1,i,0)^T. Let Hδ0 be their full outgoing
Dirichlet fields on G_Cδ, and write H∞ for ordinary far field, FF4/(4π).
For such a three-column map set b(H)=4πH∞(-d) and G(H)=(H∞)*H∞.
At the accepted removed-row point yδ the source map and its full
passive correction are

 Dδ=Jδ(θ*+π)Pδ,yδ fδ(θ*+π,π)^T,
 Eδ0=||Hδ0∞c0||²>0,
 rδ=[-Im(c0* b(Dδ))-2k Re<Hδ0∞c0,Dδ∞c0>]/(kEδ0),
 L=Obs[Dδc0+rδEδ^+gδ].                                  (P23)

Thus ell=||L||_X>0, and η>0 is the accepted correlation with the
actual once-selected outer physical response. In particular (P23)
keeps the load derivative, all Gram cross terms and the passive
background. It is not a free removed-row density.

Native ac6 §8.1 proves, from its full physical source construction,
an eventual even-n threshold N_affc and a finite C_R, for this fixed
macroscopic choice, such that

 R_src=s²L+ε_src, ||ε_src||Yplus≤C_R s³, s=2π/n.            (P24)

Its source restrictions include the shifted complete real quadrature,
the O(s^8) real row perturbation, the actual nonzero feedback row and
its contraction, the full positive three-column radiation Gram,
the passive scalar and strength bounds, the two-column balancing
determinant, and all actual source-zero chart margins. The same proof
states that these and the original inequalities

 n≥max(8,N_affc), n even, s≤1,
 max(1,C_R)s≤ell η/32, max(1,C_R)s≤ell/64,
 s²ell≤e_*/8                                             (P25)

hold for every sufficiently large even n. All right-hand constants
precede n. Adding s²ell<Ecap/64 therefore leaves a nonempty eventual
set of even integers. Select one such finite n, then fix every source
row, all endpoints, disjoint finite routes, protected patches, route
clearances and the compact strength/root boxes. This is precisely the
accepted choice order with one additional macroscopic tolerance.
The original specification selecting a first eligible integer does
not identify it with the earlier frozen integer after this refinement.

For this fixed finite design the actual channel radii are
r_p(h)=ell_p h(1+hβ_p) in dimensionless coordinates, physical radii
r_p(h)/k, and rounding has physical scale h²/(100k). The six real
protected cavity-wall controls solve

 Re Z(h,β,u_h)=t_h² A_mat, |u_h|≤C_A h³,
 t_h=h³ exp(-μ_ch/h),                                    (P26)

on the accepted unique contraction branch. A_mat is the real symmetric
three-mode tuning target, not the observation annulus. All mouths,
rounded junctions and complete complementary fields are retained.

Here is the full transfer estimate used, so that its microscopic cost
is visible. Let μ_h,j be the normalized actual aperture measure of
each of the THREE full lifts. At this fixed design write M_TV for their
uniform total variation bound, e_mass(h)→0 for their full mass error,
and d_ap(h)→0 for their actual aperture diameter. Let K_0^+,K_1^+
bound the complete Yplus Poisson kernel and its first source derivative.
Let G be the full limiting ordinary-far-field Gram, g_K>0 its lower
bound on the finite parameter box, b_load the linked original load,
c=(A_mat-ikG)^-1b_load, C_c=sup|c| and H_K=sup||H||Yplus.
For the actual complete lift far fields F_h (ordinary normalization)
and actual load b_h retain

 G_h=F_h*F_h, Z=Re Z-ikG_h, b_h=4πF_h(-d),
 Z α_h=b_h, U_D=w_h^phys α_h+v_h^phys,
 Δ_b=sup||t_h^-1b_h-b_load||,
 Δ_G=sup||t_h^-2G_h-G||,
 e_c=2(Δ_b+kΔ_G C_c)/(k g_K),
 e_H^+=sqrt(3)[K_0^+e_mass+K_1^+d_ap M_TV],
 Eplus(h)=C_bg K_0^+h³+e_H^+C_c+(H_K+e_H^+)e_c.           (P27)

Every error in (P27) tends to zero at this same fixed design. The
background v_h^phys, actual third coefficient, original linked load,
entire Gram and all outgoing modes appear. No norm of an arbitrary
chosen density has replaced the actual solution. The estimate is
used only for initial C0-in-parameter field transfer, not differentiated
to manufacture a shape-response bound.

Keep every native geometric, full complementary-inverse, same-root,
mouth-clearance and conormal-transfer condition. In particular choose
one positive h for which the native E_q,1,E_q,2 moduli pay its actual
transverse-zero stability margins, the feedback mouth fits its cap,
h max|β_p|≤1/2, Δ_G≤g_K/2, and

 Eplus(h)≤min{s²ell η/32,s²ell/64,d_n/4}.                  (P28)

d_n>0 is its native finite source-box separation reserve, not a
new endpoint statement for a moved outer wall. All of these thresholds
are strictly positive after n and routes are fixed; the accepted
eventual inverse/root bounds and vanishing error moduli leave an
interval of positive h. A positive dyadic in this interval specifies
one physical instance. No relative decay of e_mass to a power of h
is presumed. No mathematical limiting material at h=0 is taken.

Combining (P24)–(P28) gives
R_seed=s²L+ε with ||ε||Yplus≤s²ell η/16. Since 0<η≤1,

 (15/16)s²ell≤e_seed≤(17/16)s²ell<Ecap/32.                (P29)

The accepted finite outer rule applied once leaves D† fixed and produces
the actual B† with 0<e†≤e_seed. All strict first-use and first-output
eligibility, complete geometric/field costs and inner-zero margins are
those of native ac6 for the newly selected parameters. Its output has
positive separation, positive reach, positive channels and original
smooth legal topology. The earlier old output remains unchanged.

Because D† was not altered in that outer step,
||S_D†-S_B0||_X=e_seed. Therefore the full actual external scattering
norm of D† stays close to the fixed nonzero B0 field although its
internal conormal/inverse may be large. Equations (P29) and (S16)
give the reference source margins needed below. This is the payment
of the source-gap occupancy, not merely an assertion that e is small.

## 9. Full physical neighborhood, source bounds and regularity costs

After the preceding one selection, freeze D†, B† and every physical
source, root, route, positive h and reference constant. Let g† be
their positive wall separation. Fix complete disjoint reference collars
for the two walls within |x|<44/k. For each E† choose a smooth cutoff
and extend a real smooth reference height h_E by
H_E,h(y+rν_E†)=χ_E(r)h_E(y)ν_E†(y), and zero outside its collar.
Let Φ_E,h=I+H_E,h. Only this map is applied to E†. There is no demand
that the two independently defined maps coincide in the intervening
space. Denote the finite extension constants by
||H_E,h||C^j≤A_E,j||h_E||C^j, for each fixed j.

Choose first a positive geometric radius r_geo,E in C6 using the
finite atlas of the entire reference wall, its tubular radius, its
marked channel tubes and its enclosing-ball clearance. Require
||DH_E,h||<1/4 and displacements less than a strict fraction of g†.
The global inverse follows by solving x=x'-H_E,h(x) by contraction.
The actual normal and area are

 ν_E(Φ y)=DΦ^-Tν_E†/|DΦ^-Tν_E†|,
 dS_E=det(DΦ)|DΦ^-Tν_E†|dS_E†.                            (P30)

Local tubular charts remain injective with singular values bounded
away from zero under sufficiently small C2 perturbation. For pairs
outside these local chart neighborhoods the compact reference wall
has positive separation; shrinking the C0 displacement preserves it.
Applying this also to the complete reference tubes proves a reach
bound at least half the recorded reference reserve. Each marked
channel remains an embedded tube with at least half its chosen radius
reserve. Decrease the two displacement bounds so their sum is <g†/2.
This proves the full nesting and gap bounds. Smooth ambient isotopies
preserve material, entire-boundary and own-exterior connectedness.
The enclosing-ball and observation separation are retained. These are
full geometry conditions, not just estimates on protected patches.

Let K_E=||B_E,0^-1|| on the complete space V_E of (P1). Include the
extension constants in C_op,E so that
||B_E,h-B_E,0||≤C_op,E||h_E||C1. For

 K_E C_op,E r_E≤1/4                                      (P31)

the complete perturbed inverse is ≤4K_E/3, and hence ≤2K_E.
Its exact difference from the reference solution is
(B_E,h^-1-B_E,0^-1)ell_p. If C_obs,E bounds the fixed outgoing
sphere-to-X observation map, the inverse identity gives

 ||S_E(h)-S_E(0)||_X≤C_S,E||h_E||C1,
 C_S,E=(4/3)C_obs,E K_E² C_op,E||ell_p||.                 (P32)

Increasing this finite constant accommodates fixed norm/trace choices.
The same construction gives a finite Yplus constant. There is no
unpaid deep continuation: the observation map is outside S_45.

Native9c Part II's local H4 pullback and scalar-conormal estimates,
or their difference equation with the coefficients in (P1), give

 ||q_E(h)∘Φ_E,h-q_E†||C1≤C_q,E||h_E||C6.                (P33)

C_q,E contains the complete inverse, original load, fixed chart/trace
constants and the finite coefficient derivatives. It is not claimed
uniform in the new design or h. Formula (P30) converts the conormal
to the current scalar normal; no hidden area density is substituted.
More explicitly, on fixed nested fluid collars the pulled difference
w=u_h-u_0 has zero wall trace and satisfies
L_h w=-(L_h-L_0)u_0. The right side has H² norm bounded by
C||h||C6||u_0||H4, by the finite coefficient product rule in native9c
R15. Its H¹ norm is already controlled by the full inverse identity.
The native local Dirichlet estimate R13 therefore gives an H4
difference bound. The scalar normal pullback is
q_h∘Φ=|DΦ^-Tν_0|∂ν_0u_h, because the tangential trace of u_h is
zero. Its H^(5/2) surface bound embeds into C1 on this two-dimensional
smooth fixed wall. This proves (P33), with the normal coefficient
variation and complete collar constants included.
On a fixed smooth member every higher derivative is finite by the
same physical regularity. A C6 ball does not bound all higher
derivatives uniformly, and no such bound is used in §§2–7.

To specify an actual zero margin, take one reference transverse zero
in a smooth chart Q*(s)=(Re q_D†,Im q_D†), Q*(0)=0. Let λ*>0 be the
smallest singular value of A*=DQ*(0). Choose a disk |s|≤r* with
||DQ*(s)-A*||≤λ*/4. Set

 ε_q=min{λ*/8, λ*r*/16}.                                (P34)

If a pulled Q differs in C1 by <ε_q, then
s↦s-(A*)^-1Q(s) has derivative norm ≤3/8 and center displacement
≤r*/16. It maps the closed disk of radius r*/2 into itself and is
a contraction. Its zero lies in that disk and its derivative has
smallest singular value ≥5λ*/8. This is an actual q zero, not a
transported label of the old zero. Coordinate norm constants can be
included in C_q,D. Every other zero remains in the equations; we
require only one protected transverse entry.

Choose positive r_D,r_B satisfying (P31) and the geometric bounds,
with additionally

 C_q,D r_D<ε_q/2,
 C_S,D r_D<min{m0/8,1/8}.                               (P35)

All quantities on the right and all cost constants have now been
fixed before any candidate graph is selected. For instance half the
minimum of the finitely many displayed positive ratios, with 1 added
to each denominator if needed, is a definite valid choice. No
minimizer or future correction is used in choosing these radii.

By (P29), (S16), (P32) and (P35), every smooth graph in these radii has

 ||F_D||_2≥m0-e_seed-C_S,D r_D>m0/2,
 ||S_D||_X≤M0+e_seed+C_S,D r_D<M0+1.                     (P36)

Its complete inverse, geometry and transverse-zero conditions are
also paid, as shown above. Define C_gap by (S20), using these already
chosen radii and the original master residual. The reference pair is
strictly in it because e†>0 and e†<Ecap/32. Continuity from (P32)
even supplies a nonempty open neighborhood of that pair inside C_gap.
We do not shrink the declared class to a list of successful updates
or impose a sign on an already known descent direction.

For every member (P36) implies ρ_D≥m0²/[4(M0+1)]≥8Ecap.
Thus §§3–5 exclude positive inner physical second-order stationarity
throughout this occupied class. It follows that there is no positive
physical local minimum in its smooth open interior: every fixed real
smooth wall velocity has a sufficiently small legal two-sided interval
there, so such a minimum would satisfy DJ=0 and Q_J≥0. The argument
supplies no uniform size or cost for a descent direction. At an actual
stationary point a negative symbol test may need high frequency, and
the available deformation interval may be arbitrarily small.

## 10. What this does and does not settle

The general global implication is proved under the physical equations
in S, and those equations are derived for a smooth unrestricted
physical second-order stationary point. Its occupied strict-gap use
is paid for one newly selected initial design, with all parameter
choices in the required order. The exclusion concerns hypothetical
stationary candidates inside that occupied class; it does not assert
that any such candidate exists.

For the old frozen first output the remaining test is exactly
e_old||S_Dold||_X<||F_Dold||²_2 (or a violation of the stronger
complex/radiation identities). No supplied constant comparison pays
this old-state inequality, so it is not claimed. Adding (S17) changes
the initial selection; it cannot be imposed retrospectively on its
old fixed n,h. The old accepted outer descent already rules out
physical stationarity of that particular state, for a different reason.

If an artificial cap G(h)≤0 is active, the minimum equations are
DJ+λ DG=0 and positivity of the constrained Lagrangian on its critical
cone. They do not imply DJ=0 or positivity of the physical Q_J on all
smooth velocities. In particular a positive Sobolev multiplier can
dominate the negative-order test in §2. Contact reactions have the
same issue and must retain their own first/second terms. Thus nothing
here applies a reaction-free sign to R52's constrained minima.

C_gap is an open smooth class, not a compact relaxation. A sequence
can leave its graph/source/zero margins, reach an artificial boundary,
or lose required regularity. No boundary escape mechanism, compact
minimizer or zero-multiplier inner regularization has been proved.
No fixed-factor new correction, source-control price, safe uniform
step, renewed invariant class, summable path or exact equal-FF4 pair
follows. Outer phase-cycle occupancy remains an additional unpaid
test for the stronger no-smallness theorem. This whole new result is
an author proof attempt awaiting independent verification.

# END P.md


---

# BEGIN RESULT.md

# R53 result and exact status

execution_backend: PHAROS.
AUTHOR_UNVERIFIED_COMPLETE_GLOBAL_PHASE_AND_OCCUPIED_GAP.
No fact_submit, verifier verdict, new fact or target completion.

The complete S/P reconstructs the physical stationary Hessian sign
for smooth legal walls, then proves the new global phase/source
mechanism internally. R52 and the helper advice are not predecessors.

An inner transverse conormal zero supplies actual closed phase circles.
The all-tangent sign first forces db to be parallel to the actual
phase one-form; periodicity then forces db=0, including the radial
direction. The complete reciprocal Green lift propagates the same
constant over the whole wall without an analytic-wall or global-log
assumption. Transfer and its actual outgoing surface source identify
the residual dual on every outgoing outer observation with b times
the inner optical dual.

Residual self-pairing fixes b=e²/(γP)>0, with P=||F_B-F_D||²_2 and
γ=k/(16π²), and retains the additional complex angular condition.
Testing with the actual inner scattered field gives the sharper
P≥eρ_D, hence e≥ρ_D=||F_D||²_2/||S_D||_X>0. The outer adjoint remains
η=ibq_B-2bT_Bτ, with all incoming/outgoing radiation and its undivided
source tensor. The inner Hessian still contains the full radiation
and Gauss–Newton terms. An additional outer transverse zero or the
specified strict phase cycle makes both multipliers constant and
contradicts the complete angular identity; this stronger exclusion
needs no smallness assumption.

The source-gap class is now genuinely occupied, at AUTHOR scope,
through a NEW INITIAL selection. Its floor is fixed from the actual
macroscopic torus BEFORE n,h:

 Ecap=min{1/4,m0/8,m0²/[32(M0+1)]},
 m0=||F_B0||_2>0, M0=||Obs s_B0||_X.

The explicit accepted ac6 §8 selection permits adding s²ell<Ecap/64
before choosing its finite even n, then intersecting every original
positive-h source, Gram, load, root, geometry and q-chart condition.
The resulting actual finite first output has 0<e†<Ecap/32 while its
inner scattered field stays within Ecap/32 of S_B0. A full physical
C6 neighborhood, paid with its complete inverse and actual chart
constants, has ||F_D||_2≥m0/2 and ||S_D||_X≤M0+1. Its independent
open sublevel 0<e<Ecap is nonempty and satisfies e<ρ_D/8 throughout.
It therefore contains no positive physical second-order stationary
point. No claim asserts stationary occupancy.

This does NOT qualify or alter the previously frozen R51/R52 first
output. The exact unpaid old-state test remains
e_old||S_Dold||_X<||F_Dold||²_2. Its old strict outer descent is already
accepted and is kept separate. No outer phase entry is supplied for
either the old or new member.

The new initial floor has no microscopic inverse in its threshold.
The subsequent neighborhood radius may depend very badly on that
inverse and on h. This distinction pays occupancy but supplies no
uniform physical descent price, cap escape, minimizer, inner regularity
bootstrap, further fixed-factor H step, renewal or exact CB pair.
R52's artificial multipliers cannot be discarded to apply this theorem
to its constrained minima.

Route worth continuing: yes, as a global necessary-condition and
occupied exclusion result. The next substantive step is an independent
whole read, followed by either an actual boundary/regularity mechanism
for minimization or a quantitative feasible physical decrease. Repeating
compactness or imposing a reaction-free sign on cap minima would not
advance that step. The optional stronger test needs actual outer
phase-cycle occupancy. This bounded round starts no successor.

# END RESULT.md


---

# BEGIN SOURCE_PARAMETER_COST_LEDGER.md

# R53 complete source, parameter, cost, regularity and reading ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
A hash binds bytes. It is not a reading certificate or correctness verdict.

## Controlling scope and direct reading

TASK.md was read first. It requests one durable global phase/source
consumer, no new generic compactness/minimizer theorem, exact native
GM readback, and a timestamped natural report. Its no-gate/no-actor/
no-Goal/no-private-memory/no-automatic-successor boundaries control
over the generic round workflow. Internal GM findings are expressly
requested; no external publication is authorized or performed.

Current PROBLEM.md and the pinned PHAROS_LONG_TERM_TASK.md were read
in full. Current OPERATOR.md opening 1–65, GUIDANCE.md opening 1–85
and its 392–425 do-not-cite/context section were read. Current complete
INTERFACE.md and PARALLEL24_COMMON.md were read. Their H/master-X,
original experiment, single-gate and protected-task scopes are retained.
SOURCE_INDEX and its historical reading ledger were not freshly opened.

The entire MINIMUM_GLOBAL_PHASE_ADVICE.md and its entire direct
MINIMUM_GLOBAL_PHASE_READ_LEDGER.md were read. The final advice
paragraph was recovered in a separate bounded display after aggregate
output truncation. The entire THREE_MECHANISMS_SYNTHESIS_1438.md and
its entire direct READ_LEDGER were read in a clean bounded display.
These are advice/provenance, not accepted premises. Their underlying
other helper reports, private snapshots and source papers were not
thereby read. Helper66's approximate-stationarity refinement is not
part of this worker object.

Own public R52 S through line 210, P 170–450, complete RESULT and
SOURCE_PARAMETER_COST_LEDGER were consulted to recover the Hessian
mechanism and its cap distinctions. Own public R51 P 1–275 was read
for its transfer/source signs. Neither author's object is a brick;
the relevant arguments are reconstructed in the new P. All original
R51/R52 files are preserved unchanged.

Indexed gm_search/gm_get recalled main direction ba9e21c427dd5218
and the R52 author summary b0179ab330b2a4c0. Indexed fact_search
preceded proving. Broad initial search/file-list output was oversized;
no proof premise is taken from an undisplayed hit. Later fresh exact
fact_get(with_proof=true) returned and bound the three native inputs.

Execution deviation: initial generic-contract recall read this
worker's own local_memory/notes.jsonl twice, one oversized tail and
one bounded tail, before the task-specific private-memory prohibition
was fully applied. That reading was stopped. No private-memory file
was written, no other worker's private memory was read, and no such
recall is a mathematical premise. This is disclosed rather than
claiming zero private-memory access. Own directory discovery also
showed hidden-home filenames, but no such contents, credential or
account file was opened.

Skills read/applied: query-memory; obtain-immediate-conclusions and
direct-proving inside the single whole proof. Their usual fragment
publication/verification and private-record steps are subordinated
to TASK's one-object, no-private-memory and no-gate directions.
The direct proof and its dependency checks required no new external
theorem or literature search. external_refs.json is empty; the native
facts retain their own transitive source provenance.

## Native inputs: retrieval, personal reading, exact use

Fresh full native S/P objects are saved in sources/. Historical author
headings inside those objects are preserved. Their native graph
membership comes from fact_get, not from manuscript headings. Retrieval
does not imply a complete fresh reading of every proof page.

| fact_id | Direct personal scope this round | Exact mathematical use |
|---|---|---|
| 9c6765dbbdd8695f | P 350–450, 500–644 and 872–1122; related shape/inverse mechanism also recalled through the public R52 derivation | Complete reciprocal Green/Poisson/FF4 conventions; full radiation identity; smooth exterior DtN order and sign; fixed physical inverse/pullback and finite C6 conormal/observation mechanism. The required second variation and double commutator are newly proved inside P2. |
| edce6d1507222d53 | S 1–140, using only one-obstacle parts 1–2 and positivity/translation at their stated scope | Full original source/Green/FF4 identity, optical law, outgoing uniqueness and the physical translation test. No matched-pair premise from later parts. P retrieved but not freshly read as a whole. |
| ac6edaca56e3ddfa | Complete S; P 558–610 and 709–833; explicit parameter-selection lines recovered after an oversized locator display | Actual original inner zeros, full source and finite first output; all sufficiently large even-n then sufficiently small positive-h selection with fixed preceding constants. Added strict-gap tolerance is an internal NEW INITIAL refinement, not a statement about an arbitrary frozen member or renewal. |

The three full proofs were retrieved for exact version binding and
available inspection. No reading credit for their entire long proofs
is claimed. Accepted fact content is used only as explicitly cited;
R51/R52/helper material supplies motivation and sign cross-checks only.

## Complete mathematical dependency sequence

1. Native full inverse and source identities establish smooth actual
   fields, the complete observation adjoints, incoming/outgoing maps,
   all radiation and the original optical functional.
2. P2 differentiates the physical zero trace twice, checks adjoint/area
   transport, and derives the undivided all-tangent sign by the exact
   double commutator and real oscillatory tests. No relaxed-minimum
   regularity or reaction-free KKT assumption is inserted.
3. P3 proves the covector assertion and periodicity on actual q-image
   circles, including radial constancy. P4 uses the actual Green lift
   and zero-Cauchy continuation across the complete connected fluid.
4. P5 proves the transfer injectivity of the dual using an actual
   surface source, then performs the full complex residual and inner
   scattered-field tests. This yields the optical source floor.
5. P6 retains the exact source F_z(-d)=-e², incoming exterior jump,
   complete outer cone at zeros and full finite-frequency Hessian.
   P7 uses all exterior multipoles only as mathematical tests to
   contradict two wall constants.
6. P8–P9 apply the accepted initial source construction at its explicit
   selection scope to pay one new strict-gap instance and a full
   physical smooth neighborhood. No unverified intermediate result
   is adopted as a predecessor; all new steps stay in this consumer.

## Parameter order and simultaneous payment

| Order | Object fixed or chosen | Dependencies and paid inequality |
|---|---|---|
| 1 | Original k,d,p and master A,Aplus,X,Yplus | Coefficient one; full complex FF4; all observations unchanged. |
| 2 | Macroscopic torus B0, m0,M0,Ecap | Actual nonzero F_B0 and full S_B0. Ecap=min(1/4,m0/8,m0²/[32(M0+1)]), independent of n,h and the later inner inverse. |
| 3 | Native actual phase point, finite real Fourier profile, fixed δ, L,ell,η,e_* and outer response constants | Exactly native ac6 pre-n construction. No new physical illumination or free source. |
| 4 | One finite even n | All native source predicates and P25, plus s²ell<Ecap/64. All are eventual with right sides fixed before n. |
| 5 | Full finite source design | Every real row, feedback, endpoint, disjoint route, positive clearance, protected support, full Gram and original load, strength/tuning boxes frozen. No row or third column dropped. |
| 6 | One strictly positive h and all six roots | Full inverse/root, mouth, physical geometry and q-chart thresholds, Δ_G≤g_K/2, P27–P28. Complete transfer errors vanish at fixed n; no rate relative to h² or uniform inverse in h is assumed. |
| 7 | New actual finite first output (D†,B†) | Native outer step with D† unchanged; 0<e†≤e_seed<Ecap/32; full path costs inherited at exactly this new instance. Old R51/R52 member untouched. |
| 8 | Complete graph collars, geometry reserves, K_E,C_op,E,C_obs,E,C_q,E and zero margin ε_q | Actual positive-scale reference. Every inverse acts on the whole fluid, including channels/cavities/mouths. |
| 9 | Positive C6 radii r_D,r_B | P31 and P35 plus full reach/channel/gap/ball reserves. No need for these radii to have a uniform lower bound as n,h change. |
| 10 | Independent class C_gap | All smooth graphs in the fixed radii with 0<e<Ecap. Uniform source bounds m0/2,M0+1 and actual q zero hold throughout. Reference and an open neighborhood are actual members. |
| 11 | A hypothetical stationary candidate and its actual residual | It determines both a_E and all radiation sources. Only then are b and any quotient inferred, never chosen as actuators. |
| 12 | High-frequency sign/phase/angular tests | Finite test first, sufficiently small legal path parameter next. No uniform test norm, safe step or control cost is asserted. |

This order avoids the invalid inference “arbitrary absolute accuracy
implies accuracy below its own unknown microscopic control price.”
The floor threshold is determined by the fixed outer scattering
before the microdesign. Complete inner inverse costs enter only
the positive neighborhood radius AFTER the actual source-gap member
has been constructed. That pays occupancy and local estimates, not
a uniform improvement/renewal budget.

## All source and physical costs retained

| Object/cost | Payment or exact identity | Limit of the conclusion |
|---|---|---|
| Actual field | Full original load ell_p in P1; U_D=w_h^phys α_h+v_h^phys in P27 | No free phase, complex shape or altered incidence. |
| Original source | P23 includes removed row, linked load derivative, full Gram cross term, passive source correction | No leading-column substitution for the actual field. |
| Three-mode source | c=(A_mat-ikG)^-1b_load; actual full Gram G_h and all three aperture measures | No vanishing third coefficient or discarded resonant/complementary direction. |
| Physical transfer | Eplus in P27 contains complete mass, aperture-diameter, coefficient and background errors | C0 initial transfer only, no unpaid derivative in n,h or shape. |
| Geometry | Physical channel radius r_p(h)/k; rounding h²/(100k); positive source clearances; native inner reach and full outer costs | One positive scale frozen, no degenerating limiting material. |
| Complete weak response | P31 gives inverse≤4K_E/3; P32 gives full X and analogous Yplus difference | Constants may depend badly on the chosen full inner inverse. |
| Normals and physical areas | Exact determinant/inverse-normal formula P30 | No reference-area omission or density swap. |
| Conormal chart | P33–P35 plus actual contraction map, derivative lower bound≥5λ*/8 | Only a needed transverse entry is asserted; all other zeros stay in all equations. |
| Higher regularity | Every candidate is C∞; each fixed derivative finite | No all-orders uniform envelope from the C6 class, no bootstrap for rough minima. |
| Residual adjoint | Entire annular H² and angular H² columns in S4/P13 | No free dual density or change to angular L² objective. |
| Radiation | T_E=γℱ_E^*ℱ_E, τ and η exactly as S10–S12 | All modes, outgoing/incoming maps, positive pairing and source value retained. |
| Stationary sign | Exact first/second physical formulas, then high-frequency test | Not positivity/ellipticity of the physical Hessian; only a necessary symbol condition. |
| Source floor | P≥eρ_D; m_D²/M_D≥8Ecap in C_gap | No lower bound for arbitrary states outside this class. |
| Outer phase entry | Conditional definition in S | No old/new actual outer zero, rank or strict phase cycle certified. |
| Artificial constraints | Multipliers and contact reactions remain outside the physical hypotheses | No application to R52 cap minima merely because they attain a constrained minimum. |

## Exact boundaries and next test

The old-state comparison e_old||S_Dold||_X<||F_Dold||²_2 is unpaid.
The NEW INITIAL class is occupied, but physical second-order stationary
points in it are excluded. This is not an empty-class trick and does
not assert an occupied stationary branch. The new result does not
classify all first-order common annihilators or resolve R51's general
source cancellation question.

The next review should check the whole source-to-class consumer,
especially the explicit native §8 choice scope, full-X source floor,
radial multiplier argument and physical continuation. Further progress
toward the exact goal requires a feasible quantitative decrease or a
genuine boundary/regularity mechanism. Compactness alone and positive
artificial multipliers do not supply these.

No mathematical computation, numerical probe or symbolic script was
needed. Copying, text assembly, hashes, exact string comparisons and
native retrieval/readback are documentary operations. No Goal call,
new actor, gate, credential action, external message/publication or
automatic successor occurs. The private-recall deviation above is
the sole noted execution-boundary exception.

# END SOURCE_PARAMETER_COST_LEDGER.md


---

# BEGIN PARAMETER_LEDGER.json

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED",
  "round": 53,
  "original_physics": "Preassigned k>0, d in S2, p=exp(ik d.x), coefficient one; complete legal CB walls and own exteriors; full complex FF4.",
  "master_norm": "H2(50/k<|x|<52/k) direct sum H2(S2), with original unit weights",
  "larger_norm": "H2(46/k<|x|<54/k) direct sum H2(S2)",
  "selection_type": "NEW_INITIAL_PARAMETER_REFINEMENT_OF_NATIVE_ac6; old R51/R52 frozen instance untouched",
  "order": [
    {"object":"B0,m0,M0,Ecap", "depends_on":"original k,d and actual fixed torus scattering only", "definition":"m0=||F_B0||L2>0; M0=||Obs s_B0||X; Ecap=min(1/4,m0/8,m0^2/(32(M0+1)))"},
    {"object":"theta_star, real finite Fourier profile f, delta, L,ell,eta,e_star", "depends_on":"native ac6 macroscopic actual-field construction, before n,h", "constraints":"retain every original predesign selection and complete source/load/Gram"},
    {"object":"one finite even n", "depends_on":"all preceding macroscopic constants", "constraints":"native ac6 P8.2 plus s^2 ell < Ecap/64; s=2pi/n; all sufficiently large even n remain eligible"},
    {"object":"finite source rows, routes, clearances, strength/root boxes", "depends_on":"chosen finite n", "constraints":"full three-column Gram, linked original load, actual third coefficient, feedback and all source-zero margins retained"},
    {"object":"one h>0 and all six physical roots", "depends_on":"same fixed finite design", "constraints":"all native complement/root/geometry/q-chart inequalities; Delta_G<=g_K/2; Eplus<=min(s^2 ell eta/32,s^2 ell/64,d_n/4)"},
    {"object":"new actual pair Ddagger,Bdagger", "depends_on":"chosen finite n,h and inherited finite first-use rule", "constraints":"0<e_dagger<=e_seed<=17 s^2 ell/16<Ecap/32; ||S_Ddagger-S_B0||X=e_seed"},
    {"object":"full geometry/inverse/observation/conormal constants", "depends_on":"frozen new pair, all complete fluid and wall branches", "constraints":"K_E finite; source and zero-chart margins fixed before neighboring graphs"},
    {"object":"positive independent C6 graph radii r_D,r_B", "depends_on":"same fixed reference constants", "constraints":"K_E C_op,E r_E<=1/4; full geometric margins; C_q,D r_D<epsilon_q/2; C_S,D r_D<min(m0/8,1/8)"},
    {"object":"occupied class C_gap", "depends_on":"fixed graph radii and predesign Ecap", "definition":"all smooth independent complete graphs with 0<e<Ecap", "guarantees":"||F_D||L2>=m0/2; ||S_D||X<=M0+1; actual inner transverse zero; e<rho_D/8"},
    {"object":"hypothetical physical stationary residual", "depends_on":"one actual member and its one Riesz dual", "constraints":"undivided physical stationarity and all-tangent Hessian sign, with no artificial reaction removed", "result":"excluded by the global optical source floor"}
  ],
  "old_frozen_unpaid_test": "e_old ||S_Dold||X < ||F_Dold||L2^2",
  "stronger_unpaid_outer_entry": "actual outer transverse zero or embedded loop with Im(dq_B/q_B)(loop velocity)>0 everywhere",
  "not_claimed": ["stationary occupancy", "finite-regularity minimizer becomes smooth", "uniform positive graph radius across designs", "uniform descent cost or safe step", "new fixed-factor H correction", "invariant renewal", "exact distinct CB pair"],
  "mathematical_computation": "none"
}

# END PARAMETER_LEDGER.json


---

# BEGIN SELF_AUDIT.md

# R53 self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This self-audit is not an independent correctness verdict.

1. **Physical hypotheses.** The fields use the preassigned k,d and
   coefficient-one plane on complete own exteriors. The pair is legal,
   smooth and nested with full walls in the fixed observer geometry.
   The theorem explicitly assumes physical stationarity/sign, or derives
   them from an unrestricted smooth physical second-order stationary
   point. It does not infer them from a constrained KKT system.

2. **Sign and normalization.** Material-outward exterior DtN has symbol
   -|ξ|. With σ_D=-1,σ_B=1 the exact symmetric double commutator yields
   -σ Re(da_bar dq). The optical source uses γ=k/(16π²), FF4 throughout
   observations, and ordinary far fields only where explicitly labeled
   in the native three-mode source transfer. The inner Hessian has the
   radiation term -2bγ||F||², with the Gauss–Newton term retained.

3. **Radial constancy.** Circle monotonicity alone would permit b(r).
   The all-tangent covector conclusion db=μ|q|²α, followed by zero
   angular derivative and α(∂θ)=1, forces μ=0 at every punctured-disk
   point. Thus the radial derivative also vanishes. No global logarithm
   is used; all periods and all other zeros remain in the physical field.

4. **Global continuation.** The lift is the actual bounded residual
   functional applied to complete Green observations. It is homogeneous
   only in the source-free inner region and is not declared outgoing
   through its observation sources. Zero extension uses both Cauchy
   traces. Truncated-exterior and shell connectedness are proved from
   the legal own exterior, complete outer wall and positive gap.

5. **Full dual identification.** The passage from an inner constant to
   every outer observation is proved with the transfer adjoint and a
   physical Σ layer. Continuity, full outgoing uniqueness and its jump
   remove the residual density. No qualitative Runge/complex actuator
   premise has been slipped in.

6. **Complex source tests.** b=e²/(γP) is fixed by the actual residual,
   and the imaginary angular condition is retained. The S_D test is
   admissible because s_D is outgoing on G_B. Cauchy–Schwarz yields
   P≥eρ_D, not a source-mass bound. P≤e² uses the literal master norm.
   F_z(-d)=-e² retains its complete complex value and the source is not
   erased by a tensor trace or outgoing-energy assertion.

7. **Outer branch.** The sign of η=ibq_B-2bt was checked both by the
   incoming/outgoing derivative jump and by subtraction of optical
   functionals. The derivative tensor is undivided at q_B=0. Full
   finite-frequency and mixed-wall positivity is not concluded from
   its principal sign. No actual outer phase entry is presumed.

8. **Two-wall contradiction.** Point evaluation is distinguished from
   the smooth angular density using ALL multipoles with a pole inside
   B, H² density, then shrinking bumps. Their norms need not be uniform.
   These are mathematical tests, not new measured or controlled fields.

9. **Occupied class versus old state.** The new Ecap is determined by
   the fixed torus before n,h. Adding one n inequality is permitted by
   the explicit accepted eventual selection. All later physical errors
   and source roots are intersected at one finite n and positive h.
   The old frozen member is not reselected or declared qualified.
   The new class contains an actual pair and an open neighborhood;
   it does not claim that a stationary member exists.

10. **Cost and regularity.** Full inverse constants, collar extensions,
    complete channel/reach/gap and scalar-conormal costs determine
    positive C6 radii only after the seed is fixed. Their possible
    microscopic size is stated. Every candidate is smooth; no rough
    minimizer is upgraded. There is no compactness/minimizer theorem,
    uniform descent price, cap escape, further H/renewal or exact root.

11. **Status and provenance.** Only fresh native 9c/edce/ac6 are direct
    accepted inputs. R51/R52 and helper reports are rebuilt internally
    where needed. The whole result remains AUTHOR_UNVERIFIED and no
    fact_submit is used. No external result is newly imported.

12. **Execution exception.** Two initial own-note tail reads violated
    the task-specific private-memory restriction before it was fully
    applied. They were stopped; there were no private-memory writes,
    sibling private-memory reads or private-recall proof premises.
    This exception is recorded in the source ledger and natural report.
    Other requested no-Goal/no-actor/no-gate/no-credential/no-external-
    publication/no-successor boundaries are preserved.

Independent whole review is still needed. The author review found no
remaining internal carrying gap, but that assessment is not verification.

# END SELF_AUDIT.md


---

# BEGIN STATE_DELTA.json

{
  "execution_backend": "PHAROS",
  "round": 53,
  "worker": "stage11r2b",
  "status": "AUTHOR_UNVERIFIED_COMPLETE_GLOBAL_PHASE_AND_OCCUPIED_GAP",
  "direct_native_predecessors": ["9c6765dbbdd8695f", "edce6d1507222d53", "ac6edaca56e3ddfa"],
  "new_author_results": [
    "Smooth physical Hessian and undivided all-tangent sign reconstructed inside this whole proof",
    "Actual phase circles force radial as well as angular constancy; physical Green lift propagates it over the complete wall",
    "Actual residual dual equals one optical dual on every outgoing outer observation; full complex source conditions retained",
    "Sharper optical source floor P>=e rho_D and hence e>=rho_D",
    "Full incoming/outgoing outer radiation constraint and finite-frequency inner Hessian",
    "Two actual phase entries imply incompatible global constants for positive residual",
    "NEW INITIAL native-parameter selection pays a nonempty full physical source-gap neighborhood"
  ],
  "old_frozen_member_qualified": false,
  "old_frozen_member_changed": false,
  "outer_phase_entry_occupied": false,
  "physical_stationary_class_occupied": false,
  "physical_state_class_occupied_author_claim": true,
  "new_fact_ids": [],
  "fact_submit_calls": 0,
  "goal_operations": 0,
  "new_actors": 0,
  "mathematical_computations": 0,
  "automatic_successor": false,
  "route_worth_continuing": "yes",
  "first_remaining_practical_arrow": "Independent whole review, then actual feasible quantitative decrease or boundary/regularity mechanism; the global exclusion itself supplies no uniform price or minimizer",
  "execution_exception": "Two initial reads of own notes before task-specific private-memory restriction was fully applied; stopped, no private writes or private-memory mathematical premises"
}

# END STATE_DELTA.json


---

# BEGIN DEPENDENCY_GRAPH.mmd

flowchart TD
  N9["native 9c: complete inverse, Green, physical shape and DtN"] --> H["P2: physical Hessian and undivided sign — new AUTHOR"]
  NE["native edce: complete original source and FF4 optical law"] --> O["P5–P7: optical self-pairing and radiation — new AUTHOR"]
  N9 --> G["P3–P4: phase circles and complete Green propagation — new AUTHOR"]
  H --> G
  G --> O
  NA["native ac6: actual source and explicit finite initial selection"] --> C["P8–P9: NEW INITIAL occupied strict-gap class — new AUTHOR"]
  N9 --> C
  NE --> C
  O --> R["Whole R53 exclusion theorem — AUTHOR_UNVERIFIED"]
  C --> R
  A["R51, R52, helper advice — motivation only"] -. "reconstructed internally, not predecessors" .-> R

# END DEPENDENCY_GRAPH.mmd


