# Complete proof and physical-price audit

execution_backend: PHAROS. AUTHOR_RESEARCH / UNVERIFIED.
All new assertions below belong to this one object. No intermediate author
claim is treated as a fact. The direct native inputs actually used are
91c17995419db195 (repaired N37), 9c6765dbbdd8695f (full physical forward
and conormal mechanism), ac6edaca56e3ddfa (one frozen first-H instance),
and affc6ad13adab66d (its full source and finite costs).
The endpoint fact 51343c4890a489e9 is used only to identify the already
accepted budget criterion. A36, fact 3079f11ab880c409, is a scope
comparison for qualitative closure, not an assumed priced inverse.

## 1. Quantifier order and the normalization that changes the budget

Fix the actual pair, complete unit-plane fields, physical metrics, actual
q_D zero chart, full Dirichlet and DtN operators, supports and observer.
Next fix the independent sequence b_m in (S1). Only after this select
the uniform phase data and finite forward constants. The variables e,
θ, ε=θe and N are controller parameters. Until (S11) is imposed, e is
an amplitude parameter and is NOT asserted to be an independently
variable residual of the frozen pair. Its actual residual is one fixed R.

Native 91c17995419db195 P §§1–3 gives a tensor K0=χ²S0 with
div(K0J_D)=0, S0 positive on the fixed annulus, and a continuous
real-linear map r↦L_r with
div(L_rJ_D)=r, supp L_r⊂A1, ||L_r||C^m≤c_m||r||C^m.
Its coordinate construction integrates μ(R,φ)Rr, where dS=μR dR dφ.
Thus the needed compatibility is exactly ∫r dS=0. There is no
coordinate-area substitution.

Let δ_c>0 be the small C0 radius in that native construction, reduced
so its positive finite-phase coefficients have a fixed margin. Choose
λ0≥max(1,2b_0/δ_c). For every r in (S1), r/λ0 lies in the same small
ball. Its tensor K0+L_(r/λ0) admits the SAME finite covectors, squared
partition and cutoffs. The noncollision margins for φ_i±φ_j are fixed.
Multiply the amplitudes by √λ0. The resulting exact tensor is
Kbar_r=λ0K0+L_r. Positivity and all coefficient margins precede e.

For clarity, on a finite chart the coefficient has the form
c_lj(r/λ0)=c_lj(0)+T_lj(L_(r/λ0)),
where T_lj is a fixed smooth linear tensor-coordinate map and
c_lj≥c_min>0. The amplitude is
a_lj=√λ0 χζ_l sqrt(c_lj).
Repeated product and chain differentiation shows that its C^m norm is
bounded by a finite expression in b_0,...,b_m, the fixed chart data,
λ0 and c_min^-1. Taking the finite sum gives A_m<∞.
This establishes UNIFORM derivative control on the whole box; merely
bounding ||r||C0 would not establish it.

Now multiply every amplitude, including the neutral ones, by √e.
The tensor becomes eKbar_r, whose divergence is er. It is positive for
every e>0 even when eλ0<1. The printed general-profile convention
λ(r)≥1 in N37 is a sufficient construction, not a necessary restriction
on a positive tensor already factored in this way. In contrast,
K0+L_(er) would keep a neutral baseline of size one. We do not use it.

## 2. Complete jets and direct passage to master X

Native N37 P §5 differentiates the exact full physical wall problem.
For an arbitrary real supported h and its total compensator
g=H_Dh²+2h Re[Λ_D(q_Dh)/q_D],
the first jet W and compensated second jet Z satisfy
W=-E_D(q_Dh),
Z|Γ_D=2i h Im(conj(q_D)Λ_D(q_Dh))/conj(q_D).                 (1)
This is the complete outgoing Λ_D. Its smoothing radiative part is
retained. Expanding h=Σh_j gives every ordered term
h_iΛ_D(q_Dh_j) and every curvature product h_i h_j.
Scaling h by √e scales g and Z by e, and W by √e. These are exact
identities in a fixed forward map. They do not claim homogeneity of
the nonlinear scattered field or its incident load.

N37's repaired P(6.6), with the complete operator construction of
§§6a–6e, states for its finite affine q-coordinate phases
|N∫ b h A_qh dS-(1/4)∫br dS|
              ≤C_* A_8²||b||C8/N.                           (2)
Here A_qh=Im(conj(q_D)Λ_D(q_Dh)); the sign is carried by r.
The diagonal, mixed and smoothing terms are already all included
in (2). A_8 is bounded uniformly by §1.

We use (2) directly with the master observer kernels. On the entire
closed annulus 50/k≤|x|≤52/k and all real angular directions ω, the
full exterior kernels are
k_x(y)=∂ν_y Φ_k(x-y)-Λ_D[Φ_k(x-·)|Γ_D](y),
k_ω^∞(y)=∂ν_y exp(-ikω·y)-Λ_D[exp(-ikω··)|Γ_D](y).
Their integrals against boundary data give E_D and FF4, without
conjugation. Source derivatives of each kernel are uniformly bounded
to every fixed order: the explicit incident test is separated from
Γ_D, and the full fixed DtN maps H^(j+1) to H^j. The same bounds hold
after each observation derivative through order two. Angular charts
cover the entire sphere, with fixed metric conversion constants.

