# C149 author proof draft 001 — whole-wall graph and retained ramified edges

Status: sections 1-3 and 5A have scoped native correct in review_001.
Section 5B and E1-E10 have scoped native correct in frozen review_002 A-D.
Other follow-ons remain AUTHOR_RESEARCH. This is a complete draft
of the calculations below, not a proof of TASK A–D. The original target and
quantifiers are in TARGET_AND_SOURCE_LOCK.md. All distances below are Hermitian
distances; q uses the complex bilinear square. The cap smoothing parameter is
epsilon_cap, NOT any original leaf width.

## 1. The entire real shell and its threshold graph

Write W={Z real:-lambda<=P(Z)<=0}, with boundary Gamma0-Gamma_lambda, and
X*=A+b nu. Put h=(Z-A).nu, xi=(Z-A).t, eta=(Z-A).l, l=nu cross t.
The real levels are smooth compact strictly convex surfaces: Hessian P has
diagonal entries 12Z_j^2+2>0, and its only real critical point is the origin.
Both levels surround A, since P(A)<=-m<-lambda. No convexity of D is used.

The original endpoint polynomial is

 H(B)=P(A)+(4r^3+2r)B+6(r^2-m2)B^2+4rB^3+(1+c4)B^4,
 m2=alpha^2 t2^2+beta^2 t3^2, c4=t2^4+t3^4.

Here r^2>=m2, 1/2<=c4<=1, and -1<P(A)<0. Thus H(1)>0 and its
unique positive zero b satisfies b<1. Taking the real part of P(Y*)=0 gives

 P(X*)=b^2(1+6m2)-c4 b^4>0.                         (1)

Consequently X* is outside W and d_*=min_W |X*-Z|>0. The axial intersections
Z_mu=A+h_mu nu, mu=lambda,0, are defined by

 f(r+h_mu)=1-mu-f(alpha)-f(beta),
             0<h_lambda<h_0<b.                     (2)

For ALL Z in W put d=|X*-Z| and theta0=(b-d)_+. If theta0>0, then d<b,
h>0, and d>=|b-h| implies theta0<=h. Equality holds exactly on the axis
xi=eta=0, 0<h<b. On W this equality set is the whole compact segment
h_lambda<=h<=h_0. Thus the complete threshold source set

 K0={Z+i tau theta0(Z)t: Z in W, 0<=tau<=1}          (3)

is paid as follows. Its theta0=0 part consists of real exterior-D points.
Its tau theta0<h part lies in the original support tube T, hence in A0.
The remaining part is exactly A+h(nu+i t), h_lambda<=h<=h_0, on the
original positive-a null leaf. In null coordinates it is (a,b_N,s)=(2h,0,0).
The actual compact-leaf theorem supplies a neighborhood of this compact
segment, with its original widths and its proved T overlap. It is not an
axial value used as an ambient germ. Fix one actual finite compatible old
chart cover of (3), retaining those widths. Denote a strictly positive buffer
of a smaller compact neighborhood inside that cover by mu_src. Its existence
uses compactness and the full ambient leaf charts. Its numerical value is
not supplied by the input and is not invented here.

The labels in (3) match: T has the physical A0 label; every used leaf chart
has the proved T label; the real compact remainder has the physical label.
Choose their neighborhoods small enough that these are those matching
overlaps. The arbitrary choice of small subcharts does not shrink the old
atlas for novelty comparisons. In particular, this argument pays the FULL
off-axis source patch, rather than only (2).

