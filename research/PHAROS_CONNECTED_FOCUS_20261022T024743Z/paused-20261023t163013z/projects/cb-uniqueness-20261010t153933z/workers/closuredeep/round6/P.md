# Complete R6 conditional moving-source argument

execution_backend: PHAROS. AUTHOR_UNVERIFIED. One whole consumer.
Every new claim below is internal. There is no AUTHOR predecessor.

## P1. Native occupancy on a fixed deep housing

Accepted b0d83d237e1e7fff supplies the actual stationary W_0 on all
G_(237/(50k)), with its original incident plane and full exterior field.
Accepted ac6edaca56e3ddfa, S1 and proof1, supplies one actual angle θ*
for which, on a sufficiently shallow inner torus of radius b_s<8/k,

 J(b_s)=Im(conj(W_0(Y_(b_s)(θ*,0)))
                    ∂θ W_0(Y_(b_s)(θ*,0))) ≠0,
 W_0(Y_(b_s)(θ*+π,π))≠0.                               (1.1)

Here Y_b is the usual torus parametrization with physical minor radius
b. The actual W_0 is axisymmetric by native exterior uniqueness and
analytic continuation. The two real functions
J(b) and K(b)=|W_0(Y_b(θ*+π,π))|² are real analytic for b_*<b<8/k.
Indeed the parametrization is analytic and every point of this open
radial interval lies in the native analytic domain. Their product is
not identically zero by (1.1). A nonzero one-variable real-analytic
function cannot vanish on an interval: its first nonzero Taylor
coefficient at any boundary of a zero interval contradicts analyticity,
and continuation of the zero Taylor series through overlapping
intervals would otherwise force it to vanish at b_s.

It follows that some b in (3799/(800k),3801/(800k)) has J(b)K(b)≠0.
Fix one such b once. This is a legitimate initial housing choice; it
does not move an already frozen housing. If a deterministic choice is
wanted, enumerate rational kb in that interval and take the first with
J(b)K(b)≠0. Density and openness give existence, not a numerical test.
This proof uses no spectral monotonicity claim from AUTHOR R46.

If Re g_0 and Im g_0 were real dependent, g_0 would have constant phase
and J(b) would vanish. They are independent. Their φ dependence is zero,
whereas cosφ has nonzero ±1 azimuthal components, so the three real
profiles f_0 are independent. Let P be the actual complete exterior
Poisson map of this fixed C_b. If P(z·f_0) has zero full far field,
native edce6d1507222d53 exterior uniqueness gives zero outgoing field,
hence zero complete trace. Taking real and imaginary parts then gives
z=0. Thus G^0(0)>0. Write γ_0=λ_min G^0(0)>0.

Under CW the map a↦g_a is smooth in every required norm. The fixed
Poisson kernel is bounded into Yplus and has bounded source derivatives:
this follows by applying the native full exterior inverse to the
separated fundamental-solution boundary load, exactly as in be009 P1
and native428 P1. The observer is at least a fixed positive distance
from C. The full far-field component uses the entire outer-sphere
representation, not finitely many directions. Therefore G^0(a) is
continuous and G^0(a)≥γ_0 I/2 on some positive interval around zero.

Here is a priced sufficient local test. On any preliminary CW interval
let U_0=||F^0(0)|| and U_1=sup||∂a F^0||. If α is within that interval,

 (2U_0+α U_1) α U_1 ≤ γ_0/2,                           (1.2)

then the asserted Gram bound holds on |a|≤α. Simultaneously require
α||f||C6≤r_B/4 and α||f||C0≤(8/k-b)/4, using the native ac6 graph
constant r_B. These retain legality, the common observer separation
and a positive gap to C. The same native derivative bound on g_a in
C¹, together with J(b)K(b)≠0, gives a positive source phase rectangle
and opposite nonzero value locally if those are required downstream.
For a larger prescribed I every such margin is an actual test, not
an inference from its value at zero.

The original degree-one cavity fits: z1<3π/2<3799/800<kb.
The Euclidean ball of radius z1/k about the core point x0 lies in C,
since distance to the core circle is at most distance to x0. Thus the
cavity/control collar can be chosen with positive clearance b-z1/k.
The clearance is much smaller than the shallow be009 clearance; the
new constants retain this loss. Native428 allows this independently
supplied positive clearance. No old numerical clearance is reused.

## P2. The actual target law, complete flux and real Gram

All statements in this section are on the supplied CW interval and
fixed C. By uniqueness on G_C,

 W_a=V+P g_a.                                           (2.1)

The difference is outgoing, has trace g_a and the same coefficient-one
incident plane cancels. Its values on the exterior observation annuli
are those of the actual U_(B_a). No continuation inside the entire
drilled exterior G_D is needed.

The target derivatives are not free densities. With y fixed on ∂B,
x_a=y+a v(y), v=fν_B, differentiate the actual identity
U_(B_a)(x_a(y))=0. On the actual exterior the Eulerian derivative is
outgoing and satisfies

 U'_a|∂B_a=-v·∇U_a=-q_a(v·ν_a),
 U'_a=-E_(B_a)[q_a(v·ν_a)],
 U''_a|∂B_a=-2v·∇U'_a-v^t D²U_a v.                    (2.2)

The second expression includes tangential effects and curvature via the
actual Hessian; no radial derivative is substituted for a physical
normal. There is no incident derivative. Native9c6765dbbdd8695f supplies
these complete real smooth exterior derivatives by the fixed-load
inverse; the second boundary identity follows directly from the chain
rule. CW identifies ∂a W_a and ∂a²W_a as their actual continuations on
G_C. In particular g'_0 is the continued trace of -E_B(f q_B).

