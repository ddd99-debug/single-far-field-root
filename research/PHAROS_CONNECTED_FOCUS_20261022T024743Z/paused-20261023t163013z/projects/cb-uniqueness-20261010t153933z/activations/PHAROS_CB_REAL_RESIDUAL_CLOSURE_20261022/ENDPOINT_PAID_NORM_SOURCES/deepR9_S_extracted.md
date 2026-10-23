# R9 — Geometry price of the literal moving-row family

execution_backend: PHAROS. Worker closuredeep. AUTHOR_UNVERIFIED.
One whole statement/proof; fact_id=null. No gate is authorized.
Plan GM004bd76990ccd637. R8 GM a1b22cfd063e5c36 remains an author
source, not a predecessor. Its observation estimate is explicitly a
supplied comparison hypothesis below.

## 1. Physical objects and finite data

Fix k>0 and d in S², and retain only p(x)=exp(ik d·x), with coefficient
one. A legal CB material is a nonempty bounded path-connected open set
with compact, connected, embedded, one-sided C∞ boundary and connected
own exterior. Normals point from material into fluid. U_E=p+s_E is
the actual sound-soft total field on the entire own exterior. FF4 is
s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Keep the full observation norms
 X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C)⊕H²(S²;C).
The second component is the complete complex FF4; no modes or spatial
derivatives in these norms are removed.

Use dimensionless geometry z=kx. The housing is the fixed torus
 C_b={x:(sqrt(x1²+x2²)-32/k)²+x3²<b²},
with b in (3799/(800k),3801/(800k)). The cavity is the ball with center
z0=32e1 and radius z1, the first positive zero of spherical j1.
Writing x0=z0/k, its three physical L²-normalized modes are
φ_j(x0+rω)=N_cav j1(kr)Y_j(ω), Y(ω)=sqrt(3/(4π))ω,
with N_cav>0 chosen for unit L² norm, and q_cav=N_cav k j1'(z1).
They are zero extended. The six controls, in z coordinates, are
T_u(z0+rω)=z0+[r+z1 κ_rad(r)κ_Q(ω)
Σ_(l=1)^6 u_l Y(ω)^t T_l Y(ω)]ω, extended by identity.
Here T_l is a fixed Frobenius-orthonormal basis of real symmetric
3×3 matrices, and the fixed smooth radial/patch cutoffs κ_rad,κ_Q
are supported on the protected control collar and equal to one on
smaller prescribed pieces; their quadratic Gram has the supplied margin.
The actual outer body B_a is the complete normal graph a f of the exact
real Fourier profile in accepted ac6edaca56e3ddfa, with a possible fixed
orientation reversal. Accepted 60541c9bdc0832e4 supplies its local common
W_a on all G_C_(237/(50k)); it does not supply any frozen a_H comparison.

Fix a compact buffer J=[-2A,2A] in that actual continuation interval,
with A>0 independent of h. Fix ONE finite even n, s=2π/n, m=n², the
physical-area cells Q_p, their fixed housing endpoints y_p, and the
literal real rows of the R8 construction:
 r_p(a)=r_p(0)+∫_(Q_p)(Re(g_a-g_0),Im(g_a-g_0),0)dS,
 g_a=W_a|∂C_b, σ_p=|r_p|, ξ_p=r_p/σ_p.                 (1)
The one initially selected generic constant perturbation, including
the reduced far-corner row, is part of r_p(0). It is not selected again.
Assume the supplied whole-J positive row, entry/pole/control separation,
route, collar and two-face angle margins of native428 I1–I6. These are
actual finite-data hypotheses, not margins uniform over changing n.