Choose a fixed cutoff ω_A=1 near every carrier support and A1,
supported where q_D≠0. For each observation derivative use
b=ω_A ∂obs^α k/conj(q_D), |α|≤2, in (2).
Their source C8 norms have a common finite bound. Multiply by 2i in
(1), integrate each resulting pointwise derivative bound over the
finite annulus/sphere, and sum the finitely many derivative orders.
This proves
||N Obs Z-(i/2)Obs E_D(r/conj(q_D))||X≤C_av/N.                (3)
The same proof in Yplus is available when needed. There is no
identification of N37's complex-collar norm or N48's out norm with X,
and no inward continuation from far-field smallness.

After amplitude scaling, A_8,e²=e A_8², so (3) is exactly Ce/N
for Z_e. All metric, physical density, cutoff and full-kernel factors
stay in C_av. The e dependence is not removed by concealing the
neutral baseline inside that constant.

In the actual q chart every carrier phase is affine with nonzero
covector. Repeated integration by parts against the preceding smooth
kernels, including their observation derivatives, gives
||Obs W_N||X≤C_L N^-L                                    (4)
for any fixed integer L. Each constant uses finitely many amplitude
and kernel derivatives and is uniform on (S1). Thus M_N in (S4) is a
well-defined finite supremum of explicit FORWARD responses, not an
inverse price. No monotonicity or lower decay estimate is used.

For a fixed normalized profile the noncollision calculation gives
||h_N||L²²→(1/2)Σ_j∫a_j² dS>0. The neutral positive tensor makes the
last quantity positive even when r=0. For large N, q_Dh_N is nonzero.
If its outgoing field had zero full far field, complete exterior
uniqueness would force its boundary trace to vanish. Hence W_N≠0.
This is why the linear term cannot be silently deleted.

## 3. The full physical maps and all interactions

Take fixed two-sided whole-wall collars of D and B, with widths below
their actual tubular radii, their positive gap margin and their
clearance to {|x|=44/k}. Let
T_Eρ(y+tν_E(y))=χ_E(t)ρ(y)ν_E(y), E=D,B,
with χ_E=1 near zero and zero before the collar ends; extend by zero.
The ambient map is Ψ_E,ρ=I+T_Eρ. For each fixed j, let E_E,j be a
bound for T_E:C^j(Γ_E)→C^j(R³), including the dimensionless weights
L0^(i-1), L0=1/k. These constants include all inverse collar-width
powers from cutoff differentiation and the actual normal-chart
derivatives. They may be very large for this positive-h body.

On Ω_E=B_(45/k)\closure(E), retain the complete space
V_E={v∈H¹(Ω_E;C):TrΓ_E v=0}.
If F=I+D(T_Eρ), J=det F and C=JF^-1F^-T, the weak operator is
A_E(ρ)[u,v]=∫Ω_E(C∇u·∇bar v-k²Ju bar v)
                 -<T_45 Tr u,Tr v>,                         (5)
where T_45 is the FULL outgoing sphere DtN, with every Hankel
multiplier. The fixed load is
ell_p(v)=<∂r p-T_45 p,Tr v>.
All ambient maps are identity near that sphere. Therefore neither
p nor ell_p changes. All hidden fluid, cavity and channel modes are
in V_D. The actual K_E=||A_E(0)^-1|| is finite; for D the native
bound may include C_n(1+2/(kg_K t_h²)). It is not replaced by the
three-dimensional Schur inverse.

Finite matrix differentiation in (5) gives
||A_E(ρ)-A_E(0)||≤C_A,E||D(T_Eρ)||∞.
For K_E C_A,E||D(T_Eρ)||∞≤1/2 the complete inverse is ≤2K_E.
On a slightly smaller C1 ball its analytic inverse and the fixed
separated observation map give bounded first, second and third
derivatives of O_E(ρ)=Obs(U_(E_ρ)-U_E).
This is the mechanism in native N37 §4 and 9c Part II; the all-wall
outer version and master observation are also explicit in ac6 §5.

Let x_N=s h_N+s²g_N/2, s=√(εN). Native N37 P(8.1)–(8.2),
now with the uniform constants from §1, gives
||x_N||C^j≤H_j sN^j+(G_j/2)s²N^(j+3),
||O_D(x_N)-s Obs W_N-(s²/2)Obs Z_N||X
 ≤C[s³N^5+s⁴N^8+(sN+s²N^4)³].                            (6)
If sN³≤1, the last line is ≤C_rem s³N^5 after increasing the
fixed constant: s⁴N^8/(s³N^5)=sN³, and
sN+s²N^4≤2sN. The requirement that x_N remain in the full inverse
ball is separate and retained.

The ordinary inner term is y=ε f_D. The exact integral identity
O_D(x+y)-O_D(x)-D O_D(0)y
 =∫_0^1 [D O_D(x+t y)-D O_D(0)]y dt
and the uniformly bounded Hessian imply
||O_D(x+y)-O_D(x)+ε Obs E_D(q_D f_D)||X
 ≤C ε||f_D||C1 (||x||C1+ε||f_D||C1).                       (7)
This one identity includes the ordinary/carrier term, the
ordinary/compensator term and all higher interactions. It uses the
full map, not an addition of separate physical responses.

For the actual outer body, the same argument gives
O_B(ε f_B)=-ε Obs E_B(q_B f_B)+E_B,rem,
||E_B,rem||X≤C ε²||f_B||C1².                              (8)
The q_B in (8) is its own current unit-plane conormal. Residuals are
observed in a fixed external annulus, not pulled onto a moving wall.
Consequently the exact residual is R+O_B(ρ_B)-O_D(ρ_D); its separate
two arguments produce no additional cross-body Hessian.