For completeness, if Φ_a is the native full-wall ambient chart, then
ν_a∘Φ_a=DΦ_a^-tν_B/|DΦ_a^-tν_B| and
dS_a∘Φ_a=det(DΦ_a)|DΦ_a^-tν_B|dS_B. The scalar conormal pullback is
|DΦ_a^-tν_B|∂ν_B(U_a∘Φ_a), with no area factor. These are the
physical measures in (2.2). On Γ the area dS is fixed, so its a
derivative is exactly zero.

For smooth real traces f_i,f_j, bilinear reciprocity and the conjugated
outgoing Green identity in the conventions of native edce/be009 give

 ∫ f_i Λ f_j=∫ f_j Λ f_i,
 ∫(f_iΛf_j-f_j conj(Λf_i))=2ik∫_(S²)conj(F_i)F_j.

The left side equals 2i Im∫f_iΛf_j. Thus G=F*F is real symmetric.
This remains true for real atomic trace measures: approximate each
Dirac by a real smooth physical-area unit mass and pass to the limit
through the smooth complete far-field kernel. No global finite-energy
claim at a boundary atom is used. The original-plane bilinear identity is

 b_j=4πF_j(-d)=∫ f_j q_C dS, q_C=∂ν_C V.              (2.3)

For atomic rows the integral becomes Σ_p r_pj q_C(y_p).
There are no independently supplied incident coefficients.

Integrate the imaginary energy identity for W_a over B_a\closure(C).
The outer wall has W_a=0, and the inward boundary has outward shell
normal -ν_C. Therefore
Im∫Γ conj(g_a)∂ν_C W_a=0. Substituting (2.1), the full outgoing
flux Im∫conj(g_a)Λg_a=k||(P g_a)^infinity||² and (2.3) gives

 -Im(c0*b^0(a))=k c0*G^0(a)c0.                         (2.4)

No shell nonresonance is required for this identity. All angular
components, all three columns and both full boundaries remain.
After a≠0 the target need not be axisymmetric; G13,G23 and b3 are
not removed by invoking the stationary symmetry.

## P3. A finite REAL row family on the whole compact interval

Partition Γ using a finite smooth atlas into physical-area measurable
cells Q_p of intrinsic diameter ≤τ, with boundary of area zero, and
choose distinct sample points y_p in their interiors. Let
r_p^raw(a)=∫Q_p f_a dS. Smooth dependence follows by differentiating
under a fixed finite-area integral. Define r_p=r_p^raw+e_p with
constant e_p∈R³. Then (S1) and all its derivative formulas hold.
In particular the third entry has no target derivative, but its
nonzero column and its full cross terms are kept.

The following global selection is useful and is stronger than a
continuity shrink at a=0. In any arbitrarily small open ball of
perturbation vectors e=(e_1,...,e_m)∈R^(3m), there exists an e such that
for EVERY a∈I all rows are nonzero, no row is parallel to either pole,
and no two rows have the same unit direction.

Here is a direct proof. A zero row forces e_p=-r_p^raw(a). Its bad set
is the image of the variables a and the other 3m-3 coordinates, hence
has dimension at most 3m-2. A row on the polar line forces
e_p=t e3-r_p^raw(a), t∈R; the parameter dimension is 3m-1. Equal
unit directions for p≠q require a positive t and

 e_p=t(r_q^raw(a)+e_q)-r_p^raw(a).                       (3.1)

Again the variables a,t and all e_j except e_p have dimension 3m-1.
Exhaust t and the unrestricted e variables by countably many compact
boxes. On each box these parametrizations are Lipschitz, since the
rows are smooth on I. A Lipschitz image of a bounded box in R^d,
d<3m, has zero 3m-dimensional volume: cover the box by O(η^-d)
cubes of side η; their images fit in balls of radius Cη, with total
volume O(η^(3m-d))→0. A countable exhaustion and the finite union
over p,q still have zero volume. They cannot fill the perturbation
ball. Choose e outside this union and as small as the error budget
requires. This is an initial selection, never a frozen-design repair.

Compactness now gives positive lower bounds
s_*=min_(a,p)|r_p(a)|, d_*=min_(a,p≠q)|ξ_p(a)-ξ_q(a)|,
and positive pole clearance. The finitely many smooth direction curves
ξ_p(I) have zero area on S² by the same covering argument. Their union
is compact. Consequently its complement contains a small open spherical
patch whose closure misses that union and the two polar neighborhoods.
Use such a patch for the ORIGINAL six quadratic controls. A nonzero
real quadratic form cannot vanish on an open sphere patch (its
restriction is analytic and then would vanish on all directions).
Their weighted six-by-six quadratic-profile Gram is therefore positive.
Fix this patch, all six cutoffs and their inverse constant now.

Explicitly, with R=z1/k, Y(ω)=sqrt(3/(4π))ω, the original six maps are
T_u(x0+rω)=x0+[r+Rχ_rad(r)χ_Q(ω)Σ_(l=1)^6 u_l Y(ω)^t T_lY(ω)]ω,
extended by identity. Here (T_l) is a Frobenius-orthonormal basis of
real symmetric 3-by-3 matrices, χ_Q is supported in this protected
patch and positive on a smaller open patch, and χ_rad is the original
smooth cavity collar cutoff. The positive quadratic-profile Gram
prices the inverse of L_six:v↦-R³q_cav²∫χ_Q(Σ v_l Y^tT_lY)YY^t.
These six maps are selected once at initialization and are never
replaced along the moving source path.

There are common protected polar disks of radius r_pol∈(0,1/4), with
their doubled collars missing all entries and control support. Every
required separation is a positive minimum on a compact set. This
establishes global one-path data, not a multi-parameter genericity theorem.

If r_p(0), e_p, the control patch or the routes were frozen previously,
NONE of these choices is made again. Use the exact increment law in S1.
For example, if R_1=max_p sup|r_p'| on a preliminary interval, then
|a|R_1≤s_0/4 keeps |r_p|≥3s_0/4 and
|ξ_p(a)-ξ_p(0)|≤2|a|R_1/s_0. Requiring this last expression below
one eighth of all initial directional/protected margins gives a local
same-start interval. The full interval requires its actual minima.

