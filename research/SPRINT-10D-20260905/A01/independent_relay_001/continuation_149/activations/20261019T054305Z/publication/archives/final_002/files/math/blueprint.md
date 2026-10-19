# C149 working blueprint — CHECKPOINT; main target UNPROVED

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

# Complete truncated-bank boundary and the actual retained carrying cap

SCOPED NATIVE CORRECT exactly as embedded in review_002 A-C. This was
after freezing review_001 and is not part of that earlier packet. This is
the same source history and the same one compact-leaf repair. It resolves
the local endpoint attachment previously left open in working PROOF 6 and
exhibits the remaining non-T compensation as an actual closed chain.

In sections 1–2, e is a seam truncation parameter, independent of the cap
parameter epsilon_cap and of every fixed epsilon_j in the old leaf charts.
Section 3 uses the original graph with its admitted small epsilon_cap.

## 1. Every local wall attachment is paid, including multiple real roots

The complete COORDINATOR_WALL_EDGE_RETRACTION_004 was read and checked.
For a real incidence on either Gamma_mu at Y*, write Z=A+h nu+xi t+s l.
Then xi=0 and 2bh=|Z-A|^2, hence h>0 because A lies strictly inside both
level bodies. The rational circle polynomial in PROOF (17) is nonzero and
has degree at most eight. Thus the incidence sets are finite, with every
multiple root retained, and have a uniform strictly positive T clearance.

The covectors dq and dP are complex independent there. Dependence would
give Y*-Z=c grad P(Z); the gradient is real nonzero, so q=0 implies c=0,
contrary to Im Y*=b t!=0. Choose one coordinate linear form L=v_j with
det D(q,P,L)!=0. This is possible since the two gradients are independent.
It gives a holomorphic inverse Psi_mu(q,p,L), p=P+mu, on a sufficiently
small polydisk whose image closure lies in the already paid T chart.
For completeness, the local inverse follows by normalizing the invertible
Jacobian to the identity and solving v=w-(F(v)-v) on a small closed complex
ball where the derivative of F-identity has norm <1/2. The contraction
iterates converge uniformly for w in a smaller ball, giving a holomorphic
inverse. All maps here are the actual polynomial q,P and linear L; no
unproved source field is inserted in this coordinate construction.

Choose a small fixed e>0 so the seam q=-e^2 on the real plane section is
regular. This is possible without deleting any original q=0 degeneracy.
The plane section is a smooth compact real-analytic strictly convex oval:
its plane contains the interior point A, so a normal parallel to the plane
normal cannot occur on the zero-height section. q restricted to this oval
is nonconstant. If constant, the oval would be a whole circle centered at
X*, and the circular-section coefficient calculation in coordinator 001
would force X*=0, whereas its first coordinate r+b>0. A nonzero real-analytic
derivative on a compact oval has finitely many zeros. Avoid their finitely
many q values when choosing e. As e tends to zero, every new seam endpoint
approaches an original incidence, so finitely many of the above charts
cover ALL endpoints for sufficiently small e. Original tangencies and
multiple roots have not been replaced by a generic-input assumption.

At each real seam endpoint v_e, fix its real b_N=h_e>0 and s=s_e and use
the existing half-turn curve

 r=e exp(i phi), a=2b+(r^2-s_e^2)/h_e,
                  pi/2<=phi<=3pi/2.                       (E1)

At both ends its projection is v_e, but the roots are opposite. Write
this curve in its actual coordinates as (q_phi,p_phi,L_phi). The full
two-patch

 E_mu(phi,tau)=Psi_mu(q_phi,(1-tau)p_phi,L_phi), 0<=tau<=1,  (E2)

preserves q=r^2 EXACTLY. Its tau=1 edge lies on the actual complexified
wall P=-mu; its phi-end edges are constant because p_phi=0 there. Hence
its oriented boundary is exactly the connector minus the true wall curve,
up to the chosen overall orientation. It closes that connector-to-wall
attachment on the ROOT cover, not just in projection. All actual U_sigma
values and derivatives are those of T. On each compact patch |q|=e^2;
freezing the source patch, a target ball of radius less than
min(1,e^2/[16(M+1)]) gives a strict nonzero root margin by the near-one
ratio construction, where M=max|Y*-v| on that patch. Take the minimum
over the finite collection. This pays whole open target windows.

The integral of an OPEN E_mu is not set to zero. Its actual contribution is
integral_boundary E_mu beta+integral_E_mu H using PROOF (14). On the outer
wall curve U_sigma=0 on its original complex Q germ, so its beta value term
vanishes there; H and full normal data remain. On the inner wall beta is
generally nonzero. These terms must be attached with their real orientations.
Closed negative-cut components have no such endpoint attachments and remain
in their entirety. No tube on an unexamined component is silently discarded.

## 2. A global half-turn three-chain pays the WHOLE truncated bank boundary

Here the candidate half-turn can be written over the entire real planar
shell, rather than just at individual endpoints. Let

 R_e={A+h nu+s l in W: L(h,s)^2=2bh-h^2-s^2>=e^2}.

It is a compact oriented planar two-chain with all its actual boundary
components, including closed wall components. All its points have h>0,
uniformly by compactness. Define the explicit three-chain on the root cover

 K_e(phi,h,s):
   r=L(h,s) exp(i phi), b_N=h, s=s,
   a=2b+(r^2-s^2)/h,       pi/2<=phi<=3pi/2.                 (E3)

At phi=pi/2 and 3pi/2 its projections are the original real R_e, on the
two different banks. At every intermediate phi,

 Re a=h+L^2(1+cos(2phi))/h>=h>0,
 Re b_N=h>0, Im s=0.                                      (E4)

Thus the ENTIRE K_e stays in the ACTUAL T; this is stronger than a small
endpoint displacement argument. Its root never vanishes: |q|=L^2>=e^2.
All sources, including those far from the small collar, have the SAME
previously proved physical T field. The image is compact and smooth on
each face, with finite mass; the positive h and L lower bounds control
every denominator and derivative. Corners use their ordinary chain
orientations. No new geometric source field is assumed.

Let T_e(C) denote the induced half-turn tube over an oriented boundary curve
C of R_e, with the SAME formula (E3). With product orientation dphi wedge
orientation(R_e), the exact lifted boundary is

 partial K_e=R_e^- -R_e^+ -T_e(partial R_e).

Consequently the actually CLOSED lifted two-cycle

 Z_e=R_e^+-R_e^-+T_e(partial R_e)=-partial K_e              (E5)

has exactly zero complete Green period, by Stokes OFF q=0. Its tube term
includes EVERY inner-wall arc, outer-wall arc, q=-e^2 seam curve, and closed
boundary component. At a corner the two tube endpoint curves cancel because
they are the same (E3) with opposite induced orientations and the same root.
The bank/wall primitive charge (16) is compensated by these actual tubes,
not removed. In particular an individual bank or tube need not have zero
period. Formula (E5) proves the complete finite truncated relation.

If a complex-wall endpoint attachment is needed, insert all patches (E2)
with their paired orientations and retain their beta/H integrals. This is
an explicit change of the boundary presentation, not a claim that those
open patches vanish. For fixed e, compactness and the displayed q margin
give one positive full target ball for (E3)-(E5). No limit e->0, no crossing
of the meromorphic primitive pole, and no finite target-history theorem
through B_dagger follows from this truncated identity.

This actual global bank-cycle closure is consistent with the old C146
zero-period theorem for closed T cycles. It is not the original p-U class.

## 3. Identify the non-T carrying compensation as an ACTUAL chain

Use the inner wall first. Let d_A=dist(A,Gamma_lambda)>0 and choose
0<h_c<d_A^2/(4b). Choose a real sphere S_R centered at A enclosing K,
with R>2b and h_c below its top. Split Gamma_lambda and S_R by h=h_c;
write Gamma^-,Gamma^+,S_R^-,S_R^+ and let A_h be the real planar annulus
between Gamma_lambda and S_R at h_c, oriented by +nu. Every point outside
the inner level with h<=h_c has

 Re q(Y*,v)=|v-A|^2-2bh>=d_A^2-2bh_c>d_A^2/2.             (E6)

The real exterior region below that plane has boundary
S_R^- -Gamma^- +A_h. Its full Green identity and the original real
plane/radiation calibration give the actual cap

 C_out=S_R^+-A_h, Z_out=Gamma^-+C_out,
                         I_sigma(Z_out)=p_sigma.         (E7)

All cap sources lie in T. The whole real sphere period p follows directly
from the complete physical formula U=p-Sq_D: on the real fluid between D
and S_R, Green gives I(S_R)-S q_D=U. The initial real-open identity and
the positive sphere gap R^2-2bR carry it to Y*. Thus this use of (E7) does
not substitute an unread verdict for a radiation proof.

Now take the ACTUAL graph Gamma_g=F_1(Gamma_lambda) of PROOF 1-3. On the
left part h<=h_c, (E6) also implies d>b by a uniform gap. Hence theta0=0
there and theta_epsilon_cap tends uniformly to zero. For a sufficiently small
admitted epsilon_cap, the fixed-target sweep J^- of Gamma^- from identity to F_1 stays in the
paid A0 real collar and retains a positive kernel margin. Let S_side be its
complete rim sweep over partial Gamma^-, with the product orientation, so

 partial J^-=F_1(Gamma^-)-Gamma^- -S_side.

S_side lies in T for sufficiently small epsilon_cap, since h=h_c>0 and theta_epsilon_cap<h_c.
Define the ACTUAL new cap and closed compensation

 C_g=F_1(Gamma^+)+S_side,
 Xi=C_g-C_out,
 Gamma_g=Z_out+Xi+partial J^-.                            (E8)

All sources and roots on C_g come from the completed graph or this explicit
rim sweep. Its non-T portion is the precisely retained old-leaf patch
h<=theta_e; all other parts are paid T. Its lifted boundary equals that
of C_out, because both are minus partial Gamma^-. Therefore Xi is a
genuinely closed lifted cycle, with matching field labels on the boundary.
On a common strictly positive ambient target ball, (E8) gives

 I_sigma(Xi)=-U_sigma^G.                                  (E9)

The sign and nontrivial full-germ charge are now explicit. U_sigma^G is not
identically zero as an AMBIENT germ: through T and the connected physical
exterior that would contradict the coefficient-one plane plus its outgoing
(or sharp incoming) decaying scattered part. Its Q restriction is zero,
which does not eliminate this ambient Cauchy charge.

In TASK notation one may take Gamma_new=Z_out, Delta=-Xi and H=-J^-.
Then partial H=Gamma_new-Gamma_g-Delta and

 p_sigma-I_sigma(Gamma_new)+I_sigma(Delta)=U_sigma^G.       (E10)