By (3), s²Z_N/2=ε(i/4)E_D(r/conj(q_D))+O_X(ε/N).
Divide (6)–(8) by ε, and bound the linear term by
s M_N/ε=M_N√(N/ε). This proves (S8).
Replace s by us and εf by u²εf at each u∈[0,1].
Compensation then persists exactly, the effective direction is u²εL,
and each error is bounded by the same ε times (S8).
The corresponding field excursion is O_X(ε), uniformly on (S1).
A straight interpolation of the final graph would not retain this
second-jet cancellation; it is not used.

## 4. One frequency for a whole normalized class and all fixed orders

Fix N0 large enough for the preceding full estimates.
For each ε>0 small, superalgebraic (4) guarantees a nonempty set in
(S6), hence a least integer without any monotonicity assumption.
Let β>0 be arbitrary. Choose one fixed integer L with
β(L-1/2)>1. At the trial integer n=ceil(ε^-β),
√n M_n≤C_L n^(1/2-L)≤C'_L ε^[β(L-1/2)]≤ε
for all sufficiently small ε. The trial also exceeds N0 and
ceil(log(2/ε)). Therefore N(ε)≤ceil(ε^-β).                 (9)
This is a subpower upper bound for EVERY β; it is not an inversion
of a presumed exponential tail or a lower decay law.

The first two terms of (S8) satisfy
C_av/N→0 and M_N√(N/ε)≤√ε.
For each fixed positive power p, (9) implies ε^c N^p→0 whenever
c>0, by choosing β<c/p. In particular
sN³=√ε N^(7/2)→0,
√ε N^(13/2)→0,
||x_N||C1≤C(√εN^(3/2)+εN^5)→0.                          (10)
Thus the full inverse ball and all response hypotheses hold on one
positive interval. Equation (S7) follows with d_b(ε)→0.

For fixed j and α<1/2 choose β so
β(j+1/2)<1/2-α and β(j+4)<1-α.
Substitution of (9) in (S9) gives the claimed ε^α bound.
The selected N is the same for every j; only the proof's fixed β and
the resulting constant vary with j. We do NOT take a minimum over
infinitely many order-dependent smallness thresholds.

To make a bound on the entire interval 0<ε≤ε_* at a fixed high order,
first use the asymptotic bound on 0<ε<ε_j. On the compact remaining
amplitude interval [ε_j,ε_*], a single sufficiently large trial integer
meets the selector test for every ε after accounting for the floor.
The selected frequencies are therefore bounded there. The fixed profile
box bounds all their coefficients at the chosen order. Enlarge that
order's constant. This gives finite fixed-order bounds without requiring
ε_* to satisfy infinitely many unrelated inequalities.

## 5. Complete geometry, inverse, area, field and conormal prices

Differentiating (S5) in u and integrating gives
∫||∂uρ_D||C^j du
 ≤H_j sN^j+(G_j/2)s²N^(j+3)+ε b_j,
∫||∂uρ_B||C^j du≤ε b_j.                                 (11)
Apply the fixed collar extension to obtain (S9).
These are whole-path costs, not just endpoint displacements.

Choose finitely many low-order smallness thresholds from the frozen
pair: ||Dw_E||∞≤1/4, the inverse condition following (5), a complete
C² tubular/reach stability radius, displacements below one eighth
of the gap and observation clearance, and, if using the marked
q_D chart later, the native C6-to-C1 conormal stability radius.
Equations (9)–(10) and their fixed-order analogues meet all these
conditions for a common ε_*>0. The smallness pertains to the actual
same-body constants; it is not asserted affordable at the actual e_R.

The map I+w_E is globally invertible: for each y, x=y-w_E(x) is a
contraction. Its singular values lie in [3/4,5/4].
It is an ambient isotopy, preserving nonemptiness, complete boundary
connectedness, material path connectedness and connected own exterior.
The two collar supports can be chosen disjoint using the fixed gap.
The inner map fixes the outer wall and maps B to itself; the outer
map is identity near D. Their composition therefore transports the
entire pair and its shell, preserving shell connectedness as well.
The fixed normal-coordinate charts and separated pairs of wall points,
with C² displacement small, give a positive lower tubular radius.
For a marked fluid ball of radius c at a channel core, bi-Lipschitz
control maps it to a set containing a ball of radius 3c/4 about the
image core. Thus each originally positive channel and mouth clearance
has a positive lower bound. Independent displacements smaller than
the gap reserve preserve strict nesting and distinctness. The inner
material never disappears into h=0.

For the inverse Ξ=(I+w)^-1, DΞ=(I+Dw∘Ξ)^-1. At order j≥2,
D^jΞ=-(DΨ∘Ξ)^-1
 Σ_(partitions π, |π|≥2)
       (D^|π|Ψ∘Ξ)[D^|Q1|Ξ,...,D^|Q_|π||Ξ].                 (12)
Every inverse derivative on the right has smaller order.
Differentiate (12) in u, using
∂uΞ=-(DΨ∘Ξ)^-1(∂uw∘Ξ), to price the inverse path.
A conservative bound at order j uses a_j+1 and finite polynomials
in the already bounded derivatives through j+1. Those are bounded
uniformly at each fixed order by §4.

