# N54 complete finite moving-source and route component

AUTHOR_UNVERIFIED. Source/geometry candidate only. No physical transfer, H or accepted fact is claimed. Accepted predecessors: affc6ad13adab66d, be009316fe50f7a8. Plan ca0c71317f6e2b72; intermediate 33a35a4bcd396eb8; diagnostics ffe26c9d402e4d9c.

<!-- BEGIN S.md -->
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

<!-- END S.md -->

<!-- BEGIN P.md -->
# N54 proof — finite source tracking and geometry, with explicit unpaid consumers

AUTHOR_UNVERIFIED. All new assertions below belong to this one proof
attempt. No intermediate author result is imported as a fact.
The carrying accepted facts are affc6ad13adab66d and be009316fe50f7a8.
Their uses are identified where needed. In particular, their fixed-route
physical convergence is not extended by assertion.

## P1. The entire interval, actual continuum source and its uniform margins

The normal point x_V+δν_C(x_V) is on ∂B. If r_V≥δ it lies in the
closed ball V_ball, contradicting |W|≥m_V there and W=0 on ∂B.
Thus r_V<δ and 0<z_f<δ. On I the depth of Γ_z below ∂B is
w_z=δ+z<2δ≤ε_B/2 and ≤1/k. Consequently all of G_Cz lies in the
single continuation domain supplied by accepted be009, with a positive
common continuation reserve. This is a statement about W's proved
extension, not physical fluid for B inside B. Each G_Cz is connected
and contains G_B. Exterior uniqueness gives

                    W=V_z^bg+P_zg_z.                    (P1.1)

In the shell b_z<s<a_B the orthogonal toroidal volume factor is
J(s,θ)=s(R+s cosθ), and 7/k<s≤8/k. Therefore

 min J/max J ≥ 7·24/(8·40)=21/40.

For a function vanishing at both shell boundaries, integrate the
one-dimensional interval Dirichlet inequality along every (θ,φ),
then use this ratio and retain tangential energy as nonnegative:

 ∫shell |∇v|² ≥ (21/40)π² w_z^-2 ∫shell |v|²
                         > k²∫shell |v|².              (P1.2)

If Re g_z and Im g_z were real-linearly dependent, a constant phase
rotation of W would have imaginary part zero on both shell walls.
Its Helmholtz energy identity and (P1.2) make it zero in the shell.
Interior analytic continuation on the connected exterior makes it
zero on G_B. Along x=td its value is sin(kt-α)+O(t^-1), which is
not identically zero. This contradicts the fixed coefficient-one
plane asymptotic. Thus the first two profiles are independent for
EVERY z in I. The third, cosφ, has azimuthal modes ±1, so all three
real profiles are independent.

The full exterior Dirichlet operator of C_z varies smoothly in z
in each fixed Sobolev chart scale. Here is the uniformity argument
needed, without presupposing a source-transmission theorem. Pull
back to C by the explicit map in P6. The volume coefficients and
all fixed derivatives are bounded, while the 45/k outgoing DtN and
the original incident load remain unchanged. At each z the full
Dirichlet exterior problem is invertible: this is the complete
outgoing exterior uniqueness/existence used in accepted be009.
For z near z_0 write

 L_z^-1=[I+L_z0^-1(L_z-L_z0)]^-1 L_z0^-1.

The inverse series applies whenever the displayed perturbation
norm is below 1/2. A finite covering of I supplies a common inverse
bound. Boundary elliptic estimates in the smooth common charts
give all fixed higher Sobolev bounds. Differentiating
L_z L_z^-1=I then gives the finite fixed-order z derivatives.
This concerns the ordinary housing operator only.

For a separated observer the exact kernel construction from be009 is

 P_z,y(x)=∂ν_y Φ_k(x-y)-Λ_Cz[Φ_k(x-·)|Γ_z](y),
 Φ_k(v)=exp(ik|v|)/(4π|v|).                              (P1.3)

Source points have positive distance from A_plus. The source boundary
functions and their derivatives are bounded in every fixed trace
space. The preceding inverse estimates and Sobolev embedding give
all fixed (z,θ,φ) derivatives of P_z,Yz into H²(A_plus).
The full FF4 expression replaces Φ_k(x-y) by exp(-ikω·y) and
retains its actual normal derivative and complete DtN. Taking two
angular derivatives gives the identical conclusion for H²(S²).
Thus all source kernels used below are smooth into Y_plus, with
bounded derivatives. No angular truncation is involved.

For real smooth boundary profiles, bilinear reciprocity and the
conjugated outgoing Green identity give a real symmetric Gram:

 ∫(f_iΛf_j-f_j conjugate(Λf_i))
                    =2ik〈(P_zf_i)^∞,(P_zf_j)^∞〉.

The left side is twice i times a real number by reciprocity.
If the far field of a complex combination of the three columns
vanishes, the exterior field vanishes and then its boundary trace
vanishes. Real independence implies complex independence by taking
real and imaginary parts. Hence G_z^0 is positive definite.
Continuity and compactness now give a positive least-eigenvalue
minimum; positivity was proved before this compactness step.

The physical plane-load identity from be009 is
b_j^0=4π(P_z f_j)^∞(-d)=∫Γz f_j∂ν V_z^bg.
The imaginary energy flux of W through the shell is zero since W
vanishes on ∂B. Using (P1.1) and the full outgoing radiation identity
therefore gives

 Im(c0*b_z^0)+k||F_z^0c0||²=0.                           (P1.4)

This proves ρ(H_z^0)=1 for the actual moving target, without
introducing another illumination. Write
g_*=min_z λ_min(G_z^0)>0 and E_*=min_z||F_z^0c0||²>0.
On one fixed small neighborhood of this compact continuum family,
G≥g_*I/2, E≥E_*/2, 3/4<ρ<5/4, and each fixed derivative of ρ
has a finite bound. Indeed numerator and denominator are smooth
linear/quadratic functions of the full far-field columns, the
denominator has the printed positive bound, and point evaluation
at -d is bounded on H²(S²). The finite atom Gram is also real:
approximate its real delta data by real smooth mollifiers and use
the smooth far-field kernel in (P1.3) to pass every Gram entry
to the limit.

## P2. A nonvanishing leading field without a global one-point assumption

Accepted affc supplies θ_* and the nonzero initial antipodal value.
Continuity gives z_2>0, with z_2<z_f after reducing it, such that
g_z(θ_*+π) stays nonzero on [0,z_2]; take z_1=z_2/2.

For each z in I, P1 gives a point θ with g_z(θ)≠0. By continuity
this point continues to work on a neighborhood of z. Select a finite
subcover. Points can be moved slightly to be distinct and to avoid
any finite prescribed angular exclusions, because their nonzero
sets are open. Choose φ_j to make all u_j distinct and separated
from u_bar and (θ_*,0), and from the limiting old near-row location.
At every z at least one selected sample is nonzero. The continuous
sum of their squared magnitudes has a positive compact minimum.
This proves (S1). No path of one selected nonzero point is assumed.

Choose χ as in S2. Its switching interval lies entirely where the
old antipodal coefficient is nonzero. For z≤z_2 the atom at u_bar
therefore has nonzero first-two-column coefficient. For z≥z_2,
χ=1 and at least one of the distinct added atoms has nonzero
first-two-column coefficient. There is thus, at every z, at least
one nonzero atomic coefficient in D_z c0.

We prove L_z≠0, including its passive correction. Suppose L_z
vanishes in X. Its field vanishes on the open observer annulus,
so it vanishes on all connected G_Cz. Away from the finite source
points its boundary trace is r_z(D_z)g_z. Since g_z is not
identically zero, this forces r_z(D_z)=0. The remaining finite
point-source sum cannot vanish: near a source point whose coefficient
is nonzero, its boundary conormal has a nonzero r^-3 singularity;
the conormals of all other finitely separated sources are smooth
there. Here r is physical surface distance to that source.

The singularity assertion uses the complete kernel, not a substitute
flat operator. The local calculation in accepted affc P1 has leading
off-diagonal kernel 1/(2πr³) for the real part of ∂ν_xP_z,y(x).
Its proof applies at each Γ_z: flattening its smooth wall leaves
principal Fourier factor exp(-|ξ|t), whose conormal symbol is -|ξ|
and whose off-diagonal inverse transform has precisely that leading
coefficient. The varying metric and curvature enter the order-zero
remainder, with kernel O(r^-2). The smooth common charts in P1
bound those remainders on this compact torus family. The Helmholtz
and outgoing terms do not remove the principal coefficient.
Equivalently, the distributional trace of this finite Poisson sum
is a nonzero atomic measure, whereas a zero field has zero trace.
Either argument excludes cancellation at a distinct atom.

Smoothness of P_z and of the real functional r_z gives continuity
and indeed smoothness of L_z into Y_plus. Its positive X norm on
the compact interval proves all constants (S4). Notice that this
argument still works if g_z(θ_*+π) vanishes later in the interval.
The multiple anchors are precisely what prevents that loss of rank.
At z=0, χ=0 and L_0 is EXACTLY the leading field of accepted affc.

