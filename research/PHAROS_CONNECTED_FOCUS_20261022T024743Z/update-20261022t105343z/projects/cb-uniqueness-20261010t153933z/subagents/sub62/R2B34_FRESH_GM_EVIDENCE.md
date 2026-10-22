# stage11r2b round34 complete one-row exposed-source candidate

AUTHOR_UNVERIFIED. execution_backend: PHAROS. No fact_submit.
The following are the complete five final artifacts, bound by the SHA256 list below.

564619882447a9ba002043a51a1c2bda722ea54f1d47a4f65568b13dd0e7f52f  S.md
8ced296ba172fc839f931159112fb62e41f277f897bc5cffc27ed1303bc719ca  P.md
801d70ad31c0897b61ee3fae8fbaecf585b86e9edecc227ced0130e65fbd38a5  RESULT.md
09d8f3ae2fb98519a8e9a2b03ff9067f3a04c863b9008dd8bebfc30834525cb7  SOURCE_READINGS.md
35705efdd97145ed234f650b34e7cea7ea0481cc31609ef2414b0001771ce3a3  SELF_AUDIT.md


# BEGIN S.md

# Same-body exposed conormal zeros by replacing one existing row

execution_backend: PHAROS. stage11r2b, continuation round34, 2026-10-22.
Status: AUTHOR_UNVERIFIED. One complete new proposition and proof attempt.
The accepted predecessor is be009316fe50f7a8; this new exposed-wall
conclusion has not been submitted to a verifier. No new gate is authorized.

## Fixed objects and conventions

Fix k>0 and d in the real unit sphere before selecting any geometry.
The sole incident field is p(x)=exp(ik d·x), with coefficient one.
A legal CB material D is a nonempty bounded path-connected open subset
of R³ with compact connected embedded one-sided C∞ complete boundary,
and connected own exterior G_D=R³\closure(D). Its actual sound-soft
total field is U_D=p+s_D. The normal ν_D points from material into
its own fluid. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

Use the fixed construction of accepted fact be009316fe50f7a8. In an
orthonormal frame with e3=d, let ρ_cyl(x)=sqrt(x1²+x2²), R0=32/k,
a=8/k, x0=R0 e1, and
B={(ρ_cyl-R0)²+x3²<a²}.
Let ε_B>0 be a complete inward analytic continuation width of U_B,
fix δ=min(ε_B/4,1/(2k)), b_C=a-δ, and
C={(ρ_cyl-R0)²+x3²<b_C²}, Γ_C=∂C.
The fixed actual continuation W of U_B exists on all G_C.
Put V=U_C, g=W|Γ_C, and let P be the complete outgoing exterior
Dirichlet Poisson operator on G_C, for physical surface area.
Its kernel P_y has boundary trace δ_y. Write v^∞ for the ordinary
far field, equal to the FF4 coefficient divided by 4π.

Fix the same complete observation collar and complex width as be009:
K={x:dist(x,∂B)≤δ/4}, O_η={z in C³:dist(z,K)<η},
X=H∞(O_η), and
||v||_Y=max(||v||_X,4π||v^∞||_C0(S²))
for outgoing differences. The positive η is chosen once from the
fixed housing and target, before any requested accuracy.

Let f1=Re g, f2=Im g, f3(y)=y1/sqrt(y1²+y2²),
H^0=(Pf1,Pf2,Pf3), and c0=(1,i,0)^T.
The fixed cavity is the same ball K0=B_R(x0), R=z1/k, where z1 is
the first positive zero of the spherical Bessel function j1.
Its complete k² Dirichlet kernel consists of the three real L²-normalized
degree-one eigenfunctions
φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j, j=1,2,3,
where N>0 is the common normalization. Put q_*=Nk j1'(z1)<0.
No further mode is removed. Let μ² be the first Dirichlet eigenvalue
of the unit disk in R².
Use the same six real cavity-wall controls supported away from all
inner mouths and two protected polar caps.

For a finite list of distinct y_p in Γ_C and nonzero rows r_p in R³,
write
H_j=Σ_p r_pj P_(y_p), F=H^∞, G=F*F,
b_j=4π H_j^∞(-d),
ρ(H)=-Im(c0* b)/(k c0*G c0).
Here * denotes Hermitian transpose and F*F is the complete L²(S²)
Gram with ordinary angular area. No radiation direction is removed. Finite vector norms are Euclidean
and matrix norms are the induced operator norms. A C¹ norm in a fixed
chart is the maximum of the function sup norm and the sup of the
real derivative's operator norm; on a fixed surface set the equivalent
metric version is used. Total variation of a trace measure with
density f is the integral of |f| against physical surface area.

## Proposed conclusion

For every ε>0 one can choose an initially admissible finite quadrature
list with m rows in the construction of be009, then replace just one
of its existing rows and move just that row's outer endpoint, without
adding a row, a port, a mode, or a cavity, with the following result.

There is one final finite design, a fixed positive physical length e,
and h_ε>0 such that every 0<h<h_ε gives a single actual legal CB
material D_h satisfying all of the following.

1. closure(D_h)⊂B, dist(closure(D_h),∂B)≥δ, and
B\closure(D_h) is connected. For the same original plane p,
||U_Dh-W||_Y<ε.
The entire complex collar and full complex FF4 are included.

2. The construction uses the same one degree-one cavity and m positive
channels. In dimensionless coordinates z=kx, channel p follows a fixed
smooth embedded route of length ℓ_p and has radius
ℓ_p h(1+β_p h); corners are rounded at scale h²/100.
All β_p are finite design constants. The same outgoing six-control
root u_h, with |u_h|≤C_new h³, is used both for the approximation
and for the exposed zeros. The complete boundary has genus m.
The smallest physical channel radius is ≥c_new h/k and the complete
normal tubular radius is ≥c_new h²/k, with c_new>0 depending on the
chosen finite design.

3. There is a fixed smooth orientation-preserving chart
Ψ:{s in R²:|s|≤2r}→Γ_C, with 0<r<1/4, and a fixed λ>0,
both chosen before h, whose image and a larger surface neighborhood
miss every mouth and rounding for all 0<h<h_ε.
On this patch ∂D_h is exactly Γ_C, with the same normal into fluid.
The actual conormal q_h=∂_(ν_Dh)U_Dh has exactly one zero in
Ψ({|s|≤r}), lying in Ψ({|s|<r/4}), and its real derivative in
s coordinates has smallest singular value at least λ/2.
On the fixed exposed annulus r/2≤|s|≤r,
|q_h(Ψ(s))|≥λ r/4,
∂_θ arg q_h(Ψ(r'cosθ,r'sinθ))≥1/2
for every r/2≤r'≤r.
Thus each positively oriented circle in this annulus has winding
number +1. The displayed derivative is defined locally and equals
Im(conjugate(q_h)∂_θq_h)/|q_h|²; no single-valued angle on the
whole annulus is asserted. A second transverse zero of opposite
oriented index can also be retained on a disjoint exposed patch.

4. The new finite-design bias and the positive-h error have the
separate budgets
Q_new=||ρ(H)Hc0-Pg||_Y<ε/2,
||U_Dh-W||_Y≤Q_new+E_new(h), E_new(h)→0.
There is also an explicit fixed-patch modulus R_q(h)→0, constructed
from the same-root full aperture masses, their bounded total variation,
the actual three coefficients, and the full background trace, such that
||q_h-q_ext||_C1(T)≤R_q(h).
Here T is the union of two fixed exposed zero disks and a neighborhood
of Ψ's closed chart, and
q_ext=q_C+ρ(H)Σ_p(r_p1+i r_p2)K_(y_p),
q_C=∂_(ν_C)V, K_y(x)=∂_(ν_C,x)P_y(x).
All points of T are separated from all limiting endpoints.

