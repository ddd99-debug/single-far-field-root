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
