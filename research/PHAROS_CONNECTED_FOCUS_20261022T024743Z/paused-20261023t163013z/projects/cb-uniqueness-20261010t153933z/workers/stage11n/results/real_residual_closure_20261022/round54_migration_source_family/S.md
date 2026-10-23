# N54 — A finite moving-housing source controller with actual entry and route data

execution_backend: PHAROS. Worker stage11n. AUTHOR_UNVERIFIED.
No fact_submit is authorized or made. This is a source-and-geometry
component, not a verified fact, a completed physical migration, or H.
Its only mathematical predecessors are accepted affc6ad13adab66d and
be009316fe50f7a8. New assertions are proved internally in P.md.
R41, N53 and the helper advice are methods/directions, never premises.

## 1. Fixed objects and the quantifier on the initial design

Fix k>0, d in S² and p(x)=exp(ik d·x), with coefficient one.
A legal material is nonempty, bounded and path connected, with connected
compact embedded one-sided smooth complete boundary and connected own
exterior. For a legal material E, U_E=p+s_E is its full outgoing
Dirichlet field. FF4 means s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Use the accepted coordinates e3=d, R=32/k, a_B=8/k,
S(x)=dist(x,{(R cosφ,R sinφ,0):φ in R/2πZ}),
B={S<a_B}, δ=min(ε_B/4,1/(2k)), b=a_B-δ, C={S<b}.
Here ε_B is the complete inward continuation width proved in be009,
and W is that continuation of the actual U_B.

Retain an independently fixed closed ball
V_ball=closed Ball(x_V,r_V), x_V in ∂C, |W|≥m_V>0 on V_ball.
It is the original ball being exited, not a ball chosen from a source
tolerance. Its existence is input; no numerical values are asserted.
Then r_V<δ. Set z_f=(δ+r_V)/2 and I=[0,z_f].
For z in I put b_z=b-z, C_z={S<b_z}, Γ_z=∂C_z, and

 Y_z(θ,φ)=((R+b_z cosθ)cosφ,(R+b_z cosθ)sinφ,b_z sinθ),
 J_z(θ)=b_z(R+b_z cosθ), g_z(θ)=W(Y_z(θ,φ)).

Let V_z^bg=U_Cz, P_z be its full physical-area exterior Poisson
operator, P_z,y its kernel, f_z=(Re g_z,Im g_z,cosφ), H_z^0=P_z f_z,
F_z^0=(H_z^0)^∞, G_z^0=(F_z^0)*F_z^0, c0=(1,i,0)^T.
Superscript infinity means ordinary far field; FF4 is 4π times it.
The Hermitian inner product is conjugate-linear in the first slot.

Keep the master real Hilbert observations
 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Y_plus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C),
with the full FF4 in the second term, squared-sum norms and exactly
the derivative conventions of affc. All physical constructions are
inside |x|<44/k, and the full outgoing weak problem uses 45/k.

The positive existence statement below uses ONE JOINT INITIAL
selection in the accepted affc family. Choose its n, row perturbations,
the original routes and protected six-control patch before h is
selected. The source/route family starts exactly at that affc τ=0
source and geometry. It does not start at τ=3/4, 15/16 or N53's end.

For an arbitrary previously frozen affc body, the same formulas start
at its exact rows and routes, but its old support/route/radius/error
comparisons must pass as they stand. This proof does not replace its
support, choose a new h after movement, or assert those comparisons.
This distinction is part of the conclusion, not a hidden smallness
assumption on an old h.

## 2. Data chosen from the actual source before the grid

Choose the affc point θ_* with
Im(conj(g_0)∂θg_0)(θ_*)≠0 and g_0(θ_*+π)≠0.
Put u_bar=(θ_*+π,π). There are finitely many distinct fixed angular
anchors u_j=(θ_j,φ_j), 1≤j≤J, separated from u_bar and (θ_*,0),
such that

             min_z Σ_j |g_z(θ_j)|² > 0.                 (S1)

They can also avoid the limiting locations of the two old near rows.
Choose 0<z_1<z_2<z_f so g_z(θ_*+π)≠0 for 0≤z≤z_2.
Choose a smooth χ(z) in [0,1], equal to zero for z≤z_1 and one
for z≥z_2, and set λ_j=1/(4J). Define complete column maps

 D_z^bar=J_z(θ_*+π)P_z,Yz(u_bar) f_z(u_bar)^T,
 D_z^j=J_z(θ_j)P_z,Yz(u_j) f_z(u_j)^T,
 D_z=D_z^bar+χ(z)Σ_j λ_j D_z^j.                         (S2)

For any three-column perturbation E let F_E=E^∞, b_E=4πF_E(-d),
E_z^0=||F_z^0 c0||², and

 r_z(E)=[-Im(c0*b_E)-2k Re〈F_z^0c0,F_Ec0〉]/(kE_z^0),
 L_z=D_z c0+r_z(D_z)P_zg_z.                            (S3)