The finite-design construction proves, rather than assumes, the
source condition used to select the new endpoint. After removing the
chosen row as reference coefficient data only, let H^- be the remaining
columns, ρ0=ρ(H^-), and
β0=q_C+ρ0 ∂_(ν_C)(H^-c0).
There exists y away from every remaining endpoint with
β0(y)≠0 and Im(d_Γβ0(y)/β0(y))≠0.
The final row is (Re ζ,Im ζ,0), with ζ≠0, where the full updated
ρ(ζ)=ρ(H^-+P_y(Re ζ,Im ζ,0)) solves
ρ(ζ)ζ=-2πe³β_ζ(y),
β_ζ=q_C+ρ(ζ)∂_(ν_C)(H^-c0).
All b, G, ρ and the full real symmetric tuning matrix A are
recomputed with this row.

The proof fixes the quadrature, its error reserve, the endpoint y,
e, ζ, all routes, their transmission parameters, A, protected charts
and positive margins first. It then chooses the same positive h to
pay the Y error, scaled conormal error and every geometric threshold.
A zero row or h=0 is never asserted to be a legal physical body.

No constant is asserted uniform as ε or the finite design changes.
There is no residual/reach rate, inexpensive response estimate, uniform
inverse, nonlinear closure, second exact zero wall, or original
equal-far-field pair. The annulus supplied here is exposed; it does
not inherit the buried-cap t_h^-1 conormal scale or any claimed
improvement of a downstream control cost.

# END S.md

# BEGIN P.md

# Complete proof attempt

execution_backend: PHAROS. stage11r2b, round34. AUTHOR_UNVERIFIED.
All new steps below belong to this single proposition. They are not
independently accepted premises. No fact_submit is performed.

## 1. Exact reuse of the accepted seed

We use accepted fact_id be009316fe50f7a8 with its actual B,C,W,V,P,
fixed K,η,Y, sole plane p, three real profiles and one degree-one
cavity. Its proof §§1–3 establishes the fixed constants
K_P0=sup_y||P_y||_Y<∞ and K_P1=sup_y||d_yP_y||_Y<∞,
real positive G^0=(H^0)^∞*(H^0)^∞, and the exact identity
Im(c0*b^0)+kE0=0, E0=c0*G^0c0>0.                    (1.1)
Let λ0=λ_min(G^0)>0. Also K_P0>0, since G^0>0 excludes
an identically zero Poisson operator on the observation collar.

The finite-design construction in that accepted proof is not restricted
to a prescribed mesh, source location, route, or positive lower bound
on a row. Its precise admissibility requirements are: a finite list
of nonzero real rows with distinct unit directions avoiding ±e3,
distinct exterior endpoints, a real positive Gram, rank-two real and
imaginary coefficient vectors satisfying the optical identity, and
fixed mutually disjoint routes with positive clearance. Sections 3–8
construct the body, full complement, six-control outgoing root, and
relative aperture transfer for such a fixed list. We will verify every
one of these requirements for the edited list before using those
estimates. We do not infer exposed conormal convergence from the
predecessor's printed buried-cap conclusion.

The useful unchanged estimates, with the new finite design fixed,
are stated and specialized in §6 below. Their constants are allowed
to change. This is reuse of the accepted physical construction, not
a new claim of uniformity over designs.

## 2. A genuine one-row reserve in the complete Y norm

Let H range over real-profile finite column maps, considered as
operators C³→Y, and put t=||H-H^0||. Ordinary far fields satisfy
||F-F^0||_(C³→L²)≤κt, κ=1/(2sqrt(π)).
Indeed their C0 operator difference is ≤t/(4π), and the sphere has
area 4π. Moreover ||b-b^0||_2≤t: test b^T against unit complex
vectors using the same full far field at -d. Write M_F=||F^0||,
D1=κ(2M_F+κ). For t≤1,
||G-G^0||≤D1 t, |E-E0|≤2D1t,
|Im(c0*(b-b^0))|≤sqrt(2)t.                               (2.1)

Choose η0>0 so small that η0<1 and
D1η0<min(λ0/2,E0/4),
Cρ η0<1/4,
C_Q η0<ε/4,                                             (2.2)
where
Cρ=2(sqrt(2)+2kD1)/(kE0),
C_Q=(5/4)sqrt(2)+Cρ||Pg||_Y.
For every H in this ball, the complete real Gram and passive margins are
G≥(λ0/2)I, E≥E0/2,
ρ=-Im(c0*b)/(kE) in (3/4,5/4),
|ρ-1|≤Cρ||H-H^0||.                                     (2.3)
The inequality for ρ follows by subtracting (1.1) in its numerator
and denominator; it does not freeze G. Also
σ_min([Re(ρc0),Im(ρc0)])=ρ≥3/4,
d/dr[r Im(c0*b)+kr²E] at r=ρ equals kρE≥3kE0/8.            (2.4)
Thus real phase independence and the nonzero optical root have
explicit positive margins.

For clarity the Gram is real even for the atomic real rows used here.
For real smooth traces, bilinear reciprocity makes the full DtN
transpose symmetric. Its conjugated outgoing flux identity identifies
its anti-Hermitian part with k times the far-field Gram. Transpose
symmetry makes this kernel entrywise real and symmetric. Approximate
each boundary Dirac mass by real smooth densities; the separated Y
and far-field kernels are continuous in the source point. This proves
the same statement for every finite real row list. All cross terms
and all three columns remain.

Use the quadrature construction of be009 §3, with cells of diameter
≤τ and area ≤C_atlas τ². It gives
||Σ_p P_(y_p)v_p^T-H^0||≤K_P1τ∫|f|,
v_p=∫_(cell p)f dS.
Take τ small, then perturb these finitely many rows by arbitrarily
small total norm, to obtain simultaneously
||H^old-H^0||<η0/4,  K_P0 max_p|r_p^old|<η0/4.              (2.5)
Both are possible because f is bounded and the maximal cell area
tends to zero. Perturb every row so that its third component is
nonzero, its unit direction is distinct from all others and is not
±e3. These requirements remove finitely many planes, rays and lines,
whose complement meets every open ball. The total perturbation can
be smaller than both strict reserves in (2.5). Initially choose
enough cells that m≥4.

Select one existing index p0. Set its reference coefficient to zero
and write H^- for the remaining columns. Then
||H^--H^0||<η0/2.                                       (2.6)
This is an algebraic reference. There is no physical zero channel.
Every other row and endpoint will henceforth stay fixed.

Choose a new location y after §3. At that location put
H(ζ)=H^-+P_y(Re ζ,Im ζ,0), ζ in C.
Let r*=min(1,η0/(4K_P0)). If |ζ|≤r*, then
||H(ζ)-H^0||<3η0/4<η0.                                  (2.7)
This pays for deletion of every component of the old row and addition
at an arbitrary new endpoint:
||H(ζ)-H^old||≤K_P0(|r_p0^old|+|ζ|).                        (2.8)
In particular no small-distance assumption on the endpoint movement
has been substituted for a field budget.

All ρ changes are paid as well. On this ball the map H↦ρ(H) is
Lipschitz. One explicit constant is
L_op=sqrt(2)/(kE_min)
       +2N_max C_G/(kE_min²),