## P4. Quantitative C^J tracking and all passive derivatives

Let K_P0=sup_y||Obs P_y||_(Yplus), K_P1 the corresponding intrinsic
Lipschitz constant, and M_r=sup_I∫Γ|∂a^r f_a|_2 dS. Operator norms
from C³ are used throughout. With H^0=P f_a,

 ||∂a^r(H-H^0)||≤ε_r,
 ε_0=K_P1 τ M_0+K_P0 Σ|e_p|,
 ε_r=K_P1 τ M_r for r≥1.                               (4.1)

To prove it, subtract P_y_p from P_y inside each fixed cell, multiply
by the real row integral, and integrate the kernel Lipschitz bound.
Differentiate under this same integral for r≥1. No derivative of a
quadrature error bound is taken. For every compact observer set away
from Γ, the same argument with ∂x^βP_y proves mixed a/spatial bounds;
the constants are the corresponding complete kernel seminorms.

Write q_r=ε_r/(4π), U_r=sup||∂a^r F^0||, and let Cev be the full
H²(S²) point-evaluation constant, including the finite vector factor.
Then ||∂a^r(bvec-b^0)||≤Cev ε_r. For r=0,1,2 the complete Gram errors
are bounded by

 D0=2U0 q0+q0²,
 D1=2(U1 q0+U0 q1+q0 q1),
 D2=2U2 q0+4U1 q1+2U0 q2+2q0 q2+2q1².                (4.2)

These follow by expanding (F^0+Q)* (F^0+Q), Q=F-F^0, with the
product rule; they include every cross term. Here q0 denotes the
error number ε0/(4π), NOT the cavity normal constant q_cav.
In higher orders use the complete binomial expansion of this product.

Suppose D0≤γ/2. Then G≥γ I/2, E=c0*G c0≥γ. Put
d=N-kE. Equation (2.4) implies
|d^(r)|≤d_r:=sqrt(2)Cev ε_r+2k D_r. Define

 R0=d_0/(kγ),
 Rr=[d_r+k Σ_(j=1)^r binom(r,j) E_j R_(r-j)]/(kγ),    (4.3)

where E_j is any explicit upper bound for sup|E^(j)|, such as twice
the sum of all binomial products ||F^(l)|| ||F^(j-l)||. The identity
kE(ρ-1)=d and Leibniz prove |ρ-1|≤R0 and |ρ^(r)|≤Rr for r≥1.
Choose the initial mesh and perturbations so D0≤γ/2 and R0≤1/4.
Then 3/4≤ρ≤5/4. All ε_r tend to zero simultaneously as the mesh and
constant perturbations are initially refined; all U_r and γ precede
that choice. The finite recursion therefore has Rr→0 for each fixed r.

Let H_r=sup||∂a^r H||≤sup||∂a^r H^0||+ε_r. From
S_src-W_a=(H-H^0)c0+(ρ-1)Hc0 follows the explicit bound

 Q_r=sqrt(2)[ε_r+Σ_(j=0)^r binom(r,j) R_j H_(r-j)].     (4.4)

This proves (S4), including any preassigned finite derivative list.
The single mesh is not claimed to achieve arbitrarily small tolerances
at infinitely many derivative orders. All higher-order seminorms at
the resulting finite design are nevertheless finite.

The finite Gram is real by P2. Multiplying (S3) by c=ρ(e1+i e2)
gives bvec in all three coordinates. The sole duplicated entry A12
agrees because N=kρ(G11+G22), the definition of ρ. For any complex z,
|z*(A-ikG)z|≥k z*Gz≥kγ|z|²/2; Cauchy-Schwarz gives the stated
complete inverse. This is the original passive law, not a chosen load.

Here are the first and mixed derivatives without a hidden matrix entry.
For bvec=u+iv define the real-linear symmetric matrix
L(bvec)=[[u1,v1,u3],[v1,v2,v3],[u3,v3,0]], and define
K(G)=[[-G12,G11,-G23],[G11,G12,G13],[-G23,G13,0]].
Then A=ρ^-1 L(bvec)+kK(G). For any two differentiations i,j along
a supplied parametrization of this path,

 G_i=F_i*F+F*F_i,
 G_ij=F_ij*F+F_i*F_j+F_j*F_i+F*F_ij,
 N_i=-Im(c0*bvec_i), E_i=c0*G_i c0,
 ρ_i=(N_i-kρE_i)/(kE),
 ρ_ij=(N_ij-kρE_ij-kρ_iE_j-kρ_jE_i)/(kE),
 A_i=ρ^-1L(bvec_i)-ρ_iρ^-2L(bvec)+kK(G_i),
 A_ij=ρ^-1L(bvec_ij)
       -ρ^-2[ρ_iL(bvec_j)+ρ_jL(bvec_i)+ρ_ijL(bvec)]
       +2ρ_iρ_jρ^-3L(bvec)+kK(G_ij).                   (4.5)

The operator norms of L and K are at most 3 in Euclidean matrix norms,
so (4.5), ρ≥3/4 and the displayed Gram products are explicit finite
prices for A and its derivatives. Equivalently c_i=M^-1(bvec_i-M_i c)
and c_ij=M^-1(bvec_ij-M_ij c-M_i c_j-M_j c_i), M=A-ikG.
These agree with c_i=ρ_i c0, including the third equation.

For the concrete two-coordinate traversal q=s a, q∈I, take T(a,s)=T(q).
Then T_a=sT', T_s=aT', T_as=T'+asT''. This pays the mixed derivative
without purporting to supply any additional independent profile or
controller rectangle. In particular rows move in the first two real
entries; their directions and generally their route lengths change.
This is different from the N59 lift R_p(τ,a)=R_p(τ), which holds rows
fixed and has no term ΣP_y r_p' for the moving target.