For later use choose N, a_f, a_min from S. This choice depends on
actual continuum fields, not on n, a future h, or a successful
output. All these numbers are finite, and a_min>0.

## P3. All-row continuation: zeros, collisions and the protected support

Use the exact affc perturbed rows and feedback at z=0. Fix n for
the moment. Define t_p^base(z)=v_p(z)+ε_p, and keep the feedback
row fixed. We choose d_p successively. Prescribe positive numbers
δ_p with z_fΣδ_p≤s^8; allow |d_p|<δ_p.

For a previously selected nonzero smooth row t_q(z), the new row
t_p^base(z)+z d_p can have the same direction at some z>0 only if

 d_p=[t t_q(z)-t_p^base(z)]/z,  z in (0,z_f], t>0.        (P3.1)

Zeros are excluded by the same formula with t=0. Avoiding either
cavity pole is achieved by replacing t_q by +e3 or -e3. Include the
fixed feedback direction as another previous curve. Each forbidden
set is a countable union of compact smooth images of two-dimensional
rectangles, using z≥1/j and 0≤t≤j. Such an image has empty interior
in R³: a Lipschitz map of a bounded rectangle can be covered by
O(ε^-2) balls of radius Cε, whose total volume is O(ε). Compact
images are closed. Their countable union cannot fill any open ball.
For completeness, this last assertion can be implemented by
successively choosing a closed rational-center ball inside the
previous ball and outside the first j closed forbidden images,
with radius tending to zero and positive distance from the excluded
finite union. The limit point avoids every forbidden image.

At z=0 none of the forbidden events occurs, by the accepted initial
rows. Nonzero/distinct initial directions and bounded |d_p| also
give a small initial z interval with no event. The construction
therefore avoids all events on the closed interval, not just at
selected parameter values. Induction over the finite row list
gives (S5). No assertion that the raw directions were already
collision-free is used.

Because positive multipliers do not change directions, this same
selection works on the ENTIRE two-parameter (z,a) box. Define

 r_* = min_(z,a,p)|r_p(z,a)|,
 d_ξ = min_(z,p≠q)|ξ_p(z)-ξ_q(z)|,
 d_pol = min_(z,p,±)|ξ_p(z)∓e3|.

Each is positive: the relevant function is continuous on a compact
set after pointwise positivity has been proved. These minima may
be extremely small and depend on n; none is claimed uniform in n.
All fixed derivatives of ξ_p follow by differentiating r_p/|r_p|
and are finite, with denominators bounded by powers of r_*.

The finite union of smooth entry curves is a compact subset of
S² of area zero. For a direct area proof divide each parameter
interval into O(ε^-1) pieces on which the curve diameter is ≤Cε;
the total area of covering spherical disks is O(ε). Choose small
closed polar caps missing those curves. Their complement still
contains an open ball missing both the curves and the caps.
Select a smaller tuning patch Q there, with

             dist(Q,union_p ξ_p(I))=d_Q>0.              (P3.2)

This selection happens ONCE BEFORE h and before the initial affc
geometry are fixed. It is not a movement of existing controls
after e_0 is defined.

Use the native six quadratic profiles χ_Q Y_cav^T T_αY_cav on
this same Q, with the original radial cutoff. Their limiting
six-by-six shape matrix is nonsingular: its quadratic form on
Sym_3 is a nonzero fixed-sign multiple of
∫χ_Q (Y_cav^T T Y_cav)². A quadratic form vanishing on an open
spherical patch vanishes on the whole sphere by its polynomial
identity, and then evaluating on e_i and (e_i+e_j)/sqrt2 gives
every matrix entry zero. Thus the integral is positive for T≠0,
and compactness on the unit sphere of Sym_3 gives a positive
limiting tuning margin. The new finite-h root comparison is
still R42's obligation; this argument supplies its actual fixed
control data.

For arbitrary ALREADY FIXED tuning patches, (P3.2) is a test,
not a consequence of (P3.1). A curve can pass through an open
patch while avoiding every other entry. If that test fails,
the present exact-support construction is not certified for
that older body. This is why joint initial selection is explicit.

## P4. The complete source expansion and all six passive entries

Choose the anchor grid indices by nearest angular grid points.
For sufficiently large n their distinct fixed anchors and exclusions
give distinct permitted indices q_j. Each approximation error is
at most Cs. The original p0 and w approach u_bar with difference
O(s), and both remain a fixed distance from the feedback point.

Consider the Y_plus-valued periodic column function
T_z(θ,φ)=J_z(θ)P_z,Yz(θ,φ) f_z(θ,φ)^T.
P1 bounds its four derivatives uniformly in z. Integrating twice
by parts with (1-∂θ²-∂φ²)² bounds each Fourier coefficient by
C(1+|l|²)^-2. This majorant is summable in two dimensions, so
the Fourier series converges in the Banach column norm. The
shifted n by n grid keeps only frequencies n times integer
vectors. Summing their majorants gives

              ||Σ_all p P_z,yp v_p-H_z^0||≤C s^4.       (P4.1)

The argument is for the actual physical area J_z and the full
field/FF4 norm. It also controls the complete far-field load.

The regular row perturbations have total size at most 2s^8
uniformly in z. Multipliers are between 3/4 and 2; their total
source cost is therefore O(s^8). The exact initial feedback has
size O(s^8) by affc and is kept, so it contributes O(s^8) at its
moving endpoint. These are absolute full-column estimates.

Subtract the virtual p0 contribution from (P4.1), add (1-a)
times the w contribution, and subtract aχλ_j times each q_j
contribution. Kernel and profile smoothness yield

 P_z,yp0 v_p0=s²D_z^bar+O(s³),
 P_z,yw v_w=s²D_z^bar+O(s³),
 P_z,yqj v_qj=s²D_z^j+O(s³).

There are finitely many anchors fixed before n. Combining these
identities gives

             H_z,a=H_z^0-a s²D_z+E_z,a,
             ||E_z,a||_Y_plus≤C_H s³.                  (P4.2)

The coefficient of the first atom is exactly
-1+(1-a)=-a. Thus the missing channel is never restored or
replaced; its existing neighbor supplies the correction.
At z=0,a=1 the anchor changes vanish, the neighbor multiplier
is one, and z d_p=0. This is exactly the old affc τ=0 source,
including its feedback. Its near-row strengths are exactly one.

For n sufficiently large, (P4.2) lies in the common neighborhood
from P1. Write ρ=N(H)/(kE(H)), with
N(H)=-Im(c0*b_load), E(H)=||F c0||².
Differentiating this exact quotient at H_z^0, using N=kE,
gives r_z(E) in S3. Its second derivative is bounded there.
Taylor's formula applied to (P4.2) gives

 ρ_z,a=1-a s²r_z(D_z)+O(s³),
 P_zg_z-ρ_z,a H_z,a c0
       =a s²[D_zc0+r_z(D_z)P_zg_z]+O_Y_plus(s³).         (P4.3)

This proves S9. Every remainder constant can be fixed independent
of large n: it uses the common kernel/profile derivatives, the
finite anchor list and the total perturbation bound, not entry
separation or a favorable routing constant. The latter matter
later for h, not for this source estimate.

For the real symmetric solve use c=ρc0 and the matrices in S8.
The choice of ρ gives
Im(c*b_load)+k c*Gc=0. Equivalently X_c^TY_c is symmetric.
Since X_c^TX_c=ρ²I_2, Q^TQ=I_2 and Q^TT is symmetric.
Multiplying (S8) by Q gives AQ=T; hence AX_c=Y_c. Separating
its two real columns proves

                         (A-ikG)c=b_load.               (P4.4)

There is no deletion of the third equation, even though c3=0
for the limiting solve. A33=0 in this chosen interpolation;
that zero is part of the specified real target, not a free
physical control. The full physical coefficient may have a
nonzero third entry at finite h and belongs in R42's error.
The matrix inverse is nonsingular because
|Im(v*(A-ikG)v)|=k v*Gv≥k(g_*/2)|v|². Thus
||(A-ikG)^-1||≤2/(kg_*).

## P5. Independent source cone, actual initial scale and finite recovery

Take C_R to bound the complete remainder in P4.3 in Y_plus.
Choose one even n satisfying all affc initial requirements,
the anchor separation and common Gram thresholds, and
C_Rs≤a_min l_*/128. This choice is possible: all quantities
on the right preceded n. The subsequent arbitrarily small
all-row perturbations still satisfy the bound used to choose n.

Let d_s=a_min l_*s²/128. Then
||R_src-a s²L_z||_Y_plus≤d_s. In particular
||R_src||_X≥a s²l_*-d_s>0 throughout the box.
The same estimate gives the finite source relative-domain bound

 ||R_src||_Y_plus/||R_src||_X
       ≤(M_*+l_*/128)/(127l_*/128).                     (P5.1)

For an affc-qualified initial body of this selected design, the
accepted actual initial estimate is
(31/32)s²l_0≤e_0≤(33/32)s²l_0. This proves S11 by dividing
the upper/lower triangle inequalities in P4.3 by those bounds.
No new source field has been substituted into e_0.