E_min=E0/2, N_max=kE0+sqrt(2)η0,
C_G=2κ(M_F+κη0).
The identities (2.1), along a segment in the ball, show
|ρ(H)-ρ(H')|≤L_op||H-H'||.                               (2.9)
Finally, for any H in (2.7),
Q(H)=||ρHc0-Pg||_Y
 ≤(5/4)sqrt(2)||H-H^0||+|ρ-1|||Pg||_Y
 ≤C_Qη0<ε/4.                                            (2.10)
This one estimate includes row deletion, all three old components,
movement, the new row and passive renormalization. It is stronger
than the requested ε/2 finite-design budget.

## 3. The full point-source background supplies the source condition

Set ρ0=ρ(H^-), S(x)=Σ_(p≠p0)(r_p1+i r_p2)K_(y_p)(x),
U0=V+ρ0 H^-c0, β0=q_C+ρ0S.
The field U0 is homogeneous in the entire connected G_C, equals
p plus an outgoing field, and is smooth up to every open wall patch
whose closure avoids the finitely many remaining endpoints. Its
trace is zero on every such patch. Nothing here asserts smoothness
or H¹ regularity at the source endpoints.

Here is the localized Cauchy argument, with the exact domain checked.
If a real smooth homogeneous Helmholtz solution w on the exterior
side of a smooth source-free wall patch has both zero trace and zero
fluid normal derivative on that patch, extend it by zero across a
smaller patch in a small Euclidean ball. Integration by parts against
a compactly supported smooth test has no surface value or normal
jump term, so this extension solves (Δ+k²)w=0 distributionally.
Interior elliptic regularity makes it smooth; the constant-coefficient
Helmholtz equation makes it real analytic. For example its values
on smaller balls are represented by Green kernels on a larger sphere,
whose separated analytic power series converge uniformly. The
extension is zero on a nonempty open half of the ball, and hence
zero throughout a smaller ball. Interior analytic continuation then
makes the original w zero on connected G_C. This never crosses a
point source: those points lie on the boundary, and continuation is
entirely within G_C.

For every real θ the actual combination
w_θ=Im(exp(-iθ)U0) cannot vanish in G_C, since along x=Rd,
w_θ(Rd)=sin(kR-θ)+O(R^-1).
Choosing kR-θ=π/2 modulo 2π gives a contradiction. The same argument
shows U0 itself cannot have zero Cauchy data on an open patch.
These are the local mechanisms of fact_id 2c98210dc59fde04 §1,
reproved for the present boundary-point-source field; its complete
smooth-wall statement is not directly instantiated at the endpoints.

Take any nonempty open patch avoiding the remaining endpoints.
If β0 were zero throughout it, the preceding zero-Cauchy argument
applied to both components would be impossible. Thus there is a
smaller connected simply connected patch on which β0≠0. If
Im(conjugate(β0)dβ0) vanished on the whole original patch, then on
this smaller patch d arg β0=Im(dβ0/β0)=0. The phase is constant
there. One fixed w_θ would consequently have zero trace and zero
normal derivative on that patch, which was just excluded.
Therefore every nonempty source-free patch contains a point y with
B0=β0(y)≠0, a0=Im(dβ0(y)/β0(y))≠0.                       (3.1)

Fix such a y and a small closed geodesic disk about it missing every
other endpoint. Write b0=|B0|>0 and a*=|a0|>0. Fix its slightly
larger disk as well, so S, q_C and their derivatives through order
three have finite bounds there. This choice precedes e and h.
The source condition is now proved, not an additional premise.

## 4. The two-real feedback with its full passive response

For |ζ|≤r*, recompute the complete F(ζ), b(ζ), G(ζ), E(ζ) and
ρ(ζ) as in S. They are polynomial or rational smooth functions of
the two real coordinates; their denominators are bounded away from
zero by (2.3). In particular
F(ζ)c0=F^-c0+ζ P_y^∞,
N(ζ):=-Im(c0*b(ζ)),
E(ζ)=||F^-c0+ζP_y^∞||²,  ρ(ζ)=N(ζ)/(kE(ζ)).              (4.1)
The load varies by
b(ζ)-b^-=q_C(y)(Re ζ,Im ζ,0),
using the same-p reciprocity identity 4πP_y^∞(-d)=q_C(y).
Consequently
||DN||≤|q_C(y)|,
||DE||≤2(||F^-c0||+r*||P_y^∞||)||P_y^∞||.
Together with E_min,N_max these give a finite explicit derivative
bound Lρ for ρ by the quotient rule:
Lρ=|q_C(y)|/(kE_min)
 +N_max·2(||F^-c0||+r*||P_y^∞||)||P_y^∞||/(kE_min²).        (4.2)
One may increase Lρ to a positive constant without changing any
argument. Let ρ_min=3/4.

Write s=2πe³. The required feedback is equivalent to
ζ=Φ_e(ζ):=-s[q_C(y)/ρ(ζ)+S(y)].                          (4.3)
At ζ=0, the bracket is B0/ρ0, whose modulus M0=b0/ρ0 is positive.
The bracket is Lipschitz with constant
L=|q_C(y)|Lρ/ρ_min².
Choose e>0 so small that
2sM0<r*, sL≤1/4.                                        (4.4)
On the closed disk |ζ|≤2sM0,
|Φ_e(ζ)|≤sM0+sL·2sM0≤3sM0/2<2sM0,
Lip Φ_e≤1/4.
Thus there is a unique fixed point ζ_e there. It is a smooth function
of e near positive sufficiently small e, since the real derivative
of ζ-Φ_e is invertible by the same norm bound. In particular
|ζ_e|≤4πM0 e³, |ρ(ζ_e)-ρ0|≤4πLρM0 e³.                   (4.5)

Put β_e=q_C+ρ(ζ_e)S and B_e=β_e(y). Its C² difference from β0 on
the protected disk is at most
4πLρM0||S||_C2 e³.
Decrease e so this is small enough to give
|B_e|≥b0/2, |Im(dβ_e(y)/B_e)-a0|≤C_a e³,
|Im(dβ_e(y)/B_e)|≥a*/2.                                 (4.6)
For example the phase-gradient difference is bounded by
2||d(β_e-β0)||/b0
 +2||dβ0||·||β_e-β0||/b0².
The exact equation becomes
ρ(ζ_e)ζ_e=-2πe³B_e.                                    (4.7)
It follows that ζ_e≠0. This is the desired negative-real singular
coefficient after division by the actual background B_e. It is
not a freely imposed complex source. The first-two-column radiation cross terms are included in E(ζ)
before solving (4.3). The complete third column, its load, and all
its Gram cross terms are also recomputed and retained in G and the
full matrix interpolation and solve below. Since c0 has third
coordinate zero, those latter entries do not enter the scalar
quadratic form c0*Gc0 directly.

The final horizontal row (Re ζ_e,Im ζ_e,0) is distinct in direction
from every remaining row, because their third components were made
nonzero in §2. It is also different from ±e3. Thus no late perturbation
of a row, which could destroy (4.7), is required.

Let c=ρ(ζ_e)c0, b=b(ζ_e), G=G(ζ_e). Write c=x+iy_c and b=u+iv.
Set X_c=[x,y_c] and Y_c=[u-kGy_c,v+kGx].
The exact optical identity gives X_c^T Y_c symmetric. Define
Q_c=X_c(X_c^TX_c)^(-1/2), R_c=Y_c(X_c^TX_c)^(-1/2),
A=R_cQ_c^T+Q_cR_c^T-Q_c(Q_c^TR_c)Q_c^T.                  (4.8)
Then A is a full real symmetric 3×3 matrix, AX_c=Y_c, and
(A-ikG)c=b, ||A||≤3||Y_c||/ρ.
In particular the third equation and its original load are retained,
even though c3=0. The positive Gram also gives
||(A-ikG)^(-1)||≤1/(kλ_min G)≤2/(kλ0).
This A, not the old tuning matrix, is used in §6.

## 5. The complete torus kernel and the scaled transverse zeros

We establish the estimate on the fixed smooth torus itself. Let
r=dist_ΓC(x,y), and K_y(x)=∂_(ν_C,x)P_y(x) for x≠y.
For sufficiently small r,
Re K_y(x)=1/(2πr³)+R_y(x),
|R_y(x)|≤C r^-2, |d_x R_y(x)|≤C r^-3,                   (5.1)
and Im K_y(x), with all fixed x and y derivatives, is smooth across
the diagonal. Constants are for this fixed housing and a fixed
small coordinate neighborhood. We now justify both the complete
remainder and the imaginary assertion.

The precise external local calculus input is Gabdurakhmanov,
On the Dirichlet-to-Neumann operator for the Connection Laplacian,
arXiv:2112.13466v1 (2021), Propositions 3.2 and 3.4, Corollary 3.5,
equations (3.6)–(3.10). In boundary normal coordinates for a smooth
metric and smooth compatible connection on a compact manifold, a
classical tangential operator A_loc of order one factors the
connection Laplacian modulo a smoothing operator; its decaying
principal symbol is minus the cotangent norm. Its boundary
restriction gives the inward-coordinate derivative modulo smoothing.
Successive homogeneous coefficients follow by division by twice
the positive cotangent norm. The scalar trivial connection gives
the scalar Laplacian. Only this local factorization is used, not
a compact-domain solvability claim.

Here t increases from the material into G_C and
L_k=∂t²+H(t)∂t+Δ_(Γ_t)+k².
The half-space solution exp(-t|ξ|) fixes the sign -|ξ|, independently
of the paper's conflicting outward/inward normal labels. The potential
k² first enters the degree-minus-one coefficient. The complete
classical expansion therefore gives, in surface coordinates,
Λ_C=Op(-sqrt(g^ij(x)ξ_iξ_j))+Op(a_≤0)+R_sm,                (5.2)
where a_≤0 is a full order-zero symbol, not just a principal-symbol
error assertion, and R_sm has a smooth kernel. To adapt the local
factorization to the actual exterior problem, construct the decaying
Poisson parametrix on t≥0 with cutoff in a fixed collar. Its
boundary error is smoothing, and its equation error is either
smoothing in tangential data or supported at positive t, where the
decaying parametrix is smoothing. Correct these by the fixed full
outgoing inverse of C from be009 §4. Smooth forcing and smooth
boundary error give a correction smooth to the wall. The same
argument at every Sobolev order proves a smooth joint remainder
kernel. It uses no extension of arbitrary rough Dirichlet data
through the wall and no spectral assumption inside C.

Curvature terms have not been suppressed. At the center of geodesic
surface coordinates, let II(v,w)=<dν_C(v),w>, H=tr II.
The real homogeneous order-zero coefficient in (5.2) is
a_0(y,ξ)=1/2[II(ξ^sharp,ξ^sharp)/|ξ|²-H].                 (5.3)
Indeed the degree-one terms of the normal factorization give
a_0=-H/2-(∂t sqrt(g_t^ijξ_iξ_j))/(2sqrt(g_t^ijξ_iξ_j)).
Since ∂t g_t=2II, this is (5.3). First tangential metric derivatives
vanish at the geodesic center; elsewhere their coordinate symbol
terms are also retained in a_≤0. The Helmholtz and remaining curvature
terms lie in its lower orders. On the torus, whose principal
curvatures are 1/b_C and cosθ/(R0+b_C cosθ) in the outward normal
convention, the angular part of (5.3) is generally nonconstant and
cannot be replaced by the spherical remainder. Formula (5.3)
explains why an order-zero real contribution is allowed in (5.1).

Here are the off-diagonal bounds from the full symbol class. Take a
dyadic partition in ξ. For a symbol of order zero, integration by
parts in ξ gives for the jth shell, and l=0,1 derivatives in x,
|d_x^l K_j(x,y)|≤C_N 2^{j(2+l)}(1+2^j|x-y|)^(-N).
For 2^j≤1/|x-y| sum the geometric series; for the other shells use
N>2+l. The result is C|x-y|^(-2-l).
The same proof with source derivatives supplies every fixed mixed
derivative off the diagonal. Low frequencies and R_sm are smooth.

In geodesic coordinates u centered at y, the leading kernel in (5.2)
can be computed rather than only inferred from its order. The
inverse Fourier transform of -|ξ| off zero is 1/(2π|u|³), as follows
by differentiating the full half-space Poisson kernel
t/[2π(t²+|u|²)^(3/2)] at t=0. Freezing g at the output point u
and changing Fourier variables gives the physical-area kernel
sqrt(det g(u))/
 [2π sqrt(det g(0)) (u^T g(u)u)^(3/2)].
Since g(u)=I+O(|u|²), with differentiated bounds, this is
1/(2π|u|³)+O(|u|^-1), with first derivative O(|u|^-2).
In this chart |u|=dist_ΓC(x,y). Combining with the full order-zero
bound gives the asserted r^-2 and r^-3 estimates.

It remains essential to know that singular terms cannot occur in
the imaginary row. Define F_P f=(Pf)^∞ and Λ_C f=∂_(ν_C)Pf.
For smooth traces f,g, bilinear exterior
reciprocity gives Λ_C^T=Λ_C, and polarization of the complete
outgoing energy identity gives
(Λ_C-Λ_C*)/(2i)=k F_P*F_P.
Thus the entrywise imaginary kernel is exactly
Im K_y(x)=k∫_(S²) conjugate(P_x^∞(θ))P_y^∞(θ)dθ.           (5.4)
Transpose symmetry makes this expression real and symmetric in
x,y. The full far-field kernel is C∞ in both the source point and
θ, by the fixed outgoing inverse and boundary regularity, or by
differentiating its fixed outer-sphere representation. Compactness
then permits all derivatives in (5.4), including at x=y. This
proves the smooth imaginary assertion and completes (5.1).
It retains the full outgoing radiation, not a real local substitute.

Fix an oriented orthonormal tangent frame at y whose first vector
is a0^sharp/a*. Let X_e(z)=exp_y(ez), with z in a fixed compact
annulus, for example 1/2≤|z|≤3/2. Once e is small, this annulus
lies in the protected source-free disk. The complete limiting
conormal is
q_ext(x)=β_e(x)+ρ(ζ_e)ζ_e K_y(x).
By (4.7),
q_ext(X_e(z))/B_e=β_e(X_e(z))/B_e-2πe³ K_y(X_e(z)).         (5.5)
Taylor expansion with the fixed C² bounds gives
β_e(X_e(z))/B_e
 =1+e(dβ_e/B_e)_y(z)+O_C1(e²).
In (5.1), r=e|z| exactly. Hence the real singular remainder
multiplied by e³ is O_C1(e). In (5.4) the imaginary term
multiplied by e³ is O_C1(e³). Define the real two-row map
F_e(z)=(Re(q_ext/B_e), e^-1 Im(q_ext/B_e))∘X_e.
Then
||F_e-F0||_C1≤C e,
F0(z)=(1-|z|^-3,a0(z))=(1-|z|^-3,a* z1).                 (5.6)
The imaginary-row Taylor error is O(e), its radiation-kernel error
is O(e²), and the phase change a_e-a0 is O(e³).
The larger real curvature remainder has not been divided by e:
its coefficient in (5.5) is exactly real. This is the reason that
(5.1), rather than the spherical O(r^-1) estimate, suffices.

The zeros of F0 are z_±=(0,±1). Their Jacobian rows are
3 z_±^T and (a*,0); their determinants are ∓3a*.
Let J_±=DF0(z_±), j*=min(3,a*)>0.
Choose 0<r0<1/16 with the two doubled disks contained in the above
annulus, and
sup_(|z-z_±|≤2r0)||I-J_±^-1 DF0(z)||<1/16.
Decrease e, in addition to every condition in §§2–4, until on these
disks
||J_±^-1(F_e-F0)||_C1<min(1/16,r0/16).                   (5.7)
Then z↦z-J_±^-1F_e(z) has Lipschitz constant <1/8 on each disk
of radius r0 and moves its center by <r0/16. It maps the disk
strictly into itself and has one fixed point z_e,± there.
Its derivative is nonsingular. Undoing the output normalization
and imaginary scaling, its real q_ext derivative has determinant
|B_e|² e det DF_e(z_e,±), of the respective signs ∓.
Thus the minus disk gives positive orientation. These are actual
zeros of the complete finite-column limit field's conormal; they
are not yet called physical finite-h zeros.

All restrictions on e are small-parameter inequalities with already
fixed constants. They therefore admit a common positive choice.
Freeze one such e, ζ_e, ρ and A from now on.

## 6. One final finite physical design and the same outgoing root

Keep each unedited row and outer endpoint. Use y for the edited
endpoint and its nonzero horizontal row for the edited direction.
The cavity is still B_R(x0). All inner directions are distinct and
avoid ±e3, so protect small polar caps and choose a third open patch
missing them and all inner endpoints. It supports the same six
real wall controls as be009. Because C\closure(B_R(x0)) is connected
in three dimensions, the finite normal end segments can be joined
by disjoint smooth embedded arcs. The construction of be009 §3
perturbs finitely many polygonal vertices to avoid segment
intersections and then smooths corners. It gives positive mutual
clearance, normal straight end lengths and route tubular radii.
No extra port is introduced. Routes need only now be chosen: the
accuracy quantifier never froze their geometry before the row edit.

For route p let its dimensionless length be ℓ_p and unit inner
direction ξ_p=r_p/|r_p|. Use the positive full entrance/exit-cell
constant γ of be009 (3.3). More explicitly, let ψ1 be the positive
L²-normalized unit-disk eigenfunction with eigenvalue μ², D0 the
full square-root Dirichlet disk operator, and Λ_half the positive
half-space DtN of a zero-extended disk trace, on the complete disk
energy trace space of be009 §7. Define
A_in=〈(D0+Λ_half)^-1 1,ψ1〉>0,
γ=-2μ A_in² q_*/k³>0.
This is the accepted complete cell constant, not a fitted one-mode
impedance. Set
β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]).                 (6.1)
Then the limiting three-component row is exactly r_p.
For the edited tiny row this may be a large negative number.
It is a finite design cost. Choose h small enough that
|β_p|h≤1/2 for every p. This pays positivity of every radius;
no bound uniform in e or ε is inferred.

