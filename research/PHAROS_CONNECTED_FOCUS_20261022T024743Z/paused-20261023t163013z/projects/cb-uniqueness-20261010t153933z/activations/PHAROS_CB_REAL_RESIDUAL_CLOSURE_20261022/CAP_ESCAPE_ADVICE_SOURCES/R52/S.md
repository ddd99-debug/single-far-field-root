# Compact physical minima, the complete Hessian, and its stationary degeneracy

execution_backend: PHAROS. Worker stage11r2b, R52.
Status: AUTHOR_UNVERIFIED. One whole proposition and proof, not a fact.
No fact_submit or gate is authorized in this round.

## Fixed original experiment and reference

Fix the preassigned k>0 and d in S², and p(x)=exp(ik d·x) with coefficient
exactly one. A legal CB material is a nonempty bounded path-connected
open subset of R³ with compact connected embedded one-sided C∞ complete
boundary and connected own exterior. Its total field U_E=p+s_E solves
(Δ+k²)U_E=0 in its entire exterior, U_E=0 on its entire boundary, and s_E
is outgoing. Use FF4: s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Freeze EXACTLY the first output (D^0,B^0)=(D*,B_af) of accepted
fact_id ac6edaca56e3ddfa, with every finite design parameter, positive
channel scale, physical source, coefficient, root, and executed amplitude
unchanged. In particular B^0 is the actual moved wall, not the old torus
called B0 in that fact or in the advice. The reference gap, reaches,
channels and support clearances are positive.
These freezes specify the reference construction. Under subsequent
independent ordinary wall graphs the complete physical fields are
resolved anew; no old asymptotic source formula or root equality is
asserted to remain valid, and no retuning is performed.
Its original residual
R^0=Obs(U_B^0-U_D^0) has e0=||R^0||_X>0. Here

 A={50/k<|x|<52/k},
 X=H²(A;C) ⊕ H²(S²;C).

The first norm counts each Cartesian multiindex of order at most two
once; the second counts the function, covariant gradient and Hessian,
with full complex FF4 and ordinary sphere area. Inner products are
conjugate-linear in the first entry. Obs includes both components.
No scalar compatibility condition, substitute observer, inward
continuation, new incidence, new frequency, or angular cutoff is used.

The same accepted fact supplies a fixed smooth real complete outer
normal velocity v_* on Γ_B^0 with

 V_*=Obs P_B^0(q_B^0 v_*),   A_*=(R^0,V_*)_R>0,               (S1)
 D J(0)[(0,v_*)]=-A_*,       J=||R||_X²/2.

Explicitly v_* is the accepted old polynomial transported to the actual
first-output wall by its normal dot product, equation S8 of that fact.
P_E denotes the full outgoing Dirichlet solver and q_E=∂ν_E U_E.
The normal ν_E points from material into its own exterior.

Fix smooth independent collar extensions on the complete reference
walls Γ_E^0, E=D,B, supported in |x|<44/k. The reference graph is
X_E(h_E)(y)=y+h_E(y)ν_E^0(y); its ambient extension is Φ_E(h_E).
Only Φ_E acts on E. No extension is applied to the other material.
All Sobolev norms below are on these fixed compact reference walls.
Put P_{E,r}=(I-Δ_{Γ_E^0})^r and ||h||_{E,r}²=<h,P_{E,r}h>,
for r=4,12. These are auxiliary geometry norms and do not change X.

## A. An occupied compact relaxation and actual finite regularity

For any fixed finite M_D,M_B>0 one may choose τ_D,τ_B>0, before
minimizing, sufficiently small that

 K={h: ||h_E||_{E,12}≤M_E, ||h_E||_{E,4}≤τ_E, E=D,B}          (S2)

has all the following properties. The ratios M_E²/τ_E² avoid the
discrete spectrum of (I-Δ_{Γ_E^0})^8. All its graphs lie strictly
inside paid physical safety margins: independent global isotopies,
positive reaches and marked channels, strictly nested distinct
materials, connected entire exteriors, complete inverse bounds,
and fixed support/observation clearance. If the native five-input
class is desired, its finite-regularity inequalities and original
transverse-zero stability tests also hold strictly; smooth members
belong to that class. This uses
||h||_{H8}≤||h||_{H4}^{1/2}||h||_{H12}^{1/2}, followed by H8→C6.
It does not assert that finite-regularity walls are legal C∞ endpoints.