Delta is an actual finite chain with all source values, roots and orientations,
not a difference defined by the desired identity. Equations (E8)-(E9)
calculate its period. The same construction applies to the outer wall using
the common sufficiently small h_c, and the completed graph shell gives the
actual two-wall relation. All complete Green terms remain.

## 4. First physical arrow after these payments

The local attachment of PROOF 6 is PAID by (E2). The full truncated two-bank
boundary is PAID by (E3)-(E5), with all components and beta/H charges retained.
Neither step supplies the required non-T carrying face at the useful target.
The original class has the actual representative Xi in (E8), carrying -U
as a full germ. Moving this representative, or the equivalent entire graph,
through the ORIGINAL gamma to B_dagger requires its full paid source cover
and target-window history. It cannot be replaced by Z_e or another pure-T
closed period, whose zero has just been computed with all compensation.

The live first arrow is therefore the full source-cover/finite-transport
problem for this non-T carrying class, with the unchanged compact-leaf
widths and the other complete old charts. It is not the now-resolved local
wall edge. No universal obstruction, new target novelty, or original-pair
contradiction is inferred. The review_001 bytes and theorem scope are
unchanged; the exact E1-E10 mechanism is now covered by review_002.
Subsequent full-range applications remain unreviewed.


# Original-gamma cut equations and the continuing full-bank sweep

AUTHOR_RESEARCH; outside the accepted scopes of frozen review_001 and review_002. These calculations support the
same carrying-cap transport problem. They neither replace it by a finite
contact count nor assert that a pure-T cycle carries p-U.

## 1. Exact whole-wall cut equations along the ORIGINAL path

Keep x(B)=u(B)+i w(B), zeta=u-r, T=sqrt(B^2+w^2), B in [b,b+2R_g],
with C!=0 and the original root. Use nu,t,l=nu cross t without rotating
the quartic coefficients. A real source is Z=A+h nu+xi t+eta l. The full
negative-real cut equations are exactly

 xi=w(zeta-h)/B,
 P(A+h nu+[w(zeta-h)/B]t+eta l)=-mu,
 (zeta-h)^2/B^2+eta^2/T^2<=1,                  mu=0,lambda. (G1)

This follows by setting Im q=2[(zeta-h)w-B xi]=0, then substituting in
Re q. No axial source substitution, root deletion or transverse assumption
is made. The incidence circle is parametrized by

 h=zeta+B cos theta, xi=-w cos theta, eta=T sin theta.      (G2)

In original Cartesian coordinates this is
(u+B cos theta, alpha-w t2 cos theta-T t3 sin theta,
 beta-w t3 cos theta+T t2 sin theta). In particular no orthogonal
invariance of P has been used.

Set z=tan(theta/2), c=(1-z^2)/(1+z^2), s=2z/(1+z^2). The ACTUAL polynomial

 F_mu(B,z)=(1+z^2)^4 [f(u+B c)
  +f(alpha-w t2 c-T t3 s)+f(beta-w t3 c+T t2 s)-1+mu]       (G3)

has degree at most eight. Its leading coefficient is
P(u-B,alpha+w t2,beta+w t3)+mu. At B=b this is P(A)+mu<0;
it is not an identically zero algebraic function. At its zeros the missing
theta=pi point is explicitly retained in the second projective coordinate
chart. The polynomial itself never vanishes identically at an actual B:
the completely checked circular-section argument forces a zero-center
diagonal circle, whose value at a Q target is positive, not -mu. The same
argument works for mu=0. Multiplicity remains part of F_mu, not suppressed.

## 2. Finite parameter subdivision without a generic-input assumption

The coefficients of (G3) are real analytic algebraic functions on a
neighborhood of this compact B interval. This follows directly from the
original root formula, which has no root singularity there, and T>0.
Consider their field K over R(B); it is a finite algebraic extension.
Factor F_mu over K into pairwise coprime square-free factors with their
integer multiplicities. This is polynomial factorization in characteristic
zero; permanent repeated factors are retained with their multiplicity.

Every nonzero algebraic coefficient function has only finitely many zeros
or poles on this interval. To see the zero assertion without invoking a
stratification theorem, take its minimal polynomial over R(B). For a
nonzero function its constant coefficient is a nonzero rational function,
since otherwise the polynomial has a factor equal to the unknown variable.
At an analytic zero, away from the finitely many denominator exceptions,
that nonzero constant coefficient must vanish. A rational function has
finitely many zeros. Apply the same argument to the reciprocal for poles.

The square-free factors have nonzero discriminants and pairwise nonzero
resultants in K. This fact can equally be expressed by the finite Euclidean
algorithm: a square-free factor and its derivative, and any two distinct
factors, have polynomial combinations equal to 1 over K. Clear their
finitely many denominators. Except at zeros of these nonzero algebraic
coefficients, the specialized factors remain coprime and have simple roots.
Also remove the finitely many leading-coefficient and denominator zeros.
The resulting exceptional parameter set is finite. On every complementary
interval ordinary implicit differentiation gives analytic simple roots of
each square-free factor; their original multiplicities remain attached.
Complex-conjugate roots cannot become real without meeting, which would
be one of the removed events. Projective infinity is covered by the second
chart, so a root escaping that affine coordinate is not discarded.

Thus the actual endpoint data admit a finite subdivision with all repeated
roots and all collision parameters retained. This is a finiteness argument,
not an evaluated list of numerical parameters for an unspecified D. It is
not the desired source-chain theorem.

For completeness, the real plane section in (G1) is empty, a tangent point,
or one smooth strictly convex analytic oval, because P is strictly convex.
Possible changes of this section are also finite here. For each unit
direction n(B)=Im Y(B)/T, the maximum and minimum of n.Z on either compact
strictly convex level occur at unique points. Their analytic dependence
follows from the equations P=-mu and grad P parallel n: the Hessian is
positive on the tangent plane, so their bordered Jacobian is invertible.
Here is an elementary algebraicity check for those support values. With
lambda_n>0, each coordinate solves the cubic
4Z_j^3+2Z_j=lambda_n n_j for the maximum (use -n for the minimum). Thus
Z_j is algebraic over K(lambda_n). On the real branch, P(Z(lambda_n))+mu
is strictly increasing from -1+mu to infinity: differentiating gives
lambda_n times a positive quadratic form of the inverse positive Hessian.
It is therefore not identically zero as an algebraic function. Its minimal
polynomial has a nonzero constant coefficient in K(lambda_n). At the
support point P+mu=0, clearing denominators gives a nonzero polynomial
equation for lambda_n over K; specialization exceptions are among finitely
many nonzero coefficient zeros. Consequently lambda_n, Z and n.Z are
algebraic over K on this analytic branch. No general stratification or
global contour theorem is being imported. At B=b the cutting plane contains
the interior point A, hence neither support margin is zero. Those analytic
algebraic margins have only finitely many zeros by the preceding argument.
Between these events the oval persists. The finitely many (G3) incidences
then divide it into the entire negative-cut arcs. A wholly negative oval
with NO endpoints is retained as a closed cut component. Tangent point
sections and isolated multiple-root contacts are retained separately.

## 3. Exact source clearance of the continuing half-turn sweep

The explicit bank sweep (E3) also has a formula for the ACTUAL Y(B), not
just the endpoint. In old null coordinates write

 A_t=x(B)-r+B, B_t=x(B)-r-B,
 q=(a-A_t)(b_N-B_t)+s^2.

On a real negative-cut source (G1), put L^2=-q>=e^2 and

 H=h+B-zeta,  J=xi-w=-w H/B,
 b_N=h+i xi, s=eta,
 r=L exp(i phi), a=A_t+(r^2-eta^2)/(b_N-B_t).              (G4)

Whenever H>0 this has no denominator zero. Its endpoints are the two
actual real-source banks. The full roots are the displayed r, so |q|>=e^2.
Since s is real, the exact minimum of its T inequality over the entire
half-turn is determined by

 min_phi Re a
   =h+L^2(H-|H+iJ|)/|H+iJ|^2
   =h-L^2 B(T-B)/(H T^2).                                (G5)

Indeed the minimum of Re[(1+exp(2i phi))/(H+iJ)] over a full q turn is
(H-|H+iJ|)/|H+iJ|^2. With J=-wH/B this gives the last expression. Therefore
the WHOLE tube and its three-chain lie in the ACTUAL paid T precisely when

 h>0 and h-L^2 B(T-B)/(H T^2)>0,                          (G6)

under H>0. At B=b, w=0 and this reduces to h>0, recovering (E4).
The adverse term in (G5) is quadratic in w near the endpoint; it is not
an e^-2 forcing penalty. Compactness gives a positive initial interval
where every required bank and tube has this actual T clearance. All inner,
outer, seam and closed-component boundary terms obey the same product
boundary identity (E5). Finite target windows follow from their actual
compact q and source margins. No assertion that (G6) holds through B_dagger
has been made: if the real cut reaches h<=0, T alone no longer pays it,
and the OTHER old charts must actually cover the relevant source faces.

This continues the computed zero-charge bank completion where its genuine
source test holds. It cannot replace the non-T Xi of (E8)-(E10), whose
full period is -U. The carrying task is still to move Xi or the equivalent
whole graph through the full original interval, preserving all chart and
root labels. The finite cuts and local wall retractions do not pay that
remaining non-T source face or establish target novelty.


# Full original-atlas test of the retained carrying face

AUTHOR_RESEARCH, after review_002 freeze. This is the continuing calculation
on the SAME Xi/effective graph and the same ONE compact-leaf repair. It is
not a new conditional carrying theorem or a claim that all possible source
histories fail. The full finite-range cover quantified below is unproved.

## 1. The actual face; exact A0 disk test, not just a tube test

Keep the original graph theta=theta_epsilon(Z), Z=A+h nu+xi t+eta l in W.
For the original Y(B) put zeta=Re x(B)-r, w=Im x(B), and define

 H=h+zeta-b, T_c=theta+B-b>0,
 v_B(Z)=F_1(Z)+Y(B)-Y*
       =A+H nu+xi t+eta l+i(w nu+T_c t).                  (F1)

No symbol here changes the old t or rotates the quartic. For Xi it is the
right graph face h>=h_c that carries the non-T source data. The entire W
image is also required for the two-wall shell and its swept side history.
The non-T condition is exactly H<=T_c (not a universal q condition).
The full null coordinates are

 a=H+T_c+i(w-xi), b_N=H-T_c+i(w+xi), s=eta.               (F2)

There is an explicit subset of this face for which A0 payment is FALSE,
not merely unestablished. Since A is in Dbar, the source's real closed
characteristic disk contains A exactly when

 wH+T_c xi=0,
 H^2+xi^2+eta^2<=w^2+T_c^2.                             (F3)