The accepted complete construction, at these fixed data, supplies
the following estimates and exact identities. We list their scope
to check reuse under this edit.

* The complete complement of the three degree-one moments has a
fixed-design bounded inverse. The proof in be009 §4 uses the
full closed-cavity complement and the full outgoing exterior of
this same C; removing a small coefficient in reference data has
not changed either limiting operator. The final finite routes
satisfy the same clearance and capacity-zero arc argument.
* On the same six protected cavity controls, the limiting real
Schur derivative is the Gram of the six quadratic harmonics on
an open patch, hence invertible. For the newly computed finite
matrix A, the actual opened outgoing problem has a real root
Re Z(h,u_h)=t_h²A, |u_h|≤C_Ah³, t_h=h³exp(-μ/h).
Its exact full identities are
Z=Re Z-ikG_h, G_h=F_h*F_h real symmetric,
b_h=4πF_h(-d), U_Dh=w_h^phys α_h+v_h^phys, Zα_h=b_h.       (6.2)
The three lift volume forcings and complementary forcing cancel
in this actual field, as in be009 §5; no port load is independent.
* At this root the complete measures
μ_h,j=t_h^-1 Tr_ΓC(w_h,j^phys)dS
satisfy, on the full mouth caps A_p(h),
max_j||μ_h,j||_TV≤M_TV,
e_mass(h):=max_j Σ_p|μ_h,j(A_p(h))-r_pj|→0,
d_h:=max_p sup_(z in A_p(h))dist_ΓC(z,y_p)≤C_new h/k.       (6.3)
These are precisely the relative same-root estimates of be009
(7.3)–(7.5), including zero component entries. Their proof uses
the full shared receiver, all transverse modes, the curved
Wronskian and holomorphy on |u|≤ch² to pay the O(h t_h)
retuning error. Our horizontal row has a zero third component,
which is already covered by the absolute normalized error in
(7.3); no nonexistent relative error to that zero is required.
* The complementary trace ν_bg,h=Tr_ΓC(v_h^phys)dS obeys
||ν_bg,h||_TV≤C_bg h³. Outside C its complete difference
from V is exactly Pν_bg,h.                             (6.4)

