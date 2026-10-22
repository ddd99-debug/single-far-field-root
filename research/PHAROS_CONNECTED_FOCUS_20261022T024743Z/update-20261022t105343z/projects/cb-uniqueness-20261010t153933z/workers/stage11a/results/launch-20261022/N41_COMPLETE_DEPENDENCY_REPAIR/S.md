# Actual annular response and the unpaid target tail — complete dependency revision

execution_backend: PHAROS. Worker stage11a, continuation round43.
Status: **AUTHOR_UNVERIFIED complete N41 revision. No new gate or fact.**
This revises the whole S/P of GM 8a60d5bf823868e5, rejected in
run20261022T071840Z_6cd647ce7bee (wrong, zero critical errors, three gaps).
The rejection remains in force for that original object. The present
candidate has not been independently assessed or natively verified.

## 1. Fixed physical objects and the precise accepted construction

### 1A. Quantifiers, original source and complete observation kernel

Fix k>0 and d in S² before choosing geometry, and retain only
p(x)=exp(ik d·x), with coefficient one. A legal CB material is a nonempty
bounded path-connected open set in R³ with compact connected embedded
one-sided C∞ complete boundary and connected complete own exterior.
For such D let U_D=p+s_D be its actual sound-soft Helmholtz total field
on G_D=R³\closure(D), with zero trace on the complete boundary and
outgoing s_D. For outgoing v use the ordinary far field v^∞, so its
full complex FF4 coefficient is 4πv^∞:
v(rθ)=exp(ikr)v^∞(θ)/r+O(r^-2).

The family quantified over here is exactly a finite design and its
selected root family constructed in accepted fact **be009316fe50f7a8**,
statement items 1–4, proof §§1–5, 8–9. Freeze any ONE of that fact's
finite target-adapted designs after its quadrature, passive matrix,
routes, cutoffs and six controls have been fixed. Then let h range
over a sufficiently small positive interval for that same design.
It is not an arbitrary family satisfying three field-norm estimates.
All the construction clauses below identify this accepted family;
(I1)–(I3) remain explicit conditional inputs at their original scope.
Constants and the positive h threshold may depend on the complete
finite design, k,d, fixed collars and any fixed derivative order.

Choose the accepted orthonormal frame (e1,e2,e3), e3=d, and write xi=x·ei.
Put R0=32/k, a=8/k, x0=R0e1, and
 B={(sqrt(x1²+x2²)-R0)²+x3²<a²}.
Use the positive complete inward continuation width ε_B for the
actual U_B supplied by be009316fe50f7a8, proof §1; reduce it below the
tubular radius of ∂B. Put δ=min(ε_B/4,1/(2k)), b=a-δ and
 C={(sqrt(x1²+x2²)-R0)²+x3²<b²},  Γ_C=∂C.
The accepted single-valued continuation W of U_B is defined on ALL G_C,
including the whole layer B\closure(C). No continuation through deep
material of C is assumed. Let V=U_C, g=W|Γ_C, and P=P_C, the complete
outgoing Dirichlet Poisson map on G_C with physical-area kernel P_y.
Thus W=V+Pg and Pf=∫Γ_C P_y f(y)dS_y.

Use the same real collar K={dist(x,∂B)≤δ/4}. Before m,h are selected,
choose the accepted η>0 so that for every y∈Γ_C the ENTIRE kernel
P_y and one tangential source derivative extend boundedly and
single-valuedly, holomorphically in the observer variable, to
O_(2η)={z∈C³:dist(z,K)<2η}; V has the same extension.
The maps y↦P_y^∞ and ∇Γ_C,y P_y^∞ are bounded in C⁰(S²) for the
complete sphere. These are the exact kernel conditions proved in
be009316fe50f7a8, proof §1, (1.2)–(1.4), using the full fixed exterior
solver and the separation dist(K,Γ_C)≥3δ/4. Fix
 X=H∞(O_η),
 ||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)),
 K_Y,j=max(sup_y||∇Γ_C,y^j P_y||_X,
           4π sup_y||∇Γ_C,y^j P_y^∞||_C0(S²)), j=0,1.
