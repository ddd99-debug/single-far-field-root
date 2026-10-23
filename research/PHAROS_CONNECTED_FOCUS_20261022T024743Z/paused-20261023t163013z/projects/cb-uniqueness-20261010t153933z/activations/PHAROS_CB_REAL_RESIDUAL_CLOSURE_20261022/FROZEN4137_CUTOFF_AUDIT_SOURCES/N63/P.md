# N63 — complete author proof and frozen-qualification audit

AUTHOR_UNVERIFIED. This proof uses native 428d11a65fe08077 for its
supplied-family weak forms, uniform complementary and receiver bounds,
all-mode value propagation, exact roots and complete physical source
identities. Native 4137c40c3effdb9e supplies the literal finite state.
Native ac6edaca56e3ddfa is read only to audit its own selection.
GM940b9aa61a8df706 (N62) supplies the definition of the quantity being
investigated, not an accepted lemma. No N60/N62 derivative claim or
other AUTHOR proposition is a predecessor.

The proof proves one energy-defect reduction and states exactly where
the old qualification still fails to pay its smallness. It does not
relabel that failure as nonexistence of a physical correction.

## P1. Exact subtraction, all moments, and the inlet work identity

All spaces and fields are as in S1. The three moments of E_j=w_j-φ_j
are exactly zero. For any t∈W,
a_u(E_j,t)=-a_u(φ_j,t).                               (P1.1)
No order-one cavity field has been estimated as a small error.

For real u, A_u and J_u are real. The seed φ_j has zero trace at
S_T. Thus a_u(φ_j,E_j)=overline(B_u(φ_j,E_j)).
By complementary orthogonality and symmetry of B_u,
Z_jj=B_u(w_j,φ_j)=D_seed,jj+B_u(φ_j,E_j).
Testing (P1.1) with E_j therefore gives the exact COMPLEX identity
a_u(E_j,E_j)=D_seed,jj-overline(Z_jj).                (P1.2)
In particular
Re a_u(E_j,E_j)=D_seed,jj-θ_h² A_jj.                 (P1.3)
Its imaginary part is the actual full radiation work. The latter is
consistent with Im Z=-kF_w*F_w; it is not an extra incident load.

Let V=V_j^I∈W have zero trace at S_T. Since V has that zero trace,
a_u(V,E_j)=overline(a_u(E_j,V)) even though a_u itself is not
Hermitian on arbitrary pairs. Indeed all possible anti-Hermitian
terms are on S_T and their pair with V is zero. Using (P1.1),
Re a_u(E_j-V,E_j-V)
 =D_seed,jj-θ_h² A_jj+Re a_u(V,V)+2Re a_u(φ_j,V).
This is Δ_Ij. Adding the exact mass and spherical DtN correction
proves the first identity in (6). An arbitrary nonzero-sphere trial
would require extra cross terms and is not allowed here.

The positive-reference bound (1) has an elementary constant. For
v∈H¹(B_T), the divergence identity for x|v|² and Young's inequality
give
3||v||L2²=T||Tr v||L2(S_T)²-2Re∫ v x·∇bar(v),
||v||L2²≤(2T/3)||Tr v||L2(S_T)²+(4T²/9)||∇v||L2².
On every spherical harmonic, -Λ_Lap has eigenvalue (l+1)/T≥1/T.
Consequently Q_u≥α||∇v||²+T^-1||Tr v||², and (1) follows.
This controls all spherical harmonics. No angular cutoff has entered.

The residual-dual identity is also exact:
a_u(E_j-V,t)=-a_u(φ_j+V,t), t∈W.
Applying the already paid native complementary inverse M_W proves
the first inequality of (12). This inverse retains the negative
cavity mode as well as all positive modes; removal of the three k²
modes is not a claim of positive Helmholtz energy on W.

## P2. Complete receiver ports, coercive reference energy and forcing

At a straight cut in channel p, with x pointing from receiver into
tube, the ν-th coefficient is I_ν exp(κ_νx)+R_ν exp(-κ_νx).
At x=0 its outward receiver conormal is κ_ν(I_ν-R_ν)
=κ_ν(2I_ν-f_ν). Physical disk area is ρ_p², so its integrated
conormal coefficient is ρ_p sqrt(λ_ν-r_p²)(2I_ν-f_ν).
Green's identity on the entire receiver gives precisely (2).
Interactions between mouths are inside a_R. Higher incoming modes,
all reflected modes, actual cut area and every stub remain.