All these cited estimates hold for an arbitrary fixed finite
admissible list in the accepted constructive proof. Their
geometric, Gram, coefficient and open-control-patch hypotheses
were verified above. The full third column, higher cavity and
tube modes, receiver, source, and original-plane background
are present. There is no new aperture rate asserted.

To record the resulting actual error, put
e_H(h)=sqrt(3)[K_P0 e_mass(h)+K_P1 d_h M_TV]→0.
Then
||t_h^-1w_h^phys-H||_(C³→Y)≤e_H(h).
Let g_new=λ_minG≥λ0/2,
Δ_b(h)=||t_h^-1b_h-b||, Δ_G(h)=||t_h^-2G_h-G||.
These tend to zero by the complete far-field part of e_H.
For Δ_G≤g_new/2, (6.2) and (4.8) imply
||t_hα_h-c||≤[2/(kg_new)](Δ_b+kΔ_G||c||)=:e_c(h)→0.        (6.5)
This uses all three equations. In particular the finite-h third
coefficient is retained even though its limit is zero. Define
E_new(h)=C_bg K_P0 h³+e_H(h)||c||
                   +(||H||+e_H(h))e_c(h)→0.              (6.6)
The full actual field consequently satisfies
||U_Dh-W||_Y≤Q_new+E_new(h), Q_new<ε/4.                    (6.7)

The topology and reach argument is also the same finite construction:
the torus and cavity sphere with m removed disks, joined by the m
tube annuli, have connected boundary of genus m. The full fluid
joins the cavity to the connected exterior of C through positive
channels; the material is path connected. The smoothing min with
width h²/100 preserves these properties, and the six-control map
is identity near Γ_C, all tubes and junctions. Its O(h³) motion
on the protected cavity patch preserves the fixed clearances.
The finite smooth-piece and corner charts give physical principal
curvature bounds C_new k h^-2 and nonlocal separation ≥c_new h/k.
Combining their local normal injectivity and that separation, as
in be009 §9, yields a complete normal tubular radius ≥c_new h²/k.
The material remains contained in C, so its gap to ∂B is ≥δ.
Each constant and every small-h threshold is for this one new design.

## 7. Complete exposed conormal transfer, not a collar inference

Fix slightly larger compact surface neighborhoods around the two
disks X_e({|z-z_±|≤r0}). They are separated from y and every other
endpoint because e was fixed sufficiently small in §5. Later we
may enlarge this compact set inside those neighborhoods to include
a final chart; call the resulting compact set T. Let T_src be a
disjoint union of small fixed caps about all endpoints, separated
from T. For small enough h all actual aperture traces in (6.3)
and (6.4) are supported in T_src.