The exponent j=0 means no derivative. Thus P maps finite source
measures into Y and is Lipschitz in y in this norm. The complex width
is a complete fixed observer width, not an analytic radius through the
drilled material. Set J_∞v=v^∞ in L²(S²,dω), where dω has total area 4π.
Then ||J_∞v||_2≤||v||_Y/sqrt(4π).

### 1B. Exact finite design, routes and smoothing

Let z1 be the first positive zero of the spherical Bessel function j1,
R=z1/k, and K0=B_R(x0). Use the accepted real L²(K0)-orthonormal basis
 φ_j(x0+rω)=N j1(kr)Y_j(ω),  Y_j(ω)=sqrt(3/(4π))ω_j, j=1,2,3,
 q0=Nk j1'(z1)<0.
These functions span the COMPLETE k² Dirichlet kernel of K0; extend
them by zero when forming ambient moments. K0 lies inside C with
clearance greater than 2/k.

For precision, the finite design is the one in be009316fe50f7a8,
proof §§2–3 and 8: quadrature of the three REAL profiles
f1=Re g, f2=Im g, f3(y)=y1/sqrt(y1²+y2²) yields distinct y_p∈Γ_C
and nonzero real row vectors R_p∈R³, p=1,...,m. The rows are the
accepted small perturbations of the cell integrals of (f1,f2,f3).
Their directions ξ_p=R_p/|R_p| are distinct and avoid ±e3.
Use the same finite rows, not newly fitted port loads. Define
 H_m z=Σ_p P_(y_p)(R_p·z), F_m=J_∞H_m, G_m=F_m*F_m,
 (b_m)_j=4π(F_m)_j(-d).
Here * is Hermitian adjoint and · in R_p·z is bilinear. The accepted
quadrature/passive margins give real symmetric G_m>0. Put
 c0=(1,i,0)^T,
 ρ_m=-Im(c0*b_m)/(k c0*G_m c0), c_m=ρ_m c0, 1/2<ρ_m<3/2.
Fix exactly the real symmetric A_m supplied by the accepted interpolation
(8.3), satisfying (A_m-ikG_m)c_m=b_m. Explicitly, for c_m=x+iy and
b_m=u+iv, put X_m=[x,y], Y_m=[u-kG_my,v+kG_mx],
Q=X_m(X_m^TX_m)^-1/2, R_*=Y_m(X_m^TX_m)^-1/2, and
 A_m=R_*Q^T+Q R_*^T-Q(Q^TR_*)Q^T.
The optical identity gives Q^TR_* symmetric. These are the SAME original
plane load and full radiation Gram; neither is prescribed independently.

In dimensionless coordinates z=kx, take the accepted disjoint C∞
embedded arclength routes γ_p:[0,ℓ_p]→R³ joining kx0+z1ξ_p to ky_p,
with interiors in k(C\closure(K0)), straight and normal to the two
walls on fixed positive-length end collars. Fix their positive tubular
radii, mutual clearances and distances from unintended walls outside
the specified end neighborhoods, and from the protected patches below.
Their curvature and every fixed finite derivative are bounded at this
design. These are the actual finite routes constructed in accepted
be009316fe50f7a8, proof §3, not merely a qualitative disjointness label.

Let μ² be the first Dirichlet eigenvalue of the unit disk. The finite
β_p are exactly the accepted row-matching choices (3.3)–(3.4):
 β_p=μ^-1 log(|R_p|/[γ_cell sqrt(3/(4π))ℓ_p³]).
Here γ_cell=-q0 η_cell/k³>0 is the fixed disk entrance/exit constant
of that construction. To specify it, let D0=sqrt(-Δ_disk) for the
Dirichlet disk Laplacian, and let Λ_H be the positive half-space
DtN energy map of the zero-extended trace. Use the accepted energy
trace space E, the completion of smooth compactly supported disk
traces in the norm squared <D0f,f>+<Λ_Hf,f>. Let ψ1 be the positive
L²-normalized disk ground state. Put
 f_in=(D0+Λ_H)^-1 1, A_in=<f_in,ψ1>, η_cell=2μ A_in².