For the reference coercivity, extend an arbitrary receiver trace f_p
across its cut into the unused straight part of the tube. On 0<s<2ρ_p
use the full disk series
v_ext(s,t)=χ(s/ρ_p)Σ_ν f_pν exp(-sqrt(λ_ν)s/ρ_p)ψ_ν(t),
where χ=1 on [0,1], is linear to zero on [1,2], and is zero thereafter.
This is an H¹ lifting; a smooth approximation has the same estimates.
The extension tubes are disjoint, fit into the paid straight collars,
and avoid every material wall except their zero-side boundaries.

The uncut decaying extension has gradient energy
Σ_ν ρ_p sqrt(λ_ν)|f_pν|². The product rule and |χ'|≤1 give
||∇v_ext||²≤(2+μ^-2)Σ_ν ρ_p sqrt(λ_ν)|f_pν|².
Also
||v_ext||L2²≤ρ_max²/(2μ²) Σ_ν ρ_p sqrt(λ_ν)|f_pν|².
Because r_p≤μ/2,
sqrt(λ_ν-r_p²)≥(√3/2)sqrt(λ_ν)
for EVERY ν. Extension by zero through the remaining material gives
an ambient H¹ function Ev with unchanged outer-sphere trace. Therefore
Q_0(Ev)≤C_lift Q_R(v),
||Ev||H1≤C_E||v||R,
C_E²=1+(2/√3)[2+μ^-2+ρ_max²/(2μ²)].                 (P2.1)
The ambient bound in P1 with α=1 gives
||v||H1(R)²≤C_lift Q_R(v)/c_B. Moreover P(v,v)≤Q_R(v).
Adding these proves (3), with its explicit c_O.

Now let V=V_j^O have zero sphere trace and z=w_j-V.
As in P1 the mixed a_R terms are Hermitian when one factor is V;
the port form is Hermitian on all factors. Thus
Re A_R(z,z)=Re g_j(w_j)-2Re g_j(V)+Re A_R(V,V)=Δ_Oj.
Since Tr z=Tr w_j on S_T, adding the mass and spherical correction
gives the second identity in (6). Notice that g_j(w_j), not g_j(V),
is the total supplied work. The actual conormal cannot be replaced
by a Dirichlet cap integral.

For the residual-dual estimate let r=g_j-A_R(V,.). Restrict r to
the zero-cut space and solve there using the actual native inverse:
a_R(z0,t)=r(t), ||z0||H1≤M_R0||r||R'.
This particular solution has zero cut traces and retains all forcing.
The remainder zH=z-z0 satisfies the homogeneous interior receiver
equation on zero-cut tests. Native428 P3.4 is therefore applicable
to zH, not to z. It gives
Re A_R(zH,zH)≥min(c_rec,1)||zH||R².
The full equation for zH is
A_R(zH,t)=r(t)-A_R(z0,t).
With b_R an actual continuity bound for A_R,
||zH||R≤(1+b_R M_R0)||r||R'/min(c_rec,1).
Add z0 to get (11)--(12).
For example one may use
b_R=2+k²+C_T,R²||Λ_T||H1/2→H-1/2,
where C_T,R is the fixed receiver-to-sphere trace bound. There is no
division by a disappearing cut area in this formula; the port term
is part of ||.||R. This is also a direct audit that a forced receiver
has not been assigned homogeneous coercivity.

## P3. Quantitative compact lower terms from already paid base bounds

This section makes the compact terms in (6) quantitative at the same
h. A new qualitative weak-limit assertion would not suffice.

Use the native bounds, enlarged over the finite three columns,
||E_j||H1(B_T)≤C_I N_I, ||w_j||H1(R)≤C_O N_O,
N_I=h^(3/2), N_O=h^(3/2)exp(-μ/h), |u|≤C_root h³.     (P3.1)
If the native bound is recorded as C(h^(3/2)+|u|), take the explicit
C_I=C(1+C_root h^(3/2)) at this h. All constants below belong to this
fixed finite geometry. Let the entire inlet and housing cap areas
be ≤a_I h² and ≤a_O h², respectively; fringes are included.

### P3.1. Interior cavity L² after exact three-mode subtraction