## P5. Actual moving entries, disjoint routes and radius calibration

All geometry in this section is dimensionless z=kx, z0=kx0. The original
cavity has radius z1. Let s_p=|r_p| and ξ_p=r_p/s_p. For any two path
derivatives i,j, direct differentiation gives

 s_p,i=ξ_p·r_p,i,
 s_p,ij=(r_p,i·r_p,j+r_p·r_p,ij-s_p,i s_p,j)/s_p,
 ξ_p,i=(I-ξ_pξ_p^t)r_p,i/s_p,
 ξ_p,ij=r_p,ij/s_p
       -(r_p,i s_p,j+r_p,j s_p,i+r_p s_p,ij)/s_p²
       +2r_p s_p,i s_p,j/s_p³.                         (5.1)

The positive s_* makes these complete finite bounds. They include actual
direction changes, rather than treating a real row as a variable complex
coefficient at a fixed cavity entry.

Choose a radial collar |r-z1|<ε_c lying wholly inside C and separated
from Γ, with ε_c<(kb-z1)/8. Initial routes can be built with short
radial inner ends and straight normal outer ends in disjoint collars.
The region C\closure(K0) is path connected: paths through the ball can
be detoured onto its small surrounding spherical collar inside C.
Connect the end segments by polygonal arcs in this region. Finitely
many freely perturbable vertices in small open boxes avoid all
nonadjacent segment intersections: each such intersection imposes a
lower-dimensional condition in those vertex variables. Smooth corners
at a smaller positive scale and keep the endpoint collars exact. This
gives one finite collection of disjoint embedded routes γ_p(0), with
positive tubular, mutual, wall and nonlocal margins. This is the same
elementary routing construction used in native be009 P3, now in the
actual deeper region with its smaller positive clearance.

There is an explicit full-interval lift of the moving entries. Choose
a smooth cutoff χ(t), equal to one near t=0 and supported in t<1.
Choose δ_ang>0 below one quarter of every directional, polar and
protected-control separation on I. On S² put

 ω_p(a)=ξ_p(a)×ξ_p'(a),
 Z_a(ω)=Σ_p χ(|ω-ξ_p(a)|²/δ_ang²)(ω_p(a)×ω).            (5.2)