Moreover the same guards can ensure, simultaneously on K,

 e0/2 ≤ ||R(h)||_X ≤ 3e0/2,
 D J(h)[(0,v_*)] ≤ -κ,      κ=A_*/2>0.                     (S3)

The velocity in the second inequality is the fixed REFERENCE height
v_*; away from zero its current normal component is
(ν_B^0·ν_B)v_*. It is not reselected from the current residual.

K contains 0 strictly, is weakly compact in H12×H12, and is compact
in C^{10,α}×C^{10,α} for each 0<α<1. The actual physical weak problem
and observation extend to these graphs; h↦R(h) is C², indeed smooth
as an H1 inverse/observation map on a C1-small open reference chart.
J attains a minimum J_min on K and

 0<e0²/8≤J_min<J(0).                                      (S4)

The strict upper bound comes from a feasible initial step along v_*,
not from an assumed optimization algorithm. Without the additional
smallness (S3), attainment and the formulas below still hold for any
physically safe class (S2), but neither positivity nor this uniform
outer derivative sign is asserted.

## B. The actual residual adjoint and both physical wall Hessians

At any graph under consideration let Γ_E be its complete current wall,
H_E=div_{Γ_E}ν_E, Λ_E=∂ν_E P_E, A_E=Obs P_E, σ_D=-1 and σ_B=1.
Define one residual-generated bounded real dual

 λ_R(w)=Re<R,w>_X,   a_E=A_E^*R,   c_E=Re(q_E conjugate(a_E)). (S5)

For the full Poisson column P_{E,y}(x) per physical area and its FF4
Q_E(ω,y), the density means exactly

 a_E(y)=Σ_{|α|≤2}∫_A ∂^αR(x) conjugate(∂^αP_{E,y}(x)) dx
       +Σ_{j=0}²∫_{S²} ∇^j F_R : conjugate(∇^jQ_E(ω,y)) dω. (S6)

No density is freely prescribed. All appearances of a_D and a_B use
this SAME R and the complete master norm. For real current normal
velocities f=(f_D,f_B), put
Lf=-Σ_E σ_E A_E(q_E f_E).
For additive current normal graphs, the complete formulas are

 U'_{E,f}=-P_E(q_E f_E),
 dot q_{E,g}=-Λ_E(q_E g_E)-H_E q_E g_E,
 dot a_{E,g}=A_E^* Lg-Λ_E^*(g_E a_E)-H_E g_E a_E,             (S7)

 U''_{E;f,g}=P_E[
       f_E Λ_E(q_Eg_E)+g_E Λ_E(q_Ef_E)+H_Eq_E f_Eg_E],         (S8)

 J'[f]=-Σ_E σ_E∫_{Γ_E} c_E f_E dS,
 H_J[f,g]=Re<Lf,Lg>_X
    +Σ_E σ_E Re∫_{Γ_E}conjugate(a_E)
       [f_EΛ_E(q_Eg_E)+g_EΛ_E(q_Ef_E)+H_Eq_Ef_Eg_E]dS.         (S9)

The dot denotes pulled scalar material traces. In (S7), Lg includes
both walls. The -H_Eg_Ea_E term is the physical-area transport term;
its omission gives an incorrect Hessian. All cross-wall interaction
is in the full Gauss–Newton term and in the actual residual adjoints.
There is no mixed second field derivative between independent bodies.

At a merely H12 graph a current-normal chart need not preserve H12.
The actual differentiable chart is the fixed reference one. For
reference variations v,z, write at the current wall
V_v=v_Eν_E^0=f_vν_E+T_v and V_z=z_Eν_E^0=f_zν_E+T_z.
Define II_E(T,W)=D_Tν_E·W and

 β_E(v,z)=II_E(T_v,T_z)-T_v·∇_Γ f_z-T_z·∇_Γ f_v.
 D_h²J[v,z]=H_J[f_v,f_z]-Σ_E σ_E∫ c_E β_E(v,z)dS.            (S10)

Also, with J_E^surf the exact reference-to-current area Jacobian,

 w_E=J_E^surf(ν_E^0·ν_E)>0,
 D_{h_E}J=-σ_E w_E(c_E∘X_E) in H^-12(Γ_E^0).                (S11)

The normals, areas, transport and all curvature terms in these
identities are actual current ones. Every actual q zero is retained.

## C. Exact stationary cancellation and the remaining sign condition

The complete outgoing operators obey

 Λ_E=S_E+iT_E,
 T_E=k/(16π²) F_E^* F_E,                                  (S12)