Together with the actual source constraint -lambda<=P(Z)<=0 (or P=-mu
on a wall), these are equations/inequalities on the ENTIRE source image.
They do not select a freely chosen density point. Because T_c>0, (F3)
is equivalently

 xi=-wH/T_c,
 eta^2<=(T_c^2-H^2)(1+w^2/T_c^2).                       (F4)

Every point satisfying (F3) is outside A0, including equality: A0 requires
the whole CLOSED disk to avoid Dbar. A source whose disk merely meets the
interior of D without containing A might also be outside A0; (F3) is a
certified subset, not a characterization of all A0 failures. No inference
about the target's A0 membership is made from this source calculation.

The two equalities P=-mu and wH+T_c xi=0 have an actual solution branch
(h,xi) near (h_mu,0) at B=b, eta=0. Indeed their Jacobian determinant
with respect to (h,xi) there is P_h(A+h_mu nu)*theta(h_mu,0,0)>0.
It stays an actual real wall branch by the implicit function theorem.
At b, theta(h_mu,0,0)>h_mu, so (F4) is strict at eta=0. Thus this is a
nonempty actual source family, not an empty formal test. No continuation
of this particular parametrization to B_dagger is assumed; if it turns
or splits, the full set (F3) still retains every point and component.

## 2. Exact remaining old-chart inequalities on this face

On (F4), write d_-=T_c-H>=0. Then

 b_N=-d_-+i(w/T_c)d_-,
 a=(H+T_c)(1+i w/T_c), s=eta.                           (F5)