Let δ_K be the distance from k² to the rest of the complete Dirichlet
spectrum of K0, after removing exactly the three degree-one modes.
Native428 P2, using its accepted predecessor be009, gives δ_K>0.
In particular the first radial l=0 mode below k² is NOT removed.

For g∈L²(K0), subtract its three orthogonal mode projections and
solve (-Δ-k²)v=g_perp, v|∂K0=0, v⊥span{φ_1,φ_2,φ_3}.
The full eigenfunction expansion gives
||v||L2≤δ_K^-1||g||,
||Δv||L2≤(1+k²/δ_K)||g||.
The integration-by-parts Hessian identity on a ball with Dirichlet
boundary has a nonnegative boundary-curvature term. Therefore
||D²v||L2≤||Δv||L2. Also
||∇v||²≤||v||||Δv||. It follows that one may take
K_K²=δ_K^-2+δ_K^-1(1+k²/δ_K)+(1+k²/δ_K)²,
||v||H2≤K_K||g||L2.                                 (P3.2)
The estimate can first be checked for finite spectral sums and then
passed to the H² limit. No new spectral truncation of the field occurs.

Let T_ν be the fixed smooth-ball bound
||∂νv||L4(∂K0)≤T_ν||v||H2,
and T_I the ambient trace bound ||Tr E||L4(∂K0)≤T_I||E||H1.
These are full Sobolev trace operator norms on fixed smooth surfaces.
Choose C_ctrl so
|a_u(v,t)-a_0(v,t)|≤C_ctrl|u|||v||H1||t||H1            (P3.3)
on the cavity/control collar, at the actual root. It follows directly
from the known coefficient suprema of A_u-I and J_u-1 divided by
|u|, with the continuous value at u=0.

Extend v in (P3.2) by zero out of K0. It belongs to W. The lift equation
gives a_u(w_j,v)=0, and a_0(φ_j,v)=0. Integrating derivatives onto v
in K0 and using L(E_j)=0 yields
∫K0 E_j bar(g)
 =-(a_u-a_0)(w_j,v)-∫∂K0 Tr E_j ∂νbar(v).             (P3.4)
The Z-volume terms vanish because ALL three moments of v vanish.
They have not been dropped by a nonresonance assumption.

Hölder on the complete inlet caps gives
||Tr E_j||L4/3≤sqrt(a_I)h T_I C_I N_I.
Let Φ=max_j||φ_j||H1. Combining (P3.2)--(P3.4) gives
L_K(h)=K_K[
 T_ν sqrt(a_I)h T_I C_I N_I
 +C_ctrl|u|(Φ+C_I N_I)],
||E_j||L2(K0)≤L_K(h).                               (P3.5)
This is the useful extra power h. It was obtained using the full
fixed-cavity adjoint after exact mode subtraction, at the actual u,
without a zero-control replacement or an h limit.

### P3.2. Sealed exterior and all receiver pieces

Let C_ref be the native uniform receiver reflection-extension bound
in H¹. Let T_C be the ambient H¹-to-L⁴ trace bound on ∂C, and S_Γ the
H¹/²(∂C)-to-L⁴ embedding bound. The complete trace g=Tr_∂C w_j is
supported on the actual caps. Hence
||g||H-1/2(∂C)
 ≤S_Γ||g||L4/3
 ≤b_cap h C_O N_O,
b_cap=S_Γ sqrt(a_O) T_C C_ref.                       (P3.6)
The convention for the dual H^-1/2 norm fixes the displayed constant.

Use the actual sealed-housing outgoing Dirichlet solver at this C.
There are fixed finite constants P_L,P_T such that its full Poisson
extension satisfies
||P_C g||L2(G_C∩B_T)≤P_L||g||H-1/2,
||Tr_S_T P_C g||H1/2≤P_T||g||H-1/2.                 (P3.7)
Here is the applicability argument, rather than a free backward
continuation estimate. Solve the adjoint zero-Dirichlet problem for
an arbitrary L² test on the fixed truncated exterior using the
sealed inverse. Local elliptic regularity at the smooth housing
gives its normal trace in H¹/², bounded by that L² test norm. The
adjoint spherical DtN enforces the full transparent boundary;
at the sphere it can equivalently be treated using its exterior
extension. Green's formula gives the first bound by transposition.
For the second bound, the sphere is separated a fixed positive
distance from the housing. The same transposed Green construction
for sphere traces, or local elliptic estimates on an intervening
annulus followed by a trace inequality, gives P_T. Only the fixed
sealed problem and smooth separated sets occur. P_L,P_T can be
recorded as these exact operator norms or as their certified upper
bounds from the sealed inverse and atlas. They are not claimed
numerically known from the published native packet.