This reproduces the accepted choices; no new cell theorem is asserted.
Fix the same compact β box and drill dimensionless radii
 r_p(h)=ℓ_p h(1+β_p h)>0.

The smoothing is exactly accepted (3.5). In the dimensionless variables
take material-positive defining functions
 G_in=(|z-kx0|²-z1²)/(2z1),
 G_C=[(kb)²-(sqrt(z1coord²+z2coord²)-kR0)²-z3coord²]/(2kb)
near Γ_(kC), where zicoord=z·ei, and extend G_C smoothly with no
additional zero, strictly negative outside a larger toroidal neighborhood.
For each extended route use
 G_p=(dist(z,γ_p)²-r_p(h)²)/(2r_p(h))
in its fixed tubular neighborhood and the same smooth strictly positive
extension away from it. Extend the routes through both walls as in §3,
so no artificial tube cap is introduced. With s_round=h²/100 put
 Dhat_h={m_(s_round)(G_in,G_C,G_1,...,G_m)>0},
 D_(h,0)=k^-1Dhat_h,
where m_s is the minimum convolved with the same fixed even nonnegative
smooth product probability density supported in (-s,s) in each variable.
Thus m_s≤min, |m_s-min|≤s; its first partial derivatives are nonnegative
and sum to one, and separated single constraints are unchanged.
At a corner only its wall constraint and its tube constraint can be
active; the fixed normal end collar makes their gradients uniformly
independent. All extensions, smoothing density and fixed neighborhoods
are those of this one accepted design.

### 1C. Six fixed controls, coefficient bounds and the selected small root

Protect the same doubled polar caps
 Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)), |s|≤2r_m, 0<r_m<1/4,
and fixed collars inside K0. Every mouth, rounding region and control
support misses them. Choose exactly the accepted third open cavity
patch disjoint from both caps and all route endpoints. Let χ≥0 be its
fixed smooth cutoff, positive on a smaller open patch, let {T_α}_1^6 be
the accepted Frobenius-orthonormal basis of real symmetric 3×3 matrices,
and let χ_rad be its fixed radial cutoff, equal to one at r=R.
The SIX fixed smooth vector fields define
 f_u(ω)=χ(ω)Σ_α u_α Y(ω)^T T_αY(ω),
 T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω,
with identity extension off this fixed patch collar. They are independent
of h. T_u is identity in fixed neighborhoods of every route, junction,
Γ_C, the truncation sphere and both doubled polar caps. This is the
ambient map of be009316fe50f7a8, proof §3.

There is r_ctl,m>0 independent of h on which real T_u are smooth
ambient diffeomorphisms and ||DT_u-I||_∞<1/2. On the corresponding
complex parameter ball the matrices
 J_u=det DT_u, A_u=J_u DT_u^-1 DT_u^-T
are holomorphic coefficient functions on the FIXED reference domain;
there is no physical complex material. For each fixed integer j≥0
there are finite constants C_(m,j), independent of h, with
 ||T_u-Id||_C^(j+1)≤C_(m,j)|u|,
 ||A_u-I||_C^j+||J_u-1||_C^j≤C_(m,j)|u|,
 sup_(|u|<r_ctl,m) (||D_u^a A_u||_C^j+||D_u^a J_u||_C^j)
       ≤C_(m,j), a=1,2.                                  (C1)
One may shrink the ball to obtain uniform inverse-matrix bounds.
These are the explicit coefficient consequences of those six fixed
smooth fields and accepted proof §§3–4; no order-uniform or m-uniform
bound is asserted. In particular the full pulled-back form perturbation
has H¹×H¹ operator norm ≤C_m|u|.

To specify the branch, fix the SAME outer sphere S_T=∂B_T containing
the construction and its complete outgoing DtN Λ_T. On the ambient
H¹(B_T) define
 V_h={v:v=0 a.e. on D_(h,0)}, ℓ_j(v)=∫K0 φ_jv,
 W_h={v∈V_h:ℓ_1(v)=ℓ_2(v)=ℓ_3(v)=0},
 B_u(v,w)=∫B_T(A_u∇v·∇w-k²J_u vw)-<Λ_TTr v,Tr w>.