where S_E and T_E have real symmetric physical-area kernels, and
F_E b is the full FF4 of P_E b into unweighted L²(S²).
The latter identity is the radiation identity, not the observer norm.
On smooth walls S_E has order one and principal symbol -|ξ|_g;
T_E and the Gauss–Newton kernel are smoothing. On H12 graphs only
the finite kernel expansion and oscillatory assertion below are used.

On one wall write q=u+iv, a=s+it, c=su+tv, and M_b for multiplication
by a real scalar b. The EXACT real symmetric DtN part is

 M_s S M_u+M_u S M_s+M_t S M_v+M_v S M_t
 =M_c S+S M_c+[M_s,[S,M_u]]+[M_t,[S,M_v]].                 (S13)

Its full radiation quadratic term is

 Q_rad(f)=2∫ f[t T(uf)-s T(vf)]dS.                         (S14)

Thus the unrestricted normal Hessian has diagonal order-one symbol
-2σ_Ec_E|ξ|_g. If c_E=0 on a wall, both order one AND real order zero
vanish there; the curvature multiplier and chart correction vanish
as well. The surviving real DtN contribution is a double commutator.
The full Hessian still contains L*L and (S14), with the indicated
wall signs. They are not zero just because they are smoother.

For ξ≠0 let Π_ξ project tangent vectors onto the orthogonal complement
of ξ^sharp. The degree -1 symbol, including the wall sign, is

 h_{E,-1}(y,ξ)=-σ_E |ξ|_g^-1
   [∇s·Π_ξ∇u+∇t·Π_ξ∇v].                                 (S15)

This assertion is valid as a finite high-frequency asymptotic at
H12 graphs: for real smooth reference packets, whose physical normal
component is f_N=χ cos(Nψ), with |dψ|>0,

 H_J[f^(N),f^(N)] =
  (2N)^-1 ∫χ² h_{E,-1}(y,dψ)dS+o(N^-1)                    (S16)

whenever c_E=0. Here χ includes the positive finite-regularity
reference/current normal factor; the other wall is held fixed.
The vector f^(N) has f_N on this wall and zero on the other wall.
The corresponding polarized assertion holds on every fixed finite
span of packets. It does not assume all-orders smooth symbols on
finite-regularity walls.

At an interior physical minimum, or on a wall whose two cap
multipliers both vanish at a minimum of (S2), the necessary pointwise
condition is, for EVERY tangent vector τ,

 -σ_E[(∂_τ s)(∂_τ u)+(∂_τ t)(∂_τ v)]≥0.                  (S17)

This is the undivided condition, including at q=0. On an open set
where q≠0, c=0 is equivalent to a=i b q for a real b.
With j_q=Im(conjugate(q)∇q), (S17) becomes

 -σ_E(∇b·τ)(j_q·τ)≥0 for every τ.                         (S18)

If j_q≠0 it is equivalent to ∇b=η j_q with -σ_Eη≥0.
Thus η≥0 on D and η≤0 on B. If j_q=0 the symbol condition
imposes no condition on ∇b. No global argument, logarithm, phase,
or division across a zero is used. The sign-compatible symbol has
a characteristic direction ξ parallel to j_q, and is never an
elliptic degree -1 symbol on a two-dimensional nonzero-q patch.

Conditions (S17)–(S18) are necessary, not sufficient for the complete
Hessian or for a minimum. In the specialization of a constant b on
a whole wall, the S contribution vanishes exactly, but

 Q_rad(f)=2b k/(16π²)||F_E(q f)||²_{L²(S²)}.                (S19)

This is an identity for that specialization, not an assertion that
the actual residual adjoint has constant b.

## D. The full constraint system and the precise regularity branch

At a minimum h of (S2) there are nonnegative multipliers λ_E,μ_E,
unique under the stated active-gradient independence, satisfying

 λ_E(||h_E||_{E,12}²-M_E²)=0,
 μ_E(||h_E||_{E,4}²-τ_E²)=0,
 λ_E P_{E,12}h_E+μ_E P_{E,4}h_E
                       =σ_E w_E(c_E∘X_E).                 (S20)

The complete second-order test is nonnegativity of

 D_h²J[v,v]+Σ_E[λ_E||v_E||_{E,12}²+μ_E||v_E||_{E,4}²]       (S21)

on the critical cone: active constraint derivatives are ≤0 and
D_hJ[v]=0. Formula (S10) is retained in D_h²J.
No fixed-volume or fixed-area constraint is part of the original
physical problem or has been added silently.