Define γ_h=t_hα_h and the complete actual trace measure
ν_h=Σ_(j=1)^3 γ_h,j μ_h,j+ν_bg,h.
This is the trace of U_Dh on Γ_C, with zero extension off all mouth
caps. It has uniformly bounded total variation:
||ν_h||_TV≤sqrt(3)||γ_h||M_TV+C_bg h³=:M_ν(h),
which is bounded for small h. If
w_p=r_p·c=ρ(r_p1+i r_p2), then its mass error obeys
e_ν(h):=Σ_p|ν_h(A_p(h))-w_p|
 ≤sqrt(3)||γ_h||e_mass(h)
       +e_c(h)Σ_p|r_p|+C_bg h³→0.                       (7.1)
This explicitly includes the actual third coefficient and all
background trace. It asserts no total-variation convergence to
Dirac masses.

In the full exterior G_C, exterior uniqueness gives the exact
identity
U_Dh=V+∫_ΓC P_z dν_h(z).                                (7.2)
This follows for each fixed h from its actual trace and the same
outgoing plane difference. On the exposed part of Γ_C containing
T, the wall and normal of D_h coincide with C and ν_C.
The full kernel K_z(x), d_xK_z(x), d_zK_z(x), and d_xd_zK_z(x)
are smooth on T×T_src. Define finite constants
K_T0=sup_(z in T_src)||K_z||_C1(T),
K_T1=sup_(z in T_src)||d_zK_z||_C1(T).
The off-diagonal smoothness follows from the complete kernel in
§5 or the fixed Green function; it is not only a leading
singular-symbol bound. Differentiate (7.2) up to the actual wall
and subtract its atomic limit. The mean-value estimate gives
||q_h-q_ext||_C1(T)
 ≤K_T0 e_ν(h)+K_T1 d_h M_ν(h)=:R_q(h)→0.                 (7.3)
Every summand in the actual radiation and boundary response remains
in this identity. This is the needed new exposed estimate.

For the anisotropically scaled maps on the two z disks,
F_h,e(z)=(Re(q_h/B_e),e^-1Im(q_h/B_e))∘X_e,
(7.3) gives
||F_h,e-F_e||_C1
 ≤C_X,e [|B_e|min(1,e)]^-1 R_q(h)→0,                    (7.4)
where C_X,e bounds composition on these fixed charts, including
their first derivatives. The factor e^-1 is explicitly paid
after e is fixed. Choose h so that on both disks the inverse-Jacobian
scaled error in (7.4) is
<min(1/16,r0/16).
Combining this with (5.7) and the fixed variation of DF0 gives
Lip(z-J_±^-1F_h,e(z))<3/16,
|J_±^-1F_h,e(z_±)|<r0/8.
Each closed disk is mapped strictly into itself and has one
transverse physical conormal zero. This is an actual original-field
statement for the same h and the same root as (6.7).

The disks lie at distance comparable to e from the new endpoint.
For example their geodesic distance from y is ≥(1-r0)e.
Require the whole new mouth and rounding to lie in the geodesic
ball of radius e/8 about y, and require all other mouth/rounding
caps to lie in their already separated source caps. These are
eventual conditions because their diameters are O(h/k).
The fixed routes have positive distance from these compact
zero neighborhoods away from their prescribed endpoints: their
interiors lie in C and no endpoint lies in a zero neighborhood.
Reduce h so every tube radius and rounding also fits that clearance.
A fixed larger neighborhood of each zero disk then remains
unmodified housing, separated from all mouths by a positive
design-dependent distance. No inference from h=0 is used.

## 8. A fixed exposed annulus with positive phase derivative

The positive-index limiting zero z_e,- in §5 is fixed before h.
Identify a complex value with its two real coordinates and let
L_e=D_z(q_ext∘X_e)(z_e,-).
This is a real invertible matrix with positive determinant.
Set λ=σ_min(L_e)>0. The chart
Ψ(s)=X_e(z_e,-+λ L_e^-1 s)                               (8.1)
is smooth, orientation preserving, and defined on a sufficiently
small disk. Its derivative is nonsingular, and
q_ext(Ψ(0))=0, D_s(q_ext∘Ψ)(0)=λI.
Because ||λ L_e^-1||=1, choose 0<r<min(1/4,r0/8) so the
doubled chart stays in the protected minus disk and
sup_(|s|≤2r)||D_s(q_ext∘Ψ)-λI||≤λ/32.                    (8.2)
This uses continuity of the full derivative at the limiting zero.
It implies |q_ext(Ψ(s))-λ(s1+i s2)|≤λ|s|/32.

The constants λ,r,Ψ are all finite-design data independent of h.
Use (7.3) once more, with its fixed composition constant C_Ψ,
to demand
C_Ψ R_q(h)<λr/32.                                       (8.3)
For |s|≤r, write q_h(Ψ(s))=λ(s1+i s2)+E_h(s). Then
||E_h||_C0≤λr/16, ||D E_h||_C0≤λ/16.                    (8.4)
The map s↦-E_h(s)/λ sends the closed disk of radius r/4 into
the disk of radius r/16 and has Lipschitz constant ≤1/16.
It has a fixed point inside r/4. Integration along straight
segments proves injectivity of s↦q_h(Ψ(s)) on |s|≤r:
|q_h(Ψ(s))-q_h(Ψ(t))|≥(15λ/16)|s-t|.
It also gives the asserted derivative lower bound λ/2.

On a circle s=r'(cosθ,sinθ), r/2≤r'≤r, the two errors in
(8.4) give |E_h|≤λr'/8 and |∂_θE_h|≤λr'/16. Hence
|q_h|≥λr/4,
Im(conjugate(q_h)∂_θq_h)
 ≥(1-1/8-1/16-1/128)λ²r'²,
|q_h|²≤(1+1/8)²λ²r'².
Their quotient is greater than 1/2. The homotopy
λ(s1+i s2)+tE_h(s), 0≤t≤1, never vanishes on a circle,
so its winding number is exactly +1.
This gives an entire fixed annulus with a nonzero lower bound,
not only a local zero or an unspecified nonflat phase.
The conormal here has no multiplication by t_h. Its scale λ
can be small with the finite design, but is positive before h.

## 9. Simultaneous finite-design and positive-h ledger

The order of choices and every margin are as follows.

| Stage | Fixed quantity or inequality | What it pays |
|---|---|---|
| Before ε | k,d,p,B,C,δ,K,η,V,W,P,H^0,λ0,E0 | Original data and complete fixed Y |
| After ε | η0 satisfying (2.2) | Q_new<ε/4, G≥λ0I/2, ρ≥3/4 |
| Initial quadrature | (2.5), all unedited r_p3≠0 | One small existing row, distinct final directions |
| Reference deletion | (2.6), full H^-,ρ0,S | No zero-channel physical assertion |
| Source selection | y, b0>0, a*>0, source-free disk | Proved complete-background SC |
| Feedback | (4.4)–(4.7), nonzero ζ_e | Actual negative-real cancellation with full b/G |
| Torus kernel | (5.1)–(5.6) | Real curvature remainder and full radiative imaginary row |
| Finite e | (5.7), e smaller than all endpoint/chart separations | Two limiting transverse zeros |
| Final routing | m fixed, ℓ_p,β_p,clearance,open six-control support | Same legal one-cavity construction |
| Passive matrix | Complete A from (4.8) | Exact original-load interpolation |
| Before h | r0,J_±,B_e,T,λ,r,Ψ and all kernel norms | Fixed zero and positive annulus margins |
| Positive h | abs(β_p)h≤1/2 and all construction thresholds | Every channel positive and all charts exposed |
| Same positive h | Δ_G≤g_new/2, E_new(h)<ε/2 | Full physical Y approximation |
| Same positive h | (7.4) below its stated slack | Actual zeros on same-root body |
| Same positive h | (8.3) | Complete nonzero annulus and positive winding |
| Same positive h | mouth/rounding diameters within separated source caps | No mouth enters the zero charts |