All three columns occur in D_z, F_z^0, the load and the Gram.
P proves smoothness and

 l_*=min_z||L_z||_X>0, L_*=max_z||L_z||_X<∞,
 M_*=max_z||L_z||_Y_plus<∞, l_0=||L_0||_X>0.             (S4)

These constants precede n, h and every controller output. In
particular L_z is not defined from a residual after a successful step.

Choose the least integer N≥1 with 4^-N||L_zf||_X≤l_0/16.
Set a_f=4^-N and a_min=a_f/16. The controller parameter a ranges
over the independent box [a_min,1]; it is a row-strength parameter,
not a relabeled residual. The guard a≥4a_min permits a→a/4.

## 3. Complete finite row rule and passive solve

Take sufficiently large even n, s=2π/n, and the exact affc angular
grid. Retain p0=(n/2-1,n/2-1), w=(n/2-2,n/2-1), and the feedback
endpoint y_*(z)=Y_z(θ_*,0). At z=0 use the exact accepted real
perturbations ε_p and the exact initial feedback row
r_fb=(Re ζ,Im ζ,0), with its accepted ζ≠0 and |ζ|=O(s^8).
The p0 endpoint is absent physically throughout; its channel has
already become the feedback channel. No port is replaced in N54.

For each anchor choose a distinct surviving grid index q_j(n)
within angular distance Cs of u_j, excluding w and the old near
indices. For every regular p≠p0 put

 v_p(z)=s²J_z(θ_p)f_z(θ_p,φ_p),
 t_p(z)=v_p(z)+ε_p+z d_p,                               (S5)

where constant real vectors d_p are selected with
z_fΣ_p|d_p|≤s^8. The proof selects them so ALL t_p(z) are nonzero,
their directions are mutually distinct and avoid the feedback
direction and both cavity poles for every z in I.

Set
 σ_w(a)=2-a,
 σ_qj(z,a)=1-aχ(z)λ_j,
 σ_p=1 for every other regular row,
 r_p(z,a)=σ_p(z,a)t_p(z), r_fb(z,a)=r_fb.                 (S6)

Thus every σ lies between 3/4 and 2. All entries of every row are
real. The row directions depend on z but not on a. At (z,a)=(0,1)
they equal the exact affc initial rows. No near-row balance or
unused conormal-zero hypothesis is imposed during N54.

Define
 H_z,a=Σ_all existing p P_z,yp(z) r_p(z,a)^T,
 F_z,a=H_z,a^∞, G_z,a=F_z,a*F_z,a, b_load=4πF_z,a(-d),
 ρ_z,a=-Im(c0*b_load)/(k||F_z,a c0||²), c_z,a=ρ_z,a c0.   (S7)

There are common positive Gram/passivity margins. Put
X_c=[Re c,Im c], Y_c=[Re b_load-kG Im c,Im b_load+kG Re c],
Q=X_c(X_c^TX_c)^(-1/2), T=Y_c(X_c^TX_c)^(-1/2), and

              A=TQ^T+QT^T-Q(Q^TT)Q^T.                 (S8)

This gives a bounded smooth REAL SYMMETRIC matrix and
(A-ikG)c=b_load. All six entries, the third equation, the complete
original load and all Gram cross terms are retained.

The complete SOURCE residual is
 R_src(z,a)=P_zg_z-ρ_z,a H_z,a c0.
P proves, uniformly for z in I and a in [a_min,1],

 H_z,a=H_z^0-a s²D_z+O_Y_plus(s³),
 R_src(z,a)=a s²L_z+O_Y_plus(s³).                        (S9)

The remainder bound C_Rs³ is independent of large n and includes
the raw quadrature, all real perturbations, missing row, feedback,
neighbor displacement, activated deficits and passive normalization.
Choose the single n so

                    C_R s≤a_min l_*/128.               (S10)

For any affc-qualified initial h of this same initial design, its
ACTUAL initial residual e_0=||U_B-U_D(h,0,1)||_X satisfies
(31/32)s²l_0≤e_0≤(33/32)s²l_0 by affc. Therefore (S9) gives
actual-e_0 comparisons for the SOURCE family:

 (32/33)(a||L_z||_X-C_Rs)/l_0
 ≤ ||R_src(z,a)||_X/e_0
 ≤ (32/31)(a||L_z||_X+C_Rs)/l_0.                         (S11)

This does not identify the source field with the physical moving
field. The source Y_plus/X ratio has a finite uniform bound.

## 4. Actual moving entries, routes and circular geometry

There is a fixed protected cavity patch disjoint from the ENTIRE
finite collection of entry trajectories and from small polar caps.
Choose the same six accepted quadratic control profiles there,
once, during joint initial selection. The accepted six profiles
share one cutoff; they are disjoint from mouths/routes, not claimed
to have pairwise disjoint supports.