On G_C the physical lift has no volume moment forcing and the control
map is identity. Its exact Poisson extension is P_C g. Thus (P3.7)
applies to the actual w_j, with no altered source.

The remaining receiver consists of straight thin stubs and the entire
rounded-mouth neighborhoods. Let their neighborhood union have
volume ≤v_O h³. Disk Poincare on the straight pieces and Hölder/L⁶ on
the rounded pieces give
||w_j||L2(stubs/rounding)
 ≤[ρ_max/μ+v_O^(1/3)h S_B C_ref] C_O N_O.
Using (P3.6)--(P3.7), define the explicit bounds
L_O(h)=[ρ_max/μ+v_O^(1/3)h S_B C_ref+P_L b_cap h]C_O N_O,
T_O(h)=P_T b_cap h C_O N_O.                           (P3.8)
No energy in a fringe or transition strip is deleted.

### P3.3. Remaining inlet-side volume and complete compact corrections

Outside K0 every inlet correction equals w_j. Decompose that fluid
into the middle tubes, rounded endpoint neighborhoods and receiver.
Let v_I h³ bound the volume of all needed endpoint neighborhoods,
including inlet overlaps with K0; overcounting is harmless. In a
curved literal tube let g_min,g_max be the known positive metric
bounds. Transverse disk Poincare gives the constant
C_tube=sqrt(g_max/g_min)ρ_max/μ.
The global ambient Sobolev bound pays the rounded neighborhoods.
Consequently a sufficient whole-volume bound is
L_Ij(h)=L_K(h)+[C_tube+v_I^(1/3)h S_B]C_I N_I+L_O(h). (P3.9)
The sphere trace of E_j equals that of w_j and is bounded by T_O.
Control coefficients are already included in L_K.

Because ρ_max≤3ℓ_max h/(2k), every term in
L_Ij/N_I is explicitly O(h)+O(|u|/N_I)+O(h exp(-μ/h));
the constants are exactly those in (P3.5), (P3.8), (P3.9).
In particular bounded energy alone was not misidentified with small
energy: an actual smoothing power was derived for the compact volume
terms. At the root |u|/N_I≤C_root h^(3/2).

For any zero-sphere trial V, ||E-V||L2²≤2(L_Ij²+||V||L2²),
and analogously in the receiver. The boundary correction is bounded
in absolute value by C_Λ T_O². These prove (9). Apply (1),(3),(6)
and replace a possibly negative Δ by its positive part to get (10).
The replacement weakens a sufficient upper bound only; no lower-bound
interpretation is attached to it.

## P4. Localization, admissible full-cell trials and all annuli

For an annulus of radii a and 2a,
a^-1||v||L2(annulus)≤(28π/3)^(1/3)||v||L6.
The full outside-core H¹ term and the rim gradient term each cost
at most the global H¹ norm. Summing the finite m annuli gives
Γ_I(z)≤C_loc,I||z||H1.
For the receiver use the full extension (P2.1), so
Γ_O(z)≤C_loc,O||z||R.
This is an estimate for all of each transition annulus; no trace
supported only on an ideal disk is substituted.

The quantities in N62 S(5) use z=kx, without changing the physical
field amplitude. Direct change of variables gives
||v(z/k)||L2=k^(3/2)||v||L2,
||∇_z v(z/k)||L2=k^(1/2)||∇_x v||L2.
The annular term transforms with k^(1/2). Thus Γ_z≤K_k Γ_x.
Triangle inequality, (10),(12), and the definitions of N_I,N_O now
prove (13), including the correct exponential normalization.

Here is a concrete class of trials to make the reduction reviewable.
It is not necessary to assume their approximation error small.

At each inlet use the COMPLETE native flat junction correction e_in:
the lower half-space has background -X3, the attached positive tube
has zero side wall, and its disk trace is
f_in=(D0+Λ_H)^-1 1.
The correction is in homogeneous H¹ and L⁶, as proved in native428
P5. Its coefficient for mode j is -ρ_p q_j(ξ_p), with
q_j=q0 sqrt(3/(4π))ω_j. This includes signed or zero components.
The first disk coefficient alone is not used as the trial field.