Each last-stage condition holds for all sufficiently small positive h
with all earlier data frozen. Their finite intersection contains
(0,h_ε) for some h_ε>0. The accepted finite-design geometry gives
gap≥δ and reach≥c_new h²/k on this same interval.
Combined with Q_new<ε/4 and E_new(h)<ε/2, this proves the requested
strict ε error. One can replace ε/4 by any smaller reserved fraction.

No step compares R_q or E_new to h² uniformly over changing designs.
The logarithm in (6.1), the source gradient a*, e, λ, r, route
clearances, kernel norms, and inverse constants may deteriorate as
the requested accuracy changes. The three-column limiting field
is used only to select and then prove stable local zeros. The actual
body and complete original field are supplied at finite positive h.
The temporary missing row and the closed-cavity limit are never
legal output bodies. The proposition supplies a new same-body
exposed source annulus, and no full-wall zero or counterpair.

# END P.md

# BEGIN RESULT.md

# Result and natural handoff

execution_backend: PHAROS. stage11r2b round34.
AUTHOR_UNVERIFIED. No fact_submit, no independent acceptance, no new fact.

The bounded probe has a complete affirmative author proof in S.md/P.md:
for every prescribed complete Y accuracy, one existing sufficiently
small quadrature row can be replaced, with the full passive response
recomputed, so the same actual positive-h legal toroidal construction
has both that accuracy and a protected exposed conormal zero with a
nonvanishing annulus of positive winding.

The source condition is supplied internally. For the reference data
with the selected row removed, the remaining complete point-source
background still equals the original coefficient-one plane plus
outgoing radiation and has zero trace on each source-free wall patch.
A constant phase on any nonzero conormal subpatch gives zero Cauchy
data for one real component, contradicting that plane at infinity.
This proves the availability of a point with nonzero conormal and
nonzero phase gradient; it does not apply the complete smooth-wall
statement of 2c982 at a singular endpoint.

The row feedback is a two-real-variable contraction:
ζ=-2πe³[q_C(y)/ρ(ζ)+S(y)].
The full updated b and G enter ρ(ζ) before solving it. The resulting
ζ is nonzero and O(e³); it satisfies
ρ(ζ)ζ=-2πe³β_ζ(y).
All three columns and the full real symmetric tuning matrix are
retained. Initial nonzero third components on the other rows ensure
the edited horizontal row has a distinct inner direction.

The torus kernel calculation allows the actual real curvature term:
Re K_y=1/(2πr³)+O(r^-2), with first-derivative error O(r^-3).
The complete imaginary kernel is the smooth outgoing far-field Gram.
The negative-real coefficient therefore yields C¹ convergence of
the anisotropically scaled map to
(1-|z|^-3,a* z1),
with O(e) total error, including the e^-1 imaginary row.
There are two limiting simple zeros of opposite index.

The actual finite-h step uses the full aperture measures at the same
outgoing six-control root. The complete original trace has bounded
total variation and converging masses at every endpoint. Differentiating
the separated complete kernel on the unchanged housing patch gives
the explicit modulus R_q(h) in P(7.3). It transfers the zeros and a
fixed positive-winding annulus to the actual q_h; collar convergence
and buried-cap convergence are not substituted for this estimate.

The finite-design budget is Q_new<ε/4, with Gram ≥λ0I/2,
ρ≥3/4 and optical derivative ≥3kE0/8. It includes deletion,
movement, all old row components, addition and ρ changes.
After e and all design data are fixed, the same positive h pays
E_new(h)<ε/2, the scaled zero margin, annular margin and all geometry.
The new body keeps outer gap ≥δ and reach ≥c_new h²/k.
All tiny-row logarithms are finite-design costs in the h threshold.

What this does not supply: a uniform residual/reach or response-cost
bound, the actual signed-control cost for the edited seed, a uniform
inverse, nonlinear iteration or full zero wall, or an original CB
equal-far-field pair. A particular already frozen coarse quadrature
need not admit the edit at a prescribed error; the theorem uses the
original quantifier allowing the finite quadrature to be chosen
after ε. It adds no row to the selected finite design.

Route worth continuing: yes, within the newly supplied exposed-source
interface, subject to a whole independent read if main elects one.
The next mathematical check should focus on P§5's full exterior
kernel adaptation and P§§6–7's exact reuse and same-root trace transfer,
not on re-proving the accepted seed. Actual exposed signed response,
its target coupling and its costs remain separate from this source
construction and from a42's ordinary real first-shape response task.

This is the natural TASK boundary. No automatic successor, gate,
new actor, external message/upload, root strategy/Goal mutation,
model/account change, 2D work or mathematical computation was performed.


# END RESULT.md

# BEGIN SOURCE_READINGS.md

# Source readings and exact scope

Reader: stage11r2b, 2026-10-22, continuation round34.
execution_backend: PHAROS. Reading record, not a correctness verdict.

## Current steering

TASK.md was read in full at entry and again after the complete proof
draft. Both reads give the same round34 one-existing-row task.
Its SHA256 is
c721e6a6aa8444ac4a43589e80138799103d284d9e771156b0c83ba6f6907726.
PROBLEM.md was read in full, including the current direction override.
The current top of expert_guidance/GUIDANCE.md, its Do not cite /
superseded section, and bounded historical ranges were read.
No claim of reading every historical sentence is made: an initial
large combined display was truncated, and current restrictions were
recovered with separate bounded displays.
Both known launch/history START_HERE files were read for the access
and history boundaries; superseded actor/direction clauses did not
override the current TASK. No root strategy file was edited.

The complete card
control/focus-review-1200-20261022/EXPOSED_PHASE_CONTROL_TRANSFER.md
was read separately after the initial combined output truncated.
Its five-step architecture, one-row restriction, negative-real
feedback proposal, and distinctions between actual q, kernel and
same-body limits are credited to sub61. It is advice, not a premise
accepted by virtue of that card.

Own local-memory tails were read. Indexed gm_search/fact_search
were used for current source, kernel, old obstruction and novelty
checks. No backing-store scan or sibling private memory was used.
No unrelated historical library was reopened.

## Native accepted sources actually retrieved

1. be009316fe50f7a8: the full native statement and proof were fetched.
The full proof, lines 1–1096, was read in bounded ranges. A truncated
middle display was repaired by separate reads of 884–964 and
965–1076; the transmission/cell text 528–779 was read separately.
The accepted proof supplies the fixed torus, target, Y, complete
finite construction, all three-mode complement, shared receiver,
relative same-root mass and TV estimates, and geometry.
P§6 of the new object spells out the hypotheses checked before reuse.
No printed buried-cap conclusion is treated as already giving the
new exposed q_h convergence.

Local original S/P hashes remain
9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a
and
dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838.
The immutable native statement still contains its historical AUTHOR
header. Its fact_id records acceptance; that old header is not used
to downgrade the accepted predecessor.

2. 710f3a7e2925744b: native statement/proof fetched. The carrying
method personally read in this round is proof 320–518, including
same-root transfer ending, complete exterior trace/conormal
comparison (§4), and all local kernel/source/scaled-zero argument
(§5). Its earlier one-port transmission proof 1–319 and later
descent consumer 519–839 were not reread. Its one-port geometry
and actual physical q are not used as this body's q.
The present source argument, torus curvature remainder, feedback
and three-column measure transfer are supplied in the new P.

3. 2c98210dc59fde04: full returned statement and proof 1–86 read.
The original-plane nonconstant-phase mechanism in P§1 is used
as a method, with its exact local extension established anew in
new P§3. The complete finite-order, area, loop and later local
example arguments were not reread or relied on.