The guard is a≥4a_min. It is an explicit algebraic condition on
the actual row multipliers, stated before a correction. The
source estimate holds on the larger legal box a≥a_min, so the
quartering remains inside that box. If an actual model error
of at most d_s is eventually proved, its combined discrepancy
from a s²L_z is at most 2d_s=a_min l_*s²/64. For guarded a,
this is at most 1/256 of a s²||L_z||_X. Hence

 ||R_next||_X/||R_current||_X
       ≤(1/4+1/256)/(1-1/256)=65/255.                  (P5.2)

The source alone satisfies the stronger version with 1/512;
we retain (P5.2) to display the physical error allowance.

The migration component uses z from 0 to z_f, a=1, and then
N quarterings at z_f. Smooth reparameterizations constant to
all orders at their endpoints join these finitely many pieces.
By the independently selected N,
a_f||L_zf||_X≤l_0/16. The conditional total endpoint norm is
at most (1/16+1/64)s²l_0=5s²l_0/64. Dividing by the accepted
initial lower bound yields 5/62. At every intermediate parameter,
a≤1, so the corresponding upper certificate is
(64L_*/l_0+1)e_0/62. This pays any SOURCE-scale amplification;
it is not the generic unretuned-compression bound from R41.

At the endpoint a_f=16a_min. The same fixed guard still holds.
Quartering once gives 4a_min, which still satisfies the guard;
quartering again gives a_min, which is in the legal box but
no longer in the input guard. These are the original reserve
numbers. They are never reset from the new residual, and no
infinite contraction claim is made.

The input cone is independent: at stated (z,a), require the
printed full row/root/geometry margins and
||R-a s²L_z||_Y_plus≤a_min l_*s²/64, with a≥4a_min.
The center L_z, radius and guard were specified from W and the
continuum kernels before any output. Membership for source
fields is proved. Membership for moving actual fields is requested
only on the one-parameter arc T specified in P8 and requires S13.
There the migration branch has a=1 and the quartering controller
acts on z=z_f. It is not inferred from a q chart or compactness.

The controller uses ordinary real changes of channel size,
direction and calibrated geometry and the six real tunings.
It does not use a conormal inverse chart, phase annulus or
Gevrey generator. Thus preservation of such unused structures
is neither an assumption nor an unpaid hidden step of this
particular source component. Any later phase-based consumer
would have to establish its own actual q conditions.

## P6. One isotopy of every existing route

We now fix the finite n and the row curves. This is a construction
of the INITIAL geometry, before h. It also gives an exact-start
test for any already fixed route system satisfying the protected
support condition P3.2.

First construct an outward-band cutoff η(S) as follows. It is zero
for S≤11/(2k), increases to one by S=7/k with positive derivative
at most k, stays one up to b+δ/4 and decreases to zero by b+δ/2.
Its fixed derivatives obey C_j(k^j+δ^-j). Such a cutoff is made
by integrating a smooth nonnegative function of integral one
on (11/(2k),7/k), with supremum at most k, and multiplying by
a smooth decreasing outer cutoff on the stated δ/4 interval.

Set Φ_z(Y_s(θ,φ))=Y_(s-zη(s))(θ,φ) on this band and identity
elsewhere. In the orthonormal toroidal directions its positive
singular values are

 1-zη'(s), (s-zη(s))/s,
 [R+(s-zη(s))cosθ]/[R+s cosθ].

They are bounded below by 1/2, 10/11 and 47/48 respectively.
The scalar radial function is strictly increasing and equals
the identity off the band, so Φ_z is a global diffeomorphism,
with inverse Lipschitz constant at most two. It maps C to C_z,
is identity near K0 and the control collar, and is supported
inside |x|<40/k. Near each housing endpoint η=1, so it takes
the entire straight segment y_p(0)+tν_0 exactly to
y_p(z)+tν_z. End length is unchanged.

Next define on the cavity sphere
Ω_p(z)=ξ'_p(z)ξ_p(z)^T-ξ_p(z)ξ'_p(z)^T.
Then Ω_p ξ_p=ξ'_p. Choose smooth angular cutoffs equal to one
on caps of radius d_in/2 about ξ_p(z), supported in caps of
radius d_in, where

 0<d_in<min(d_ξ,d_pol,d_Q)/10.

Their supports are disjoint. In physical cavity coordinates
x=x0+rω use the vector field

 V_in(z,x)=χ_rad,in(r) r Σ_p χ_p(z,ω)Ω_p(z)ω.            (P6.1)

Choose its radial support in a small collar of r=z_1^Bessel/k,
contained in {|x-x0|<5/k}, and equal to one on all chosen
straight cavity end segments. It is tangent to every
concentric sphere and vanishes near Q. Its smooth flow Ξ_z
preserves K0 and fixes the tuning collar. Starting at
x0+rξ_p(0), its exact trajectory is x0+rξ_p(z) on those
segments. No reference mode basis is rotated: K0 remains the
same physical reference ball, and the entries sample its original modes
at their actual moving points.

The supports of Ξ_z and Φ_z are disjoint because S(x)≤|x-x0|
on the cavity collar, whereas Φ_z is identity for S≤11/(2k).
Set Ψ_z=Φ_z∘Ξ_z. It preserves all the required sets, fixes
the common control patch and maps C to C_z. It starts at
the identity. Both maps have finite all-order derivatives.

Select the original affc finite routes once, with short normal
ends and avoiding the protected collar. Their existence is
part of accepted be009: connect endpoints in C\closure(K0),
perturb finitely many polygon vertices in three dimensions
to avoid intersections, then smooth while preserving ends.
The original choice is frozen. Define

             γ_p(z)=k Ψ_z(γ_p(0)/k).                   (P6.2)

This is a common transport of ALL curves. Other route interiors
may move; none is replaced by a newly chosen arc. Diffeomorphism
preserves their disjointness and embeddedness. The calculations
above preserve normal straight end collars exactly.

Let L_Ψ bound the first derivatives of the dimensionless Ψ_z
and its inverse, M_j their higher derivatives, and d_0 the
minimum initial mutual/unintended-wall clearance after the
fixed end collars have been excluded. Include distance from
the tuning collar in d_0. Then the corresponding clearances
are ≥d_0/L_Ψ, and

 ℓ_0,min/L_Ψ≤ℓ_p(z)≤L_Ψℓ_0,max,
 κ_p(z)≤L_Ψ²(M_2+M_1κ_0,max).                          (P6.3)

For the curvature inequality differentiate an initial unit-speed
curve twice, and divide its perpendicular acceleration by the
square of its transformed speed, which is ≥L_Ψ^-2.

Here is a finite way to price L_Ψ and all higher bounds. If
A_j(z)=sup_x|D_x^j V_in(z,x)|, the flow has first derivative
bound exp(∫A_1). With B_1 this bound, recursively take B_j to
satisfy

 B_j' = A_1 B_j+
 Σ_(π a partition of {1,...,j}, |π|≥2)
       A_|π| ∏_(blocks E in π) B_|E|,  B_j(0)=0 (j≥2).

Repeated chain differentiation of the flow equation proves
these bounds. Backwards flow gives the inverse bounds.
The explicit derivatives of Φ_z are then combined by the
same finite partition formula. All A_j are bounded from
the actual ξ curves and positive cutoffs; hence every B_j
and the integrated path cost is finite.

For a common Euclidean tube neighborhood, select a small
initial arclength separation a_loc. Compactness of each
initial embedded extended curve gives positive distance
d_far,0 between points with parameter separation ≥a_loc.
For shorter separations choose a_loc so the transformed
arc turns by less than 1/8, using P6.3 and the bi-Lipschitz
parameter comparison. Local normal disks are then injective
up to a fixed fraction of the inverse curvature bound.
A valid common tubular radius is a sufficiently small
positive number below

 min(a_loc/(16L_Ψ),1/(16(1+κ_max)),
                 d_far,0/(16L_Ψ),d_0/(16L_Ψ)).          (P6.4)

The local graph estimate prevents two nearby normal disks
from meeting, and the d_far,0 bound prevents the remaining
intersections. Include mutual curves in the finite distance
minimum. This proves positive tubular neighborhoods and
smooth squared-distance functions for the whole family.

## P7. Literal circular tubes, full rounded geometry and costs

All row norms are now bounded above and below, and P6.3 gives
positive length bounds. Thus every β in S12 and every fixed
(z,a) derivative is finite. Let B_β=max|β| and ℓ_max=maxℓ.
Impose h B_β≤1/2. Then

 (ℓ_min/2)h≤r_tube,p≤(3ℓ_max/2)h,
 γ_cell ℓ_p³ exp(μβ_p)sqrt(3/(4π)) ξ_p=r_p.             (P7.1)

This is the exact physical vector calibration. It accounts
for actual length and entry direction, not just positive
scalar strength. For instance

 ∂_zβ_p=μ^-1[(r_p·∂_zr_p)/|r_p|²-3∂_zℓ_p/ℓ_p],
 ∂_zr_tube,p=h(1+hβ_p)∂_zℓ_p+ℓ_p h²∂_zβ_p.            (P7.2)

The first term in the second equation is retained.