The pairings here are bilinear, without conjugation. Let
w_(h,j)(u)∈φ_j+W_h be B_u-orthogonal to all W_h and put
S_(h,ij)(u)=B_u(w_(h,i)(u),w_(h,j)(u)).
These are the full lifts and full symmetric Schur matrix, not a
three-mode approximation to the complementary space.

Accepted be009316fe50f7a8, proof §4, (4.2)–(4.5), supplies
 ||S_h(0)||≤C_m h³,
 L_h^ctl=D_u Re S_h(0) invertible, ||(L_h^ctl)^-1||≤C_m,
 Re S_h(u)=Re S_h(0)+L_h^ctl u+R_h^ctl(u),
 ||R_h^ctl(u)||≤C_m|u|², ||D_u R_h^ctl(u)||≤C_m|u|.
Indeed the limiting derivative is the invertible six-control Gram map
 u↦-R³q0²∫S² f_u YY^T dω.
Use specifically its contraction fixed point
 u_h=(L_h^ctl)^-1[t_h²A_m-Re S_h(0)-R_h^ctl(u_h)],
 t_h=h³exp(-μ/h),  |u_h|≤C_m h³,  Re S_h(u_h)=t_h²A_m.   (C2)
It is the selected small root, not an arbitrary solution of the Schur
equation. For small h its ball lies within |u|≤c_ctl,m h² and within
the fixed coefficient neighborhood. The complete complementary inverse
on W_h remains uniformly bounded there. The complete closed-cavity
moment-zero inverse at the SAME coefficients is uniformly bounded as
well. These are the accepted §4 inverse and small-root construction,
with (C1) spelling out the form perturbation it uses.

Set D_h=T_(u_h)(D_(h,0)). This, with exactly the preceding cutoffs,
rows, routes and branch, is the material in this theorem.

### 1D. Inherited whole geometry and exact physical fields

By accepted be009316fe50f7a8, statement items 1,2,4 and proof §§3,9,
there exist c_geo,m,C_geo,m,h_geo,m>0 such that for
0<h<h_geo,m the SAME D_h is legal CB, its complete boundary has genus m,
closure(D_h)⊂closure(C)⊂B, dist(closure(D_h),∂B)≥δ, and the ENTIRE
shell B\closure(D_h) is connected. All m channels are present.
Its smallest physical channel radius is at least c_geo,m h/k; the
rounding scale is h²/(100k); all principal curvatures are at most
C_geo,m k h^-2; and the normal map (y,s)↦y+sν_Dh(y) on the COMPLETE
wall is injective for |s|<c_geo,m h²/k. The protected caps remain
exactly spherical, with physical chart scale Rr_m independent of h.
These are inherited accepted conclusions for the specified smoothing
and selected root. The complete-radius assertion uses the accepted
uniform local graphs after h² rescaling AND separation of nonlocal
pieces at scale c_geo,m h/k, with T_(u_h)-Id=O_m(h³) in C² and identity
at all junctions. It is not inferred from curvature alone.

From now on evaluate all lifts and forms at this u_h and write t=t_h.
Superscript phys means composition with T_(u_h)^-1. Let v_h∈W_h
solve B_(u_h)(v_h,z)=L_p(z) for z∈W_h, where
L_p(z)=<∂_r p-Λ_T p,Tr z> on S_T. The actual original-plane field has
 U_Dh=w_h^phys α_h+v_h^phys, c_h=tα_h,
 H_h=t^-1w_h^phys|G_C, B_h=v_h^phys|G_C-V,
 M_h=t^-2S_h=A_m-ikF_h*F_h, F_h=J_∞H_h,
 M_h c_h=b_h/t, (b_h)_j=4π(w_(h,j)^phys)^∞(-d).
These exact identities, including S_h^T=S_h and the full radiation
identity, are those of accepted be009316fe50f7a8, proof §5.
All three moments, every complementary mode, all radiation cross terms
and the original linked unit-plane load remain. Put M_m=A_m-ikG_m.

### 1E. Retained conditional interfaces, with no widening of their scope