The exact physical surface formulas are
ν_new∘Ψ=F^-Tν/|F^-Tν|,
J_surf=det F |F^-Tν|,   dS_new∘Ψ=J_surf dS.                (13)
Repeated product, inverse and chain differentiation prices normals,
metrics, area and reciprocal area through order j by a_j+1 and
fixed finite factors. Regraphing over a sufficiently nearby wall
uses its nearest-normal projection, whose derivative is invertible
by the same reach and C² margins. Applying (12) to that coordinate
inverse gives a conservative order j+2 price. No regraph is needed
to define X, and no physical part of a regraph is omitted from (11).

The full weak inverse variation is bounded by the resolvent identity:
A(ρ)^-1-A(0)^-1=A(ρ)^-1[A(0)-A(ρ)]A(0)^-1.                (14)
Its path variation is bounded by 4K_E² times the coefficient path
variation, and its norm stays ≤2K_E. The corresponding H¹ field
variation is (14) applied to the UNCHANGED ell_p.

For complete collar regularity use the native 9c Part II difference
equation
L_ρ(u_ρ-u_0)=-(L_ρ-L_0)u_0, with zero entire wall trace.
The accepted localized H4 estimate, followed by tangential
differentiation and solving for the highest normal derivative,
extends to every fixed order as in native ac6 §5.4 and affc §8.
Its forcing is a finite Leibniz sum of coefficient differences and
fixed-field derivatives. At order j, a conservative price uses
a_j+6, the full K_E and the complete chart and coefficient norms.
It includes cavity, rounded-lip and channel collars for D.

The exact scalar conormal formula is
q_new∘Ψ=|F^-Tν| ∂ν(U_new∘Ψ).                              (15)
There is no area Jacobian in (15); the distinct area factor remains
in (13). Sobolev trace and embedding, with the preceding collar
estimate, give the same fixed-order path price for q_new.
This also pays the inverse q-coordinate chart when its real
Jacobian has the retained positive singular-value margin.
All these finite derivative losses preserve the power ε^α in (S10).

A transported phase density can preserve its mean by
r_new(Ψy)=r(y)/J_surf(y). Then
∫Γ_new r_new dS_new=∫Γ r dS=0 exactly.
This statement only preserves area balance and gives a priced
transport. It does not identify the next target, preserve a Schur
root, or show that the transported support is the annulus of a
newly recomputed q-coordinate with the required inverse-price bound.

## 6. Subpower normalized envelopes and an actual single-step choice

Here is the precise extension in S. Allow an independently specified
family b_m(e)≥1, locally bounded on positive compact e intervals, satisfying
e^κ b_m(e)→0 for every fixed m and every κ>0.
Choose λ0(e)=max(1,2b_0(e)/δ_c). Use the same phases and cutoffs,
and factor the amplitudes as √λ0(e) times the smooth coefficients
for r/λ0(e). The latter still have the SAME positive lower margin.
All fixed derivatives of the amplitudes and compensators are bounded
by finite polynomials in b_0(e),...,b_m(e), λ0(e) and the fixed
margin inverse. Consequently each amplitude, averaging, remainder
and integration-by-parts constant is subpower in e.

Fix θ0>0 and ε=θ0e. In the selector replace the floor by
max(N0,ceil((1+C_av(e))log(2/e))) and use the actual M_N(e).
The condition remains √N M_N(e)≤ε.
For a trial N=ceil(e^-β), choose fixed L with β(L-1/2)>1.
The factor C_L(e), being subpower, is absorbed by the strict exponent
margin. The floor is also subpower. Thus N(e) is subpower,
C_av(e)/N≤1/log(2/e)→0, and every term of (S8) tends to zero.
Multiplying (S9) by subpower constants still leaves e^α for every
fixed α<1/2. The physical body and all its full inverses are fixed.
This proves the extension; no such envelope is inferred for the
ACTUAL inverse profiles.

For a bounded box, shrink ε_* so d_b≤1/8 and all §5 conditions hold.
If (S11) is supplied, put ε=θe_R in (S7). At each u,
R(u)-(1-u²θ)R
 =u²θ[R+e_R L]+error.
Its norm is at most u²θe_R/8+θe_R/8≤θe_R/4.
The triangle and reverse triangle inequalities prove (S12).
For θ=1/4 the upper factor is 13/16.
For arbitrary actual e_R, the stated minimum θ guarantees ε≤ε_*.
This constructs a single actual physical correction under the
supplied target condition. The profiles, costs and θ are held fixed
through this one path. No update at a different body is inferred.

The native choice must not be reused without calculation. If the
unscaled first-jet size is m_N^ph in N37's original observer norm,
scaling gives m_e,N^ph=√e m_N^ph. Native damping would then be
θ=m_e,N^ph, not our chosen θ0. Its relative linear expression is
e^-3/4√(Nm_N^ph), as follows by substituting
t=√(N√e m_N^ph) into tW_e/(e m_e,N^ph).
The arbitrary-amplitude proof (6), not that native selector, is what
permits useful damping here.

## 7. Reconstructing the exact new-state source without using an author premise

This section credits priceR3 GM9dc8a48cd9b3792e §§1–5 as the lead.
The assertions used here are rederived from the native source identities
and scalar budgets, not imported from that unverified packet.