The routes are precisely the R8 routes γ_p(a)=Φ_a γ_p(0). In the cavity
collar the angular generator of Φ is
 Z_a(ω)=Σ_p χ(|ω-ξ_p(a)|²/δ_ang²)
                  [(ξ_p(a)×ξ_p'(a))×ω],
extended by r χ_rad(r)Z_a. Its cutoffs, initial arcs and all smoothing
choices are fixed. It is a rigid rotation near each radial inlet,
identity near every fixed normal outlet and control patch, and it
preserves the cavity as a set. Let ℓ_p(a) be the ACTUAL dimensionless
arclength. No length-preserving replacement route is used.
Here r=|z-z0|, χ is a fixed smooth cutoff equal to one near zero and
zero for argument at least one, and χ_rad is one near r=z1 and zero
outside the fixed cavity collar. The positive δ_ang is below one
quarter of the supplied directional and protected-patch separations.

Let μ>0 and γ_cell>0 be the complete disk/half-space constants of
428d11a65fe08077. In particular all disk modes enter γ_cell. Set
 β_p=μ^-1 log(σ_p/[γ_cell sqrt(3/(4π))ℓ_p³]),
 R_p=hℓ_p(1+hβ_p), ε=h²/100, t_h=h³ exp(-μ/h).         (2)
The physical tube radius is R_p/k. Use the exact tube defining function
 G_p=(dist(z,γ_p(a))²-R_p²)/(2R_p),
the stated fixed cavity and housing functions, and their ORIGINAL
even product convolution of min at width ε. The material is its
positive set, followed by the same six original protected quadratic
controls T_u. All extensions are included in the data.

Use all three moments and the full Schur matrix Z. The real six-root
branch is Re Z(h,a,u_h(a))=t_h² A_mat(a). Here H=ΣP_y_p r_p^t,
F is its ordinary far-field column map, G=F*F, b_load=4πF(-d),
c0=(1,i,0)^t, E=c0*G c0, ρ=-Im(c0*b_load)/(kE), and
 (A_mat)j1=Re b_load,j/ρ-kG_j2,
 (A_mat)j2=Im b_load,j/ρ+kG_j1, A_mat,33=0,           (3)
with the symmetric 13 and 23 entries. The supplied positive Gram and
ρ margins make (3) smooth with bounded first two a derivatives on J.
P_y denotes the complete outgoing exterior Dirichlet Poisson kernel
of C_b with respect to PHYSICAL AREA, evaluated at the source y.
The original plane load, all cross entries and the third equation
are retained. Native428 supplies the actual materials D_h(a), their
complete fields, small roots, and value transfer for all h<h_geo(n).

For geometry define ||V||Cj as the sum of suprema of Cartesian z
derivatives through j of a compactly supported ambient velocity.
For a scalar on the current boundary use its physical induced metric
in z coordinates and covariant Cj norms. In physical x units a
j-th derivative of a velocity has the factor k^(j-1).

## 2. The proposed geometry theorem

All constants below depend only on the fixed finite data on J, the
listed cutoffs and mollifier, k, and the native complementary/control
constants. Their dependence is specified in the ledger. They do not
use the huge unconstrained outgoing inverse as a geometry bound.
Put
 q_h(a)=max_p |R_p'(a)|/R_p(a)²,
 m_h(a)=max_p [z1|ξ_p'(a)|+|R_p'(a)|].               (4)

**Ambient maps and all six roots.** There are exact ambient isotopies
Θ_h(a,a0) carrying D_h(a0) to D_h(a), supported inside |z|<44, for
all a,a0 in J. They preserve the specified literal tubes and rounded
mouths by mapping their already defined zero sets. Their velocities
V_h satisfy
 ||V_h||C1≤C_n,     ||V_h||C2≤C_n[1+q_h(a)].          (5)
There are exact material charts, possibly on finitely many overlapping
a intervals whose sizes are independent of h, with
 ||DΘ||+||DΘ^-1||+Σ_(j=1)^2||∂a^j DΘ||≤C_n.         (6)
The exact root derivatives obey
 |u_h|+|u_h'|+|u_h''|≤C_n h³.                        (7)
These derivatives are proved from the complementary saddle, rather
than inferred from root amplitude smallness.
For 0≤t≤A put Q_h(t)=∫_0^t q_h(a)da. The same maps and their inverses
have C2 displacement bounded by C_n[t+Q_h(t)], and bounded C1 distortion
exp(C_n t). Bounds are understood with an enlarged constant on J.

**An unavoidable ambient cost at a fixed outlet.** For ANY C2 ambient
velocity V carrying this very family, with arbitrary tangential
components, at every a and all sufficiently small h,
 ||V(a)||C2≥c_n q_h(a).                             (8)
The assertion is local to a fixed housing mouth and uses the actual
fixed ε convolution. It does not require V to preserve either sharp
defining function off the physical wall. Thus the infimum of cumulative
ambient C2 length over realizations of this prescribed path satisfies
 c_n Q_h(t) ≤ inf_V ∫_0^t ||V||C2 da
                    ≤ C_n[t+Q_h(t)].                (9)
This is a path-length assertion, not an unproved lower bound for the
C2 distance between arbitrary endpoint identifications.

**Scalar normal speed.** Let v_h=V_h·ν_h on ∂D_h(a), where ν_h is the
material-to-fluid normal. This scalar is the same for every transport
of the prescribed physical path. For j=0,1,2,
 c_n ε^-j m_h(a) ≤ ||v_h(a)||Cj
                     ≤ C_n[ε^-j m_h(a)+h³].          (10)
The lower bound uses a meridian crossing an actual rounded inlet from
the fixed sphere to the moving tube. The C2 price in (10) is intrinsic
normal-profile price; it is a different norm from ambient (5).
An adapted isotopy does not remove it. The fixed smooth outer graph
has its independent h-uniform normal/profile costs.

**Normal vector, area, and reach.** In the adapted labels, if F=DΘ,
 N=ν_h(a)∘Θ, J_S=(dS_a∘Θ)/dS_0, then exactly
 N=F^-tν_0/|F^-tν_0|,
 J_S=det(F)|F^-tν_0|.                               (11)
Their first two parameter derivatives in C0 are bounded by C_n;
e^(-C_n t)≤J_S≤e^(C_n t). One sufficient spatial C1 difference bound is
 ||N-ν_0||C1+||J_S-1||C1
                  ≤C_n[t h^-2+t+Q_h(t)].            (12)
This bound is not asserted sharp and is not used as a lower obstruction.
Physical complete-boundary reach and channels satisfy
 c_n h²/k≤reach(∂D_h(a))≤C_n h²/k,
 channel radius≥ℓ_min h/(2k).                       (13)
The upper reach bound follows from actual curvature in the rounded
strip. All legal topology, nesting gap and complete fluid branches
hold throughout the unchanged J. A sufficient local normal-regraph
subdivision length is c_n h²; it is not the legal radius of this path.

## 3. Physical radii and the length diagnostic

Define quantities from the actual routes, before h:
 λ_n(a)=max_p |ℓ_p'(a)|/ℓ_p(a)²,
 d_n(a)=max_p [2|β_p||ℓ_p'|/ℓ_p²+4|β_p'|/ℓ_p],
 L_n(t)=∫_0^t λ_n(a)da, D_n(t)=∫_0^t d_n(a)da,
 X_n(t)=∫_0^t max_p |ξ_p'(a)|da.
For h max|β_p|≤1/2, the exact law (2) implies
 |Q_h(t)-L_n(t)/h|≤D_n(t).                           (14)
Consequently a fixed traverse with L_n(t)>0 has an unavoidable
ambient C2 path cost of order 1/h, attained up to fixed-data constants.
If all ℓ_p are constant on the traverse, (5) gives an h-uniform ambient
C2 realization; this is a tested property of the ORIGINAL routes,
not a permission to change them. R8's routing hypotheses do not assert
either constant length or a nonzero length derivative.

For a predeclared cumulative ambient C2 allowance B_2, (9),(14) give
the precise radius tests
 necessary: c_n[L_n(t)/h-D_n(t)]≤B_2,
 sufficient: C_n[t+D_n(t)+L_n(t)/h]≤B_2.             (15)
If the first nonzero length variation at 0 has finite order q, these
tests give a local budget radius of order h^(1/q), up to the displayed
fixed-data constants. In particular order-one variation gives order h;
one must not assume that ℓ_p'(0) is nonzero.
For a scalar-normal Cj allowance B_N,j, the corresponding necessary
and sufficient tests follow by integrating (10). For j=2 the moving
entry contribution is of order X_n(t)/h^4. Fixed-radius rigid entry
motion is an instructive case: it can have bounded ambient C2 cost
and still has this large normal-profile cost. These are not conflicting
geometry assertions or changes to the physical normal convention.
If an entry has nonzero first parameter derivative at zero, its local
scalar-normal C2 budget radius is of order h^4. This does not say that
the legal path or its ambient C2 budget has that radius.

Legality on J has an h-independent parameter radius A and relative
reach c_n h². Absolute positive reach uniform as h→0 is impossible
for this smoothing. A radius in an ambient C2 budget, a radius in a
scalar-normal C2 budget, and the sufficient old-wall regraph radius
are different quantities; no one of them is substituted for the others.

## 4. Comparison with the R8 INITIAL accuracy claim

For this comparison ONLY, supply the R8 observation conclusion
 (HC1): sup_J||S_h-S_mod||Yplus≤E_n(h)→0,
         sup_J||(S_h-S_mod)''||Yplus≤K2_n,
with K2_n fixed before h, S_h=Obs U_D_h and
S_mod=Obs(U_C_b+Hρc0). Native428 supplies the stated value modulus;
the differentiated assertion in HC1 is R8 AUTHOR, not a newly accepted
premise or a theorem re-certified here. Also supply R8's same-design
initial leading residual/angle bounds with L, ell=||L||X>0,
v=||Obs E_B(q_B f)||X>0 and η>0. Nothing from AUTHOR R38 is used.
Here B=B_0, q_B=∂ν_B U_B, and E_B is its complete outgoing Dirichlet
solver; Obs includes the entire fixed annular field and full FF4.

The observation-only sufficient test is
 E_n(h)≤M_n:=min{δ0,Aδ1/2,δ1²/(2K2_n)}.              (16)
For R8, δ0=ηs²ell/16, δ1=ηv/16 (or its explicitly stronger δ1=s²).
Take τ=1/4, ε_ang=η/8 and the deterministic bounds
 t_- =τη(1-ε_ang)s²ell/(2v),
 t_+ =τ(1+ε_ang)s²ell/v≤A.                           (17)
Then the R8 number a_R lies in [t_-,t_+]. This does not assert
contraction along that tracking path; its O(s^4) drift remains unchanged.

One sufficient COMMON INITIAL test for an ambient budget B_2 is
 0<h<h_geo(n), E_n(h)≤M_n,
 C_n[t_++D_n(t_+)+L_n(t_+)/h]≤B_2,                  (18)
together with the pre-n source/quadrature/CW tests and any independently
required normal-profile tests obtained from (10). A necessary ambient
test uses c_n[L_n(t_-)/h-D_n(t_-)]≤B_2. If B_2 is larger than
C_n[t_++D_n(t_+)], the displayed sufficient geometric lower threshold is
 h_low(n)=C_n L_n(t_+)/[B_2-C_n(t_++D_n(t_+))].        (19)
Let h_acc(n)>0 be any CERTIFIED small-h window on which (16) holds.
It is a sufficient window from convergence, not a proven necessary
upper bound for every accurate h. The missing sufficient inequality is
 h_low(n)<min{h_geo(n),h_acc(n)}                     (20)
for ONE initially chosen finite n, also satisfying every other test.
More exactly the set of h satisfying (16),(18) must be nonempty.
If a scalar-normal C2 allowance B_N,2 is independently required, a
further necessary lower threshold is
h≥[c_n X_n(t_-)/B_N,2]^(1/4), with the full radius-change terms in
P6.3 still retained. It is not imposed on an ambient-only budget.

Independent finiteness of C_n,K2_n and positivity of h_acc(n) do not
establish (20). Neither the actual length variation, the angular/row
spacing costs nor the rate of E_n(h) has the n-dependent comparison
needed to establish it. No feasible common initial budget is claimed.
For legality and a finite cost depending on the selected h, native428
does give the whole J; this is a weaker, already compatible assertion.

This whole candidate prices THIS movement. It gives no universal
renewal/no-go theorem, no frozen-member reselection, no new finite
contraction, no full-Schur inverse price, and no exact equal-FF4 pair.