On precisely the family just specified, ASSUME the following original
(I1)–(I3), with exactly their norms and error moduli. They are not
conclusions asserted here for arbitrary field-norm families. Their
locations in the accepted seed are proof §8, (8.5)–(8.7), proof §5,
(5.4), and the fixed-order local bootstrap in proof §9, (9.1)–(9.2).
The present revision retains their conditional logical status.

For definitions in (I2), let μ_(h,j)=t^-1TrΓ_C w_(h,j)^phys dS be the
complete aperture measures, let M_TV,m bound max_j||μ_(h,j)||_TV,
let e_mass,m=max_jΣ_p|μ_(h,j)(aperture p)-R_(p,j)|, and let d_ap,h
be the greatest physical geodesic aperture distance to its y_p.
This d_ap,h is distinct from the target distance d_h in (T3).
Let q_h=∂_(ν_Dh)U_Dh be the ACTUAL conormal, with ν_Dh pointing
from material into its own fluid and equal to -ω on the protected caps.

 ||H_h-H_m||_(C³→Y)≤e_H,m(h)→0,
 ||c_h-c_m||≤e_c,m(h)→0,
 ||B_h||_Y≤C_m h³,                                       (I1)
 e_H,m=√3[K_Y,0 e_mass,m+K_Y,1 d_ap,h M_TV,m],
 d_ap,h≤C_m h,    e_mass,m(h)→0.                          (I2)

The retained conditional cap input, sourced in that local homogeneous
PDE argument, is, for each FIXED integer s≥0,

 ||t q_h∘Ψ_±-a_m(s1+i s2)||_C^(s+1)≤C_(m,s)ε_cap(h),
 ε_cap=h^(3/2)+e_c,m(h)+t,                                (I3)
 a_m=-q0ρ_m sqrt(3/(4π))>0,
 Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤r_m.

Here q_h=∂_(ν_Dh)U_Dh is the ACTUAL conormal. The normal points from
material into fluid, and equals -ω on the cavity wall. Constants in
(I3) may depend on s; no analytic/Gevrey bound in s is asserted.
These interfaces remain explicit conditional hypotheses of this revision,
even though the underlying construction has accepted fact be009316fe50f7a8.
The exact decomposition below does not require (I1).
The full complementary estimate is reconstructed in P, not inferred
by dividing an absolute error by t. The concrete target-tail input is
an exact far-field projection defined below, not an unspecified inverse.

## 2. Actual phase chart, density transport and full profile norm

Use the plus cap; the minus cap changes only a sign in the third
leading moment. Take a fixed closed subannulus inside
5r_m/8<|z|<7r_m/8 and allow real smooth profiles r supported there.
Set J0(z)=R²/sqrt(1-|z|²), and require ∫r(z)J0(z)dz=0.
The profile norm is N(r)=||r||_(H^(1/2)(R²)), with zero extension.
All charts and supports below stay a fixed positive distance from
their endpoints and from every mouth and control support.

Define the exact normalized phase map
f_h(s)=t q_h(Ψ_+(s))/a_m, identifying C with R². For small h it is
invertible on a neighborhood of this annulus. Let s_h=f_h^-1,
Θ_h=Ψ_+∘s_h and let J_h be its physical area density:

 J_h(z)=R² det(Ds_h(z))/sqrt(1-|s_h(z)|²)>0.

Transport the REAL profile with its full density:

 r_h(Θ_h(z))=r(z)J0(z)/J_h(z),
 ∫_(∂D_h)r_h dS=0,       q_h(Θ_h(z))=(a_m/t)z.            (I4)

Extend r_h by zero. Here E_Dh^+f is the unique complete outgoing
Dirichlet solution on G_Dh with wall value f. The actual response is

 V_h[r]=(i/4)E_Dh^+[r_h/conj(q_h)].                       (I5)