Build the material-positive housing function for C_z, the
fixed spherical cavity function, and each Euclidean tube
function (dist(x,γ_p(z))²-r_tube,p²)/(2r_tube,p) in
dimensionless coordinates. Here is one complete extension
choice. If ρ=sqrt(x1²+x2²) in these dimensionless coordinates,
take G_C=[(kb_z)²-(ρ-32)²-x3²]/(2kb_z) for ρ≥21.
Blend smoothly with -1 for ρ≤20; the displayed expression
is strictly negative throughout the blending region, so
this creates no zero and is smooth near the axis.
Take G_in=(|x-kx0|²-(z_1^Bessel)²)/(2z_1^Bessel).
Extend each normal route segment a fixed distance through
both walls. Use its smooth normal coordinates and squared
normal distance q on an open extended arc, not the nonsmooth
distance to a terminal endpoint. Choose η_tube(q), one for
q≤(r_tub/3)² and zero for q≥(r_tub/2)². Choose an axial
cutoff η_ax, one through the whole material and both normal
junction collars, and zero before the two terminal ends.
Its transitions are wholly inside K0 or outside C_z, where
the respective wall function is bounded strictly negative.
With η_p=η_ax η_tube define
G_p=η_p(q-r_tube,p²)/(2r_tube,p)+(1-η_p).
Outside this coordinate neighborhood set G_p=1. The radial
transition is strictly positive when r_tube,p<r_tub/20;
the axial transition cannot create material boundary because
the wall constraint there stays strictly negative. Both
cutoffs vanish before their respective coordinate ends.
All extensions depend smoothly on z. Select these same
extensions for the initial affc construction; thus they
coincide exactly at z=0. Use exactly the
accepted convolution of min with an even nonnegative
product probability density at ε_round=h²/100.

Select h small enough that each tube radius plus rounding
is less than one twentieth of the common tube, normal-end,
mutual, unintended-wall, entry and protected-support margins.
All are already defined from finite data. At a rounded
junction only one wall constraint and one tube constraint
can be active. Their gradients are uniformly independent:
the wall has an axial component and the tube is transverse,
with O(h) curvature errors. The gradient of smoothed min
is their nonnegative weighted sum with weights totaling
one, so its norm has a positive lower bound. Elsewhere a
single active constraint has nonzero gradient.

This proves a complete embedded one-sided smooth boundary.
The unrounded boundary is the torus with m disks removed
and the cavity sphere with m disks removed, joined by m
annuli. It is connected and has Euler characteristic
-m+(2-m)=2-2m. In each junction the two independent
constraint coordinates show that smoothing is a small
isotopy of its corner graph. Thus genus remains m.
Connected boundary and local one-sidedness give one bounded
material component. The cavity, every positive open channel
and connected G_Cz join into its own connected exterior.
No hidden fluid or channel wall is omitted.

The six-control map T_u is the original accepted fixed-support
radial map. For a fixed small |u|≤u_geom its differential is
within 1/2 of identity. It is identity near every moving
route and near Γ_z and is supported strictly inside C_z.
It therefore preserves all these conclusions. In particular
the complete material lies in closure C_z and

 dist(closure D,∂B)≥δ+z,
 dist(closure D at z_f,V_ball)≥z_f-r_V=(δ-r_V)/2.         (P7.3)

These estimates concern the new literal circular construction,
not the image of an old elliptical cross-section. In particular,
take a jointly selected h and keep u equal to its accepted initial
affc root u_0, choosing h so |u_0|≤u_geom. This gives an actual
complete legal geometric path starting at the accepted body even
before a new root theorem is available. That off-root path is not
assigned the target source field or any small residual estimate.

For clarity the finite smooth costs can be read directly
from the defining functions, rather than assumed from the
word compact. Let F(h,z,a,u,x) be the smoothed-min defining
function after T_u^-1, in a tube about its zero set. Fix
the level neighborhood small enough that |∇F|≥c_F>0
uniformly on the parameter box. The preceding gradient
argument constructs such a neighborhood. Every derivative
of F is an explicit chain derivative of the displayed
wall/distance/radius/control functions and m_ε.
For q≥1,
||D^q m_ε||≤C_q ε^(1-q), obtained by differentiating
the convolution of the Lipschitz min. Together with the
fixed tube charts and positive radius lower bound this
makes every finite derivative maximum

 K_j(h)=1+max_(|α|+|β|≤j)
          sup |∂_(z,a,u)^α D_x^βF|

finite. These are actual, evaluable finite-design constants;
they may grow as inverse powers of h.

For any chosen smooth finite parameter path λ→(z,a,u), a
boundary transport velocity is

 V_λ=-χ_level(F) (∂_λF)∇F/|∇F|²,                      (P7.4)

with the cutoff supported in that level neighborhood.
It satisfies ∂_λF+∇F·V_λ=0 on F=0. Its all-order norms
are explicit rational chain expressions in K_(j+2)(h),
c_F^-1, the fixed cutoff derivatives and parameter-path
jets. Integrating them and applying the flow recurrence
in P6 gives finite complete map/inverse/path costs.
For the as-yet-unproved root branch, its u-path derivatives
would also have to be supplied by R42; no favorable root
price is silently inserted here.

Spatial second derivatives of F in junctions are bounded
by C_n h^-2; elsewhere tube curvature is O_n(h^-1) or
ordinary wall curvature is bounded. The gradient lower
bound therefore bounds principal curvatures by C_n h^-2.
The common nonlocal separations and local graph charts
give reach ≥c_n h²/k, after decreasing c_n to include
the positive T_u distortion. Channel radius is ≥c_n h/k.
Finite normal regraphs follow by subdividing any path
so its integrated C1 velocity on each piece is below
a fixed fraction of this reach and a fixed slope bound.
There are finitely many pieces because P7.4 has finite
integrated norms. This is not an assumption that the
whole migration fits one initial normal graph.

At z=0,a=1 the rows, directions, endpoints, routes, lengths,
β values, housing/cavity functions, min rounding and six
profiles are exactly the selected affc initial objects.
If the common small six-root branch is established, uniqueness
of that branch at (0,1) identifies it with the affc root.
There is no physical preprocessing at this starting point.

## P8. What is delivered to the physical transfer proof

The delivered data are a fixed finite m, fixed spherical
three-mode cavity and original moment basis; one fixed
six-control map; an explicit smooth compact housing family;
actual nonzero real rows and distinct entry trajectories;
one transported family of all routes with normal ends and
all positive margins; calibrated circular radii; actual
rounded domains; common observers; complete smooth
G,b_load,ρ,A with positive Gram/passivity margins; and
the source law P4.3 and finite guard P5.

The whole two-parameter box has the proved source and
geometric data. R42's supplied statement has one parameter,
so the physical estimate requested here is only on the
independent compact arc
T={(z,1):z in I} union {(z_f,a):a_min≤a≤1}.
It is exactly a one-parameter input: let b_flat:[0,1]→[0,1]
be smooth, strictly increasing inside, and flat at both
endpoints. On 0≤λ≤1/2 take z=z_f b_flat(2λ), a=1;
on 1/2≤λ≤1 take z=z_f,
a=1-(1-a_min)b_flat(2λ-1). This is smooth at the corner
and covers T. Every printed input bound remains valid
after this explicit reparameterization. No physical
uniformity over a two-dimensional box is inferred.
The required estimate on T, at the same roots, is:

 Re Z(h,z,a,u_h)=t_h² A_z,a,
 sup_((z,a) in T)||U_D(h,z,a)-[V_z^bg+H_z,aρ_z,a c0]||_Y_plus
                                      ≤d_s.            (P8.1)

Its exact error must retain normalized complete lifts,
the whole Gram and actual original load, every physical
coefficient and the complementary field. In notation
H_h=t_h^-1 w_h|G_Cz and c_h=t_hα_h, it is

 (H_h-H)c_h+H(c_h-c)+[v_h|G_Cz-V_z^bg].

N54 supplies none of the required smallness by differentiating
an old C0 limit. The fixed-housing accepted transfer does
not apply to these moving entries, junctions and housing.
The assignment delegates this new receiver/cell/complement
proof to R42; it is not duplicated or presumed here.

If R42 proves an eventual uniform modulus for these
specified data, choose one INITIAL h after all n-dependent
geometric and error thresholds, and retain the affc
thresholds simultaneously. S14 then follows by P5.
For an older fixed h, P8.1 is an inequality to verify
at that h. Old affc transfer error does not bound it.
Likewise a pre-existing support can fail P3.2, a pre-existing
n can fail S10, or a pre-existing h can violate P7.1 or
the tube-clearance tests. We do not repair any such
failure by a post-update change of seed or scale.

## P9. The exact class screen and why this is still a component

Choose a closed angular patch J_* with nonempty interior
missing every outer angular endpoint of the finite list.
They are finitely many fixed angular points, so this is
possible. Reduce the INITIAL h threshold so every mouth
and its rounding stays a positive distance from this
patch. The outer control support is empty and the six
cavity controls are remote. Thus for every z,a,u the
complete material contains exactly the toroidal patch
J_z=Y_z(J_*) in its exposed boundary, on the side of
the connected G_Cz.