Flatten the two ACTUAL unrounded faces using their signed defining
coordinates and a coordinate along the rim. Their independent-gradient
margin gives a local inverse. Match the exact cylinder on its straight
collar and the smooth cavity or housing graph on its face. This gives
a comparison from the sharp reference junction to the actual sharp
junction on the paid cell neighborhood. Its finite coefficient and
inverse constants are the norms of this specified chart. At fixed h
it is merely an admissible coordinate construction; no uniform small
rounding deformation is asserted.

The smoothed-min material is contained in the sharp material, so the
sharp fluid is contained in the rounded fluid. A zero-wall sharp
profile can therefore be extended by zero into the additional rounded
fluid and remains an admissible H¹ function. The charted full cell,
cut off to zero before the edge of its cell neighborhood, produces
V_pre,j. This observation avoids illegally treating its old sharp
wall as an actual boundary condition for the physical solution.

Set
V_j^I=V_pre,j-Σ_i φ_i L_i(V_pre,j).                   (P4.1)
This enforces ALL three exact moments. The second term is retained
in its H¹ norm, L² norm, form energy and Γ_I. Its coefficient can
be bounded directly by the known cell support and the vanishing
of φ_i on the cavity wall; it is never silently set to zero.

For an outlet use the entire harmonic half-space plus finite negative
tube ending at the scaled cut -M. Its full Robin boundary form uses
D0 and forcing 2D0 I_pj, with the ACTUAL complete incoming sequence.
The homogeneous reference energy is the gradient energy plus the
positive full cut energy, so the Lax-Milgram construction is directly
coercive. All modes are retained; for a prescribed ground component
it agrees with the native complete exit cell on the truncated tube.
Use the actual sharp-junction chart, cut off on the exterior side,
and extend by zero into the rounding layer to obtain V_j^O. One may
instead include a separately bounded entire higher incoming tail;
it must appear in the residual r_O and every bound. The main theorem
allows either choice and does not assume that a higher-mode error
has already vanished.

All trial integrals in (4),(5),(9),(13) are thus on known mathematical
functions and fixed actual charts. They include the cutoff derivatives,
their transition annuli, the full sharp-cell rim energy in the ACTUAL
rounding band, and the moment correction. In particular the residual
of the zero extension across the old sharp wall is included in r_I
or r_O. It cannot be discarded because the rounded fluid is larger.

The limiting cell's finite gradient energy makes its far tails tend
to zero and its shrinking-band energy tend to zero by absolute
continuity. This observation explains why a future small-h theorem
is plausible, but is NOT used to qualify the already frozen h_*.
Neither a numerical value nor an algebraic edge rate has been supplied
for those integrals in the old selection. The exact values at h_*,
or proved upper bounds for them, remain comparison-function costs.

There are two independent ways to use the reduction:
(1) evaluate the actual real works Δ and the lower-order formulas;
(2) estimate the complete trial residual dual norms, including the
rounding/transition forcing, then use the OLD inverse constants.
Both give (13). Neither is paid merely by knowing the scalar outlet
mass defect. Taking V=0 in the triangle estimates recovers the
fully paid coarse bound
ν_I≤K_k(2+m a_*S_B)C_I,
ν_O≤K_k(2+m a_*S_B C_ref)C_O.                        (P4.2)
It is finite and need not be small.

## P5. Source assembly and the exact same-h budget interface

This section is a conditional consumer of a cap derivative bound,
not a proof that the unverified N62 derivative theorem has passed.
It shows precisely what an energy estimate would have to pay.

Let a be the new scalar housing/profile parameter at the literal
old base, with old h and rows fixed, and assume the finite smooth
family and same small root exist near a=0. Such a local family does
not alter the base or reselect h. Let
H=Σ_p P_(C_a,y_p(a))R_p^t, F=H^infinity, G=F*F,
b=4πF(-d), c=(A-ikG)^-1 b.
Let Hhat=θ_h^-1 w^phys on G_Ca, Fhat=Hhat^infinity,
Ghat=Fhat*Fhat, bhat=4πFhat(-d),
chat=(A-ikGhat)^-1 bhat.
Every one of the three columns is present. Define
Δ=Hhat-H, z=chat-c, Berr=v_h^phys-U_Ca.
The complete physical source identity of native428 gives
U_D=U_Ca+Berr+Hhat chat.
Subtracting the source matrix equations and differentiating gives
z=Mhat^-1(δb+ikδG c),
z'=Mhat^-1(δb'+ikδG'c+ikδG c'-Mhat'z),
Xi=[U_D-(U_Ca+Hc)]'
   =Berr'+Δ'c+Δc'+Hhat'z+Hhat z',                   (P5.1)