For every fixed integer s, Θ_h,J_h and their inverses have bounded
C^s norms and converge to their spherical limits with error
C_(m,s)ε_cap. The physical profile transport is bounded in H^(1/2)
and C^s, uniformly at this fixed m. Its boundary datum has norm
≤C_m t N(r) in H^(1/2)(∂D_h), and ≤C_(m,s)t||r||_C^s.
In the UNNORMALIZED q coordinates u+iv=q_h, physical area has density
(t/a_m)²J_h((t/a_m)(u,v)); its derivative of order j is bounded by
C_(m,j)(t/a_m)^(2+j). The corresponding inverse physical chart is
Θ_h((t/a_m)(u,v)); its derivatives of order j≥1 are bounded by
C_(m,j)(t/a_m)^j. No unscaled chart or flat-area convention is used.

## 3. Full Schur response and leading range

Put κ_(h,j)=∂_(ν_Dh)w_(h,j)^phys on the cap and define the exact
complex moment functional on real profiles by

 (L_h r)_j=∫ [κ_(h,j)(Θ_h(z))/(a_m conj(z))]r(z)J0(z)dz.

Then the ENTIRE observer response has the exact decomposition

 V_h[r]|G_C=(i/4)H_h M_h^-1 L_h r+R_h[r],
 ||R_h[r]||_Y≤C_m t² N(r).                               (R1)

The same estimate holds for all smooth profiles in the specified
space, including profiles depending on h with unbounded norm. The
bound is homogeneous in their full H^(1/2) norm; it is not a statement
about finitely many Fourier coefficients only.

Let z=ρ exp(iθ), ω_+(z)=(Re z,Im z,sqrt(1-|z|²)). Define

 L_m r=ρ_m^-1∫[ω_+(z)/conj(z)]r(z)J0(z)dz,
 A2(r)=∫r e^(2iθ)J0 dz,
 A1(r)=∫r [sqrt(1-ρ²)/ρ]e^(iθ)J0 dz.

The real mean-zero condition gives exactly

 L_m r=(A2/(2ρ_m),-i A2/(2ρ_m),A1/ρ_m),
 ran_R L_m={l∈C³:c_m*l=0}.                               (R2)

Both complex moments A1,A2 vary independently. Thus the leading full
observer range is the complex TWO-dimensional (real FOUR-dimensional)
space

 F_m^bal=H_m M_m^-1{l:c_m*l=0}.                           (R3)

In particular all three physical columns and the full 3×3 inverse
occur, even though this leading balanced image has real dimension four.
There is a finite fixed-m right inverse into smooth real profiles for
this leading frame. A unit leading response costs at most C_m in N.
It is not an inverse for the whole observer target.

The complete leading approximation, in the actual Y norm, obeys

 ||V_h[r]-(i/4)H_m M_m^-1L_m r||_Y
 ≤C_m[e_H,m+ε_cap+t²]N(r).                               (R4)

It uses (I1)–(I3); no rate is invented for e_mass,m. Equation (R1)
is stronger for the part outside the ACTUAL three-column frame than
the total leading-frame error (R4).

## 4. The actual target, its finite part and its nonzero remaining tail

The target is Z_h=W-U_Dh on G_C, outgoing. Put

 Δ_m=Pg-H_m c_m,              ||Δ_m||_Y=Q_m,
 D_h^col=H_h-H_m.

Its exact full decomposition is

 Z_h=Δ_m+H_m(c_m-c_h)-D_h^col c_h-B_h.                    (T1)

Let Π_m^bal be the bounded projection onto (R3) obtained by orthogonal
projection of the COMPLETE ordinary far field onto the corresponding
two columns and lifting by those same columns. Then

 Z_h^bal=Π_m^bal Z_h,
 Z_h^rem=(I-Π_m^bal)Δ_m
   +(I-Π_m^bal)H_m(c_m-c_h)
   -(I-Π_m^bal)(D_h^col c_h+B_h).                         (T2)

All terms are actual target, quadrature/passive, receiver or original
background errors. The finite coefficient term belongs to the frame
precisely when c_m*M_m(c_m-c_h)=0; no such condition is assumed.
Its complementary coefficient can be displayed using
n_m=M_m^-1c_m/(c_m*c_m): for any d∈C³,
d-[c_m*M_m d]n_m is in M_m^-1(c_m^⊥).
Equations (T1)–(T2) identify the target's frame components without
substituting an arbitrary outgoing test field.

