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