Keep the one finite n and strictly positive h of native ac6. Let
s_g=2π/n (distinct from the carrier amplitude s), ell>0 and η>0 be
its fixed leading-source norm and angle. Write Σ_u=Y_u(T²),
Y_u=Y0+u fν0, 0≤u≤a. Native ac6 supplies
(1-η/16)s_g²ell≤e_0≤(1+η/16)s_g²ell,
47e_0/64≤e_u≤e_0,
a≤t0 e_0/v0, t0=1/4, a||f||∞<δ/256.                       (16)
The lower bound follows from its complete increment bound in P §7.1, equation (7.3);
it is a bound on the whole executed finite path, not a conjectured
later residual law. Let Kδ={dist(x,Σ0)≤δ/4}. This is a paid complete
collar, separated from Γδ by at least 3δ/4.

At the SAME six-root solution the exact full equations of ac6 P(8.4)
and affc P(6.5) are
Z=t_h² A_n-ikG_h, G_h=F_h*F_h,
b_h=4πF_h(-d), Zα_h=b_h,
U_D*=w_h α_h+v_h^bg.
Set Hhat_h=w_h/t_h, Fhat_h=F_h/t_h and c_h=t_h α_h.
Division gives (S13). In particular c_h,3 is retained even though the
model coefficient c_n=ρ_n(1,i,0)^T has zero third entry.

Outside the complete housing Cδ each lift is homogeneous and outgoing,
and the complementary field minus U_Cδ has those same properties.
By its exact trace and exterior uniqueness,
U_D*=U_Cδ+Eδ(ν_bg+Σ_j c_h,j μ_h,j),
W0-U_D*=Eδ Ξ_h.                                          (17)
No Dirac distribution is inserted into a weak H¹ solution.
The traces μ_h,j and ν_bg are the actual finite physical measures.

Let A_p,h be each actual aperture and y_p its fixed endpoint, and put
m_pj=μ_h,j(A_p,h),
σ_pj=μ_h,j|A_p,h-m_pj δ_y_p.
Then ∫dσ_pj=0 and
μ_h,j=Σ_p(m_pjδ_y_p+σ_pj) exactly. In the separated collar,
Eδσ_pj(x)=∫A_p,h[Pδ,y(x)-Pδ,y_p(x)]dμ_h,j(y).
Consequently
z_u=-W0+Eδg-Eδν_bg
       -Σ_p(Σ_jc_h,jm_pj)Pδ,y_p-Σ_(p,j)c_h,j Eδσ_pj.       (18)
This includes all old physical endpoints, the existing feedback
endpoint, all spreads and the full background. The originally
deleted endpoint has no actual aperture. Finite positive-h traces
are not replaced by point sources.

Every Σ_u lies inside Kδ and outside Cδ. Restricting (17) therefore
gives z_u=-U_D*|Σ_u. The outgoing field U_Bu-U_D* has trace z_u on
its entire wall, so exterior uniqueness proves R_u=Obs E_Bu z_u.
For each source y∈Γδ the same argument gives the exact forward
transfer
Obs Pδ,y=∫Σ_u Obs P_Bu,x Pδ,y(x)dS_u(x).                    (19)
All source/receiver products are separated and smooth, so finite
measure integrals and observation derivatives can be interchanged.
No continuation of the NEW U_Bu through its material is asserted.

We now give source-defined constants for (S15). Put
K_j,0=sup_(y∈Γδ)||Pδ,y||C^j(Kδ),
K_j,1=sup_(y∈Γδ)||∇_Γδ,y Pδ,y||C^j(Kδ).
Include fixed chart conversion if aperture diameter is measured in
Euclidean distance. These constants are finite at every fixed order
by the complete fixed Green/DtN representation and elliptic boundary
estimates; all x and source derivatives are on separated compact sets.

Let fδ=(Re g,Im g,cosφ), H0=Eδ fδ, c0=(1,i,0)^T, and
G_j=||Eδg||C^j(Kδ). The actual raw rows are
v_p=s_g² Jδ(y_p)fδ(y_p).
For the periodic Banach-valued integrand
T_j(θ,φ)=Jδ(θ)Pδ,Yδ(θ,φ)fδ(θ,φ)^T
in C^j(Kδ;L(C³,C)), let M_j,4 bound
(1-∂θ²-∂φ²)²T_j.
Four integrations by parts bound its Fourier coefficient at l∈Z²
by M_j,4(1+|l|²)^-2. This is summable. The Fourier series equals the
integrand by uniform Fejér convergence, and the actual n×n rule
kills every nonconstant frequency except l=nq, q≠0.
Therefore its column error is ≤C_Q M_j,4 s_g^4. Here C_Q is the
finite positive lattice-sum constant after the fixed 2π conversion.

Native affc P §2 supplies Σ|r_p-v_p|≤s_g^8 and the one feedback
row |ζ|≤C_ζs_g^8. Deleting its old row costs at most V_*s_g²,
where V_*=sup Jδ|fδ|. Since s_g≤1, the final complete H_n obeys
||H_n-H0||C^j(Kδ)≤D_j s_g²,
D_j=C_Q M_j,4+K_j,0(V_*+1+C_ζ).                           (20)
This is signed periodic cancellation followed by a finite row bound.
Taking the total variation of the entire signed source first would
destroy this estimate.