Exact returned native S/P snapshots and predecessor lists are in
sources/be009_*, sources/710_*, and sources/2c982_*.
Fetching a whole proof is not counted as reading its unlisted parts.

Native 91c17995419db195, 3079f11ab880c409 and the current N41 gate
are downstream/sibling context only. Their proof packages and
verifier runs were not accessed. No claim of supplying their costs
is made. Rethlas C127 and C093–C095 keep their existing credit;
their primary historical manuscripts were not reread this round.

## Primary local kernel source

Ravil Gabdurakhmanov, On the Dirichlet-to-Neumann operator for the
Connection Laplacian, arXiv:2112.13466v1 (2021).
Official page: https://arxiv.org/abs/2112.13466
The current official submission history was checked with web access;
it lists v1 only. The exact v1 PDF was downloaded to this worker's
downloads/2112.13466v1.pdf and extracted once to the adjacent .txt.

Actual reading: text lines 108–165 for the connection-Laplacian,
Dirichlet and normal conventions; 427–694 for boundary coordinates,
complete Proposition 3.2 and recursion (3.6)–(3.10); 694–873 for
Remark 3.3, complete Proposition 3.4 and its supporting heat argument,
and Corollary 3.5. The remainder of the paper, including the inverse
boundary determination theorem, is not claimed read or used.

The scalar trivial-bundle specialization, the direction of the normal,
the lower-order Helmholtz potential and the distinction between local
factorization and global compact solvability are expanded in new P§5.
The paper's outward-normal prose and inward-coordinate equation are
not conflated. The half-space Fourier solution fixes our sign.
The new exterior correction is constructed on t≥0 with its own
full fixed outgoing inverse; no extension of arbitrary rough
boundary data across the wall is presumed.
The torus subprincipal curvature term, full order-zero kernel bound,
physical-area leading constant, and smooth radiation-Gram imaginary
kernel are explicitly checked in the new proof.

PDF SHA256:
040dbbed665e143967f677c26b22ab29c28c58bfb1f3ccee4575e14f4018451a
Extracted text SHA256:
91eecbed9a9adcb80dd257722c6eb14f58fc74065c5b31536e4470a5892c1332

Two Matlas searches were made, first for the full DtN factorization
mechanism and then with the exact author/title/Proposition 3.2.
They returned one related order-one principal-symbol theorem
(arXiv:1406.0934, Theorem 3.2) and unrelated results, respectively.
These hits were not used as substitutes for the exact source.
The exact paper came from the accepted 710 source citation and was
then personally read via the official arXiv version. The attempted
known shared path literature/papers/2112.13466v1.txt did not exist;
no literature-directory scan was performed.
No Matlas theorem identifier for the Gabdurakhmanov proposition is
fabricated. No fact submission, hence no external_refs submission,
was made in this no-gate task.

## Skills and procedural boundary

Query-memory, direct-proving and search-math-results were applied
and announced. Obtain-immediate-conclusions was read as a possible
procedure; no separately promoted elementary result was manufactured.
The five-stage proof is one internal argument and one author object.
No verify-proof/fact_submit was invoked because TASK explicitly
forbids a gate this round. No calculation needed pharos compute.
 
Backend provenance: native pharos MCP calls succeeded in this round.
The installed CLI rejected `pharos --version` because it requires a
subcommand; no numeric installation version is claimed. No private
configuration or package-store scan was used to infer one.

# END SOURCE_READINGS.md

# BEGIN SELF_AUDIT.md

# Whole-object self audit

execution_backend: PHAROS. stage11r2b round34.
This is the author's self-audit, not independent verification.
No correctness verdict or fact_id is claimed for the new proposition.

| Obligation | Evidence in the completed proof | Author assessment |
|---|---|---|
| Fixed original k,d and coefficient-one p | S fixed definitions; P§3 asymptotic uses exactly that p | Paid within draft |
| Same fixed torus, full collar and FF4 | S; P(2.1), (2.10), (6.7) | Paid within draft |
| One existing row, no extra port/mode/cavity | P(2.5)–(2.8), P§6 | Paid; m may be chosen initially under forall ε |
| Small row availability | Maximal cell area tends to zero; perturbation has controlled total norm | Paid for chosen fine quadrature, not all frozen designs |
| Third column and real phase margins | G≥λ0I/2, ρ≥3/4, σ_min=ρ, full A in (4.8) | Paid |
| Source condition for complete remaining response | P§3 localized zero-Cauchy extension and original-plane contradiction | Supplied, not assumed |
| No illegal application at point sources | Continuation entirely in G_C; extension only on source-free open patch | Checked |
| Feedback uses all actual b/G | P(4.1)–(4.7), explicit derivative and contraction | Paid |
| No collision of edited inner direction | All unedited third components nonzero; edited row nonzero horizontal | Paid without later perturbing feedback |
| Full real A and same outgoing root | P(4.8), (6.2), same c and all third-coordinate equations | Checked |
| Torus curvature terms | Explicit a0 in (5.3); all order-zero symbol remainder retained | New carrying calculation |
| Full kernel remainder, not principal symbol only | Dyadic shell derivative bound, physical-area kernel, smoothing correction | New carrying calculation |
| Radiative imaginary part | Exact full Gram formula (5.4), smooth through diagonal | Checked |
| e^-1 imaginary scaling | P(5.5)–(5.6), (7.4) | Explicitly paid |
| Actual original q_h on exposed wall | Exact full trace representation and (7.1)–(7.3) | Newly proved in draft |
| Same-root relative measures and background | P§6 cites and checks exact accepted be009 constructive estimates | Carrying reuse checked; no new uniformity |
| Zero third lift component | Absolute normalized mass error, not relative-to-zero division | Checked |
| Two transverse zeros and sign | P§5 inverse-Jacobian contractions; actual transfer P§7 | Checked |
| Positive physical annulus | P§8 orientation-preserving affine chart, modulus and phase quotient | Paid with fixed pre-h margins |
| Mouths and rounding outside support | P§§6–7 route clearance, endpoint/source-cap separation | Paid after final h threshold |
| Full CB geometry and own fluid | Accepted construction instantiated with finite admissible data | Checked |
| Reach and outer gap | P§6 and final ledger | Fixed-design ≥c_new h²/k and ≥δ only |
| Same positive h for all requirements | P§9 finite intersection of eventual intervals | Paid |
| Large negative β for tiny row | P(6.1) and |β_p|h≤1/2 | Paid as finite cost, no uniform bound |
| No endpoint or cost overclaim | S limitations, P§9, RESULT | Preserved |

Two presentation defects were caught and corrected before publication.
First, a kernel-norm name initially collided with the standing cavity
K0; the proof now uses K_P0,K_P1. Second, the ρ sentence was sharpened
to distinguish c0's scalar optical energy from the full Gram: the
off-third-column entries do not enter c0*Gc0 directly, but are retained
in G, A, the full solve and the finite-h coefficient error.
Neither correction changes the construction or its formulas.

The main points for an independent whole read are the new P§5
exterior local-calculus adaptation (including the exact order-zero
bound) and P§§6–7's use of the accepted constructive estimates for
the final edited finite list. The author has found no unpaid source,
feedback, kernel or actual-q transition in this scope, but this is
not a substitute for the native verifier.

No proposed cheap-control conclusion is hidden in the annulus.
Its λ,r,e and complete-kernel constants can deteriorate with ε.
No cell error rate versus h², uniform inverse, repeated iteration,
second zero wall or original matching pair follows.

Task was reread after drafting and remained unchanged. There was no
new actor, math computation, fact_submit, external message/upload,
root strategy/Goal/model/account change, sibling private-memory
access or 2D work. A complete natural round report accompanies
the whole evidence publication. There is no automatic successor.


# END SELF_AUDIT.md