If λ_E+μ_E>0 and there are no additional contact reactions, that
wall is C∞. This is a sufficient artificial-constraint bootstrap,
not a necessity theorem for regularity. A quantitative safe version is

 ||h_E||_{H^{m+8}}≤(λ_E+μ_E)^-1
             ||σ_Ew_E(c_E∘X_E)||_{H^m},                   (S22)

for every available integer m≥0. It follows directly from the
reference spectral multipliers. Local physical boundary regularity
then iterates it. One need not assume the advice's sharp Hölder
gain: a conservative C^{r,α}→H^{r-2} right-side estimate yields
C^{r+4,α} at the next step. Each finite bound includes the complete
physical inverse and the inverse multiplier.

A cap can be active with zero multiplier. If λ_E=μ_E=0, (S20)
gives c_E=0, and at most two cap tangent hyperplanes do not remove
the local negative-symbol test. Thus (S17) still holds on that wall.
This branch has no positive-order elliptic energy supplied by J.
It has not been proved rough or smooth by the present argument.

The specific occupied class in A satisfies the stronger conclusion

 λ_B M_B||v_*||_{B,12}+μ_B τ_B||v_*||_{B,4}≥κ,
 λ_B+μ_B≥κ/max{M_B||v_*||_{B,12},τ_B||v_*||_{B,4}}>0.        (S23)

Consequently EVERY minimum of this class has a smooth outer wall.
For fixed caps and fixed reference, its outer walls have finite
uniform bounds in every fixed order. No positive inner multiplier
is inferred. In particular the joint interior-stationary branch
is EMPTY in this small class: the outer first derivative in (S3)
never vanishes. The generic physical-stationary formulas above
remain the interface for other safe classes or a zero-multiplier
inner wall; they do not assert occupancy of a joint stationary point.

## E. An occupied fully smooth artificial alternative

The distinction between physical and artificial regularity can be
made with the SAME frozen experiment, not a freely prescribed field.
Replace (S2), explicitly, by the different compact constraint

 K_joint={||h_D||_{D,12}²+||h_B||_{B,12}²≤M²},               (S24)

where M>0 is chosen sufficiently small before minimizing. If H4
guards are retained, choose them strictly larger than M so they
are redundant and inactive. This is a new auxiliary norm constraint,
not a change of k,d, source, observer, reference or a physical
claim about the independent caps.

All safety, residual and descent bounds of A hold on K_joint.
Every minimizer satisfies (S4), has active joint cap, and has one
common multiplier λ satisfying

 λ≥κ/(M||v_*||_{B,12})>0,
 λ P_{E,12}h_E=σ_Ew_E(c_E∘X_E), E=D,B.                    (S25)

Therefore BOTH walls of every minimizer are smooth legal distinct
CB walls. This is an occupied, positive-residual, fully smooth
constrained minimum in the original physical experiment. The known
physical descent is outward at the cap:

 D G_joint(h)[(0,v_*)]=-D J(h)[(0,v_*)]/λ>0.               (S26)

It cannot be used as a feasible descent within (S24). This supplies
counterpressure to the implication “compactness plus elliptic
constraint regularity yields zero residual,” not a counterexample
to CB uniqueness or to all global variational methods.

## F. Other constraints and the exact unresolved endpoint

If genuine geometry constraints G_α(h)≤0 are added and are C² with
a constraint qualification, (S20) has the additional
Σ_α η_α D_EG_α on its LEFT, η_α≥0, and (S21) has
Σ_αη_αD²G_α. A gap constraint generally acts on BOTH walls.
Nonsmooth contact constraints require their actual normal cone.
Pointwise height contact can give Radon-measure reactions; derivative
contact can give derivatives of measures. Even a positive Sobolev
multiplier does not give the smooth bootstrap above with such
uncontrolled reactions. These contacts are not present in (S2)
or (S24), whose actual geometric safety margins are strict.

The first-order ordinary common-kernel/source question from R51 is
not settled. The new second-order test applies to actual residual
duals at minima and not to every arbitrary common annihilator.
The actual residual-generated nonconstant phase branch at a joint
stationary wall has not been globally classified or excluded.
No unpenalized zero minimum, exact equal-FF4 pair, renewed target
price, invariant iteration, or general CB/SC theorem is claimed.
The occupation results are for the declared artificial compact
classes, with their surviving constraints and positive residuals.