The same calculation in the native full source observation norm,
including its continuous far-field evaluation at -d, gives a
constant D_src. The exact passive quotient
ρ(H)=-Im(c0*b(H))/(k||H∞c0||²)
has a finite derivative bound C_ρ on its native neighborhood,
where the denominator is at least half its positive value at H0.
Native affc gives ρ(H0)=1 and 3/4<ρ_n<5/4. Hence
|ρ_n-1|≤C_ρD_src s_g².
Since H0c0=Eδg and c_n=ρ_nc0,
||Eδg-H_n c_n||C^j(Kδ)≤A_j s_g²,
A_j=C_ρD_src G_j+(5√2/4)D_j.                             (21)
The original load and radiation denominator both enter C_ρ.

The already-paid POSITIVE scalar moduli of ac6 P(8.3) are
e_H^+=√3[K_0^+e_mass+K_1^+d_ap M_TV],
e_c=2(Δ_b+kΔ_G C_c)/(kg_K),
Eplus=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c
                          ≤s_g²ell η/32.                 (22)
All denominators K_0^+,K_1^+,H_K can be chosen strictly positive
native upper bounds. No newly desired higher-order norm appears
on the right-hand side.

To see explicitly why the coefficient modulus pays every component,
subtract the model equation from the actual one:
c_h-c_n=(A_n-ikGhat_h)^-1
 [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].
The imaginary energy inequality with Δ_G≤g_K/2 bounds its inverse
by 2/(kg_K), giving e_c. It retains the plus Gram difference, every
cross entry and the third coefficient.

Let H_j=K_j,0 σ_max Σ_p|r_p| bound the complete model columns on the
already frozen source box, and set
L_j=max(1,K_j,0/K_0^+,K_j,1/K_1^+,H_j/H_K).
The exact zero-mass spread formula and the total variation bounds yield
e_H^j:=√3[K_j,0e_mass+K_j,1d_ap M_TV]≤L_j e_H^+.
Using
Hhat_h c_h-H_n c_n=(Hhat_h-H_n)c_n+Hhat_h(c_h-c_n),
and the complementary trace bound, gives
||U_D*-(U_Cδ+H_n c_n)||C^j(Kδ)
 ≤C_bgK_j,0h³+e_H^j C_c+(H_j+e_H^j)e_c
 ≤L_j Eplus.                                             (23)
The last inequality is termwise in nonnegative scalar moduli.
It is not an exterior-to-wall inverse estimate on arbitrary fields.

Combining (21)–(23) gives
||W0-U_D*||C^j(Kδ)≤s_g² Ztilde_j,
Ztilde_j=A_j+L_j ell η/32.
Let C_Y,j be a fixed composition bound under all Y_u and set
W_j=sup_(0≤u≤a)||fν0·∇W0∘Y_u||C^j(T²),
c_-=(47/64)(1-η/16), c_+=1+η/16.
Because W0∘Y0=0, the fundamental theorem of calculus gives
||W0∘Y_u||C^j≤u W_j.
With (16), we obtain
||z_u∘Y_u||C^j
 ≤s_g²[C_Y,j Ztilde_j+t0 c_+ell W_j/v0].                   (24)
A SOURCE-DEFINED choice is therefore
Z_j=[C_Y,j Ztilde_j+t0 c_+ell W_j/v0]/(c_-ell).             (25)
This proves (S15) at every fixed order on the ORIGINAL frozen path.
All constants are finite expressions in the original source margins,
separated forward kernels and fixed charts. No quotient of measured
wall error by measured residual defines them, and no new h or n is
selected as j increases. They are not claimed modest or uniform
across designs.

## 8. Paid ordinary profiles and the exact nonlocal remainder

Let Q_j bound the derivatives of the NEW q_u pulled back under Y_u,
uniformly over this finite path. These are finite complete-forward
bounds by native ac6 §5.4 and its full scalar conormal formula.
For a fixed λ>0 define m_u,λ and J_u as in S.
The exact algebra is
q Re(z conj(q))=|q|²z-iq Im(z conj(q)).
Thus
z-qm=(λ²z+iqJ)/(|q|²+λ²).                                (26)
This identity is pointwise at the NEW wall and is then passed through
the complete E_Bu. It keeps the conjugated coefficients in (18)
when forming J. It does not take absolute values before summing.

Here is an explicit normalized derivative price. Increase Z_j and Q_j
to bound every derivative of exact order j. Define
d_j=Σ_(r=0)^j binom(j,r)Q_r Q_(j-r), j≥1,
n_j=Σ_(r=0)^j binom(j,r)Z_r Q_(j-r), j≥0,
I_0=λ^-2,
I_j=λ^-2 Σ_(r=1)^j binom(j,r)d_r I_(j-r), j≥1.
Differentiating (|q|²+λ²)(|q|²+λ²)^-1=1 proves the reciprocal
bounds I_j by induction. Leibniz then gives, with a fixed
periodic-to-physical atlas factor C_atlas,j,
B_j(λ)=C_atlas,j Σ_(l=0)^j Σ_(r=0)^l
                         binom(l,r)n_r I_(l-r).             (27)
It follows that ||m_u,λ/e_u||C^j≤B_j(λ).
This normal control is defined by the actual source and conormal
before any success test. No inverse problem is hidden in (27).

The entire normalized leftover is precisely G_λ in (S16).
The full physical shell identity illustrates a condition it retains.
On the complete shell B_u\closure D*, UD* has trace -z_u and
normal derivative q_u-Λ_u z_u on Σ_u, with zero trace on EVERY
inner wall component. Its imaginary Green identity, followed by
the outgoing identity for E_Bu z_u, gives
Im∫Σ_u conj(z_u)q_u dS
 =Im∫Σ_u conj(z_u)Λ_u z_u dS
 =k||F_Ru||L²²/(16π²).