The cavity is the original ball K0 centered at x0=Re1 with radius
z_1^Bessel/k, where z_1^Bessel is the first positive zero of spherical
j1. Its three reference degree-one modes in physical coordinates
and their normalizations are unchanged. The subsequent six-control
map still deforms the cavity on its protected patch.
Entry p is x0+(z_1^Bessel/k)ξ_p(z),
ξ_p=r_p/|r_p|. The proof constructs one smooth ambient isotopy
carrying EVERY original route, including any interiors that move.
It maps C to C_z, preserves K0, fixes all six control profiles,
and transports the complete straight normal end segments exactly.

The resulting dimensionless routes γ_p(z), lengths ℓ_p(z), entry
separations, wall/route/tuning clearances and tube neighborhoods
have positive uniform bounds. Every fixed derivative has a finite
bound given by the flow recurrence in P and GEOMETRY_LEDGER.md.
This is a proved family, not separate routings at isolated z.

For the actual dimensionless circular tube radii use

 β_p(z,a)=μ^-1 log(|r_p(z,a)|/
                     [γ_cell sqrt(3/(4π)) ℓ_p(z)^3]),
 r_tube,p(h,z,a)=ℓ_p(z)h(1+hβ_p(z,a)).                  (S12)

Here μ and γ_cell are the full accepted disk-cell constants.
Build Euclidean distance tubes about these routes and the literal
be009 smoothed minimum at width h²/100. Rebuild circular sections;
do not substitute images of old circular tubes under a distorted map.
The initial defining functions and extensions are chosen exactly
as in the selected affc construction.

For all sufficiently small one positive h and all parameters in
the box, the complete pre-root bodies, and their small six-control
images, are legal. They retain one cavity, m=n² channels, the same
three reference modes, genus m, positive channels/reach, and gap
at least δ+z from ∂B. Their complete material at z_f is at distance
at least (δ-r_V)/2 from V_ball. All finite smooth path and regraph
costs are specified; no infinite summability is asserted.

For a jointly selected h, keeping u equal to the accepted initial
root u_0 gives a literal legal geometric path starting at the actual
affc body; its moving fields are not asserted to follow the source
model. This supplies actual geometry and the target A_z,a to R42.
Existence and the normalized estimate at the required six roots
over this new family are NOT proved in N54.

## 5. Independent finite handoff and the remaining physical test

The source controller first moves z from 0 to z_f with a=1,
then uses N quarterings a→a/4 at fixed z_f. Its endpoint is
a_f=16a_min. Two further quarterings are available before the
fixed guard a≥4a_min is exhausted. No guard is reset or renamed.

For the physical consumer define the independent compact parameter
arc T={(z,1):z in I} union {(z_f,a):a_min≤a≤1}.
A single smooth parameterization, flat at the corner, covers this
whole arc. It includes the migration, recovery and printed reserve.
The physical consumer must prove the full same-root estimate

 E(h)=sup_((z,a) in T) ||U_D(h,z,a)-[V_z^bg+ρ_z,a H_z,a c0]||_Y_plus
                    ≤a_min l_* s²/128,                 (S13)

where D(h,z,a) solves ALL SIX root equations
Re Z=t_h² A_z,a, t_h=h³exp(-μ/h), with the complete three moments,
original load and complementary field. R42 owns this proof.
It is neither supplied by smooth data nor differentiated from C0.

If (S13) and those roots are supplied, the physical family on T has
uniform error at most a_min l_*s²/64 from a s²L_z. The independent
source cone is that error inequality, a in [a_min,1], the printed
source/geometry/root margins, and controller guard a≥4a_min.
Its physical restriction uses the migration branch a=1, followed
by the quartering controller on z=z_f. The source law remains valid
on the whole two-parameter box; no two-parameter physical transfer
is inferred from R42's one-parameter statement.
No transverse q zero, phase annulus or Gevrey profile is used.

The conditional physical arithmetic is explicit:
 e_next/e_current≤65/255 for each guarded quartering,
 e_final/e_0≤5/62<1/2,
 max_path e/e_0≤(64 L_*/l_0+1)/62.                      (S14)

The final state still has a=16a_min and belongs to the same
independently declared finite source-controller guard. An eventual
uniform E(h)→0 would permit one JOINT INITIAL h after (S10) and all
geometry thresholds, and would leave the affc initial source,
geometry and root exactly unchanged at (0,1). It would not prove
(S13) at an arbitrary old h. No such physical estimate is credited
before it is proved and the actual data hypotheses are matched.

## 6. Precise class boundary

The proof rebuilds the thin-layer/retained-torus screen on this
entire interval. Every body constructed here retains open exact
parallel-torus housing patches. Exact equal FF4 with the fixed B
is excluded for this restricted family. A sufficiently small full-wall
tube satisfying explicit nonzero-trace/accessibility comparisons
is excluded as well; no master-X floor is inferred from that trace.

The family is a finite source-tracking component. It is NOT proposed
as the full permissible closure class. A paid physical continuation
from its endpoint beyond the retained-housing confinement, with a
new controller handoff, has not been supplied. Consequently even a
future proof of (S13) would not by itself make this packet H.
The larger class/handoff and the physical estimate are separately
identified outstanding work. No exact root or infinite escape is
claimed or demanded for this finite component.