where Mhat=A-ikGhat. The volume moment densities cancel by the SAME
full equation Zα=b_h; their derivative is also zero after all terms
are differentiated. There is no independent complex source.

Assume supplied finite derivative bounds ||Berr'||≤B1h³,
||Δ||≤D0≤1, ||Δ'||≤D1 and Ghat≥g_h I. These are honest additional
derivative inputs; (P3.1), or C0 transfer alone, does not give them.
In the full Yplus norms put
H0=||H||, H1=||H'||, Cc0=|c|, Cc1=|c'|, A1=||A'||,
D=H0+1, Γ=(k g_h)^-1, cF=1/(4π).
Let Cb be the full H²(S²) point-evaluation bound for b. Define
g0=cF²(2H0+1), g1=2cF²D, g2=2cF²H1,
z0=Γ(Cb+k g0 Cc0),
m0=A1+2k cF²D H1, m1=2k cF²D,
z1=Γ(Cb+k g1 Cc0+m1 z0),
z2=Γ(k g2 Cc0+k g0 Cc1+m0 z0),
C1=Cc0+z0+D z1, C0=Cc1+H1 z0+D z2.                 (P5.2)
The complete Gram product gives
||δG||≤g0D0, ||δG'||≤g1D1+g2D0,
||Mhat'||≤m0+m1D1.
Thus |z|≤z0D0, |z'|≤z1D1+z2D0. Substituting in (P5.1) and
using D0D1≤D1 proves ||Xi||≤B1h³+C1D1+C0D0.
In particular the actual third component of chat is retained.

For the normalized cap measure transported to the old housing chart,
let e_base be the old summed mass error, M0 its TV bound, and assume
the supplied first derivative TV bound M1. For fixed rows, subtract
the transported Poisson kernel at the cap center BEFORE differentiating
the complete cap integral. Source-gradient and diameter estimates give
D0=√3(K0 e_base+K1 d_ap M0),
D1=√3(Ka0 e_base+Ka1 d_ap M0+K0 ω+K1 d_ap M1),         (P5.3)
if the summed absolute cap-mass derivative is at most ω.
Kernel derivatives include housing, endpoints, normals and physical
area. The parameter derivative of a point mass in TV is not invoked.

If the N62 proposed scalar-test theorem is separately supplied, it
would allow ω=C_der[hL²+h^(3/4)+ν_I+ν_O+ε_tail].
Our AUTHOR estimate (13) can then be inserted as B_E. This is exactly
(14). The source assembly (P5.1)--(P5.3) has been proved here; the
derivative estimate itself has explicitly remained a conditional
interface. It is not an accepted downstream consequence.

The exact actual-start predictor is
R_pred(a)=R_h(0)+R_src(a)-R_src(0),
R_h=U_Ba-U_Da, R_src=U_Ba-[U_Ca+Hc].
It obeys
R_h(a)-R_pred(a)=-∫_0^a Xi(t)dt.
If Xi is differentiable on the actual proposed segment and
sup||Xi'||Yplus≤Λ_Xi, the fundamental theorem of calculus gives
||R_h(a)-R_pred(a)||X≤|a|Ω_cert+(a²/2)Λ_Xi.
This proves the conditional budget (15),(16). The actual outer-only
ordinary segment has constant inner field; it is distinct from this
new correlated profile family. The current outer field and q_B enter
R_src and its gain and are not replaced by their initial values.

No conclusion about the sign or size of
||R_pred(a)||X-||R_h(0)||X follows from (13). This is the separate
signed-predictor task. All profile-dependent constants C_der, Ka0,
Ka1, H1, Cc1, A1, B1, M1 and Λ_Xi must belong to the SAME actual
profile f and normalization of a. Replacing f by sf and a by a/s
does not manufacture a smaller physical transfer price.

## P6. Audit of what the old qualification actually pays