Consequently
∫Σ_u J_u dS=-k||F_Ru||L²²/(16π²).                         (28)
This is one scalar weighted moment, not control of all the
kernel-weighted phase observations in (26).

Two tempting constructions do not discharge (S17).

First, a pointwise quotient based on J_u lives on Σ_u, whereas
the physical phase profile in (S2) lives on Γ_D and is sent through
E_D. These are distinct complete Poisson operators on distinct
walls. Even on Σ_u, the formal phase coefficient matching the
regularized term would be
r_out=4|q_u|²J_u/(|q_u|²+λ²).
It is generally supported on the whole wall, need not have zero
physical-area mean, and its implementation would require a separate
outer phase construction. At λ=0, (28) makes its mean nonzero
whenever the residual is nonzero. Dividing by a vanishing q_u is
also not an allowed unregularized physical profile. Subtracting
one bump to balance a mean would add its full observed field and
would not transfer this profile to the inner annulus.

Second, the exact source decomposition can be transferred by (19),
but source transfer is a FORWARD operation. It does not turn its
signed complex density into a real ordinary density plus a supported
balanced phase profile with bounded normalized derivatives.
The full conormal phase, aperture spreads, linked coefficients and
background remain inside (26). Multiplying a known phase profile by
e is valid; it does not find the needed phase profile.

If a triple in (S17) were supplied, linearity of L shows
R_a/e_a+L(v_D,m_a,λ/e_a+v_B,r)
       =G_λ+L(v_D,v_B,r).
Thus (S11) follows with b_j≥B_j(λ)+p_j. This is the exact connection
between the source result and the homogeneous physical theorem.
Ordinary-profile occupancy is proved; affordable augmented inverse
occupancy is not.

## 9. What qualitative closure can and cannot add

It would be too strong to say that no bounded normalized profiles
can EVER be obtained from a compact source class. Here is the
precise qualitative argument and its limitation.

On this fixed pair let T=U_D|Σ=-z and Q=∂ν_B U_D.
Native A36, fact 3079f11ab880c409, gives for
K(h,r0)=traceΣ E_D[-q_Dh+i r0/conj(q_D)]
the H^(1/2)(Σ) range closure ker ell_*, where
ell_*(v)=Re∫Σ v conj(λ_*)dS,
λ_*=i(Q-Λ_B^-T)≠0.
Take the allowed nonzero-q set strictly inside A1.
The actual identity is ell_*(z)=Π,
Π=k||F_R||L²²/(16π²).
Choose the smooth ψ=λ_*/∫Σ|λ_*|²dS, so ell_*(ψ)=1.
Then z_c=z-Πψ belongs to ker ell_* and
||Obs E_B(z-z_c)||X≤C_ψ e_R²,
C_ψ=(k/(16π²))||Obs E_Bψ||X.                              (29)
There is no substitution of Q for the true q_B in a physical
outer shape derivative; Q appears only in the exact inner-range
annihilator supplied by A36.

For any independently specified bounded C² source set on this
fixed wall, its closure is compact in H^(1/2).
Indeed it is bounded in H², and in the native surface eigenbasis
the squared H^(1/2) tail above eigenvalue Λ is at most
(1+Λ)^(-3/2) times the squared H² bound. Finite mode projections
are bounded in finite dimension, which proves total boundedness.
Projection v↦v-ell_*(v)ψ preserves this property.
The forward map Obs E_B:H^(1/2)→X is bounded by the full weak
inverse and separated observation.

For a chosen absolute normalized tolerance, take a finite net in
this projected source set. By the A36 range closure each net
center has one smooth (h,r0) approximant in that tolerance.
There are finitely many such controls; their maxima at each fixed
C^j order define a finite simultaneous profile box.
The sign/normalization conversion to (S2) is f_D=-h, r=-4r0.
This is a qualitative uniform C∞-seminorm bound at a fixed
approximation tolerance, not just a separate finite-Sobolev control.

However, the finite-net argument supplies NO quantitative bound on
those maxima in terms of the available physical allowance.
It also leaves the actual optical defect C_ψe_R in normalized
units. Unless that defect is paid, this argument does not give
(S11) at accuracy 1/8. Even when it is paid, its unspecified
large profile constants determine the tiny forward threshold
ε_* and the actual total-cost certificate.

The source bounds (25) therefore remove a possible compactness
obstruction but do not complete the necessary JOINT comparison.
For one target, declaring the norms of some selected approximants
to be finite after finding them is not an affordable price.
For a future family, selecting a fresh unpriced box after every
output is not an invariant input class.

This also explains why no impossibility theorem is claimed.
A36 supplies qualitative compatibility after a scalar correction;
another quantitative nonlocal argument might pay (S17).
The present work isolates the missing quantitative estimate, rather
than refuting its physical feasibility.

## 10. Schedule tests with actual lower-order reserves

The following are analytic tests of the derived certificates. None
constructs a sequence of bodies.

(a) Fixed frequency is an actual obstruction for this carrier.
Fix one normalized profile and N with W_N≠0. Let ε→0 with
s=√(εN). Equations (6)–(8), now with all N-dependent constants
fixed, give
O_D(ρ_D)-O_B(ρ_B)=√(εN) Obs W_N+O_X(ε).
Hence the norm divided by ε diverges like
√N||Obs W_N||X/√ε. No bounded effective O(ε) direction removes
that term. Scaling the quadratic jet by e does not make the full
map homogeneous, even when the desired phase profile is zero.
This refutes the FIXED-FREQUENCY inference only.