Here is a formula for that source clearance in the ORIGINAL chart witnesses,
so mu_src need not be an unnamed existence constant. Use a finite collection
of the actual old leaf charts L_j covering the axial segment. Write their
open a-bases O_j, transverse centers epsilon_j and radii r'_j exactly as
in the old leaf proof. For a source v, define

 c_R(v)=(rho_lambda-dist(v,W))_+,
 c_T(v)=(Re v_n-sqrt((Im v_t)^2+(Im v_l)^2))_+/sqrt(2),
 c_j(v)=min(dist(a(v),C\O_j),
                 (r'_j-||(b_N(v)-epsilon_j,s(v))||)_+)/sqrt(2),
 c(v)=max(c_R(v),c_T(v),c_1(v),...,c_J(v)),
 mu_src=(1/8) min_{Z in W,0<=tau<=1} c(Z+i tau theta0(Z)t).   (24)

Distance to the complement of an open base is zero outside that base. The
norm of the null-coordinate map is at most sqrt(2), which explains its
clearance factor. The entire rho_lambda tube of W is in A0: the same
real gradient bound as for Gamma_lambda gives dist(W,Dbar)>=d_lambda,
and a complex perturbation of norm <rho_lambda moves every point of its
real characteristic disk by less than 2rho_lambda<d_lambda. Its real
center remains exterior. Thus c_R is a genuine physical-chart clearance.
The tube inequality has Lipschitz constant sqrt(2), giving c_T. The leaf
inequalities give c_j. At every point of (3) at least one displayed gauge
is positive, by the exhaustive cases above. Their maximum is continuous,
so the displayed finite compact minimum is strictly positive. Equivalently
one can extract finitely many balls of radius c(v)/4, use their half-radius
cover of K0, and take one quarter of the least radius. All values in (24)
are fixed original chart or source-geometry quantities. No new leaf radius
is selected to cover a postcontact patch. Every later source-clearance claim
in sections 2–3 may use this particular mu_src.

## 2. An explicit smoothing, source clearance, and kernel clearance

Choose 0<e=epsilon_cap<min(b,d_*,mu_src)/4 and set

 a_Z=b-d,
 theta(Z)=(a_Z+sqrt(a_Z^2+e^2))/2=theta0(Z)+delta(Z),
 F_tau(Z)=Z+i tau theta(Z)t,
 Y_tau=X*+i tau b t,  0<=tau<=1.                    (4)

The square root in (4) is a positive real scalar. It is unrelated to the
kernel root. We have 0<delta<=e/2 and 0<theta<b; the latter follows from
e^2<4bd. The full source homotopy stays within e/2 of (3), so every face,
side, and the entire transformed shell has actual known U_sigma and all its
derivatives, with source-domain buffer at least mu_src-e/2.

Let M_a=max_W|b-d| and

 delta_min=e^2/[2(sqrt(M_a^2+e^2)+M_a)],
 k0=min(d_*,b) delta_min>0.

For d<b, d^2-(b-theta)^2=delta(2d-delta)>=d_*delta_min.
For d>=b, the same difference=(d-b+theta)(d+b-theta)>=b delta_min.
Therefore on the WHOLE shell, not merely its axial points,

 Re q(Y_tau,F_tau(Z))
   =d^2-tau^2(b-theta)^2 >= k0.                    (5)

This is a sufficient root construction for (4), not a necessary condition
on TASK-admissible chains. Negative and complex q remain permissible for
other constructions. The root in (5) is continued from the positive real
root at tau=0. It is the right-half-plane square root throughout (4).
The phase sigma has not changed when specifying this root.

F_tau is an embedding because its real part is Z. Since |grad theta|<=1,
its differential has norm <=sqrt(2). Surface masses are at most twice the
original areas, and transformed shell volumes at most 2sqrt(2) times the
original volume. Swept walls have finite mass by smoothness on the compact
parameter domain. No normal square root or unknown density is introduced.

## 3. Actual sides, two walls, finite windows, and accumulated compensation

Orient every wall outward from its enclosed real sublevel body, and transport
that orientation with F_tau. Let C_mu,tau=F_tau(Gamma_mu). On each fixed
target window below, the lifted F_tau(W) has boundary C_0,tau-C_lambda,tau.
All fields and roots on this three-chain are the same as on its boundary.
Stokes for the full two-term eta therefore gives I(C_0,tau)=I(C_lambda,tau).

For a finite surface patch decomposition Gamma_mu=sum P_k, the swept patch
[tau_j,tau_{j+1}] x P_k has boundary

 F_{tau_{j+1}}P_k-F_{tau_j}P_k
                   - F_*([tau_j,tau_{j+1}] x partial P_k). (6)

Every last term in (6) occurs twice with opposite orientations on neighboring
patches. The actual source maps, U labels and lifted roots coincide on that
side. Thus these sides cancel on the cover, not merely in projection. There
is no discarded endpoint disk: the entire closed wall is moved at once.
This includes closed negative-cut components as well as all endpoint pairs;
the construction never enumerates only transverse endpoints.

Put Dmax=max_W d+b and choose

 0<rho<min(1,k0/[32(Dmax+1)]).

For fixed tau, changing the target by <=4rho changes q by at most
8Dmax rho+16rho^2<k0/2. Take N integer with b/N<rho/4 and tau_j=j/N.
Each target-independent source C_mu,tau_j serves the full ball
B_j=B_C3(Y_tau_j,rho). For Y in an adjacent overlap, the entire swept wall
between tau_j and tau_{j+1}, as well as the transformed shell when used,
has |q|>=k0/2, by comparison with Y_tau at each intermediate tau.
The roots on these balls are the actual continuation of (5); equivalently
use sqrt(q(Y,v)/q(Y_tau_j,v)) near 1, multiplying the already fixed root.

Set Gamma_j=C_lambda,tau_j and Delta_j=0 as actual chains. This zero is a
CONCLUSION of the complete boundary cancellation (6), not an uncomputed
counterterm or a resetting rule. With H_j the swept whole wall,

 Gamma_j-Delta_j-Gamma_{j-1}+Delta_{j-1}=partial H_j. (7)

The accumulated compensation is sum_j 0=0, and (7) accounts for every side.
The outer wall can replace the inner wall by the displayed shell three-chain
without changing (7) or its period. Both walls use U_D, including the inner
value term. Neither the vanishing outer Dirichlet trace nor a root sign is
used to delete a Green term.

On the real open entrance near X*, the given original physical calibration
is I(Gamma_lambda)=p_sigma-U_sigma. Compact integration with the positive
kernel margins gives holomorphic Helmholtz functions on every B_j,

 U_sigma,j=p_sigma-I_sigma(Gamma_j)+I_sigma(Delta_j). (8)

Stokes with (7) proves equality on the entire ambient open overlaps.
This establishes an actual finite source history from the real entrance to
Y*. Before tau=1 the target itself is in T. Hence (8) agrees there with
the old physical T field, by continuation from its real entrance. At tau=1
it agrees with U^G on a nonempty ambient open subset of G intersect T,
and then on the connected common neighborhood of Y*. The same argument
holds for both original phases. It is a full-field match, not just Q values.

The radial target path in (4) is a calibration path, not the required
postcontact same-Q path gamma. The terminal ball supplies the same-Q zero
label only by the actual match with G: on the connected Q component through
Y* in that ball, the holomorphic restriction vanishes. Q is smooth because
critical coordinates of P are 0 or +/-i/sqrt(2), whose f values are 0 or
-1/4 and cannot sum to 1. This endpoint mechanism does NOT prove that its
terminal ball or its Q component escapes the COMPLETE old zero atlas.

## 4. What the collar inequality does and does not say

At Z_lambda, a push Z_lambda+i theta t with 0<=theta<b has

 q(Y*,Z_lambda+i theta t)=(b-h_lambda)^2-(b-theta)^2.

Re q>0 requires theta>h_lambda. Since f'<=6 on the relevant positive real
coordinate interval, h_lambda>=(m-lambda)/6=4sqrt(3)rho_lambda. Thus that
specific positive-real-kernel graph cannot be paid just by the stated
rho_lambda collar. This is NOT an obstruction to negative-q paired surgery,
NOT an unpayable root edge, and NOT a maximal-domain statement. The one
targeted source repair used above is the actual compact old leaf neighborhood,
which pays the whole small off-axis patch through (3), not an invented field.

## 5. Extension attempt along the original gamma: the FULL source patch

For the unchanged C!=0 branch, let B in [b,b+2R_g], x(B)=u(B)+i w(B),
zeta(B)=u(B)-r, T_B=sqrt(B^2+w(B)^2), e_B=(w(B)nu+B t)/T_B,
and X_B=A+zeta(B)nu. The same proposed family is

 d_B(Z)=|X_B-Z|,
 theta_B(Z)=((T_B-d_B)+sqrt((T_B-d_B)^2+e^2))/2,
 V_B(Z)=Z+i theta_B(Z)e_B.                          (9)

First guard: X_B must stay outside W with a positive distance along the
actual interval. Second guard: every source V_B(W), and the swept shell
between neighboring B values, must have matching paid full-field charts.
Neither guard has been proved through B_dagger. Formula (9) is an actual
attempt, not a definition that assumes these guards.

For Z=A+h nu+xi t+eta l, its exact old null coordinates are

 a_src=h+theta_B B/T_B+i(theta_B w/T_B-xi),
 b_src=h-theta_B B/T_B+i(theta_B w/T_B+xi), s_src=eta. (10)

T pays precisely h>theta_B B/T_B here (with positive Re a). For the
unsmoothed threshold theta0_B=(T_B-d_B)_+, the possible non-T patch with
0<h<B satisfies the EXACT transverse disk bound

 xi^2+eta^2 <= D(h,B),
 D(h,B)=T_B^2(1-h/B)^2-(zeta(B)-h)^2.              (11)

The soft push enlarges this patch; it is not omitted. At B=b, D(h,b)=0.
Let D_x=4(r+b)^3+2(r+b) and k=1-Re x'(b)=H'(b)/D_x>0. Then for fixed h,

 D(h,b+s)=2(b-h)k s+O(s^2),
 Im x'(b)=8b^2 C/D_x.                             (12)

Thus the full troublesome transverse patch generally has order sqrt(s),
while the real negative-b layer has order s. An axial germ alone cannot
pay (11). For each unchanged actual leaf chart with transverse center
epsilon_leaf and radius r'_leaf, the required test is

 |a_src-a_chart domain| interpreted as actual base-domain membership,
 (h-theta_B B/T_B-epsilon_leaf)^2
       +(theta_B w/T_B+xi)^2+eta^2 < (r'_leaf)^2.   (13)

The phrase in the first line means a_src belongs to that chart's actual
open a-base; it is not a scalar distance formula. All of (13), on the full
patch (11) enlarged by the soft push, must hold with a compact margin, or
other original A0/A1/G/015 charts must cover it with proved matching labels.
At s=0 this follows from section 1. Compactness gives some positive interval
after b, and the existing G already covers a positive such interval. It
does NOT supply the required interval of length 2R_g. One may not choose
a larger epsilon_leaf or a new transverse width to enforce (13).

This is the first unpaid SOURCE-COVER implication in the proposed extension:
the explicit full set (9) and its needed homotopies through B_dagger have
not been placed in the unchanged paid atlas. An axial failure of (13) would
not prove that the full old atlas fails; A0's whole disks, A1's original F,
G, 015 and every actual leaf chart remain available. No impossibility or
useful arrival is inferred from the present absence of this cover.

There is also an exact A0 exclusion test for a SUBSET of this full source
patch. It prevents paying the entire patch by T/A0 merely because its real
projections lie on a physical wall. Set xi=-w(B)h/B and choose real (h,eta)
on either actual wall

 Z=A+h nu-(w(B)h/B)t+eta l,  P(Z)=-mu.             (19)

Then e_B.(A-Z)=0. The source V_B(Z)'s real characteristic disk contains A
exactly when

        theta_B(Z)^2 >= h^2 T_B^2/B^2+eta^2.       (20)

Whenever (20) holds, V_B(Z) is outside A0, since A is in closure(D).
No assertion about a whole characteristic circle would suffice here; (20)
tests an actual point of the closed DISK. For the hard threshold and eta=0,
the equivalent squared condition (when T_B-h T_B/B>0) is

 E(h,B)=T_B^2-zeta(B)^2+2h(zeta(B)-T_B^2/B)>=0.    (21)

At B=b, E=0 and partial_B E=2(b-h)k>0. The positive wall intersection
h=h_mu(B), eta=0, exists smoothly for B close to b by the nonzero radial
derivative at (2); h_mu(b)=h_mu. Thus (20) holds strictly there for small
positive B-b, even before smoothing. This particular source point cannot
be paid by A0. Its exact coordinates simplify, with d_neg=theta_B B/T_B-h,
to

 b_src=-d_neg+i(w/B)d_neg,
 a_src=2h+d_neg+i(w/B)(2h+d_neg).                 (22)

The entire neighboring patch still requires (13), not just (22). For
example, the exact G test on the full source graph is

 |V_B(Z)-Y*|^2=(h-b)^2+xi^2+eta^2
                    +(theta_B B/T_B-b)^2+(theta_B w/T_B)^2<R_g^2.
                                                               (23)

A1 must be tested against its unchanged F,d1 by the minimization formula
in DEPENDENCIES; 015 and the other leaf charts retain their actual labels.
Equations (19)-(23) establish a real obstruction to ONE proposed A0 payment
of explicit sources, not to the paid-atlas union or to another source chain.

## 5A. Frozen endpoint graph: an actual off-axis kernel incidence

The coordinator's COMOVING_GRAPH_002 has been read and checked against
sections 1–3. Its suggested fixed-graph test is useful because it avoids
assuming that the updated source family (9) is already paid. Freeze
C_mu=F_1(Gamma_mu), so theta_e depends only on the original real Z. On the
ORIGINAL gamma, its exact kernel is

 q=(zeta-h)^2-w^2+xi^2+eta^2-(B-theta_e)^2
                       +2i[(zeta-h)w-xi(B-theta_e)].          (25)

An actual zero occurs on this fixed surface for sufficiently small e. This
is a mechanism-specific calculation, not an obstruction to moving sources.
Let h_mu(w) be the positive solution near h_mu of

 P(A+h_mu(w)nu+w t)=-mu,

which exists since partial_h P=4(r+h_mu)^3+2(r+h_mu)>0 at w=0. Put
Z_mu(B)=A+h_mu(w(B))nu+w(B)t. This is a REAL point of the entire actual
Gamma_mu, not a freely chosen density point. Define E=e^2 and

 F_mu(B,E)=B-zeta(B)+h_mu(w(B))-theta_sqrt(E)(Z_mu(B)).

Near (b,0), b-|X*-Z_mu(b)|=h_mu>0, so the softplus is real analytic in
(B,E), including E=0. Direct differentiation gives

 F_mu(b,0)=0,
 partial_B F_mu(b,0)=k=1-Re x'(b)>0,
 partial_E F_mu(b,0)=-1/(4h_mu).

The positive derivative proves a unique real local zero B_mu(E) and

 B_mu(E)=b+E/(4h_mu k)+O(E^2)>b.                 (26)

For a sufficiently small admitted e, this is inside (b,b+2R_g). At that
point xi=w, eta=0 and B-theta_e=zeta-h_mu(w), so BOTH the real and the
imaginary parts in (25) vanish exactly. Equivalently source b_N equals
target b_N, while their a coordinates differ. For C!=0, w'(b)=8b^2 C/D_x
is nonzero; hence this is an off-axis real source for small e>0.

Thus the frozen endpoint graph cannot supply a uniform nonzero-|q| margin
all the way to Y_dagger. Formula (26) constructs an incidence; it does not
claim to locate the first one among all off-axis sources. Define the actual
first incidence by the minimum of B over the compact full-wall zero set
up to this witnessed event. It exists and is >b, since (5) pays the start.
All earlier or simultaneous roots remain part of that set. The exact
candidate repair is the updated whole-source graph (9) or a retained-bank
surgery, with the unchanged source margins; the unpaid full interval
coverage in section 5 is not resolved by this local calculation. No root
sign reset is allowed at (26), and no C!=0 conclusion is assigned to C=0.

## 5B. Pay that local crossing by a full co-moving contour, not a root reset

The normal calculation in COORDINATOR_GRAPH_NORMAL_003 is correct. If
g=grad theta_e, a=|g|<1, v=n.t, z=n.g and omega=t.g, the cofactor is
N=(1+i omega)n-i v g and

 Re(N.N)=1-[(omega-vz)^2+v^2(|g|^2-z^2)]>=1-|g_T|^2>0.     (27)

Indeed omega-vz=t_T.g_T and |t_T|^2+v^2=1. The imaginary part is
2(omega-vz). Thus q=0 has a nonzero complex tangential derivative on
the complexified graph unless source equals target. This is a local
statement; it gives no automatic global contour or source values.

There is a sharper calculation for the actual forcing, without an e^-2
inverse estimate. On the hard-threshold cut with xi=0 and d<b, theta0=b-d.
For a tangent vector L to a real level with t.L=1,

 D_Z q(Y*,F_0 Z)[L]=-2i d,
 partial_B q(Y(B),F_0 Z)|_(B=b)=2[(b-h)x'(b)-d].             (28)

The tangential correction velocity solving dq/dB=0 is therefore
[((b-h)x'(b)-d)/(i d)]L. Its scalar magnitude is <=|x'(b)|+1.
Such L exists uniformly on the compact xi=0 cut: take
L=(t-(n.t)n)/(1-(n.t)^2). If d_A is the distance from A to the inner
level and R_A=max_W|Z-A|, convexity gives n.(Z-A)>=d_A on every shell
level, and xi=0 gives sqrt(1-(n.t)^2)>=d_A/R_A. Hence |L|<=R_A/d_A.
This bound does not deteriorate as e decreases. At the axial point the
velocity coefficient is exactly w'(b)+i(1-u'(b)). A claimed unavoidable
e^-2 transport cost is therefore unjustified. Formula (28) alone is not
a global integration theorem, particularly near the softplus transition.

A completely explicit local contour history pays the incidence (26) without
having to claim such a global theorem. Keep the whole endpoint graph F_1
and translate it by the actual target displacement:

 D(B)=Y(B)-Y*,
 V^tr_B(Z)=F_1(Z)+D(B),   Z in W.                          (29)

This is a continuation of the same graph/compact-leaf repair. It introduces
no new density, no new target path, and no independent source assumption.
Choose s0 in (0,2R_g] so that the original x branch is defined on
[b,b+s0], and let M=1+max_[b,b+s0]|Y'(B)|. Set

 s_tr=min(s0,mu_src/(4M))>0.

Then the ENTIRE image V^tr_B(W), including every off-axis face, stays within
mu_src/4 of the already paid endpoint graph for b<=B<=b+s_tr. It has the
same original field labels with positive margin. At every center there is
the EXACT cancellation

 q(Y(B),V^tr_B(Z))=q(Y*,F_1(Z)),                            (30)

so its initial root is retained exactly, including its value at these
centers. Take the same small positive ball radius as section 3, and a finite
mesh with target displacement on each mesh interval <rho/4. On adjacent
fixed-target overlaps, translation of the entire wall and shell has the
same k0/2 kernel margin as before. Its boundary is again (6)-(7), all sides
cancel on the cover, and accumulated Delta remains the actual zero chain.
The compact two-term integrals therefore give matching full Helmholtz germs
on the WHOLE balls. These centers lie on the original gamma, so their Q
overlaps propagate the original zero label from G, with the original x root.

Because s_tr is independent of sufficiently small e and (26) is O(e^2),
e can be chosen within the already allowed cap bound so that B_mu(e^2)
is below b+s_tr/2 for both walls. Thus (29) actually passes the frozen-graph
incidences with a complete source history and no omitted compensation.
This is a positive local repair of a concrete kernel event, not a no-go.

The useful-target question remains separate. Extending (29) to ALL of
[b,b+2R_g] requires its exact full source image to remain paid; the small
uniform-clearance argument does not establish that. Its exact coordinates
for the unchanged leaf tests are

 a_src=h+theta_e+zeta+B-2b+i(w-xi),
 b_src=h-theta_e+zeta-B+i(w+xi),  s_src=eta.                  (31)

In the active hard-threshold region, write D_b=B-zeta(B), delta=theta_e-theta0.
For h<b the possible non-T patch is exactly bounded by

 xi^2+eta^2<=2(b-h)(D_b+delta)+(D_b+delta)^2,                 (32)

provided b-h+D_b+delta>=0; otherwise that patch is empty. Thus the same
FULL transverse patch, rather than an axial contour alone, must be checked
against the original leaf radii, original base domains and the other old
charts. The explicit paid interval s_tr is not claimed to reach 2R_g, nor
to leave the complete old zero atlas. Its newly constructed field is not
used as a source for itself. The exact full-interval source-cover test
(31)-(32) is a concrete remaining continuation calculation.

## 6. A different attack: negative banks and the actual primitive edge

The source primitive of E146-04, read in full, applies near the complete
negative-cut part of W at Y*. There h>0, so its single coordinate
B_src=b_N never vanishes. With a0=2b, q=b_N(a-a0)+s^2, source root R^2=q,
E(q,b_N,s)=U_sigma(a0+(q-s^2)/b_N,b_N,s), J0=1/(2i), and
alpha=(s/b_N)db_N-ds, the EXACT two-term identity is

 eta=d beta+H,
 beta=-J0 E exp(sigma i kappa R) alpha/(2pi R),
 H=J0 exp(sigma i kappa R)/(2pi)
   {dR wedge[(E_s/b_N)db_N+4E_q alpha]
                   +(2R E_q-sigma i kappa E)/b_N db_N wedge ds}.
                                                               (14)

H is holomorphic at R=0 and closed; beta is not. On opposite banks,

 beta_+-beta_-=-J0 E cos(kappa R) alpha/(pi R).       (15)

This keeps U_sigma fixed. It is not replacement by the opposite physical
phase. On a real wall arc Z(s)=A+h(s)nu+s l inside the negative disk,
write L(s)=sqrt(2b h-h^2-s^2)>0 and take R_+=iL, R_-=-iL. Then

 (beta_+-beta_-)|arc
   = U_sigma(Z(s)) cosh(kappa L(s))/(2pi L(s))
                                (s h'(s)/h(s)-1) ds.            (16)

This is an actual known-source primitive period. On Gamma_lambda it is
not known to vanish. On Gamma0 the beta contribution vanishes because
U_sigma=0, but the remaining H integrals and endpoint sides do not thereby
vanish. Where h is not a graph of s, use the coordinate-free one-form
U cosh(kappa L)/(2pi L) ((s/h)dh-ds); no vertical arc is deleted.

The complete cut equations for either wall at this endpoint are

 P(A+h nu+xi t+s l)=-mu, xi=0,
                         (b-h)^2+s^2<=b^2.                    (17)

Every component of (17) is retained, including closed components with no
endpoints. Its endpoint circle has rational parameter
h=2b/(1+z^2), s=2bz/(1+z^2). Multiplying P+mu by (1+z^2)^4 gives a real
polynomial of degree <=8; its leading coefficient P(A)+mu is negative,
so it is not zero. The omitted circle point is A, strictly inside the level,
and is not an endpoint. Roots with all multiplicities are retained.

For a truncated planar shell region

 R_e={A+h nu+s l in W: q=-L^2<=-e^2},

take its TWO actual lifted banks R_e^+ - R_e^-. Their boundary contains
the inner and outer wall bank arcs AND every q=-e^2 edge with their induced
orientations. On every such chain the exact compensation formula is

 integral_(R_e^+-R_e^-) eta
   = integral_boundary(beta_+-beta_-)
                            +integral_(R_e^+-R_e^-) H.         (18)

The wall terms in (18) include (16). The q=-e^2 edges still require actual
root-connecting surfaces. Identifying their projections is invalid. A
half-turn R=e exp(i phi), phi from pi/2 to 3pi/2, at fixed (b_N,s), moves
a=a0+(R^2-s^2)/b_N and supplies one explicit candidate connector. Its
source displacement is at most 2e^2/min h near a compact cut edge, so for
small e its values are paid in T. Its entire orientation and endpoint
attachments to BOTH wall banks must be retained. At transverse wall
endpoints these attachments leave lifted wall edges, and at multiple roots
there is no license to replace them by a transverse endpoint disk.

Equation (18) is a concrete paired-bank compensation attempt, not a closed
cycle claim. In particular neither the limit e->0 nor cancellation of all
connector-to-wall edges has been proved here. The first outstanding edge in
this alternative is the pair of lifted inner-wall edges at q=-e^2 joining
the half-turn connector to the two retained Gamma_lambda banks. Its known
primitive contribution is (15)-(16), not an unspecified zero or free cap
density. Completing that edge in T alone would fall under the EXACT old
relative-period restriction in E146-04; using a non-T leaf face must be
calculated, not excluded. This attack has not been promoted to a no-go.

## 7. Dependency and scope boundary

Update after review_001 freeze: the local wall attachment left open in
section 6 is now paid for all endpoints in
DERIVATION_002_COMPLETE_BANK_BOUNDARY_AND_CARRYING_CAP.md, section 1.
Its section 2 gives the complete finite truncated bank boundary, including
all closed components, as an explicit three-chain boundary in T. Its
section 3 retains the actual non-T carrying compensation Xi with period
-U_sigma^G. These are now accepted exactly as frozen in review_002 A-D;
they do not change review_001 or close the main target.
The first physical arrow is transport of that full carrying class through
the original target interval, not the now-paid local connector attachment.

The physical two-wall Green calibration, holomorphic Helmholtz source fields,
and the original endpoint/leaf charts are the named native inputs. Their
actual consumed proofs and reading scopes are in DEPENDENCIES.md. No residue,
Picard–Lefschetz, domain-filling, or scattering theorem from an unread paper
is used. The calculations above use elementary differentiation, compactness,
Stokes on chains with a nonzero root, and the displayed exact primitive.

Sections 1–3 provide the independently reviewed endpoint mechanism with a complete
finite source history and zero accumulated compensation for its specific
whole-wall homotopy. Section 5B is accepted only on its paid short interval.
The remaining whole-interval parts of sections 5–6 are incomplete attempts
on the original target. They establish neither novelty against the complete
old zero atlas, nor arrival at Y_dagger, nor an original-pair contradiction.

Closeout continuation: complete D003-D006 follow-ons are included in the
working blueprint. D005 records the failed finite-range comparison; D006
records the hard-graph full source set and exact retained charge, including
the pending central attachment and corrected parabolic seam. They remain
AUTHOR_RESEARCH; see RESULT.md for the single first unpaid main arrow.