If its actual full FF4 agreed with B, exterior uniqueness
would identify U_D with W on G_B and then on G_Cz,
using W's paid continuation. Boundary continuity at J_z
would give g_z=0 there. The function g_z is real analytic
on the connected torus; vanishing on an open patch
forces it to vanish everywhere. This contradicts P1.
The same conclusion follows from the thin-shell energy
calculation P1.2. The nonresonance here is ONLY for
B\closure C_z. It is not asserted for the cavity/channel
domain B\closure D, whose resonances remain in the solve.

A useful stronger witness for this finite family is

 m_J=min_z max_(u in J_*) |g_z(u)|>0.                    (P9.1)

Each maximum is positive by analyticity, and is continuous
in z by uniform continuity on the compact product. Hence
the minimum is positive. The maximizing point need not
be fixed in z.

For a specified small full-wall tube around the family,
let L_W bound |∇W| on a paid compact neighborhood of
these patches, and let η_dom be its available width.
If the actual ambient displacement is at most
min(η_dom/4,m_J/[4(1+L_W)]) and each image witness remains
on the branch accessible to G_B in W's known domain,
then |W| at that image is at least 3m_J/4.
For example the accessibility condition is ensured
by a sufficiently small full C1 normal graph on a larger
patch, with positive side reserve and global displacement
small enough to join its outer collar to
{S>b_z+2 times the displacement bound}.
If such a tube is proposed, these explicit side/graph
comparisons must be included; displacement alone is
not asserted to prove accessibility in arbitrary geometry.
Under them the tube is also root-free.

No bounded continuation from X to this witness has been
proved, so P9.1 does not supply a numerical X-residual
floor or a lower bound against e_0/2. It does not
contradict the finite source correction.

The actual declared family in S is ONLY the finite source
component I×[a_min,1] with its circular construction.
It retains these housing patches, so it cannot be
the permanently confined permissible closure class.
N54 supplies neither a paid full-wall continuation
beyond this confinement nor a new controller at that
larger class. Saying that arbitrary smooth walls are
allowed would not supply that missing interface.
Conversely this restricted screen is not an exclusion
of all fixed-B full-wall classes. The conclusion is
the precise outstanding class/handoff obligation,
not an assertion that an exact root is required
before this component can be useful.

## P10. Countertests, exact limitations and decision

Two simple diagnostics were used to reject insufficient
inferences before the construction was completed.

1. On a periodic parameter θ, let
g_z(θ)=sinθ+i[sin(2θ)+(z-z_c)cosθ], with 0<z_c<z_f.
Re g_z and Im g_z are independent for every z, but
g_z(0)=i(z-z_c) crosses zero. Thus continuum phase
rank and compactness do not preserve a fixed nonzero
sample. This is an analytic-function diagnostic,
not a claimed physical Helmholtz counterexample.
P2 avoids the invalid inference by a finite cover
of actual nonzero samples.

2. The unit vector path (cos(πt),sin(πt),0), 0≤t≤1,
passes through the center of a fixed open cap about e2.
It can avoid every prescribed finite list of other
entry points while still entering that cap. At t=1/2
any sufficiently small row perturbation remains in
the cap. Thus measure-zero collision avoidance
cannot promise avoidance of an already fixed open
tuning support. P3 selects its protected patch at
joint INITIAL design and separately lists the old-
support test. No new initial selection is passed
off as a theorem for arbitrary earlier frozen data.

The source interval and all-row route construction
therefore pass the tests at their printed joint-initial
scope. Physical transfer and a permitted class beyond
the retained torus remain the two separate unresolved
consumers. The former is now presented with actual
data and source inequalities rather than an assumed
compact family. The latter is not repaired here by
another stationary-J calculation or by resetting the
finite guard. This is the useful scope to continue.

<!-- END P.md -->

<!-- BEGIN SOURCE_LEDGER.md -->
# N54 source ledger

All new entries have AUTHOR_UNVERIFIED status. Only affc6ad13adab66d
and be009316fe50f7a8 are accepted mathematical predecessors.

| Quantity | Actual definition and choice order | Evidence / scope |
|---|---|---|
| Target and incidence | Original fixed k,d,p and actual U_B | No free incident field |
| W and moving g_z | Same accepted full inward extension, g_z=W on Γ_z | P1: depth δ+z<ε_B/2 |
| Background | V_z^bg=U_Cz and W=V_z^bg+P_zg_z | Complete ordinary exterior solve |
| Full profiles | (Re g_z,Im g_z,cosφ) | P1 thin-shell independence, real positive full Gram |
| Continuum passive identity | Im(c0*b_z^0)+k||F_z^0c0||²=0 | Actual shell flux and linked plane load |
| Leading atoms | One old antipodal atom plus χ times finitely many fixed anchors | Anchors selected from actual nonzero g_z samples before n |
| Anchor rank | min_z Σ_j|g_z(θ_j)|²>0 | Finite cover proof P2, not one-point continuation |
| Leading field | L_z=D_zc0+r_z(D_z)P_zg_z | Full passive derivative S3 |
| Leading margins | l_*, l_0, L_*, M_* | Positive by atomic singularities and continuity, P2 |
| Guard | N least integer≥1 with 4^-N||L_zf||≤l_0/16; a_f=4^-N; a_min=a_f/16 | Fixed before n and outputs |
| Existing source list | n²−1 regular rows plus the original feedback channel | No new mouth or replacement |
| Exact initial data | ε_p, ζ, y_*, old grid and τ=0 multipliers | affc initial source, not an updated state |
| Moving raw row | s²J_z f_z at unchanged angular node | All real components track actual g_z |
| All-row correction | z d_p, z_fΣ|d_p|≤s^8 | Zero at start; P3 excludes zeros and all whole-path collisions |
| Regular strengths | 2-a at w; 1-aχ/(4J) at q_j; one elsewhere | Positive between 3/4 and 2 |
| Feedback | Exact initial horizontal row, fixed | Contribution O(s^8); no new phase selection |
| Full finite source | H=ΣP_z,yp r_p^T | All three columns retained |
| Actual linked load | b=4πH^∞(-d) | Not selected to force desired coefficients |
| Full Gram | G=F*F≥g_*I/2 | All cross terms; real identity proved for delta data |
| Passive coefficient | ρ=-Im(c0*b)/(k||Fc0||²), c=ρc0 | 3/4<ρ<5/4 |
| All six A | S8 real symmetric interpolation | Third equation retained; A33=0 is a target value |
| Full source residual | P_zg_z-ρHc0=a s²L_z+O_Yplus(s³) | P4 includes every raw/feedback/deficit/passive term |
| Source tolerance | C_Rs≤a_min l_*/128 | One initial n; independent of h |
| Original actual e_0 | e_0 between 31s²l_0/32 and 33s²l_0/32 | Accepted affc at same selected initial design/h |
| Source comparison | S11 and finite Y_plus/X ratio P5.1 | A comparison to actual initial e_0, not physical moving-field equality |
| Physical tolerance | τ_plus=a_min l_*s²/128 on the explicit arc T | Fixed positive after n, before h |
| Recovery | Migration at a=1, then N quarterings at z_f | Source proof complete; physical version awaits R42 |
| Residual reserve | Endpoint a_f=16a_min; then 4a_min and a_min | Two further guarded calls; no renaming/reset |
| Conormal input | Ordinary housing smoothness only | q-zero/phase profile not used |
| Larger class | Not supplied | Parallel-torus component still has P9 obstruction |

The physical third coefficient, complete lifts and complement belong to
the R42 error formula. The limiting c3=0 is not a physical truncation.
No value of a physical moving error is inferred from the source ledger.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN GEOMETRY_LEDGER.md -->
# N54 geometry ledger

The construction is joint INITIAL data. An arbitrary earlier body's
control support and h are not silently reselected.