(b) A polynomial frequency can pay response and fail high geometry.
Fix a nonzero normalized profile. For every fixed j, differentiating
the finite carriers gives
||∇^j h_N||L²²
 =N^(2j)[(1/2)Σ_l∫a_l²|dφ_l|^(2j)dS+o(1)].
The leading coefficient is positive. Every mixed phase is
noncritical, so integration by parts makes its leading integral
o(1); lower differentiated amplitudes lose a power of N.
Thus ||h_N||C^j≥c_j N^j.
By (S4),
||s²g_N/2+ε f_D||C^j≤C_j(s²N^(j+3)+ε).
If sN³→0, the triangle inequality therefore gives the ACTUAL lower
bound ||ρ_D(1)||C^j≥c'_j√ε N^(j+1/2).

Take N=ceil(ε^-β), 0<β<1/13. The superalgebraic first jet allows
a sufficiently large FIXED L to pay the linear error; the nonlinear
error √εN^(13/2) tends to zero. Also sN³→0 and C² heights tend
to zero. Nevertheless the preceding lower bound diverges when
1/2-β(j+1/2)<0. This specific physical sequence does not have
all-order summable geometry. It is not a lower bound for every
possible actuator or every frequency choice.

(c) Uniform renewal WOULD make subpower frequency compatible.
Assume an actual sequence has current versions of (S1)–(S12)
with a common fixed θ0>0, uniform constants at each fixed order,
and all coordinate/prefix costs paid on the fixed reference
manifolds. These are additional, currently unproved physical
hypotheses. Then e_l≤q^l e_0, q=1-3θ0/4, and
a_E,l,j≤C_E,j,α (θ0 e_l)^α.
Summing the actual upper bounds gives (S18).

Let η_E be the native 51343c4890a489e9 low-order allowance at its
chosen reference, or a separately paid recentered allowance.
Let A_E,pre,2 be EVERY already executed physical prefix cost in
that same coordinate convention. Define
b_E=η_E-A_E,pre,2 and require b_E>0, separately for D and B.
The new sufficient entrance inequalities are
θ0 e_0≤ε_*,
C_E,2,α θ0^α e_0^α/(1-q^α)≤b_E, E=D,B.                   (30)
For every fixed j>2 the corresponding sum is finite; it need not
be small. Any additional C6 total-smallness reserve needed to
renew q charts must be paid separately. The exact PDE endpoint
then belongs to the ALREADY accepted conditional fact, not a
new theorem in this packet.

At θ0=1/4, q=13/16. Equation (30) is a concrete fixed-damping
all-order schedule test. It neither supplies those uniform
updated-state hypotheses nor shows the frozen e_0 meets (30).

(d) Smaller damping is not automatically a cure for total cost.
For this certificate, as θ0→0,
θ0^α/[1-(1-3θ0/4)^α] ~ 4 θ0^(α-1)/(3α).
Since α<1/2, the sufficient total bound gets WORSE.
This is an asymptotic statement about this certificate, not a
lower bound on an unknown optimal physical control.
It already prevents the argument "choose every damping tiny,
therefore the total allowance is paid."

For a varying actual damping sequence satisfying the two-sided
law (S12), e_(l+1)≥(1-5θ_l/4)e_l with θ_l≤1/4.
If Σθ_l<∞, use
log(1-x)≥-x/(1-x_max), 0≤x≤x_max=5/16,
to see that the infinite product of these positive factors is
positive. Consequently e_l stays bounded below by a positive
multiple of e_0. This excludes nonstalling for that schedule
under that law; it is not a statement about an unconstructed
physical sequence.

## 11. The exact remaining joint estimate and conclusion

At the frozen output, the missing data are quantitative normalized
profiles in (S17) and bounds p_j that actually fit the current
complete forward and geometric prices. For example one sufficient
finite-order parameter intersection for a single update is

C_av(b)/N≤1/32,
M_N(b)√(N/(θe_a))≤1/32,
C_rem(b)√(θe_a) N^(13/2)≤1/32,
C_mix(b)[√(θe_a)N^(3/2)+θe_aN^5+θe_a]≤1/32,               (31)

together with the actual full-inverse, C² geometry and C6 q-chart
thresholds in §5 and the individual body cost bounds in (S9).
Here b_j includes BOTH p_j and the explicitly paid B_j(λ).
For a genuinely nonstalling tail, those estimates need uniform
current-state versions and the cumulative inequalities (30),
including every prefix and regraph cost. The actual e_a cannot
be replaced by choosing a more accurate seed.

Scaling the entire carrier succeeds at its precise scope: the
averaging certificate is Ce/N, all ordinary terms scale with e,
the unavoidable first jet is explicitly suppressed, and a uniform
normalized profile envelope permits fixed damping and all-order
positive-power costs. Even subpower normalized envelopes suffice
on the fixed body.

What is NOT proved is an affordable envelope for the actual
nonlocal phase inverse, its actual threshold intersection at
the already frozen output, or renewal at later physical states.
The first-H source reconstruction supplies actual source and
ordinary-profile occupancy only. No exact pair or new fact is
claimed; the original CB endpoint remains open.