Each summand is tangent to S². The supports are disjoint; at ξ_p(a),
Z_a(ξ_p)= (ξ_p×ξ_p')×ξ_p=ξ_p'. The field vanishes on the fixed
polar charts and control patch. Its derivatives of every fixed order
are bounded by explicit finite product/chain expressions in δ_ang^-1,
the cutoff derivatives and the row derivatives in (5.1).

Extend (5.2) radially to
V_a(z)=χ_rad(r) r Z_a((z-z0)/r), r=|z-z0|,
where χ_rad=1 on a smaller collar of r=z1 and is zero outside the
ε_c collar. It is smooth, compactly supported strictly inside C,
and tangent to every centered sphere. Its a-dependent flow Φ_a with
Φ_0=id exists on the complete compact interval (both directions from
zero): bounded derivative makes the ODE uniquely solvable, bounded
support prevents escape, and reverse time gives the smooth inverse.
Because r is constant along this flow, it preserves K0 as a SET.
Uniqueness of the angular ODE implies
Φ_a(z0+r ξ_p(0))=z0+r ξ_p(a) wherever χ_rad=1.
Thus the inner radial straight collars remain exactly radial. The
outer ends and their straight normal collars are unchanged.

Define γ_p(a)=Φ_a∘γ_p(0), and then parametrize by actual arclength.
The flow preserves embeddedness and disjointness. It fixes C, K0,
the six-control support and the two protected chart collars. Compact
parameter dependence supplies uniform positive clearances. To price
them, set V_j=sup_I||D_z^j V_a|| and let L_I be the length of I.
The flow and inverse are Lipschitz with constant
B1=exp(L_I V_1); their displacement is ≤L_I V_0. For j≥2, an
explicit majorant is the recursive solution

 B_j(t)≤exp(∫ V_1)∫ Σ_(partitions π, |π|≥2)
                  V_|π| Π_(E∈π) B_|E|,                (5.3)

with integration over the subinterval from 0 to t and positive
lengths; reverse time gives the same inverse ledger. Parameter and
mixed derivatives follow by differentiating ∂aΦ_a=V_a(Φ_a), using
the already displayed row/cutoff bounds. No physical response is in
these geometric constants.

Distances between disjoint compact pieces are at least their initial
distances divided by B1 when the pieces are transported; the fixed
walls and protected supports are preserved by the same flow. Derivative
bounds through order two bound curve curvature by
B1²(B2+B1 κ_init). Combine its reciprocal with the transported
nonlocal separation and the fixed straight-collar lengths, with a
fixed small safety factor, to obtain a positive common route tube
radius. The local assertion follows from injectivity of the normal
map on a graph arc with bounded tangent derivative; different arcs
cannot overlap at smaller radius by the nonlocal separation. This
also explains which complete input quantities determine that radius.

For a fixed parameter t along the original curve, let w=∂tγ_p and
u=w/|w|. Its actual length and derivatives are

 ℓ_p=∫|w|dt, ℓ_p,i=∫u·w_i dt,
 ℓ_p,ij=∫[(w_i·w_j-(u·w_i)(u·w_j))/|w|+u·w_ij]dt.     (5.4)

All terms are finite by (5.3), and ℓ_p(0)/B1≤ℓ_p(a)≤B1ℓ_p(0).
This is the actual length, not the old length or a coordinate interval.

Use the original full-disk/half-space cell constant of native428:
μ² is the first Dirichlet disk eigenvalue, ψ1 its positive normalized
eigenfunction, D0 the complete positive square-root disk operator and
Λ_half the DtN of the zero-extended disk trace in the joint energy
space of that fact. Set
γ_cell=-2μ q_cav〈(D0+Λ_half)^-1 1,ψ1〉²/k³>0.
No transverse disk mode is discarded. The calibrated radii are (S6),
and their actual derivatives are

 β_p,i=μ^-1(s_p,i/s_p-3ℓ_p,i/ℓ_p),
 β_p,ij=μ^-1[s_p,ij/s_p-s_p,i s_p,j/s_p²
                 -3ℓ_p,ij/ℓ_p+3ℓ_p,iℓ_p,j/ℓ_p²],
 R_p,i=hℓ_p,i(1+hβ_p)+h²ℓ_p β_p,i,
 R_p,ij=hℓ_p,ij(1+hβ_p)
              +h²(ℓ_p,iβ_p,j+ℓ_p,jβ_p,i+ℓ_pβ_p,ij).  (5.5)

The limiting complete row equals
γ_cell ℓ_p³ exp(μβ_p) sqrt(3/(4π)) ξ_p=r_p exactly.
The length-cubed factor and direction are both needed for this identity.
All parameters are now fixed before h. In particular t_h has zero a
derivative. Formula (5.5) must not be replaced by a derivative of a
path error or by a reselected h(a).

Define each literal tube by the squared Euclidean distance to the
extended γ_p(a), with function
G_p=(dist(z,γ_p(a))²-R_p²)/(2R_p), extended to a positive constant
outside its fixed tube chart. Use material-positive cavity and housing
defining functions, the original extensions through each wall, and
the SAME even convolution of min at width h²/100. The active pairs
at a junction have independent gradients because the ends are normal.
This defines the rounded domain. It does not apply Φ_a to a finite
circular tube to declare its resulting elliptical section circular.
All required defining-function derivatives are obtained from the
nearest-curve equations and their invertible tubular Jacobian, (5.3),
(5.5) and the fixed cutoffs. A derivative of order j of the smoothed
minimum costs at most C_j(h²/100)^(1-j), for j≥1.

## P6. One original finite-h physical realization and protected q charts

We check native428 rather than borrowing its conclusion for unspecified
data. Its I1 is the constant legal housing C, containing K0 and the
control collar with the positive clearance in P1. I2 is the real row
family, fixed outer points and complete routes of P3–P5, with all
positive separation/length/tubular and derivative bounds just proved.
I3 is the literal circular defining-function construction at the end
of P5, including the original smoothing and transverse gradients.
I4 is the fixed sealed-housing full inverse, Poisson kernels, all
off-diagonal protected-patch kernels and actual q_C from native9c,
edce and native428 P1. I5 is the entire A, original load and positive
three-column Gram proved in P2–P4. Reparametrize the ONE compact
interval I linearly to [0,1]; every derivative acquires its explicit
power of L_I. No independent parameter rectangle is being supplied.

Native428 therefore gives one common small-h threshold, the complete
three-moment inverse, the same six unique small real roots
Re Z=t_h² A with |u_h|≤C_root h³ and
||[D_u Re Z]^-1||≤J_L=2||L_six^-1||. The actual normalized aperture
measures have uniformly bounded total variation M_TV, diameter
d_ap≤C_ap h/k and mass error e_mass(h)→0. Define, using constants
uniform on this path,

 e_H=√3(K_P0 e_mass+K_P1 d_ap M_TV),
 Δ_b=Cev e_H,
 Δ_G=(2F_*+e_H/(4π))e_H/(4π),
 e_c=2(Δ_b+kΔ_G C_c)/(k g_*), g_*=γ/2,
 E_plus=C_bg K_P0 h³+e_H C_c+(H_*+e_H)e_c.            (6.1)

Here F_*=sup||F||, H_*=sup||H|| and C_c=sup|ρc0|. For
Δ_G≤g_*/2 these are the actual physical source, coefficient and field
errors in native428. They keep the complete background and all Gram
products. Equation (S8) holds at these same roots; no physical third
coefficient is fixed by hand. Combining (6.1) with (4.4) proves (S7).

For nesting we use the direct positive minimum
δ_B=min_(a∈I)dist(closure C,∂B_a). Since D_h(a)⊂C,
dist(closure D_h(a),∂B_a)≥δ_B. This does not require the optional
fixed-B I6 to cover a moving outer body. The constructed tube/cavity
fluid joins the connected exterior of C. Native428's complete topology
and local/nonlocal geometry proof gives connected material, connected
one-sided embedded complete boundary of genus m, connected own exterior,
channel radii ≥ℓ_min h/(2k) and reach ≥c_geo h²/k.

The protected polar charts require a short additional internal
argument, using native428's uniform lift estimate rather than its
optional housing-chart conclusion. Its P3 gives
||w_j-φ_j||H1≤C(h^(3/2)+|u_h|), uniformly on I. Its complementary
field is bounded in H¹, and (6.1) gives |chat-ρc0|≤e_c. Hence on
the fixed polar collars, where all maps and controls are identity,

 ||t_h U_D-ρ(φ_1+iφ_2)||H1
                   ≤C(h^(3/2)+e_c+t_h).                (6.2)

The difference solves homogeneous Helmholtz on the cavity side and
has zero trace on the unchanged spherical patch. Nested fixed-patch
Dirichlet elliptic estimates, followed by trace and Sobolev embedding,
give the C¹ conormal bound

 ||t_h q_D∘Ψ_±-κ(a)(ζ1+iζ2)||C1(|ζ|≤r_pol)
 ≤C_q(h^(3/2)+e_c+t_h)=e_q(h),
 κ(a)=-q_cav ρ(a)sqrt(3/(4π)), κ_min>0.                (6.3)

This applies to the actual same-body normal ν_D=-ω on the cavity
patch. Choose the SAME h with e_q(h)≤κ_min r_pol/16. The map
ζ↦-[t_h q_D(Ψ_±(ζ))-κ(a)(ζ1+iζ2)]/κ(a) contracts the radius
r_pol/4 disk into itself. Its fixed point is the unique zero on
the full radius-r_pol disk; integration of the derivative error along
segments gives injectivity and derivative singular value
≥κ_min/(2t_h). On r_pol/2≤|ζ|≤r_pol,
|q_D|≥κ_min r_pol/(4t_h) and ∂θ arg q_D≥1/2, by expanding
Im(conj(t_h q_D)∂θ(t_h q_D)); the error bounds are the same as
be009 P9. Homotopy to κ(a)(ζ1+iζ2) gives winding one. The physical
orientations of the two charts are opposite, as in the native proof.

At each positive h the zeros are smooth in a by the inverse function
theorem and the exact derivative costs in P7. The inverse q charts
are priced by differentiating their inverse relation, starting with
the bound 2t_h/κ_min for their first derivative in chart coordinates.
Actual physical area is
sqrt(det[(DΨ_±^tDΨ_±)(Z(w))]) |det DZ(w)|dw,
where Z is the inverse chart. It is positive on its chosen chart;
normal and area factors are never replaced by coordinate area.

The simultaneous INITIAL h conditions are: h below native428's
complement/receiver/root/cell thresholds; h sup|β_p|<1/2;
3ℓ_max h/2+h²/100 below one fixed small fraction of every tube,
collar, wall and protected margin; C_root h³ inside its paid
complex-control ball of radius c h²; Δ_G≤g_*/2; the chosen positive
field budget E_plus≤ε_phys; and e_q≤κ_min r_pol/16. This finite
list has a common positive interval because all data preceded h and
the native normalized moduli vanish. No quantitative rate in h, no
infinite list of vanishing budgets, and no reselection at an old h
is inferred.

## P7. Exact fixed-h physical derivatives and their complete price

We spell out the derivative construction so it is not an illicit
differentiation of (S7). At a fixed allowed positive h use native428
P7 to transport the ENTIRE literal rounded domains to a fixed space.
For their defining function F_h(a,z), a wall velocity satisfies
F_h,a+dF_h(V)=0. On a single active tube use
-G_p,a ∇G_p/|∇G_p|². At a wall/tube junction solve both active
equations using H^t(HH^t)^-1 times their negative a derivatives,
where H has the two gradients as rows. The wall function for C or
K0 is stationary, so this velocity is tangent to that wall. It extends
through cap interiors with the prescribed endpoint transport and
vanishes on the protected patches and near the outgoing sphere.
Partitions preserve these linear equations. This flow, denoted Ξ_h,a,
transports the actual rounded domains, preserves K0 and C as sets,
and fixes the six-control support. It is NOT the route-only Φ_a.

The bounds from P5 and finite powers of h^-1 give explicit seminorms
v_j(h) for this velocity. A fully specified recipe is to take the sum
over its finite atlas of the suprema of the above rational gradient
formulas and their derivatives through j, using the lower gradient
and two-gradient determinant margins. Thus this price contains only
given geometry and h, never a derivative of an unknown field.
The flow recurrence (5.3), with v_j(h) in place of V_j, pays Ξ_h,a
and its inverse. The physical map additionally composes T_(u_h(a))
on the left and T_(u_h(0))^-1 on the right.
Conversion of a dimensionless map Φ to x↦k^-1Φ(kx) multiplies its
j-th spatial derivative by k^(j-1); the same rule applies after any
parameter derivatives. These factors are included before taking the
physical velocity, weak-coefficient and regraph norms below.

Pull back the bilinear complete weak problem to this fixed space.
The full outgoing sphere DtN and the original-plane load L_p are
unchanged because all maps are identity there. Include all three
moments in the saddle operator

 T(a,u)=[B(a,u), ℓ(a)^t; ℓ(a),0].                       (7.1)

The moments have densities φ_j(Ξ_h,a(x)) det DΞ_h,a(x) on the
fixed K0, with all three original modes. They are independent of u
in the original tuning convention. Their first derivative is
(∇φ_j(Ξ)·Ξ_a)J+φ_j(Ξ)J_a; the mixed derivative is
[D²φ_j(Ξ)[Ξ_i,Ξ_j]+∇φ_j(Ξ)·Ξ_ij]J
+(∇φ_j(Ξ)·Ξ_i)J_j+(∇φ_j(Ξ)·Ξ_j)J_i+φ_j(Ξ)J_ij.
The set K0 is preserved; there is no omitted moving indicator.
Native428's transported moment right inverse and complementary
inverse give M≥sup||T^-1|| on the common control neighborhood.
This is a constrained saddle inverse, not the small Schur inverse.

All partial derivatives in (a,u) of T and B are explicitly bounded
by this geometry. For the volume coefficients of the full physical
map Θ, put F=DΘ, J=det F and A_vol=J F^-1F^-t. Use
(F^-1)_i=-F^-1F_iF^-1,
J_i=J tr(F^-1F_i), and their full product derivatives. The moments
above, the fixed sphere and the finite trace norms complete T.
The exact right-hand sides for lift saddle solutions are (0,e_j);
for the complementary field they are (L_p,0). They are fixed.

Here is an explicit recurrence for every required partial derivative.
For a multiindex α in (a,u), let T_α,B_α bound the corresponding
operator derivatives. For the matrix of the three lift solutions set
W_0=√3 M and

 W_α=M Σ_(0<β≤α) binom(α,β) T_β W_(α-β).              (7.2)

For the complementary solution replace W_0 by M||L_p|| in this same
recurrence. The complete Schur derivative has the bound

 Z_α≤Σ_(β+γ+δ=α) α!/(β!γ!δ!) B_β W_γ W_δ.            (7.3)

Here a harmless fixed matrix factor may be included in B_β; the
Frobenius column estimate with W_0=√3M already bounds all entries.
These are finite algorithms in the geometric bounds, full saddle
inverse and original load, with no unpaid physical derivative on
the right side.

Let J_u=D_u Re Z at the ACTUAL root. Exact root differentiation is

 u_i=J_u^-1[t_h² A_i-Re Z_i],
 u_ij=J_u^-1[t_h² A_ij-Re(Z_ij+Z_iu[u_j]
                         +Z_ju[u_i]+Z_uu[u_i,u_j])].  (7.4)

The Z derivatives here are partial at fixed u; the derivative on
the left is total along the root. All six components are used.
For the scalar path one can use the explicit prices

 U1=J_L(t_h²||A'||+Z_a),
 U2=J_L(t_h²||A''||+Z_aa+2Z_au U1+Z_uu U1²).          (7.5)

The multiindex implicit recurrence, obtained by the product rule
with the term J_u u^(r) moved left, gives all higher finite orders.
Local roots agree by the same native small-root uniqueness, so these
are one global branch on I. Nothing is inferred about u' from the
small amplitude |u|=O(h³).

Let K_i,K_ij bound the TOTAL saddle derivatives on this branch.
For example K_a≤T_a+T_u U1 and
K_aa≤T_aa+2T_au U1+T_uu U1²+T_u U2. Let Cobs be the fixed
full outgoing sphere-to-Yplus observation bound, including trace.
Since the observer is fixed, (T^-1)_i=-T^-1T_iT^-1 gives

 N_i=Cobs√3 M² K_i/t_h,
 N_ij=Cobs√3(M²K_ij+2M³K_iK_j)/t_h,                   (7.6)

as bounds for Hhat_i,Hhat_ij in Yplus. Corresponding bounds for
v_i,v_ij are V_i=Cobs||L_p||M²K_i and
V_ij=Cobs||L_p||(M²K_ij+2M³K_iK_j), without t_h^-1.
These formulas follow directly from the differentiated saddle solves.

Set Hhat_*=H_*+e_H, ghat_*=g_*/2 and Γ_h=1/(k ghat_*).
Let Chat≥C_c+e_c. With cF=1/(4π), complete far-field products give

 Ghat_i^bd=2cF² Hhat_* N_i,
 Ghat_ij^bd=2cF²(Hhat_* N_ij+N_i N_j),
 Chat_i=Γ_h[Cev N_i+(||A_i||+kGhat_i^bd)Chat],
 Chat_ij=Γ_h[Cev N_ij+(||A_ij||+kGhat_ij^bd)Chat
             +(||A_i||+kGhat_i^bd)Chat_j
             +(||A_j||+kGhat_j^bd)Chat_i],
 P_i=V_i+N_i Chat+Hhat_* Chat_i,
 P_ij=V_ij+N_ij Chat+N_i Chat_j+N_j Chat_i
                         +Hhat_* Chat_ij.              (7.7)

These are explicit complete first and mixed physical response prices.
They can be very large, including t_h^-1 and t_h^-2 products.
They are upper bounds, not lower bounds proving unaffordability.

For clarity the exact identities underlying (7.7) are

 bhat_i=4πFhat_i(-d),
 Ghat_i=Fhat_i*Fhat+Fhat*Fhat_i,
 Ghat_ij=Fhat_ij*Fhat+Fhat_i*Fhat_j
                            +Fhat_j*Fhat_i+Fhat*Fhat_ij,
 Mhat=A-ikGhat,
 chat_i=Mhat^-1(bhat_i-Mhat_i chat),
 chat_ij=Mhat^-1(bhat_ij-Mhat_ij chat
                           -Mhat_i chat_j-Mhat_j chat_i),
 U_D,i=v_i+Hhat_i chat+Hhat chat_i,
 U_D,ij=v_ij+Hhat_ij chat+Hhat_i chat_j
                              +Hhat_j chat_i+Hhat chat_ij.  (7.8)

The exact three lift volume forcings and complementary forcing cancel
in U_D, including after these derivatives. This is the actual field
on the full exterior, with the original physical load. In particular
the third entry of chat and all its derivatives participate in (7.8).
More explicitly, in the original tuning convention set
σ_j=(φ_j/det DT_u)∘T_u^-1. Then
-(Δ+k²)w_j^phys=Σ_i Z_ij σ_i and
-(Δ+k²)v_h^phys=-Σ_i (b_h)_i σ_i, while
Z=t_h²A-ik(F_h)*F_h and Zα_h=b_h, F_h=t_h Fhat.
Differentiating these exact identities retains the derivatives of σ_i,
Z, b_h and α_h; their sum is identically zero, not an omitted forcing.

The remaining complete geometric costs also have a finite ledger.
The full inverse is bounded by
C_data[1+2/(k g_* t_h²)] from native428. Complete map/inverse C^j
and mixed norms follow from (5.3),(7.2)–(7.5) and composition with the
fixed controls. If V0*,V1* bound the final velocity and its first
spatial derivative, set r_re=c_geo h²/(8k) and subdivide I into pieces
shorter than min(log(5/4)/(1+V1*),r_re/[8(1+V0*)]). A count exceeding
1+L_I[(1+V1*)/log(5/4)+8(1+V0*)/r_re] suffices. On each piece
normal projection is invertible by the paid reach; differentiating
its inverse relation pays every fixed regraph derivative. Material
normals and areas use F^-tν/|F^-tν| and J|F^-tν|. Total normal path
lengths are bounded by integrating these explicit velocity norms.

Full field and conormal C^j costs follow from native9c's complete
fixed-inverse local elliptic mechanism: tangential difference quotients
and the equation solve for the highest normal derivative in each paid
wall chart. One may take the recurrence
K_(r+1)≤C_r(atlas, coefficient bounds through r+2)
                  [K_r+M_full], starting with the full H¹ bound.
Parameter-differentiated forcing is supplied by (7.2),(7.8), and then
the same spatial recurrence applies. Together with (6.3) this prices
the actual zero positions and inverse q coordinates, without borrowing
any unchanged conormal from another body.

## P8. The exact remaining derivative defect

Let e_v=v_h^phys-V, E_H=Hhat-H and e_cvec=chat-c. The exact outgoing
physical-minus-source error is

 Ξ_h=U_D-(V+Hc)=e_v+E_H c+Hhat e_cvec.                 (8.1)

Its first and mixed derivatives are

 Ξ_h,i=e_v,i+E_H,i c+E_H c_i+Hhat_i e_cvec
                                          +Hhat e_cvec,i,
 Ξ_h,ij=e_v,ij+E_H,ij c+E_H,i c_j+E_H,j c_i+E_H c_ij
        +Hhat_ij e_cvec+Hhat_i e_cvec,j
                          +Hhat_j e_cvec,i+Hhat e_cvec,ij.  (8.2)

Native428 supplies (8.1) small uniformly. It does not supply small
derivatives of its normalized cap masses, total variations, backgrounds
or transmission. P7 supplies exact derivatives and finite prices, which
is a different statement. The first response error with respect to the
ACTUAL moving target is
∂i(U_D-W)=Ξ_h,i+∂i(S_src-W), and the analogous mixed formula is exact.
Thus sufficient derivative tracking tests are

 Q_1+sup_I||Ξ_h,a||≤ε_1,
 Q_2+sup_I||Ξ_h,aa||≤ε_2,                              (8.3)

with the appropriate (4.4) ramp factors for mixed coordinates.
The quantities in (8.2) are checkable actual same-h quantities. They
are not assumed to be small in the theorem.

The logical countertest is explicit: on a fixed interval let
e_ε(a)=ε sin(a/ε²)z for a fixed unit vector z in Yplus.
Then sup||e_ε||≤ε→0, but ||e_ε'(0)||=ε^-1. It refutes the general
inference from uniform smooth C0 error to small derivative, not a
physical negative theorem for this particular channel family. No
derivative conclusion in this packet uses that invalid inference.

Likewise a finite atomic leading source does not exactly equal the
smooth nonzero target trace. If V+Hc=W_a on an exterior open set,
unique continuation makes P(Σ(r_p·c)δ_y_p)=P(g_a dS) on G_C.
On any wall patch avoiding all y_p, the atomic Poisson field is smooth
up to that patch with zero Dirichlet trace; equality would force
g_a=0 there. Removing finitely many points leaves a dense open subset
of Γ, so continuity forces g_a=0 on Γ. This contradicts the positive
Gram of the first two profiles. Thus (S4) is approximation at one
finite design, never an exact leading-source representation or exact
CB construction.

## P9. Exact start and the frozen first-H endpoint

At a=0, (S1) preserves all chosen row data. The flow starts at identity;
its routes, lengths, β and radii equal their original initial values.
The defining functions, extension choices, rounding, cavity moments,
six controls and the full symmetric A are taken literally from that
base design. For c=ρc0 the native be009 symmetric interpolation has
A33=0 and equals (S3). The small-root equations therefore agree
exactly, and native428's uniqueness identifies the same root and body.
This proves same-start, not merely equality of a limiting far field.

There are two distinct uses. In an INITIAL deep design, P1–P6 construct
all the data jointly on a supplied admissible compact interval; at
a=0 they are occupied by the original native source architecture with
one cavity, three modes, real finite rows and the same six-control
form. In a previously FROZEN design the rows, mesh, route/patch data
and h cannot be selected again. The increment law and conditional
formulas still apply, but actual whole-interval margins must pass.

The new deep initialization is not the literal shallow ac6 first-H
state. To claim a consumer at that state's already executed a_H, the
following independent obligations remain:

1. An accepted or genuinely supplied actual CW interval must contain
   [0,a_H], with its stated mixed seminorms on this fixed deep housing.
   In particular a_H≤a_common must be established, not replaced by
   a smaller amplitude or a different finite Fourier profile.
2. On that SAME interval the actual continuum Gram lower bound,
   finite Gram/ρ denominators, real-row nonzero/directional/patch
   margins, actual route/collar/tubular data and nesting gap must all
   pass. A previously frozen design cannot use P3 to perturb rows
   again. Continuity alone guarantees only some positive local interval.
3. To identify the first-H inner body, its entire initial geometry and
   source data must match. They currently do not match this fixed deep
   housing. A real paid migration corridor is a separate task; no
   assumption of continuation through its cavity or full G_D fills it.
4. At an old h=h_* all native428 validity, six-root, conormal and
   geometric tests in P6 must pass at THAT h. For a net factor q<1
   relative to an actual pre-update residual e_old, a sufficient
   field condition is Q_0(a_H)+E_plus(h_*)≤q e_old, after same-start
   and any corridor costs are included. An eventual h→0 result does
   not pay this inequality. The actual residual/response/class tests
   of a subsequent H are additional, not declared by this bound.
5. If differentiated tracking is required, the signed tests (8.3),
   or a proved normalized derivative transmission theorem that pays
   them, must hold at the same h_*. The finite path error (S7) cannot
   be substituted for either derivative. P7 only supplies finite costs.

R5 currently claims only a positive a_* chosen below its inverse and
normal-Cauchy radii. Its displayed constraints contain large fixed
Fourier-strip norms and give no lower bound compared with the frozen
a_H. This R6 argument establishes NO such comparison. Even a future
acceptance of the entire R5 would not, by positivity alone, prove
[0,a_H]⊂[-a_*,a_*]. No amplitude or h has been silently changed.

This completes the whole conditional source construction and its
scope audit. The actual moving-field input, frozen endpoint access,
differentiated finite-h accuracy, physical migration and invariant
renewal remain distinct obligations. The original exact CB target is
not established by this AUTHOR packet.