For an ORIGINAL leaf chart j, its exact necessary and sufficient coordinate
membership tests are

 (H+T_c)(1+i w/T_c) in O_j,
 (d_-+epsilon_j)^2+(w/T_c)^2 d_-^2+eta^2<(r'_j)^2.       (F6)

All epsilon_j,r'_j,O_j remain fixed. In particular any such payment needs
d_-<r'_j-epsilon_j AND eta^2<(r'_j)^2-epsilon_j^2.
These two necessary inequalities alone are not sufficient. With
c=w/T_c, the exact admissible negative depth, when the square root is real,
is

 d_-<[-epsilon_j+
   sqrt((1+c^2)((r'_j)^2-eta^2)-c^2 epsilon_j^2)]/(1+c^2).

The original G test on this same ACTUAL source subset is exactly

 (H-b)^2+(T_c-b)^2+w^2(1+H^2/T_c^2)+eta^2<R_g^2.        (F7)

For A1 use the original R_c,B_c,e_c,T_c_old,d1; T_c_old is unrelated to
the new abbreviation T_c in (F1). For X=Re v_B, I=Im v_B put
u=(X-R_c).e_c, r_perp=|(X-R_c)_perp|, v=I.e_c,
I_perp=I-v e_c. The exact unchanged test is

 u^2+|I_perp|^2+min_(0<=T<=B_c)
 [(v-T)^2+max(0,r_perp-min(B_c-T,B_c-T_c_old))^2]<d1^2.   (F8)

This is orthogonal projection onto the actual compact disks defining F,
then minimization in their original T range. The complete source proof
of this old chart has been read; this formula does not enlarge it.

The original 015 source pieces are contained in A0 union G by their
proved inequalities C1-C2. They remain in the atlas with their full labels.
On (F3), if (F7) also fails, no 015 piece supplies an additional coordinate
domain. At such a point the only still available named old payment is
the actual A1 test (F8) or an ORIGINAL leaf chart satisfying all of (F6),
with its proved full field label. This is a precise remaining source face.
It is not yet proved that any such point fails all of these remaining tests.

## 3. The full off-axis width is present on the A0-excluded face itself

This width can be calculated independently of an axial guess. Write
s_B=B-b and E=epsilon^2, and near a fixed h_mu put d_mu=b-h_mu>0.
For the hard threshold E=0, the actual wall/plane solution at eta=0 has
xi'(b)=-w'(b) and h'(b)=P_xi w'(b)/P_h. In d_-=theta+B-b-h-zeta+b,
the h' terms cancel, giving

 partial_B d_- at (b,E=0,eta=0)=k=1-Re x'(b)>0,
 partial_E d_-=1/(4h_mu),
 d_-=k s_B+E/(4h_mu)-eta^2/(2d_mu)
       +O(s_B^2+E^2+|eta|^3+|eta|(|s_B|+E)).              (F9)

Here the implicit wall branch exists jointly in (s_B,E,eta): the hard
threshold is analytic near this point since b-d=h_mu>0. The first
eta derivative cancels because theta0=h at xi=eta=0 and theta0_h=1.
The xi term contributes only higher order since xi=O(s_B) on the plane.
Thus arbitrary nonzero P_eta and the changing true wall height are kept.

Substitute (F9) into the disk equality in (F4). Its leading transverse
boundary is

 eta^2=[2h_mu d_mu/b]*(k s_B+E/(4h_mu))
                       +O((|s_B|+E)^(3/2)).               (F10)

For s_B>=0,E>=0 sufficiently small, there are the corresponding two local
boundary solutions and the disk-contains-A face between them. To justify
the expansion without dropping the wall motion, use eta as parameter,
solve the disk equality for s_B by its nonzero derivative 2h_mu k at the
origin, and then invert its nonzero quadratic leading coefficient on its
two sides. For fixed positive E it is a smooth perturbation of these roots.
The error order is uniform in a small nonnegative (s_B,E) quadrant; one
can equivalently express the two roots as
eta=+/-sqrt((2h_mu d_mu/b)(k s_B+E/(4h_mu)))+O(s_B+E).

Thus even this certified A0-excluded subset grows transversely like
sqrt(B-b), not merely in negative b_N depth O(B-b). Equations (F6)-(F8)
must pay that whole patch. The expansion is local and is NOT extrapolated
to B_dagger. Its exact finite-range replacement is the full set (F3).

## 4. Whole-disk clearance and the missing finite-range quantifier

For ALL sources, not just (F3), the actual real disk has the useful exact
parametrization

 D(X,I)={X+I cross u: u real, |u|<=1}.

Consequently its Hausdorff distance under (X,I)->(X',I') is at most
|X-X'|+|I-I'|. This also holds at I=0; it is not a circular-only test.
The clearance delta_D(X,I)=dist(D(X,I),Dbar) is therefore Lipschitz
with constant sqrt(2) in the Hermitian source norm. Together with the
actual physical-exterior condition on X, a strict positive clearance
pays an open A0 source ball. For example use

 c_A0(v)=min(dist(X,R^3\G_D),delta_D(X,I))/sqrt(2)

when X is in the physical exterior G_D, and zero otherwise. This is a
genuine geometric source margin, not a bound inferred from h>0 alone.
For G and A1 the respective margins are (R_g-|v-Y*|)_+ and
(d1-dist(v,F))_+. For the fixed leaf charts use the exact gauges (24).
Membership and field labels are separate: any chosen cover must lift the
source history to the actual old atlas, with proved full-field matches.
A positive coordinate margin cannot identify two historically distinct
labels for which no overlap identity is known.

For the translated effective graph, the unproved finite-range assertion
is the existence of a finite family of ORIGINAL matched source charts and
one positive clearance c_* which covers

 {v_B(Z): Z in W, b<=B<=b+2R_g}                            (F11)

with the endpoint labels and every complete swept face. Its necessary
test on the non-T carrying face (F3) is: for EVERY such actual (B,Z),
at least one of (F6),(F7),(F8) holds with a compatible label, uniformly
on a finite compact cover. No proof of this universal quantifier has been
obtained. Neither an unknown failure of (F6) nor failure of T is being
called a failure of the old atlas. A1 and the entire other old domains
remain available at their original scales.

The short-step argument does not close (F11). It supplies only
|Y(B)-Y*|<=mu_src/4 from B-b<=mu_src/(4M), M=1+max|Y'|.
At B_dagger the same displacement is at least 2R_g. Reusing this one
buffer bound through the endpoint would require mu_src>=8R_g, which
has not been proved and is not implied by mu_src>0. For example, at an
axial threshold source c_T=0 and c_R=0 (h_mu>=4sqrt(3)rho_lambda), so
the particular gauge (24) has

 mu_src<=max_j(r'_j-epsilon_j)/(8sqrt(2))
          <max_j r0_j/(32sqrt(2)).                         (F12)

This uses the original r'_j<2epsilon_j and epsilon_j<r0_j/4; it does
not change them. No large lower bound relative to R_g follows. Even if
each already reached source has some new local margin, its successive
margins could tend to zero before the fixed finite endpoint. A finite
number of contacts or pointwise local continuation does not prove a
uniform positive cover of (F11). The retained Xi charge prevents replacing
this missing non-T payment by the zero-period completed bank cycle.

The first MAIN open arrow is still (F11), or a fully constructed compensated
contour replacement with the same original p-U class and actual source
values. This file makes its actual A0-excluded face and remaining exact
chart inequalities explicit. It proves neither a first complete-atlas
failure parameter nor a new useful arrival. Complete old-zero-atlas
novelty remains a separate downstream condition.

## 5. Exact rim costs: the first leaf edge is a transverse one

The preceding tests simplify further on the ACTUAL rim of (F3), where
the source characteristic CIRCLE passes through A, so
eta^2=(T_c^2-H^2)(1+w^2/T_c^2). These points remain excluded from A0;
using this rim does not replace the full disk criterion. Put d_-=T_c-H.
Substitution into the complete leaf norm gives the exact identity

 ||(b_N-epsilon_j,s)||^2
 =epsilon_j^2+2d_-(epsilon_j+T_c+w^2/T_c).                 (F13)

Hence that rim can be paid by chart j only if its actual a coordinate is
in O_j and

 d_-<((r'_j)^2-epsilon_j^2)/
                    [2(epsilon_j+T_c+w^2/T_c)].

This is generally much stronger than the axial necessary condition
d_-<r'_j-epsilon_j. Both statements use the same unchanged chart. A
positive axial margin does not pay this full off-axis rim. No scaling
assumption on h_mu, R_g or the old widths is used in this exact identity.

The full G test on precisely the same rim becomes

 |v_B-Y*|^2=2[(T_c-b)^2+w^2+b d_-].                      (F14)

Thus whenever its right-hand side is >=R_g^2, neither G nor any 015
piece outside A0 pays that rim point. Its remaining source payment is
the ORIGINAL A1 minimization (F8) or a leaf satisfying (F13) and its
actual base-domain and branch-label conditions. We have not proved that
both remaining alternatives fail, nor that one covers all such points.

These identities follow by writing T_c^2-H^2=2T_c d_--d_-^2 in (F6)
and (F7). They require no series expansion and hold on every component
of the implicit real source set, including ones not parametrized by the
local wall branch of section 1. Their denominator-cleared polynomial
checks are saved in exact_checks.js and exact_checks_output.json.

A concrete next same-object calculation is now fixed: on the compact
wall/rim set defined by P(Z)=-mu and equality in (F3), compare d_- with
ALL applicable original right-hand sides in (F13), use (F14) for G and
(F8) for A1, then extend any paid cover to the entire face and shell
with positive margins and matching labels. No numerical scan or adjusted
leaf radius supplies that comparison. Its unresolved universal quantifier
is part of F11, not a separately proved carrying statement.


# Original witnesses do not yet pay the finite-range comparison

AUTHOR_RESEARCH. Same C149 activation, original target and all original
scales. This records the actual failed implication in the translated-graph
attempt, without asserting that the source cover itself is false.

The complete native 007, 011, 012, 009 and A1 source proof 003 were reread
in full for this comparison. No historical verdict was substituted.

## 1. What 007 actually bounds

For each original compact a-base its proof fixes G_a, G0, an actual seed
radius r0, and 0<epsilon<min(min Re a/4,r0/4), R=2epsilon. For a compact
C outside G0 its positive harmonic-measure minimum omega_C gives

 rho_C=min_C r_leaf^(1-omega(a)) (2epsilon)^omega(a)>epsilon,
                 epsilon<r'<rho_C, r_leaf<epsilon.          (W1)

Consequently the actual transverse excess satisfies the UPPER bound

 0<r'-epsilon<epsilon(2^omega_C-1)<=epsilon.                (W2)

The first inequality follows by letting r_leaf increase to epsilon in
the minimum formula; no estimate in the proof supplies a lower bound for
omega_C in terms of R_g or the target displacement 2R_g. Its value depends
on the original a-domain, seed disk, and compact set. Also r' is chosen
strictly between epsilon and rho_C, without a specified quantitative
fraction of their difference. These are sufficient to extend along a
fixed compact leaf; they are not a lower bound paying a prescribed
transverse source patch away from that leaf.

The finite constants M_r,M_R in the two-constants estimate bound field
values, not a transverse radius comparable with R_g. Replacing them by
new unnamed large constants cannot increase the radius in (W1).
All original witnesses are retained. We do NOT shrink a chart to force a
failure or enlarge it to force coverage. Rather, the required comparison
is absent from the conclusions of the supplied proof.

## 2. What the endpoint and A1 proofs actually contribute

011 constructs an invertible analytic map Psi and a sufficiently small
strongly elliptic real half-box. Its factorial estimates have constants
depending on the actual map, coefficient bounds, ellipticity margin and
larger-box norms. They prove a full seed neighborhood and hence the
original positive R_g. They contain no comparison of that R_g with the
harmonic-measure minima or transverse excesses in (W1). The endpoint
radius is not a radius at every other point of the null leaf.

012 supplies uniform integrability and starting smoothness, and expands
the SAME local analytic estimates. Its postcontact successor is chosen
inside the already paid full germ. It neither supplies a new source
radius at an arbitrary leaf point nor pays the finite interval of length
2R_g on the original 017 path. A fixed finite derivative estimate there
does not supply the missing geometric clearance.

003 obtains the original A1={dist(z,F)<d1} by compact gluing of actual
germs near F. The proof asserts a positive d1, further restricted by the
real base's distance from Dbar. It does not give a lower bound for d1
relative to the later support seed R_g, nor an inclusion of the translated
wall image F11 into that original F-tube. Thus A1 remains a genuine
available chart whose exact membership test must be checked; its mere
existence does not settle that test.

The original 015 pieces stay in A0 union G by their proved C1-C2. They
cannot pay the actual A0-excluded rim points which also fail F14 without
another original chart. This retains their full scales and labels.

## 3. The exact finite-range implication that has not been established

For every original input under study (C0!=0 for this postcontact route),
the requested conclusion would need a finite matching source-chart cover
with a uniform positive margin for

 {F_1(Z)+Y(B)-Y*: Z in W, b<=B<=b+2R_g}.                  (W3)

On the actual F3 rim, every applicable leaf chart must satisfy

 epsilon_j^2+2d_-(epsilon_j+T_c+w^2/T_c)<(r'_j)^2,
 a=(H+T_c)(1+i w/T_c) in its ORIGINAL O_j.                (W4)

If the original G test F14 fails, the alternative is the actual original
A1 test F8 (or another genuinely applicable old leaf chart), with proved
field labels. None of (W1), the local endpoint estimates, or the compact
A1 gluing proves this universal disjunction on (W3). The compactness
argument for a finite subcover is available AFTER every point has a paid
chart; using it before that inclusion is circular.

Likewise the existing short translation proof only gives displacement
<=mu_src/4, whereas the unchanged final displacement is >=2R_g. There
is no supplied mu_src>=8R_g lower bound. Applying that same one-buffer
argument repeatedly requires new margins at the new source images;
positivity at already reached points does not prevent those margins from
tending to zero before the fixed endpoint. This is the actual failed
finite-range arrow, not a theorem that (W3) is impossible.

No scalar comparison sufficient to pay (W3) has been derived from the
fully consumed original witnesses. The next attack therefore changes the
source presentation to the actual hard null graph, retaining the same
target, field, original widths and Xi charge. It does not posit a new seed.


# Actual hard null graph: full support-face payment and retained carrying charge

AUTHOR_RESEARCH. Same original C149 target, parameters, source atlas and
ONE compact-leaf repair. This is a materially different source presentation
of the SAME right cap in Xi, not a new target or a new source field.
No part of this file is covered by review_001 or review_002 acceptance.

The original quantities r,alpha,beta,t,b,R_g,F,d1,A0,A1,015 and every leaf
width are unchanged. Use the same actual h_c, walls Gamma_mu (mu=0,lambda),
shell W and cap orientations as E6-E10. The main original obstacle
quantifiers, including arbitrary allowed genus and no convexity/strict
support assumption on D, remain exactly TARGET_AND_SOURCE_LOCK.md.
All postcontact assertions involving w!=0 are restricted to C0!=0.

## 1. Full source payment is an exact test on the ACTUAL support face

Let M=Dbar intersect {v:(v-A).nu=0}; no assumption M={A} is made.
Write Z=A+h nu+xi t+eta l, h>=h_c>0, and set

 F_h(Z)=Z+i h t,
 a=2h-i xi, b_N=i xi, s=eta.                              (H1)

The notation F_h means this single fixed affine graph, with h the source
coordinate, not an adjustable target parameter. Its real characteristic
disk is

 {A+(h+u)nu+xi t+(eta+v)l: u^2+v^2<=h^2}.

It lies in the support half-space n>=0 and meets n=0 only at
S=A+xi t+eta l. Since Dbar lies in n<=0 and the real center has n=h>0,

               F_h(Z) in A0  iff  S not in M.             (H2)

This uses the ENTIRE CLOSED disk. A point S in M, even on its edge, is
an actual disk contact, so A0 payment is false there. Conversely, if
S is not in M the compact disk is disjoint from Dbar, giving an actual
positive A0 margin. This is not an assertion about the kernel q(Y,F_h Z),
which is a different target-source question.

For S in M, P(S)<=-m. Its positive real intersections with the two level
walls are the unique h_mu(S)>0 satisfying

 f(r+h_mu(S))=1-mu-f(S_2)-f(S_3).                         (H3)

The derivative 4(r+h)^3+2(r+h)>0 pays existence, uniqueness and smooth
dependence in a neighborhood of the compact set M. In the full shell
the corresponding h values are h_lambda(S)<=h<=h_0(S); retain only
h>=h_c for the right cap. No claim that every S has an intersection
above the fixed h_c is needed. Thus the actual possible unpaid source
set is the explicit compact contact graph

 K_M={F_h(A+h nu+xi t+eta l): S=A+xi t+eta l in M,
                 h_lambda(S)<=h<=h_0(S), h>=h_c}.          (H4)

For either wall use h=h_mu(S). The cap rim is included whenever h=h_c
occurs; it is not silently discarded. The smoothness of D does not give
a finite-component or isolated-point description of M, and 009 explicitly
allows other support points. No convexity of D has been introduced.

At S=A, the actual old compact leaf charts pay the whole needed interval
of h. Their open neighborhoods also pay a genuine neighborhood of that
axial segment. On the rest of K_M the remaining exact source tests are

 leaf j: 2h-i xi in O_j,
                     epsilon_j^2+xi^2+eta^2<(r'_j)^2;
 G:                  2(h-b)^2+xi^2+eta^2<R_g^2;            (H5)
 A1:                 dist(Z+i h t,F)<d1,

where the A1 distance is the unchanged full minimization F8. The original
015 pieces add no coordinate domain outside A0 union G. All these are
FULL ambient charts with their already proved matching T labels. The
unproved source statement is coverage of ALL K_M by these original tests,
not just its axial points. Its complement in the hard graph is already
paid by (H2), so (H4)-(H5) identify the exact missing source set.

If one additionally had M={A}, compactness would pay the entire fixed
hard graph and its rim using A0 plus the original axial leaf neighborhoods.
This is a CONDITIONAL source-coverage observation only. It is not an
assumption of the main problem, a root-cycle construction, or a new arrival.
More generally the same source conclusion follows if the ACTUAL set (H4)
passes (H5) with the old matches. Neither premise is established for all
original inputs. No extra support-point seed has been invented.

## 2. An actual source homotopy exists short of its possibly unpaid end

Let theta_epsilon be the original paid soft graph and define on the right
shell

 theta_tau=(1-tau)theta_epsilon+tau h,
 F_tau^hard(Z)=Z+i theta_tau t, 0<=tau<=1.                 (H6)

If theta_epsilon<h, every tau<1 gives theta_tau<h, hence a source in T.
If theta_epsilon>=h, the entire segment h<=theta_tau<=theta_epsilon lies
within epsilon_cap/2 of the original threshold source set K0, because
h-theta0<=theta_epsilon-theta0<=epsilon_cap/2. It is therefore paid by
the already fixed compact source buffer and the same old leaf charts.
This proves source payment for the ENTIRE homotopy at every tau<1, not
only on the axis. At tau=1 its complete remaining source obligation is
exactly (H4)-(H5). A pointwise margin for tau<1 is not a uniform margin
for the closed interval: on an unexamined support contact it can tend
to zero as tau tends to 1.

Let C_soft and C_h denote the projected right cap together with its full
rim sweep from the real boundary, using theta_epsilon and h respectively.
If J^+ is the three-chain (H6) over Gamma_mu^+, product orientations give

                     C_h-C_soft=partial J^+.              (H7)

Indeed partial J^+=F_h(Gamma_mu^+)-F_1(Gamma_mu^+)
minus the swept partial Gamma_mu^+. Since partial Gamma_mu^+
=-partial Gamma_mu^-, this last term is exactly the difference of the
two complete rim sweeps. This is presently a PROJECTED chain identity.
It becomes a Green/Stokes transport only after all source endpoints,
all kernel cuts and their actual root-cover boundary terms are paid.
We do not apply Stokes across its q=0 set or assume that the projected
cap C_h already has a closed root lift.

## 3. The transformed wall is noncharacteristic, but that is local

The affine holomorphic derivative of (H1) is J=I+i t nu^T, det J=1 and
J^(-T)=I-i nu t^T. For a real unit level normal n,

 N=J^(-T)n=n-i(n.t)nu,
 N.N=1-(n.t)^2-2i(n.nu)(n.t).                            (H8)

On this right cap P_n=4(r+h)^3+2(r+h)>0. Thus n.nu>0, n is not parallel
to t and 1-(n.t)^2>0. In particular N.N!=0. At a q=0 point on this
complexified graph wall, dependence of dq and its wall conormal would
give Y-F_h Z=cN and 0=c^2 N.N, hence Y=F_h Z. For B>b this is impossible
because Im Y.nu=w!=0 whereas Im F_h Z.nu=0. At B=b it would require
Z=X*, which is outside W. Therefore all actual real-parameter incidences
have transverse complex (q,wall,L) charts, including real multiple roots.
The same argument for tau<1 in (H6) follows from |grad theta_tau|<1 and
the already derived graph cofactor formula. It pays no new source field
and no global lifting, pairing, or finite target history by itself.

The assertion w(B)!=0 follows from the actual original root, not a new
branch choice. Its quartic satisfies Im S(B)=4BC0(B^2-b^2)!=0 for B>b.
If x(B) were real, f(x(B)) would be real, a contradiction.

The complete coordinator note COORDINATOR_HARD_GRAPH_MARGIN_005.md was
read and checked directly. On these real levels sum_j f(Z_j)<=1 implies
|Z_j|<1, hence |grad P|<=6sqrt(3), while P_n>=2(r+h_c). Thus

 Re(N.N)>= (n.nu)^2 >= c_N=(r+h_c)^2/27,
 |N|_Herm^2=1+(n.t)^2<=2.                                (H18)

These are real-cap estimates. For any fixed s_0>0, continuity of the
original branch and w(B)!=0 give w_min=min_[b+s_0,b+2R_g]|w(B)|>0.
Consequently |Y(B)-F_h(Z)|>=w_min on the real source support. This
excludes its diagonal but supplies neither a complex-wall collar nor
values on K_M. No quantitative global isotopy is inferred. This checked
follow-on is AUTHOR_RESEARCH and outside both accepted packets.

## 4. ALL hard-graph kernel cuts, including the exceptional denominator

Set zeta=Re x(B)-r, w=Im x(B), D_B=B-zeta. Direct squaring gives

 q=(zeta-h)^2-w^2+xi^2+eta^2-(B-h)^2
                   +2i[(zeta-h)w-xi(B-h)].               (H9)

Together with P(Z)=-mu these are whole-wall equations. In particular the
axis xi=eta=0 cannot be a kernel zero for B>b: Im q=0 forces h=zeta,
and then Re q=-w^2-(B-h)^2<0. At B=b the hard graph has q=0 exactly
at xi=eta=0; on the shell this is the entire axial segment. Thus it is
not an incidence-free starting cycle at Y*.

For B>b and h!=B the complete negative-real cut and its incidence edge
are

 xi=w(zeta-h)/(B-h),
 eta^2<=D_B(B+zeta-2h)(1+w^2/(B-h)^2),                    (H10)

with equality for q=0, AND the actual real wall equation. Every component
and multiplicity of this implicit set is retained. If h=B, Im q=0
requires zeta=B; when that exceptional condition holds, the full remaining
cut is xi^2+eta^2<=w^2 with h=B and P=-mu, and its circle is the q=0 edge.
If zeta!=B there is no such cut at h=B. No claim that D_B>0 on the whole
original interval is made. No closed cut component is deleted.

On ANY incidence, including the exceptional one, there is the useful
exact footprint identity

            xi^2+eta^2=w^2+D_B(B+zeta-2h).                (H11)

Thus at a source whose footprint lies in M the original leaf test on the
kernel edge is exactly epsilon_j^2+w^2+D_B(B+zeta-2h)<(r'_j)^2,
together with its actual base-domain condition. Its G test is the same
quantity without epsilon_j^2, plus 2(h-b)^2<R_g^2. This is a full
off-axis source cost, not an axial germ.

Near b one can solve the actual wall and imaginary equation for h,xi
as analytic functions of (B,eta), because P_h>0 and b-h_mu>0. At b,
xi=0 and h=h_mu. Since D_B=k(B-b)+O((B-b)^2), k>0, the real equation
then has the two actual branches

 eta=+/-sqrt(2(b-h_mu)k(B-b))+O(B-b),
 xi=w'(b)(B-b)+O((B-b)^(3/2)).                            (H12)

For a direct justification put B-b=tau^2, eta=tau z. Divide the real
equation by tau^2; at tau=0 it is z^2-2(b-h_mu)k=0, with two nonzero
simple roots. The ordinary implicit theorem gives both branches. These
are off-axis incidences on the ACTUAL two walls, despite the kernel-free
axis. Whether their footprints lie in M is an actual support-face test;
it is not resolved by strict convexity of the artificial level walls.

## 5. A uniform paid central patch on a full tail is real, but loses no charge

Choose any 0<s_0<2R_g within the already proved short arrival interval.
For b+s_0<=B<=b+2R_g and h in the original axial shell segment, (H9)
has no zero on xi=eta=0. Compactness therefore gives an ACTUAL number

 k_ax=min |q(Y(B),F_h(A+h nu))|>0.                         (H13)

The source axial segment already has a full compact old-leaf cover.
Continuity and the implicit real wall graphs therefore give a fixed
positive transverse radius a_ax for which the entire hard-graph central
patch on both walls and the shell is paid by those same old charts and
has |q|>=k_ax/2 throughout that WHOLE tail interval. This radius is
chosen from the original source and kernel margins, not a replacement
leaf width. No target germ on that tail is assumed in deriving it.

One can actually push that entire small central patch a sufficiently small
real amount d nu into T, with its complete side surfaces. The compact old
chart neighborhoods pay this source homotopy; uniform continuity keeps
|q|>=k_ax/4 at all target centers. A finite cover of the target tail gives
positive balls for these fixed source patches and their sides, by the
usual near-one root ratio. A pre-existing root label on the patch at
b+s_0, if supplied by a carrying cycle, continues uniquely through this
contractible patch/interval homotopy. This does not assign a root label to
the entire unconstructed hard cap.

In particular, the small central patch by itself is not a bottleneck that
forces singularity at the axis. Its replacement by the pushed patch is
an actual boundary relation with its sides. The missing object is a
complete carrying cycle incorporating the remaining off-axis sources and
the retained Xi charge. This local-in-source, uniform-in-target operation
does not assert a full target field or a new Q-zero label on the tail.

### 5A. An actual attachment from the paid short history, with its sides

The pending root-label condition above can be paid on this central patch,
without paying the rest of the hard cap. Fix B_0=b+s_0 strictly inside the
already paid short translated interval, and put D_0=Y(B_0)-Y*. The full
initial cycle Gamma_tr,mu at B_0 is the accepted translated graph. For
Z near the axial shell segment define the actual source interpolation

 V_tau(Z)=(1-tau)(F_1(Z)+D_0)+tau F_h(Z), 0<=tau<=1.       (H19)

On the axis theta=theta_epsilon(h)>h and theta<b. Write zeta_0=zeta(B_0),
w_0=w(B_0)!=0, and

 u_tau=b-h+tau(zeta_0-b),
 v_tau=b-theta+tau[(B_0-b)-(h-theta)].

Then, at the FIXED target Y(B_0),

 q(Y(B_0),V_tau)=(u_tau+v_tau+i tau w_0)
                         (u_tau-v_tau+i tau w_0).         (H20)

At tau=0 the two factors are positive: u_0-v_0=theta-h>0
and u_0+v_0=2b-h-theta>0. For tau>0 both have nonzero
imaginary part of the fixed sign of w_0. Their principal square roots
therefore give an explicit continuous root of q, agreeing at tau=0 with
the ACTUAL translated endpoint root. This is a root attachment, not a
free choice of a sign on the hard cap. Compactness in (h,tau) gives a
strict positive minimum of |q| on the entire axial interpolation.

Its sources stay within |D_0|+epsilon_cap/2 of the corresponding point
of K0. Here |D_0|<=mu_src/4 and epsilon_cap<mu_src/4. The original compact
chart buffer therefore pays this whole interpolation, with both original
field labels and all derivatives. The real wall graphs h=h_mu(xi,eta)
exist near the axis by P_h>0. A sufficiently small fixed transverse disk
xi^2+eta^2<=a_ax^2 on each wall, and the entire real shell between these
disks, retain both this source margin and a positive kernel margin for
every tau. This choice takes a patch INSIDE the original charts; no old
width or target is changed. The small root ratio relative to (H20)
extends its root uniquely to the patch, shell and all sides. Taking the
smaller of this radius and the one in (H13) pays the same patch through
the entire target tail as well.

Let P_mu be these oriented wall patches, J_mu the pushforward of
[0,1]xP_mu by (H19), and S_mu the pushforward of [0,1]xpartial P_mu.
Both fields and roots on each side are those just constructed. Exactly

 partial J_mu=F_h(P_mu)-(F_1+D_0)(P_mu)-S_mu,
 Gamma_mix,mu=Gamma_tr,mu+partial J_mu.                    (H21)

This is a closed lifted cycle on one positive full target ball about
Y(B_0). It contains the unchanged translated wall outside the patch, the
new hard patch, AND the full side with coefficient -1. Stokes for the
two-term Green current gives I(Gamma_mix,mu)=I(Gamma_tr,mu) on that ball.
In TASK notation H=J_mu and newly added Delta=0. The same source map on
the real shell between P_lambda and P_0 gives the two-wall compatibility;
the product boundary includes its complete cylindrical side. No shell
side is dropped. The already paid full same-G and Q-zero overlap at B_0
is retained for this complete replacement step.

There is also an explicit root for the FIXED central hard patch along
the rest of the original target interval. On its axis it is

 R_ax(B,h)=sqrt_pr(zeta+B-2h+i w)*sqrt_pr(zeta-B+i w).       (H22)

Both factors have the same nonzero imaginary sign for B>=B_0, and at
B_0 this agrees with (H20) at tau=1. Off axis the exact increment is
q-q_ax=xi^2+eta^2-2i xi(B-h). Uniform compact continuity permits the
fixed patch to satisfy |(q-q_ax)/q_ax|<1/2; the near-one root supplies
its whole lift. A uniform target-ball radius exists for this compact
source patch and tail: if k is its positive center minimum and D its
maximum target-source distance, choose rho>0 with
2D rho+rho^2<k/2. A finite mesh of the target interval serves these
balls and transports this patch label. The same reasoning pays the
small real-normal push mentioned above, if that push is used.

This finishes the previously derived central attachment. It does NOT
continue the COMPLETE Gamma_mix through the tail: its remaining
translated wall and the retained S_mu sides still require their own
kernel/source history. In particular (H22) is not a full arriving field.
The effective p-U class and its Xi charge are unchanged. This is an
unreviewed partial carrying operation, not a new seed or main closure.

## 6. Exact charge test for a completed boundary-of-T cap

Here is why paying the hard graph would still not justify discarding Xi.
Consider any compact genuinely CLOSED lifted two-cycle Z, with nonzero
q, whose projection is in T together with the paid hard-graph/rim pieces
on its boundary (Re b_N=0, Im s=0, Re a>0). Assume every such boundary
point actually has one of the old full charts, with its T match. A small
real translation d nu of the entire closed cycle lies in T: it increases
Re a and Re b_N by d and leaves Im s unchanged. The compact full chart
cover pays the short translation homotopy, and its positive q margin
retains the original roots, on a common full target ball. Consequently
the complete Green periods before and after translation agree.

For Y in the actual postcontact ambient wedge Re A_t>0, Re B_t<0,
A_t=x-r+B, B_t=x-r-B, the fully read E146 N10-N15 primitive and root-cover
contraction give zero period for the translated closed T cycle. These
wedge conditions hold on a positive original interval after b because
Re B_t'(b)=-k<0; no farther wedge assertion is needed. At the endpoint
the same conclusion follows from that proof's endpoint case, or from
holomorphic identity on a common ball and its nonempty wedge intersection.
Thus

               I_sigma(Z)=0 as a FULL germ there.          (H14)

This uses the complete beta/H proof; beta is not integrated through its
pole. It preserves both physical phases and their distinct deck labels.
It does NOT cover a completion whose retained source faces leave this
class into the negative-b old-leaf neighborhood. Such faces can carry a
nonzero period and must remain in the ledger.

In particular, IF a hard-graph cap C_h is actually completed in that class
with the same lifted boundary as C_out, then Xi_h=C_h-C_out is closed and
(H14) gives I(Xi_h)=0. Its complete left-wall-plus-cap period is p_sigma.
The actual original Xi instead has I(Xi)=-U_sigma^G, a NONZERO ambient
germ by the proved physical calibration. The exact deficit is therefore
-U_sigma^G, not an unspecified small error. A valid change from the
original cap must keep a non-T compensation or the actual cut/side term
carrying that deficit. Projected identity (H7), complex transversality,
or a kernel-free axis cannot make this term disappear.

## 7. An explicit finite hard-bank completion retains that deficit

For a concrete chain rather than just a class comparison, shift the hard
graph slightly into T: G_d(Z)=F_h(Z)+d nu, with a fixed small d>0. This
uses actual T values even at footprints in M. At Y* its negative cut is
xi=0 (the other imaginary-zero case h=b has strictly positive q) and

 L_d(h,eta)^2=2d(b-h)-d^2-eta^2>0.

Choose 0<d<min(h_c,b-h_0)/2, then a sufficiently small fixed e>0, so the
whole axial shell segment meets L_d^2>e^2. Retain the COMPLETE planar
shell region

 R_d,e={A+h nu+eta l in W: h>=h_c, L_d^2>=e^2}.

Choose e with regular wall/seam intersections by the ACTUAL shifted
geometry, not by E1's earlier circle. Here the seam is the parabola

 h=b-(d^2+e^2+eta^2)/(2d).

On each compact right-wall branch P=-mu, P_h>0 gives an analytic graph
h=h_mu(eta). The function L_d^2=2d(b-h_mu(eta))-d^2-eta^2 cannot be
constant on an open interval. Indeed such a constant c would give the
polynomial identity P(A+[b-(d^2+c+eta^2)/(2d)]nu+eta l)=-mu.
Its eta^8 coefficient is 1/(16d^4)>0: nu=e1 and l.nu=0, so the other
two quartics have degree at most four. This is a contradiction. Its
critical points on each compact analytic right-wall arc are consequently
finite (the graph extends across the compact endpoints since P_h>0).
Equivalently their set and values are compact semialgebraic and contain
no constant interval. The intersections of the walls with h=h_c are
also finite, since P(A+h_c nu+eta l)+mu is a nonconstant quartic with
leading coefficient l_2^4+l_3^4>0. Avoid their L_d^2 values as well,
and avoid the one critical value of L_d^2 on the h=h_c line itself.
Thus a sufficiently small positive e^2 below the positive axial minimum
can avoid ALL these finitely many critical and corner values. This pays
regular truncated intersections on both walls and the cap rim without
changing the original roots or omitting any original multiplicity.
Every inner/outer wall arc, h=h_c rim when present, seam and closed
component remains. On its root cover define

 K_d,e: R=L_d exp(i phi), b_N=d, s=eta,
        a=2b+(R^2-eta^2)/d, pi/2<=phi<=3pi/2.             (H15)

At its banks a=2h+d. Throughout the three-chain,
Re a=2h+d+L_d^2(1+cos(2phi))/d>=2h+d>0,
Re b_N=d>0, Im s=0, and |q|=L_d^2>=e^2.
Thus the ENTIRE three-chain is paid in T, has finite mass and a strictly
positive target ball for fixed d,e. Product orientation gives exactly

 Z_d,e=R_d,e^+-R_d,e^-+T_d,e(partial R_d,e)
                              =-partial K_d,e,
 I_sigma(Z_d,e)=0.                                       (H16)

All bank primitive and H terms are compensated by these actual tubes;
none is individually deleted. In the TASK chain relation this gives the
explicit complete endpoint system

 Gamma_new=Z_out+Z_d,e, Delta=-Xi,
 H=-J^- -K_d,e,
 partial H=Gamma_new-Gamma_g-Delta,
 p-I(Gamma_new)+I(Delta)=U_sigma^G.                        (H17)

This is a genuine finite compensation attempt using the proposed graph's
actual shifted negative banks, but its entire nonzero carrying content
still resides in Xi. The d->0 limit has no uniform kernel margin: L_d^2
tends to zero. No such limit is taken, no whole-gamma history is inferred,
and no new middle arrival follows. At a later target a new complete
history for Xi is still required, exactly as in the original task.

## 8. Exact first open arrow and scope decision

The hard graph changes the source resource question from the translated
off-axis patch to the compact ACTUAL support-contact set K_M in (H4).
The supplied source proofs do not pay K_M minus the part passing (H5).
That is the first unproved full-source assertion for this presentation.
It is an unproved inclusion, not a demonstrated nonempty hole or global
no-go. At the same time (H14)-(H17) calculate why a completed cap confined
to the paid boundary-of-T class does not remove the required -U charge.
The successful bank completion retains Delta=-Xi, whose full finite
transport remains open. These are two distinct findings, not a missing
source value renamed as a zero period.

The actual full-interval central operation (H13) and transverse wall
charts (H8) are insufficient to close the off-axis banks, sides and all
source labels. No generic transversality, arbitrary cap value, new leaf
seed at S!=A, altered support hypothesis, or reselected root is inserted.
The original complete-old-zero-atlas novelty comparison is still unproved.
Main C149 remains CHECKPOINT. This attempt is not submitted for another
auxiliary review and makes no original-pair, T_QN, general-CB or Lean claim.

Closeout scope: (H18)-(H22) finish the pending same-object calculations;
the parabolic seam argument corrects the earlier unreviewed circle wording.
Neither adds source information on K_M minus the part passing (H5).
No further actually paid same-target source input has been identified
under the one permitted repair. The next unique main obligation is the
full matched source/root history of Xi, or of an explicitly equivalent
cycle retaining its -U period, through the original finite interval.


# Main original target

## statement

# C149：双壁完整 Green 周期的有限传输

状态：**PREPARED**。网页总控只发布本任务；尚未启动本地 C149、Rethlas、Archon Horizon 或 Goal。用户把本目录的固定提交启动指令交给本地工作流后，才授权执行一次新的 C149。历史轮次的启动与恢复文字只作来源，不执行。

## 1. 固定目标与证据基线

终极目标仍为三维、固定任意原给定的 $\kappa>0,\delta\in S^2$、系数一原平面波
$$
p_+(y)=e^{i\kappa\delta\cdot y}
$$
的 CB 单远场唯一性。原数据是完整复远场，不换为强度数据、不增加入射。本轮继续严格嵌套子目标 $T_{QN}$：
$$
f(z)=z^4+z^2,\qquad P(y)=\sum_{j=1}^3 f(y_j)-1,
$$
$$
K=\{P<0\}\subset\mathbb R^3,\qquad Q=\{P=0\}\subset\mathbb C^3,\qquad
\overline D\Subset K.
$$
证明每个原合法 CB 障碍 $D$ 都不能满足 $F_D=F_K$，或取得确实推动这条证明链的承重结果。保持 $D$ 非空、有界、材料连通，完整单侧嵌入的紧致光滑连通边界、连通物理外域及所有允许属；不添加凸、星形、包含中心、实解析 $D$、频率上界、单谱或非共振条件。保留全部隐藏流体、原模态和共振核。$T_{QN}$ 不等于一般位置的两个任意 CB 障碍唯一性。

最新数学归档为 C148 的 29252d05f8344d57e94b74a4760a051f6b8f9752；终场回执为 66b6f9aa922e2ff17cd6c6816988565d06949bc7。本轮提示分支以该回执为父提交基线。准确证明、真实请求与返回的不可变来源见 [SOURCES.md](SOURCES.md)、[SOURCE_BINDINGS.json](SOURCE_BINDINGS.json) 和 [C148_EVIDENCE_REVIEW.md](C148_EVIDENCE_REVIEW.md)。

C148 的 review_001 获限定原生 correct；review_002 因两项依赖缺口返回 wrong；另行冻结的 review_003 修复包获实际 correct。003 的接受只覆盖其冻结 STATEMENT 的坐标方向局部命题和有条件的中心017比较；R0–R2 在完整证明中补齐相应依赖。这不洗掉 002 的拒绝，也不覆盖任意流或任意源历史。原坐标方向中，指定四个真实源族的局部事件高度满足
$$
H(\zeta)\le h_d-\frac{c_N}{2\psi_0}|\zeta|^2<h_d
$$
对充分小非零复扰动成立。这是指定共同壁机制的障碍；不是实际场最大延拓域的判定，不排除有限大绕行、一般原方向或任何原障碍物对。

**启动基线：T_QN 未解决；一般 CB 未解决；没有新增原障碍物对排除；没有完整旧零图册之外的新中部到达；没有 Horizon/Lean 完整证明。**

## 2. 本轮主攻：用实际完整源值搬运原周期

本轮改用已知完整场的源积分，集中构造一条**有限、有根、保留全部补偿的双壁 Green 源历史**。源片允许离开 $Q$，允许有限补盖、端点管、连接侧面和非局部已付源片；目标仍沿原同一 $Q$ 分支。

严格嵌套给出
$$
m=\min_{\overline D}(-P)>0,\qquad \lambda=m/2,\qquad
\Gamma_0=\partial K,\quad \Gamma_\lambda=\{P=-\lambda\}\cap\mathbb R^3 .
$$
原 $U_D$ 在两壁之间及内壁邻域是实际物理全场。$F_D=F_K$ 只先给共同实外域的原场相等；壳层里的值来自 $U_D$，并通过已证完整胚继续与外壁原零场联系。不要把 $K$ 内的 $U_K$ 当成未经说明就有物理定义的新解。

在 $\Gamma_\lambda$ 上使用原数据
$$
a^\sigma_\lambda=U_\sigma|_{\Gamma_\lambda},\qquad
b^\sigma_\lambda=\partial_{\nu_\lambda}U_\sigma|_{\Gamma_\lambda},
\qquad U_-(z)=\overline{U_+(\bar z)} .
$$
内壁不是新障碍，一般 $a^\sigma_\lambda\ne0$；两壁数据由同一个原物理解约束，不可自由选择。minus 是原 sharp 相，不是另一次物理照射。

调动的是原问题已有的实际壳层信息，并没有增加观测。实壳层、内壁及其可认证小复邻域本就属于原全场资源；仅建立这张壁、改写 Green 公式或取消单位法向根，均不是本轮目标。

详细数学任务见 [TWO_WALL_TRANSMISSION.md](TWO_WALL_TRANSMISSION.md)。采用固定约定后，核心保持式为
$$
\partial H=\Gamma_{\rm new}-\Gamma_{\rm old}-\Delta,\qquad
U_\sigma^{\rm arr}
=p_\sigma-I_\sigma(\Gamma_{\rm new})+I_\sigma(\Delta).
$$
补偿 $\Delta$ 必须有实际几何、源端全场数据、根提升、方向和完整周期；不能定义成“使公式成立的未知差”。每一步都要把原 $p_\sigma-U_\sigma$ 类搬到下一目标窗，不能只找一个非零同调类。

这种表示不要求解移动壁上的未知 CFIE 密度，因此不机械继承 C148 的全源—源对角核、单位法向和面积平方根条件。它必须另外支付整个目标—源核根余量、全部源资料域、有限边界链和原完整场身份。既有机制障碍没有直接覆盖它，不等于它已经可行。

## 3. 首先冻结原入口、全部旧域和一个有用目标

恢复原支持数据 $A=(r,\alpha,\beta)$、$\nu=e_1$、原 $t=(0,t_2,t_3)$、$b=B_*$、原 $G=B_{\mathbb C^3}(Y_*,R_g)$，保留 **原 $0<R_g<b$**。恢复原完整 $A_0$、原 $A_1$ 的 $F,d_1$、015 以及每个叶片图的真实宽度、源根、场分支及零分支标签。

区分两个对象：

- 已付完整场图册 $\widetilde\Omega_{\rm old}$：包括实际环境全场开图及已经证明的完整重叠；有不同历史而未证匹配的同一坐标点，保留不同标签。
- 完整旧零图册 $\mathcal Z_{\rm old}$：只包含已由原零片沿同 $Q$ 联系证明为零的分支。环境场存在不自动给零标签。

原 $A_0$ 使用完整实特征闭盘：对 $Y=X+iI$，要求 $X$ 在原物理外域，以 $X$ 为心、法向 $I$、半径 $|I|$ 的整个实闭盘避开 $\overline D$，并使用原根与物理来源。不得把盘换成圆周或只测 $\partial D$。$I=0$ 时按实外域入口处理。全部旧域按原尺度恢复，不能收缩后制造“新”目标。

保留原017：
$$
S(B)=1-f(\alpha+iBt_2)-f(\beta+iBt_3),\qquad
x(B)^4+x(B)^2=S(B),
$$
$$
Y(B)=(x(B),\alpha+iBt_2,\beta+iBt_3),\qquad
x(b)=r+b,\qquad Y_*=A+b\nu+ibt .
$$
从原实零片恢复正确 $x$ 根与其实际有限历史，不在远端重置主根。原方向选择规则继续有效；四次多项式不具任意正交旋转不变性，不能把一般 $t$ 转成坐标方向。C147 关于 $B_\dagger=b+2R_g$ 的相应远点结论有 $C=\alpha t_2^3+\beta t_3^3\ne0$ 的适用前件；中心等 $C=0$ 情形不继承它。

首选在原017的合法情形固定 $B_\dagger$ 及从原入口到它的一段路径，再核对完整旧域和后续消费者。若该点仍旧，选择一个明确更后的有限目标；若原根已失效，允许一次有明确理由的另一条同 $Q$ 路径，但先给真实入口、路径、根和全场标签，不把“可继续”写进路径的定义。

在首段研究中交付 TARGET_AND_SOURCE_LOCK：所研究原输入的准确量词、$\gamma:[0,1]\to Q$、入口全场和零标签、目标相对开片 $M$、正尺度环境邻域、它为何超出完整旧零图册，以及它将怎样用于后续有限远端／修正比较。若这项尚未证明，明确标 UNPROVED，并将验证它列为主证明前件，不能先宣布新中部。

一般原输入与坐标校准的范围必须分开。候选文件的 C148 对角点
$$
z_c=(A-iB,A+iB,0)
$$
只提供可直接计算的切割弧模型。若 $m>\lambda_{\rm crit}=1-2f(A-B)$，可以选 $\lambda\in(\lambda_{\rm crit},m)$ 免于该点的实核接触，但默认 $\lambda=m/2$ 未必免接触；这条指定对角路径此时已经在原 $A_0$ 中，不得用它冒充新到达。真正困难的 $m\le\lambda_{\rm crit}$ 不能被删去。

## 4. 同一个具体构造的四项承重工作

### A. 实际源数据及原周期校准

默认 $\lambda=m/2$。先使用候选文件自包含的
$$
d_\lambda=\frac{m-\lambda}{6\sqrt3},\qquad
\rho_\lambda=d_\lambda/4
$$
验证内壁的整个复 collar 属于原 $A_0$。$m$ 可以任意小；不从 $m>0$ 推出与原目标距离无关的统一输运尺度。

在原物理实开放入口校准
$$
I_\sigma(\Gamma_\lambda)=p_\sigma-U_\sigma.
$$
若用一个足够大实球 $S_L$，必须同样从原 radiation/sharp 身份校准 $I_\sigma(S_L)=p_\sigma$，于是 $S_L-\Gamma_\lambda$ 才表示 $U_\sigma$。普通 $G$ 内小球给 $U_\sigma$ 或零，不能直接替换 $p_\sigma-U_\sigma$ 类。

每一块新 cap、side、tube、补偿及连接三链都必须先有原完整 $U_\sigma,\nabla U_\sigma$ 的合法来源。允许使用完整已付 $A_0/G/A_1/015/$叶片图中的非局部源片；若后续使用新到达域作源，必须在严格先前的一步独立闭合其全场与分支，再登记无环依赖。禁止用待证目标全场给恰好证明该目标的源片赋值。

### B. 真实切割、有限补盖与全部根边界

对已固定目标 $Y=X+iI$，从整张真实内壁求出
$$
P(Z)=-\lambda,\qquad I\cdot(X-Z)=0,\qquad
|X-Z|^2=|I|^2,
$$
以及负实核切割的全部弧
$$
P(Z)=-\lambda,\qquad I\cdot(X-Z)=0,\qquad
|X-Z|^2\le |I|^2 .
$$
这套方程覆盖整张真实源壁；不是只挑两个代表源。对角校准已经提供唯一实根、完整两端和弧的公式，不把重算这些公式当作整轮主成果。一般原目标必须认证所有根、切向相遇、端点合并和切割组件；不能假设“通常横截”来删除例外。

选一个包含完整切割弧的真实管状源片，逐项构造两岸、离 $Q$ 的补盖、端点 tubes、全部连接侧面与完整补偿。边必须在真实核根覆盖及实际源场标签中相消；投影位置相同不足以消边。根绕一次可能换 sheet，不能把未闭合 lift 写作 cycle。

首个目标是得到一个实际可写、可核的 $\Gamma_{\rm new},H,\Delta$，其必要部分确实跨出 C146–C147 已排除的指定支撑类别，同时仍有已付数据。只说“高维可以绕开”、给条件性同调命题、换一个旧管名字或把所有 $\Delta$ 设零，不合格。若必须穿越核零，先删出实际管并计算所剩边及周期，再用 Stokes；不能直接穿零后丢掉 residue。

### C. 每个目标窗上的统一完整场胚

对 $\gamma$ 构造有限个真正环境球 $B_j$，每个球配一个目标无关的有限有根源 cycle
$$
\Gamma_j^*=\Gamma_j-\Delta_j
$$
和已付紧源子图册。“目标无关”指源投影、参数化和已付源场标签固定；距离根 $r_\sigma(Y,Z)$ 仍随目标在整个球上作实际相容提升，不能固定它的数值。这里 $\Delta_j$ 是累计补偿，不能在下一步重置。证明整个闭目标球对全部源面、补偿、接缝的严格核余量；连接三链只须在它所服务的实际交叠窗内有相应严格余量。提供有限质量、参数化正则性、源域边界余量以及目标半径的可核来源。

对相邻图，在实际源根空间给出
$$
\Gamma_j-\Delta_j-\Gamma_{j-1}+\Delta_{j-1}=\partial H_j.
$$
写出并证明
$$
U_{\sigma,j}^{\rm arr}(Y)
=p_\sigma(Y)-I_\sigma(\Gamma_j;Y)+I_\sigma(\Delta_j;Y)
$$
在整个 $B_j$ 全纯、满足原 Helmholtz，与原入口及相邻图在环境开放交叠中相同。只有目标中心的值、参数 $L^2$ 解析、形式 jets、$Q$ 上一个迹或一个穿孔邻域，都不等于这个全场胚。

Green 两项、原平面波和 sharp 数据全程保留。不需要对已知源值再解特征 CK；不能用假设的 $g=U/P$ 跨特征全纯来证明它自己。设计审查中的显式 Helmholtz 模型表明，flux 全纯或任意预定有限阶 jets 通过仍可能保留分支。

### D. 同 $Q$ 零标签与有用新中部

在 C 的完整环境匹配之外，相邻目标图必须有同一 $Q$ 分支的相对开连通重叠，从原真实零片逐步传递零标签。一次离 $Q$ 的物理返回、同坐标点或同代数根，不能替代这条有限同 $Q$ 联系。

终点交付明确相对开 $M\subset Q$、其完整环境胚与严格正尺度，并证明其中有超出**完整原零图册**的有用新片；保留原方向、原两个相位、全部源历史和消费者条件。若先取得一个穿过 $\chi=0$ 的统一环境球，只登记其真实机制范围；是否为新中部必须另判。

本轮 done_when 是 A–D 对所声明原输入范围实际闭合，或取得同等强度的原障碍物对矛盾。对一个受限输入类完成 A–D，只接受那个类，不推广为全部 $T_{QN}$。

## 5. 集中预算的分岔与后续终端

这一轮不默认恢复 W 加小 Z、不做无目标的大参数扫描、不另开纯形式 jet 或抽象 Hartogs 前沿主线。原有限大整壁绕行仍未被排除，但当前没有足够具体的已认证阳性候选，主预算投向上述完整源链。

如果默认 $\Gamma_\lambda$ 的具体 surgery 在某条不可支付侧面、源资料域或核根相对类上失败，先定位实际对象及准确参数，允许**一次**有明确新增实际信息的修补：更换一个合法 $\lambda$、引入一个此前未使用的已付非局部源片，或采用一个完整证明的更宽源表示。先说明它具体支付了哪条缺口，保持原目标与量词。不得无穷替换未付前件。

若得到实际非零分支缺陷或不可搬运周期，它先是该明确机制或分支的障碍。只有另证原同数据对必须要求相应完整环境延拓／缺陷消失，才可能形成原对矛盾；不从“此方法失败”推出 CB 反例。若只完成实壳 Green 恒等式、形式消根、$\lambda_{\rm crit}$ 校准或条件性 source-chain 引理，准确收束 CHECKPOINT。

一旦 A–D 取得实际有用中部，继续沿同一 $Q$ 争取足够远的有限目标，之后才定义与原物理分支的到达修正
$$
R_\sigma=U_\sigma^{\rm arr}-(p_\sigma-S_\sigma q_D^\sigma).
$$
原端点零值若已证明，保留正确恒等式
$$
1=(S_+q_D^+-R_+)(S_-q_D^--R_-).
$$
支付 C145 的非零接触补偿、全部源面与侧面、共同分支及完整 $R_\sigma$。源壁和 tubes 随目标变化的大小、源值增长和总质量全部计入。争取严格乘积预算
$$
(C_+/L+\varepsilon_+)(C_-/L+\varepsilon_-)<1
$$
或真实完整抵消。保住 $p-U$ 类不等于 $R_\sigma=0$，外球周期为 $p_\sigma$ 也不推出固定紧源或 $O(L^{-1})$。

## 6. 冻结、独立核验和接受范围

本目录新公式与候选均是网页 TASK_DESIGN / AUTHOR_RESEARCH，**不是本轮已核数学**。先重建、纠错，再冻结准确 statement/proof/依赖；不得从 C148 的 correct 继承接受。

每个承重提交必须自包含实际使用的全部定义和依赖，特别是源数据来源、原入口、完整切割组件、核根提升、侧面、$\Delta$ 系数、整片目标余量、完整场匹配、同 $Q$ 联系、旧域比较及原 CB 量词。不要只向核验器提交一个引用“旧证明正确”的结论；供应冻结原件及实际内联的依赖证明，明确它的读取范围。

独立核验与作者隔离，最多一个在途。原生返回什么就保存什么；wrong 原件、请求、证明、返回及映射全部保留。修复后使用新冻结编号与新请求，不修改旧拒绝件、不把作者后续继承为接受。网页协作者的交叉审查不是原生独立核验。

文献仅可承担已读、已核假设的确切引理。Assier–Shanin 的 Appendix B 可参照复 Green 形式及 Stokes 计算；其二维分支与 finite-basis 结论不能当成三维源链存在定理。凡实际调用 residue、Picard–Lefschetz、特征统一化或域填充定理，必须供应实际完整定理与证明，核对本题全部条件，不能靠名称支付几何前件。

终场只选一个 PROVED / REFUTED / CERTIFIED_NUMERIC / CHECKPOINT / INPUT_INVALID / AUDIT_FAILED；另列每个冻结工具对象的状态，不能用工具证明的 PROVED 替换本轮主 verdict。分别填 T_QN_closed、general_CB_closed、new_original_pair_exclusion、new_middle_arrival、positive_mechanism_scope、native_accepted_scope、unreviewed_followon、formal_status 和唯一第一未证箭头。原生 correct 不是 Lean；canonical 晋升仍需固定对象的独立非作者审计及根裁决。

## 7. 本地执行合同：新 C149，十小时独立时钟

RH_MODE = RETHLAS_ONLY；HISTORY_VISIBILITY = V2_FULL_HISTORY。沿用当前已授权本地设备、账户与 Astra / ultra 预设；现有 B 优先分工可用时沿用，约 70–80% 高成本作者工作在 B。分别记录 requested 与 actual 模型／档位，后端不暴露时为 UNKNOWN。不为本轮迁移、重装、升级或改账户。

最多 **3 个同时活动模型角色**，包括协调、作者、helper、独立 verifier、Horizon；最多 **1 个原生核验在途**。不以额外管理角色、守护调用或嵌套作者绕过上限。守护中的模型工作也计入。已观察到的服务／内存初始化拒绝要保留，不用包装器间接重试或绕过；可按已有合法原生通道工作并直接保存普通结果文件。

首次本地处理本启动授权前登记唯一 T0，准备、读仓、研究、核验、上传全部计时，T_stop = T0 + 36000 秒。先核对本轮实际 activation、线程、分支、进程与 Goal 冲突。无冲突即实际派发研究，不只保存配置。若 C149 已活动，继承它的原时钟；已结束不复活，已有后继不回滚。

- 0–2 小时：恢复完整旧图册和原标签；冻结实际目标与 $\lambda$；校准双壁完整周期；写出完整实际 cut 及第一块有合法源值的 cap/side 候选。已有校准作为输入迅速核准，不能只产出一页定义。
- 2–6 小时：主攻一套实际有限补盖／端点管／侧链、根覆盖边界恒等式和统一目标—源余量；争取原完整胚及同 $Q$ 重叠链。仅按第5节做一次有实质新输入的针对性修补。
- 6–8 小时：把实际桥接到完整旧域之外的有用片；有余力继续远端修正与终端预算。成熟承重对象可提前冻结核验，无需等第8小时。
- 第8小时优先冻结最强成熟对象；第9.5小时进入归档，不开长研究／长核验；第10小时停止本轮全部模型工作。

每两小时保存新的实际公式、已达完整场域、源链和补偿、剩余第一缺口及下一项具体计算。启动即设置独立于额度的保存、硬停和最小归档。

可在完成可复现的具体机制决定后已无仍可执行的同目标新输入，或实际权限／额度／用户停止边界出现时提前准确收束。不凑时间、不耗尽额度、不等重置续跑。旧轮剩余额度不是本轮预算事实；只记录当前实际可见限制，不跨账户猜测。截止后仅可用非模型工具搬运已保存字节、记录工具事实；不补模型证明或总结，不自动开 C150。

## 8. Horizon、交付与本轮拥有对象

只有完整承重新证明及语义边界已冻结，且现有 Archon Horizon 的实际权限、端点可用性和剩余时间允许时，才进入形式化并记录模式变化。安装存在不等于端点可用；不绕过拒绝、不购买额度、不用付费后备、不重装升级。不得使用 sorry、admit 或改变目标语义的隐藏公理；保留实际 build log 与 #print axioms／相应依赖审计。形式化 Green 恒等式或坐标引理，不等于完整源链和 $T_{QN}$ 已形式化。

在私有仓库新 author/* 分支、continuation_149 的新 activation 下工作。交付连贯 STATEMENT.md、PROOF.md、DEPENDENCIES.md，及有实际内容的 SOURCE_CYCLE_ATLAS.md、CYCLE_AND_BRANCH_LEDGER.json、ACTUAL_Q_TRANSPORT.md、COMMON_CORRECTION.md、ACCEPTED_SCOPE_MAP.md、RESULT.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、CHECKSUMS.sha256。若某项未建立，文件准确注明第一前件，不用空目录或重复篇数替代数学。

源链账本至少逐项记 target_ball、source_chart、source_field_label、root_label、surface/side/tube、orientation、boundary_cancellation、chain_relation、kernel_margin、source_domain_margin、full_germ_match、Q_zero_overlap、compensation 和实际证明位置。计算性主张保存源码、原始输出及覆盖全部参数的认证；浮点图只用于定位。

正文、修复、失败、原生实际请求和返回全部进入统一 OBJECT_INDEX 及 SHA-256；旧包用不可变依赖，不复制未变大包。每批新增路径逐一远端回读内容与哈希，最终给固定数学提交、终场回执、准确接受范围、实际未审后续和第一未证箭头。停止、保存和上传分别验证。

保护 main、C064、canonical/control、原分叉、PR91、旧冻结对象和其他工作流。网页只新增本提示目录；本地只管理 C149 本轮登记拥有的 activation、线程和进程，不能由聊天名称推定任务归属。用户已说明 R008 的误归属是其执行失误；本轮不调查或操作 R008，其恢复仍归原会话。

旧拓扑 Goal 仅作只读状态确认，不恢复；不启动 Pharos、CB2D 或 C150。终场只停止本轮实际拥有的工作，确认本轮原生核验在途为零；不存在的旧任务不阻断本轮收尾。当前 GitHub 与本地只读事实优先于历史 handoff 的旧控制信息，不能按旧文字恢复旧 Goal、移动 PR 或执行跨项目收尾。

## proof

UNPROVED. The first full carrying-source/history arrow is in RESULT.md.
Exactly review_001 A-C and review_002 A-D have actual native correct.
D003-D006 and coordinator margin005 remain AUTHOR_RESEARCH. Neither
scoped acceptance closes the main target or establishes old-atlas novelty.
Coordinator-directed early CHECKPOINT under original user-authorized TASK209;
no new human stop instruction and no automatic successor.