| Object | Construction / explicit bound | What is not inferred |
|---|---|---|
| Required interval | z_f=(δ+r_V)/2, r_V<δ | Original V_ball is not shrunk |
| Housing | C_z={S<b-z}; Φ_z=I-zη(S)ν_tor | Helmholtz fields are not pulled by Φ_z |
| Housing singular values | ≥1/2,10/11,47/48 | No reach-limited single-graph assumption |
| Housing geometry | b_z>7/k; cylindrical radius≥24/k; inside40/k | No generic smooth-wall continuation outside the paid collar |
| Cavity | Fixed spherical reference K0, radius z_1^Bessel/k<5/k | Tuning still deforms its remote control patch |
| Entry tracks | ξ_p(z)=r_p/|r_p|, all distinct; d_ξ,d_pol,r_*>0 | Positive row size is not sufficient without the collision proof |
| Tuning support | Q selected outside full finite union of entry tracks and polar caps | A pre-existing Q needs its own d_Q>0 test |
| Six profiles | Same accepted common-cutoff quadratics on Q | Pairwise-disjoint support is not a native affc property |
| Inner flow | Tangential skew-matrix field P6.1; radial support below5/k | No change of reference mode basis |
| Outer flow | Exact normal minor-radius compression on end collars | Every housing patch moves |
| Combined flow | Ψ_z=Φ_z∘Ξ_z; supports separated | All route interiors moved by this map are charged |
| Existing routes | γ_p(z)=kΨ_z(γ_p(0)/k) | No independently re-routed port at a later z |
| Normal ends | Whole straight segments map exactly to whole straight normal segments | Merely tangent endpoint matching is not used |
| Lengths | ℓ_min=ℓ_0,min/L_Ψ; ℓ_max=L_Ψℓ_0,max | Fixed old length is not used in calibration |
| Clearances | d_0/L_Ψ; all entry/end/control margins included | End collars excluded only where intended junctions occur |
| Curvature | ≤L_Ψ²(M_2+M_1κ_0,max) | Does not alone prove self-separation |
| Self-separation | d_far,0/L_Ψ for separated parameters; local-turn control for near parameters | Both local and nonlocal checks retained |
| Tube neighborhood | P6.4 positive explicit minimum | Actual Euclidean squared distance is smooth there |
| Radius | ℓ_p h(1+hβ_p), β logarithm S12 | No transported ellipse called a circular tube |
| Radius lower bound | ℓ_min h/(2k) physically if hB_β≤1/2 | Old h does not automatically pass |
| Housing extension | Explicit quadratic torus function away from axis; negative smooth extension through axis | No spurious housing zeros |
| Tube extension | Exact normal-distance quadratic near full route; radial and axial cutoffs as in P7 | Terminal endpoint distance nonsmoothness is not used |
| Rounding | Original convolution of min at h²/100 | All mouths, lips and channels retained |
| Regular zero set | Only wall/tube pairs active, with positive gradient angle | No deletion of a corner contribution |
| Complete topology | Genus m; connected full boundary, material and own exterior | Cavity fluid and channel fluid all included |
| Gap | ≥δ+z | Gap never shrunk after updating |
| Whole-ball exit | ≥(δ-r_V)/2 at z_f for all material points | Not just the old marked wall point |
| Complete reach | ≥c_n h²/k from corner curvature plus nonlocal separation | No h-uniform reach claimed |
| All-order route costs | P6 flow partition recurrence | May depend badly on the finite data |
| Domain costs | K_j(h), c_F and velocity P7.4; flow recurrence | Root derivatives are not deduced from root amplitude |
| Regraphs | Finite subdivision from paid reach and integrated C1 speed | No infinite summability |
| Actual root branch | R42's separate complete proof obligation | Not supplied by this geometry ledger |
| Class screen | Retained exposed toroidal patch J_z, m_J>0 | No numerical X floor or exclusion of arbitrary full-wall classes |

The optional small full-wall tube exclusion in P9 requires both its
printed W-displacement bound and exterior-side accessibility. It is
not inferred from displacement alone. No broader class is declared
eligible by merely allowing nominal smooth-wall coordinates.