There is a sharper unavoidable part outside even ALL THREE columns.
Let P_h^3 be the orthogonal projection in L²(S²) onto ran F_h, and
P_m^3 the projection onto ran F_m. Define the exactly checkable scalar

 d_h=||(I-P_h^3)J_∞(Pg-B_h)||_2,
 d_m=||(I-P_m^3)J_∞Pg||_2.                               (T3)

These are distances of the ACTUAL target's far field to the entire
physical lift span: (I-P_h^3)J_∞Z_h=(I-P_h^3)J_∞(Pg-B_h).
For this finite design,

 d_m>0,   d_m≤Q_m/sqrt(4π),
 |d_h-d_m|≤C_m(e_H,m+h³),   d_h→d_m.                     (T4)

The strict positivity uses the actual smooth nonzero g and the finite
point-Poisson construction H_m. Every H_m column has zero boundary
trace on ∂C away from the finitely many y_p. Equality Pg=H_m z would
force smooth g=0 off that finite set and hence everywhere. The full
layer's nonresonance and the original unit plane exclude g≡0.
Rellich and unique continuation make the same argument valid from
far-field equality. No arbitrary analytic target is used.

For every profile r and every ε≥0 with
||Z_h-V_h[r]||_Y≤ε, (R1) gives the NECESSARY inequality

 C_m t² N(r)≥d_h-ε/sqrt(4π).                             (T5)

Consequently, at this fixed m, all sufficiently small h with
ε≤sqrt(4π)d_m/4 require

 N(r)≥[d_m/(4C_m)]h^-6 exp(2μ/h).                        (T6)

This is a lower cost for the actual source-specific remaining tail,
not a claim that it is attainable. It remains valid if the profile
is complex or the mean constraint is dropped. Keeping the mean-zero
real constraint can only restrict available corrections further.

## 5. Same-parameter limits and the bounded failure

The geometric ledger is exactly the inherited same-family conclusion in
§1D: accepted be009316fe50f7a8, statement item 4 and proof §9, at the
selected root (C2), for 0<h<h_geo,m. It gives channel radius
≥c_geo,m h/k, rounding width h²/(100k), complete normal tubular radius
≥c_geo,m h²/k, outer gap ≥δ and protected physical chart radius Rr_m.
A common conservative whole-wall displacement allowance is a fixed
small multiple of min(c_geo,m h²/k,δ,Rr_m). Pure cap-supported ambient
deformations also have fixed-m local geometric margins, but neither
margin is a nonlinear response radius. No proportionality between
profile norm N(r) and an admissible physical deformation is assumed.

The resonant cancellation pays finite moments. The actual infinite
target tail (T3) is transmitted only through the suppressed complement
in (R1). At fixed finite design its required profile cost diverges
exponentially as h→0. This rules out an h-uniform bounded-profile
consumer for this particular uncorrected target and this annular
channel; it does not rule out an original pair or a different repair. It is not a
lower bound for ordinary real inner-wall controls, actual outer-wall
motion, or the full combined system.

Across varying m and h, a necessary budget for a separately supplied
profile allowance A_(m,h) and desired residual ε_(m,h) is

 d_h≤ε_(m,h)/sqrt(4π)+C_m t_h² A_(m,h).                   (T7)

No such comparison is supplied. The missing quantitative inputs are
the ACTUAL d_h (or a sharp source-specific estimate for it), the
cell/receiver error at the selected h, their dependence on m, and any
nonlinear physical allowance A_(m,h). Merely e_mass,m→0 or Q_m→0
does not decide (T7). Even a faster cell rate alone does not remove
the positive fixed-m quadrature tail d_m.

This differs from the parked weak-norm propagation certificate:
(T5) is a direct same-body quotient estimate for the original target,
obtained from the exact Schur/complement factorization; it uses no
three-ball chain or arbitrary inverse-test target. It proves a real
fixed-design obstruction while leaving joint design selection open.
No outer scalar correction is included. For any such genuine corrected
outgoing target its own projection in (T3) would have to be recomputed;
positivity here cannot be silently transferred to it. The exact A36
flux condition, accepted fact 3079f11ab880c409, remains an additional
condition and is not solved by this cost audit.