Native428 Appendix A pays the small-h geometry/inverse/root/receiver
thresholds, Δ_G≤g_*/2, Eplus≤τ_plus, specified conormal tests and
literal initial bindings. Its formulas are
e_H=√3(K0 e_mass+K1 d_ap M_TV),
e_c=2(Δ_b+kΔ_G C_c)/(kg_*),
Eplus=C_bg K0 h³+e_H C_c+(H_*+e_H)e_c.
Native4137 SP6/HP3 sets one initial tolerance, including
Eplus(h_*)≤S0 η/2048, at one compatible n,h and all six roots.
Nativeac6 §8.2 has its own (8.5), including value, full Gram and
protected conormal errors; it is not a license to identify its
different initial selection with 4137.

The precise situation in (13) is as follows.

* The bounded-energy constants C_I,C_O,M_W,M_R0,c_rec are paid.
  The ordinary forward values, full load and full Gram errors are paid.
* The geometric/trace/spectral constants in P1--P3 are finite fixed-body
  constants. Their formula is explicit here; a numerical certified
  upper value is not present in the published selection. In particular
  finite P_L,P_T do not mean that the old tolerance included them.
* The compact terms in (9) now have an actual quantitative h/|u|
  bound. This is stronger than merely asserting compactness.
* The normalized diagonal defect Δ_I/h³ contains the ACTUAL control
  work D_seed,jj(u)/h³. The original |u|≤C_root h³ bounds it, but
  does not compare it with the full transported-cell work.
* The normalized receiver defect Δ_O/[h³exp(-2μ/h)] contains (7).
  Its incoming higher tail and energy are bounded by native428, but
  its diagonal work relative to the trial is not one of the old
  cap-mass, observer or conormal error tests.
* The alternative residuals in (12) include the flux discrepancy
  on the former sharp wall exposed by rounding, cutoff commutators,
  actual port operator mismatch and all remote receiver coupling.
  These are definite independent tests, not successful-output
  predicates. The old scalar moduli do not state their size.

Here is a direct algebraic countercheck to an unsafe replacement.
On R² let f=e1, l=e2, and for 0≤t≤1 define
B_t=[[2+t,1],[1,2]], A_t=B_t^-1, x_t=B_t f.
Then A_t x_t=f exactly. B_t is positive definite, and its largest
eigenvalue is at most 4 by its maximum absolute row sum. Thus A_t
has coercivity at least 1/4. The measured scalar l^t x_t is exactly
ONE for every t; this is a nonzero unchanged cross response.
With the fixed trial v=B_0 f=(2,1)^t, x_t-v=t e1, so
f^t x_t-2f^t v+v^t A_t v
 =(x_t-v)^t A_t(x_t-v)=2t²/(3+2t).
At t=1 the energy defect is 2/5 despite zero scalar measurement
error. This respects the entire algebraic
variational identity and coercivity. It refutes a scalar-to-energy
replacement based on those algebraic features alone.

This is NOT a construction of physical housings with identical old
observations, and it does NOT hold A_t fixed. The actual geometry
fixes its operator and its solution. Consequently it is not a
counterexample to a possible stronger theorem using all the native
geometric/PDE structure. Its role is narrower: the missing receiver
diagonal work cannot be erased by an appeal to a scalar mass test
plus an abstract coercive identity. The same distinction applies
to tuning the real Schur matrix while leaving the actual control
work in the energy identity.

Two direct attempts have therefore been completed:
(i) polarization plus exact roots reduces inlet localization to
a real diagonal control-work defect, with compact terms now priced;
(ii) full receiver Robin polarization reduces outlet localization to
the exact incoming/cut-response work, with forced residual and all
compact terms priced. A third replacement by the paid cap mass fails
at the algebraic step above. No actual physical incompatibility has
been established.

The coarse paid bound (P4.2), substituted into the conditional (14),
is a genuine sufficient upper certificate using old energy constants.
The native inequalities do not compare that profile-dependent quantity
with (15). A large resulting number is neither a necessary cost nor
a lower obstruction. A new same-h estimate of (4),(7) or (12), with
its actual constants, could still make the test pass.

The next useful proof target is therefore specific: bound the complete
normalized diagonal work defect or its residual-dual version on the
literal old geometry, including its rounded sharp-wall residual.
A new h selection, new source rows, new CW, scalar C0 interpolation,
or a signed predictor calculation does not by itself settle that
target. This packet ends the assigned bounded audit; no automatic
successor or physical correction is executed.