<!-- END GEOMETRY_LEDGER.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->
{
  "execution_backend": "PHAROS",
  "worker": "stage11n",
  "round": 54,
  "status": "AUTHOR_UNVERIFIED_SOURCE_GEOMETRY_COMPONENT",
  "accepted_predecessors": [
    "affc6ad13adab66d",
    "be009316fe50f7a8"
  ],
  "not_predecessors": [
    "9579819e9882a466",
    "27fa4f2f60a2263d",
    "5d3759343193937f"
  ],
  "original_objects": {
    "incidence": "preassigned k>0,d in S2,p=exp(ik d.x), coefficient one",
    "outer_body": "original torus B, fixed",
    "observer": "master X/Y_plus with full FF4 H2",
    "reference_cavity": "one original K0 and three reference modes",
    "controls": "same six common-cutoff quadratic profiles; joint INITIAL support selection",
    "port_count": "m=n^2, no N54 replacement"
  },
  "selection": [
    {
      "order": 1,
      "quantity": "original ball and required interval",
      "definition": "retain V_ball; r_V<delta; z_f=(delta+r_V)/2",
      "depends_on": [
        "original B,W,C,V_ball"
      ],
      "status": "proved internally"
    },
    {
      "order": 2,
      "quantity": "continuum profiles and margins",
      "definition": "g_z=W|Gamma_z; f_z=(Re g_z,Im g_z,cos phi); full positive Gram and rho(H0)=1",
      "depends_on": [
        "same W collar",
        "ordinary moving housing solve"
      ],
      "status": "proved internally"
    },
    {
      "order": 3,
      "quantity": "finite anchors and switching cutoff",
      "definition": "min_z sum |g_z(theta_j)|^2>0; chi switches while original antipodal sample remains nonzero",
      "depends_on": [
        "actual g_z"
      ],
      "status": "proved internally; precedes n"
    },
    {
      "order": 4,
      "quantity": "leading fields",
      "definition": "D_z=Dbar_z+chi sum lambda_j D_j; L_z=D_z c0+r_z(D_z)P_zg_z",
      "depends_on": [
        "complete kernels",
        "original load",
        "full Gram"
      ],
      "bounds": [
        "l_*=min||L_z||X>0",
        "L_*=max||L_z||X",
        "M_*=max||L_z||Y_plus",
        "l_0=||L_0||X"
      ],
      "status": "proved internally"
    },
    {
      "order": 5,
      "quantity": "finite guard and recovery",
      "definition": "N least integer>=1 with 4^-N||L_zf||X<=l_0/16; a_f=4^-N; a_min=a_f/16",
      "depends_on": [
        "leading fields"
      ],
      "status": "fixed before n,h and outputs"
    },
    {
      "order": 6,
      "quantity": "one grid",
      "definition": "even n, s=2pi/n, all old affc source thresholds and C_R s<=a_min l_*/128",
      "depends_on": [
        "fixed source constants"
      ],
      "status": "existential finite choice; no numerical certificate asserted"
    },
    {
      "order": 7,
      "quantity": "all-row avoidance",
      "definition": "rbase=v_p+epsilon_p+z d_p; z_f sum|d_p|<=s^8; sequential avoid all moving positive rays, zeros and poles",
      "depends_on": [
        "exact initial rows and feedback"
      ],
      "bounds": [
        "r_*>0",
        "d_xi>0",
        "d_pole>0"
      ],
      "status": "proved internally for entire interval"
    },
    {
      "order": 8,
      "quantity": "protected controls and original routes",
      "definition": "select one Q outside all entry curves, original quadratic six profiles, original routes and common isotopy",
      "depends_on": [
        "whole entry paths"
      ],
      "status": "joint INITIAL; not a repair of old fixed Q"
    },
    {
      "order": 9,
      "quantity": "calibration and geometry",
      "definition": "beta=mu^-1 log(|row|/[gamma_cell sqrt(3/(4pi))ell^3]); radius=ell h(1+h beta); same h^2/100 min smoothing",
      "depends_on": [
        "actual routes,lengths,rows"
      ],
      "bounds": [
        "B_beta finite",
        "r_tub>0",
        "ell_min>0",
        "all finite derivative bounds"
      ],
      "status": "proved geometric data"
    },
    {
      "order": 10,
      "quantity": "physical parameter arc",
      "definition": "T={(z,1)} union {(z_f,a):a_min<=a<=1}, parameterized smoothly and flat at its corner",
      "depends_on": [
        "required interval",
        "fixed guard"
      ],
      "status": "matches R42 one-parameter scope"
    },
    {
      "order": 11,
      "quantity": "physical allowance",
      "definition": "tau_plus=a_min l_* s^2/128",
      "depends_on": [
        "fixed n and source margins"
      ],
      "status": "fixed positive number independent of h"
    },
    {
      "order": 12,
      "quantity": "one initial h",
      "definition": "intersect all affc, geometric, root and normalized-transfer thresholds",
      "inequalities": [
        "h B_beta<=1/2",
        "3 ell_max h/2+h^2/100 below all fixed margins with safety factors",
        "initial |u_0|<=u_geom",
        "R42 same-root E_plus(h)<=tau_plus"
      ],
      "status": "geometry eventual; physical intersection CONDITIONAL on full R42 proof, not certified here"
    }
  ],
  "residual_comparisons": {
    "source": "R_src=a s^2 L_z+O_Y_plus(s^3), complete remainder <=a_min l_* s^2/128",
    "initial_actual": "31s^2l_0/32<=e_0<=33s^2l_0/32 for the same affc-qualified initial h",
    "conditional_physical": "sup_T ||R_h-a s^2L_z||Y_plus<=a_min l_*s^2/64",
    "conditional_net": "e_final/e_0<=5/62<1/2",
    "conditional_step": "guarded quartering ratio<=65/255",
    "conditional_max": "max_path e/e_0<=(64L_*/l_0+1)/62"
  },
  "old_instance_tests": [
    "old n must pass new source inequality",
    "old protected support must miss complete entry paths",
    "old h must pass new radius and all clearance inequalities",
    "old h must pass actual R42 physical error allowance; no reselection"
  ],
  "scope": {
    "source_family": "whole two-parameter box",
    "physical_requested": "only independent one-parameter arc T",
    "finite_reserve": "a_f=16a_min ->4a_min ->a_min, no reset",
    "class_screen": "retained exact toroidal patch; restricted family root-free",
    "larger_class_handoff": "not supplied",
    "H": false,
    "new_fact": false,
    "exact_pair": false
  },
  "activity": {
    "fact_submit_count": 0,
    "mathematical_computation_count": 0,
    "new_actors": 0,
    "automatic_successor": false
  }
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN R42_MATCHING.md -->
# R42 input comparison — AUTHOR audit, not a composed physical theorem

R42 whole GM5d3759343193937f arrived during N54. Its complete S,
input/cost ledger and RESULT, plus P1 and P8, were read directly
from the full GM evidence saved in sources/R42_FULL_GM.md.
No whole re-review of R42 P2–P7 is claimed. R42 remains unverified.
It is not a predecessor of N54.

## Parameter scope

N54 constructs source and geometric data on I×[a_min,1].
R42's statement has one real parameter λ. N54 does not silently
extend its physical theorem to a two-parameter box.

The only needed physical set is the independent arc
T={(z,1):0≤z≤z_f} union {(z_f,a):a_min≤a≤1}.
With a smooth increasing function b_flat flat at 0 and 1, use
z=z_f b_flat(2λ), a=1 for λ≤1/2; and z=z_f,
a=1-(1-a_min)b_flat(2λ-1) for λ≥1/2.
This is one smooth path, including the full migration, all N
recovery quarterings and the two further guarded quarterings.
Its definition precedes physical success. Source lower/upper
bounds were proved on the larger box and therefore hold on T.

## Exact hypothesis correspondence

| R42 hypothesis | Actual N54 supplied data and proof | Qualification |
|---|---|---|
| I1: smooth legal housings, common geometry | C_z={S<b-z}, z≤z_f<δ; P1 and P6 explicit Φ_z; b_z>7/k; cavity clearance at least (7-z_1^Bessel)/k; support inside 40/k | Actual data proved internally at AUTHOR scope |
| Original cavity and modes | Same K0, degree-one reference basis, fixed normalizations; N54 moves physical entry points, not mode coordinates | Six controls may deform the cavity patch exactly as in affc |
| Original six controls | One fixed protected Q selected outside ALL entry curves; original six quadratic profiles and fixed radial collar; positive limiting quadratic Gram in P3 | Accepted profiles share a cutoff. R42 S uses this native convention; the shared interface's word “disjoint” is read as disjoint from routes/mouths, not a new pairwise-disjoint-profile requirement |
| I2: nonzero real rows | t_p=v_p+ε_p+z d_p and positive multipliers S6; generic all-row avoidance P3; r_*>0 | Positivity established before compact minima |
| I2: distinct cavity entries | ξ_p=r_p/|r_p|; all pair collisions and poles excluded on entire I, independent of a | No scalar strength is used to rotate an entry |
| I2: outer endpoints | All old angular nodes except p0, plus the unchanged feedback angular point; transported by Y_z | p0 was already absent in affc; no N54 port replacement |
| I2: routes and normal ends | Every original curve transported by common Ψ_z=Φ_z∘Ξ_z; exact whole normal segments; P6.2–P6.4 | All moved interiors and lengths charged |
| I2: all derivative and separation bounds | Flow recurrence, positive d_ξ,d_Q,d_0, nonlocal self-separation, curvature, tube radius, ℓ_min/max | Finite-design constants may be tiny/large; no cross-design price claimed |
| I3: full defining functions | Explicit housing extension, fixed Gin, normal-coordinate tube distance with radial and axial cutoffs, exact smoothed-min kernel; P7 | Circular reconstruction, not image ellipses |
| I3: junction angles and smoothing | Disjoint supports; straight normal ends; h below printed finite margins; positive wall/tube angle and smoothed-min gradient | Requires the one initial geometric h selection |
| I4: sealed kernels and background | Actual U_Cz, full P_z, all source/parameter derivatives into Y_plus via P1 | Complete full FF4 H², no angular truncation |
| I4: conormal bounds | Ordinary housing regularity in P1 gives a finite full q_Cz bound; off-diagonal kernels where used | No transverse q-zero condition is used |
| I5: linked load and Gram | b=4πF(-d), full real G, G≥g_*I/2 from actual continuum and full-column approximation | Real row norms alone are not used as a Gram proof |
| I5: real target A and coefficient | Full interpolation S8, (A-ikG)c=b, c=ρc0, bounded ρ and A in P4 | Finite-h third coefficient still retained |
| I6: fixed B and nesting | Original B, δ+z gap, complete W domain depth <ε_B/2 | No transport of U_B as a physical symmetry |
| Radius calibration | Actual length ℓ_p(z), full row magnitude, β logarithm S12 | Includes ℓ³ and ℓ' h terms |

## Initial equality

At λ=0, z=0 and a=1. Every ε_p and ζ is the exact selected affc
initial value. The d_p contribution vanishes, χ=0, every multiplier
is one, outer endpoints and cavity directions coincide, Ψ_0=Id,
all route lengths coincide and β gives identical radii. The initial
defining functions, their extensions, smoothing kernel, six control
map and three moments are the SAME chosen objects, not limiting
approximations. H, b, G, ρ and A therefore also coincide.

If R42's common root is proved, uniqueness in the same small root
ball identifies the root and actual starting body with affc τ=0.
This is a joint INITIAL selection. No arbitrary old support, old n,
old route thickness or old h is asserted to satisfy the new tests.

## Physical tolerance and what remains unproved

After n is fixed, the supplied physical tolerance is
τ_plus=a_min l_*s²/128>0, independent of h.
There is no unbounded h-dependent recovery factor hidden in it.
The source recovery amplification and N were determined before n
from actual continuum fields. This matches R42's positive-tolerance
quantifier. Include ALL old affc h thresholds and the new geometry
thresholds in the same initial intersection.

R42 supplies a candidate modulus E_plus(h), not an accepted theorem.
N54 has not rebuilt its receiver/cell/complement proof, by assignment.
Consequently no numerical value of E_plus, no actual moving six-root
branch, and no physical contraction are promoted to fact here.
The claimed input match is itself new AUTHOR work needing review.

Even a successful composed physical finite bridge would remain inside
the retained parallel-torus class analyzed in N54 P9. A wider
permitted full-wall class and a paid transition/handoff beyond that
confinement are still missing. R42 is broad enough to accept other
housing families, but that does not construct such an extension.

<!-- END R42_MATCHING.md -->

<!-- BEGIN RESULT.md -->
# N54 result

Status: AUTHOR_UNVERIFIED_SOURCE_GEOMETRY_COMPONENT.
No fact_submit, new accepted fact, completed physical migration, H,
exact root or exact CB pair.

The new source/geometry construction covers the entire REQUIRED
inward interval z in [0,(δ+r_V)/2]. It uses the original actual
W, g_z, U_Cz and full three-column Poisson/FF4 data. It starts
exactly at affc τ=0 under one explicitly joint INITIAL design
selection. Arbitrary old n, support and h are not certified.

The substantive new mechanism is a finite set of preselected
deficit rows. A single antipodal g_z sample need not remain
nonzero during migration. Finitely many actual samples, switched
on while the old sample is still nonzero, give
R_src(z,a)=a s²L_z+O_Y_plus(s³) with min_z||L_z||X>0.
The complete passive scalar, original load, full Gram, all
three columns and all six real A entries remain in the formula.
The initial feedback row is unchanged and no port is added.

Every real row path is continued without zeros or collisions
by a sequential three-real perturbation argument against the
whole previously selected curves. This extends N53's one-row
idea to ALL moving entries. Positive separation is proved
before taking compact minima. One protected six-control patch
is selected before h outside the entire entry sweep. A common
sphere/housing flow transports every original route, including
changed interiors, while preserving normal ends. Actual
lengths, literal circular radii, full h² rounding, topology,
channels, reach, all finite smooth costs and complete exit
from the original V_ball are accounted for.

The independent finite controller uses a fixed row parameter a,
not a renamed residual. Choose N before n so
4^-N||L_zf||≤||L_0||/16; put a_min=4^-(N+2).
Migration has a=1, followed by N quarterings. The endpoint
a=16a_min has two further guarded calls available. The source
error is compared to the original ACTUAL affc e_0, and the
positive physical allowance a_min l_*s²/128 is independent of
h after n is selected. No unused q-zero or phase-chart
preservation is imposed.

R42's whole conditional candidate GM5d3759343193937f arrived
and its full S/input ledger/RESULT plus P1/P8 were read.
R42_MATCHING.md checks every stated data hypothesis against
this actual construction. Its one-parameter scope is respected:
the needed migration/recovery/reserve form one explicitly
smooth parameter arc. No two-parameter physical theorem is
silently inferred. Neither R42 nor this match is accepted.

If the full same-root physical transfer on that arc is supplied
at the stated allowance, the printed arithmetic gives
e_final/e_0≤5/62<1/2, guarded quartering ≤65/255, and a finite
whole-path amplification bound. Those are CONDITIONAL physical
consequences, not accomplished contractions in this packet.
An eventual R42 modulus can only justify a joint INITIAL h;
it cannot certify an arbitrary already frozen h.

The full permissible class remains a second, distinct gap.
The thin-layer/retained-housing screen was rebuilt for this
family. Open exact toroidal patches remain, so the component
is root-free at fixed B. An optional sufficiently small
full-wall tube is also root-free only under the explicit
nonzero-trace and accessibility comparisons. There is no
master-X floor inferred from those trace witnesses.

This packet deliberately claims only the finite source-tracking
component. It supplies no paid continuation beyond that housing
confinement and no controller in a larger independently declared
full-wall class. Even successful physical transfer would not,
by itself, make this H.

Route worth continuing: YES for a complete independent reading
of the source/entry/route construction together with R42's
matching inputs, followed by a concrete wider-class transition.
Do not spend another round merely improving toroidal local
Taylor constants or declaring the retained-torus guard to be
the full closure class. Preserve all N53 and earlier bytes.
One natural return; no automatic successor or gate.

<!-- END RESULT.md -->

<!-- BEGIN SELF_AUDIT.md -->
# N54 author audit

This is an author scope and consistency audit, not mathematical
verification. The no-fact_submit instruction remains controlling.

1. The source begins at affc τ=0 exactly. N53's τ=1 state,
   dipole residual and physical proof are not predecessors.
2. The affirmative geometry selection is joint INITIAL:
   finite n, actual all-row trajectories, common protected
   support and original routes precede h. This does not
   change an older body's support or reduce its h.
3. The original V_ball is retained. Required displacement
   comes from r_V<δ, not a tolerance-dependent smaller ball.
4. W is used only in its accepted full collar and connected
   housing exterior. No continuation through deep cavity
   fluid or changed outer material is claimed.
5. Continuum rank is proved for every z. A finite anchor
   cover handles loss of an individual sample. The stated
   analytic-function countertest is not called a physical
   counterexample.
6. All regular rows move as actual real three-vectors.
   Directions are implemented by cavity-entry motion.
   Positive strengths never masquerade as free phase changes.
7. Avoidance is over the whole parameter interval for all
   row pairs. The proof handles rows that might otherwise
   vanish; no first/third-component bound is assumed later.
8. Avoiding finite entry curves does not avoid a fixed open
   tuning patch. Joint selection is explicit; old supports
   remain a separate clearance test.
9. The accepted six profiles share a common cutoff. No
   pairwise-disjoint-support property is fabricated to
   satisfy a loose reading of the shared interface.
10. The full passive quotient and real symmetric A solve
    retain the original load, complete Gram, third equation
    and all six target entries. Limiting c3=0 does not delete
    the actual finite-h third coefficient.
11. The source expansion is in full Y_plus/FF4 H², and the
    initial e_0 is the actual affc field norm. Moving actual
    fields are not identified with their source model.
12. Every original route is transported by the same ambient
    map. Nonlocal separation, normal end segments and changed
    lengths are included. Literal circular distance tubes
    are rebuilt; transported ellipses are not substituted.
13. Smooth tube extensions use normal coordinates on an
    extended open arc and axial cutoffs outside the material,
    avoiding nonsmooth distance to a terminal endpoint.
14. The complete min rounding, genus, cavity/channel fluid,
    reach and positive gap are retained. Constant initial
    u gives a legal geometric path, but not a source-retuned
    physical estimate.
15. Source and geometry data hold on a two-parameter box.
    R42 is only requested on a single explicitly smooth
    arc containing all actual macro/recovery/reserve moves.
16. R42's full S/ledger/RESULT and P1/P8 were read and matched;
    no whole read of its P2–P7, native acceptance or composed
    physical theorem is claimed. The receiver/cell proof was
    not duplicated.
17. The needed physical allowance is a FIXED POSITIVE number
    after n, before h. It contains no hidden divergent
    h-dependent recovery factor. Old h must pass as it is.
18. The guard a_min and integer N precede all outputs. Its
    finite reserve is consumed explicitly. A successful
    output is not used to redefine the guard or center L_z.
19. The controller uses no phase representation, q inverse
    chart or Gevrey generator. Their unused conditions are
    neither forced nor claimed to persist.
20. The retained-torus screen is class-specific. It does
    not rule out all fixed-B geometries, give a master-X
    floor, or negate a finite source recovery. The larger
    permissible class and paid handoff remain absent.
21. No mathematical computation, extra actor, goal action,
    model/account/protected/2D change or external publication
    occurred. Only this own packet, local records, required
    shared report and authorized global findings are written.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_READINGS.md -->
# N54 reading and provenance

Read TASK.md first and again during packaging: it remains N54.
Read the current controlling GUIDANCE opening; the pinned
PHAROS_LONG_TERM_TASK.md with its §§3.1–3.3/4.1 requirements;
the complete current INTERFACE and MIGRATION_INTERFACE; and
the complete sub66 MIGRATION_CLASS_SCOPE_ADVICE.md. These
control scope and architecture, not correctness.

The complete sub65 MOVING_JUNCTION_SOURCE_AUDIT.md was read
on arrival. A truncated middle passage was reread separately.
Its moving-family/old-h and whole-source warnings were retained.
No helper's positive or negative opinion is a mathematical premise.

Own local notes/events were recalled through N53. Targeted
gm_search and fact_search preceded proof work. The full R41
GM9579819e9882a466 evidence was obtained and saved. Its full
statement, P5–P7, parameter ledger and result were read; the
explicit compression construction P2 was read as a method
and rebuilt internally. No whole fresh audit of all R41
forward-field arguments is claimed.

Own N53 full S, source readings and selection ledger were
read, with the all-entry avoidance and route-isotopy P2/P3
passages. N53 remains unverified GM27fa4f2f60a2263d. Its
physical transfer proof is not used or differentiated.

Accepted affc6ad13adab66d and be009316fe50f7a8 were freshly
retrieved with full proofs and saved as exact native strings
inside source wrapper files. Carrying direct readings were:

- affc: complete physical/source definitions and proposition,
  initial e_0 and exact floor scope; P1–P4 source kernels,
  initial grid/feedback, full passive solve, leading residual
  and nonvanishing argument.
- be009: P1 complete inward W collar, thin-shell estimate and
  full kernel; P2 actual profiles/load/Gram/flux; P3 original
  cavity, routes, normal ends, radius calibration, full min
  smoothing, topology and six-control map.

Other full proof bytes were retrieved for provenance, not
claimed as a fresh whole reading. Accepted status comes from
the native fact graph, despite historical AUTHOR headings.

R42 GM5d3759343193937f arrived while N54 was being written.
Its full evidence was retrieved to the own source directory.
The complete S, INPUT_SELECTION_COST_LEDGER and RESULT, and
P1/P8 were read. R42_MATCHING.md records the exact I1–I6 and
same-start comparisons. Its P2–P7 were not re-reviewed.
R42 remains AUTHOR_UNVERIFIED and is not a predecessor.

Skills applied: query-memory, obtain-immediate-conclusions,
direct-proving and construct-counterexamples. Their provided
SKILL.md files were read. The explicit current no-fact_submit
instruction overrides the normal promotion step; no new
internal claim is used as an accepted fact downstream.

No new external theorem or literature source is imported.
The local kernel, elliptic and flux arguments are adaptations
of the carrying accepted proofs, written in this packet.
No web/arXiv search or mathematical computation was needed.

No other worker's private memory or unfinished private proof
was read. Cross-worker research was retrieved through shared
GM evidence; the named shared advice and task-interface files
were read only at their assigned paths. No shared truth-store
file was scanned or edited.

<!-- END SOURCE_READINGS.md -->

<!-- BEGIN STATE_DELTA.json -->
{
  "round": 54,
  "status": "AUTHOR_UNVERIFIED_SOURCE_GEOMETRY_COMPONENT",
  "main_problem": "Exact original legal distinct equal-full-FF4 CB pair remains open",
  "new_progress": [
    "whole required interval source/controller data",
    "all moving rows and route isotopy",
    "fixed positive source recovery tolerance",
    "explicit R42 one-parameter data match"
  ],
  "unproved": [
    "R42 complete physical transfer remains AUTHOR and unconsumed",
    "larger permitted full-wall class and paid handoff"
  ],
  "accepted_predecessors": [
    "affc6ad13adab66d",
    "be009316fe50f7a8"
  ],
  "new_fact": false,
  "native_fact_submit_count": 0,
  "route_worth_continuing": "yes",
  "automatic_successor": false
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->
flowchart TD
  A["accepted affc6ad13adab66d: exact initial source/body"]
  B["accepted be009316fe50f7a8: torus, collar, source/geometry"]
  S["N54 AUTHOR: actual moving source and finite deficit controller"]
  G["N54 AUTHOR: all entries/routes and literal circular geometry"]
  C["N54 AUTHOR: positive source budget and finite handoff guard"]
  R["R42 AUTHOR5d3759343193937f: conditional physical transfer"]
  M["Unverified whole data match on explicit one-parameter arc"]
  P["Future complete physical finite bridge consumer"]
  H["Unpaid larger full-wall class and physical continuation"]
  T["H remains unproved; exact CB target remains open"]
  A --> S
  B --> S
  B --> G
  S --> G
  S --> C
  G --> M
  C --> M
  R -. "not an accepted predecessor" .-> M
  M -. "requires complete review/consumer proof" .-> P
  P -.-> T
  H -.-> T

<!-- END DEPENDENCY_GRAPH.mmd -->

