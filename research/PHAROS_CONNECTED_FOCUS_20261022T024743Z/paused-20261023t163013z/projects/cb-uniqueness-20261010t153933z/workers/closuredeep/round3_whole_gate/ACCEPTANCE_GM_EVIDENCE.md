# Complete native acceptance receipt and proof

execution_backend: PHAROS. Worker closuredeep, continuation round 3.
The correctness source is fact_id b0d83d237e1e7fff, with predecessors
be009316fe50f7a8 and edce6d1507222d53. This finding records that native result;
the R1 and R2 author records remain unverified and unchanged.

The single authorized fact_submit used source_id=387fe9b723831e96 and the
exact R2 prepared payload SHA-256
3f5f3b24b297941587f7794cc897283c99ce4a30f2260da37716063b5af0cccd.
Native run: 20261023T100423Z_d460c2454b59.
Accepted fact: b0d83d237e1e7fff.
Terminal verdict: correct; critical_errors=[]; gaps=[]; repair_hints="".
Automatic verification GM: 226e572ae98f60e2.

Fresh full-proof fact_get matched the submitted statement and proof after
removing exactly one terminal LF from each submitted string. Every other
character and the predecessor list order match. Original source records
07808d3d706fe2aa and 387fe9b723831e96 were retrieved again after the gate:
claim and evidence are exact, status=unverified and fact_id=null.

Preflight checked ten R1 and twelve R2 GM/file components, 26 frozen checksum
entries, all 23 helper-source bindings, both native predecessor strings and
graph files, SAV10 source bytes, the advice byte-copy, prior natural reports,
and the exact sole-gate release. The four R2 clarifications preserve all scope;
no R3 proof change, fragment, new external shortcut or conditional R46 input.

Artifacts: workers/closuredeep/round3_whole_gate/.
The exact approved S/P and payload, raw result, terminal report/log, fresh
native record, native binding, correction ledger and preflight bindings are saved.
Only the local Savina theorem is essential; its unchanged structured metadata
is retained in both submitted payload and native fact.

The accepted statement below is the entire submitted mathematical scope.
Its historical AUTHOR preamble is preserved literally as native stored text.
Native graph acceptance, not that historical preamble, determines its status.

===== BEGIN ACCEPTED STATEMENT =====

# Actual original torus continuation by lifted reflection

execution_backend: PHAROS. Worker closuredeep, round 2 preflight, 2026-10-23.
Status: **AUTHOR_UNVERIFIED**. This is the complete round-one proposition,
retained at its entire scope for a possible main-released whole submission.
The frozen round-one bytes are preserved separately. No verifier submission
is currently authorized; final independent advice and an exact release are
required. No acceptance, original equal-data pair, or first-reuse H is claimed.

Fix k>0 and d in the unit sphere before constructing obstacles, and fix an
orthonormal frame (e1,e2,e3) with e3=d. Write x_j=x dot e_j and retain the sole
incident field p(x)=exp(ik x_3), with coefficient exactly one. For b>0 set

    C_b = {x : (sqrt(x_1^2+x_2^2)-32/k)^2+x_3^2 < b^2},
    B=C_(8/k),                 G_b=R^3\closure(C_b),
    b_*=237/(50k).

Let U_B=p+s_B be the actual sound-soft total field in G_(8/k), with s_B
outgoing and complete complex far-field normalization
s_B(r omega)=exp(ikr)F_B(omega)/(4pi r)+O(r^-2). Write
q_B=partial_nu U_B on the whole boundary of B, with nu pointing into fluid.
The original qualitative inward analytic continuation supplied by native
be009316fe50f7a8 is denoted W_old. Let b_initial=8/k-delta, with delta and
W_old exactly as in that fact; in particular 0<delta<=1/(2k).

**Proposition candidate.** There is a unique single-valued real-analytic
function W on all of G_(b_*) satisfying

    (Delta+k^2)W=0,             W=U_B on G_(8/k).

It equals W_old on its complete domain, has the same incident plane and
outgoing scattered field at infinity, and retains the actual complete
Cauchy data W=0 and partial_nu W=q_B on boundary B. No boundary density
is chosen in this construction.

Put r_*=1/(400k) and

    K_h={x : 19/4-1/400 <=
               sqrt((k sqrt(x_1^2+x_2^2)-32)^2+(k x_3)^2)
                                      <=8+1/400}.

This is a compact subset of G_(b_*). For every integer j>=0 there is a
finite constant M_j, depending only on k and this fixed original field,
such that, simultaneously for every b in [19/(4k),b_initial],

    max_(|gamma|<=j) sup_(dist(x,boundary C_b)<=r_*)
                                      |partial_x^gamma W(x)| <= M_j.    (S1)

Here gamma is a Cartesian multiindex, and no angular modes are deleted.
There is also a single positive complex neighborhood of K_h on which W
has a bounded single-valued holomorphic extension. This last statement
is qualitative in its width; it is not a priced physical correction.

The proof constructs the ordinary and both reflected kernels, rather
than inferring W from coefficient pole avoidance. Its fixed coordinates
and bounds are as follows. In dimensionless meridian coordinates

    rho=k sqrt(x_1^2+x_2^2),  Y=k x_3,  X=rho-32,
    X+iY=8 exp(alpha),       X-iY=8 exp(beta),
    alpha=t+i theta,         beta=t-i theta,
    u(rho,Y)=U_B((rho/k)e1+(Y/k)e3),
    v(rho,Y)=sqrt(rho)u(rho,Y),
    F(t,theta)=v(32+8e^t cos(theta),8e^t sin(theta)),

the available exterior germ has t>=0 and the boundary is t=0. Set

    L=log(7/4),       T=log(400/237)<L,
    c_hat(a,b)=64e^(a+b)[1/4+1/{4(64+8e^a+8e^b)^2}].

The same letter F denotes the local complexified germ in (alpha,beta).
Its transformed complex equation is F_(alpha beta)+c_hat F=0. For each
real angular center theta_c use

    D_c={a in C : |Re a|<L, |Im a-theta_c|<1/4},
    E_c=D_c x (-D_c),
    d_0=2 sqrt(L^2+1/16), M=49(1+1/1296), A=M d_0^2.

For every source P=(a_P,b_P) in E_c the ordinary Riemann kernel R_P(a,b)
and reflected kernels V_(1,P),V_(2,P) are jointly holomorphic in P and
(a,b) in E_c x E_c and satisfy

    (partial_a partial_b+c_hat)R_P=0,
    R_P(a_P,b)=R_P(a,b_P)=1;

    (partial_a partial_b+c_hat)V_(j,P)=0,
    V_(j,P)(a,-a)=R_P(a,-a),
    V_(1,P)(a,-a_P)=1,      V_(2,P)(-b_P,b)=1.             (S2)

They are unique holomorphic solutions with these data. They obey

    |R_P|<=exp(A),          |V_(j,P)|<=exp(2A),            (S3)

and, on any smaller product chart whose four variables have distance
at least eta>0 from the respective chart boundaries,

    |partial^gamma R_P|<=gamma! eta^(-|gamma|) exp(A),
    |partial^gamma V_(j,P)|<=gamma! eta^(-|gamma|) exp(2A). (S4)

In (S4), gamma is a multiindex in the four complex source and field
variables and gamma! is the product of its component factorials.
All estimates include source derivatives. Restrictions agree on overlapping
angular charts. Simultaneous translation of source and field variables by
(a,b)->(a+2pi i,b-2pi i) preserves the kernels with the chart translated.
These assertions are internal parts of this one continuation proof.

The ordinary iteration is bounded by A^n/(n!)^2. The reflected iterations
are bounded by A^n/n!, because one fixed-endpoint characteristic variable
remains ordered even though the other lower endpoint moves. No smallness
of M, potential, original field, or Cauchy data is assumed.

Only the LOCAL reflection formula of Savina, arXiv:1009.1262v1, Theorem 3.1,
is used externally. P.md restates its complete zero-first-order local
specialization and verifies its hypotheses on the line t=0. Every estimate
needed to reach t=-T is proved here; the paper's global continuation sentence
and the inaccessible Yu theorem are not premises. Auxiliary logarithmic
fundamental solutions are not asserted globally single-valued.

Scope: this pays the stated actual deep analytic-domain input only if the
whole proposition is independently accepted. It supplies no common physical
fluid corridor for another material, no deep trace phase independence or
source Gram margin, no original passive-load/real-row realization, no routes
or positive-scale physical path, no whole-wall operational class, no H,
and no exact distinct equal-FF4 pair.

Direct native predecessors at the exact scopes used: be009316fe50f7a8
(original B, actual U_B and its matched analytic collar) and
edce6d1507222d53, one-obstacle part (actual exterior uniqueness, regularity,
source identity and conormal convention). AUTHOR findings are method leads
only. The substantial new proof is wholly internal to P.md.

===== END ACCEPTED STATEMENT =====

===== BEGIN ACCEPTED PROOF =====

# Proof of the actual deep-domain candidate

execution_backend: PHAROS. Worker closuredeep, round 2 preflight.
AUTHOR_UNVERIFIED. The entire original proposition is retained. The current
assignment authorizes preflight only; this proof is not a native acceptance.
All notation and the quantified conclusion are in S.md. Internal lemmas
below form one proof; none is a separately accepted predecessor.

## 1. The original field and the exact reduced equation

Native edce6d1507222d53, one-obstacle part and its proof section 0, gives
the unique smooth actual exterior solution and interior real analyticity.
Rotating about the d-axis preserves the original B, incident plane, zero
complete Dirichlet trace, and radiation condition. The rotated solution
therefore equals U_B. This is a symmetry of the actual complete problem,
not a projection or a replacement of the field by an angular average.

In the dimensionless meridian variables rho>0, Y the axisymmetric field
u satisfies

    u_(rho rho)+rho^(-1)u_rho+u_(YY)+u=0.

With v=sqrt(rho)u, direct differentiation gives

    u_rho=rho^(-1/2)v_rho-(1/2)rho^(-3/2)v,
    u_(rho rho)+rho^(-1)u_rho
              =rho^(-1/2)v_(rho rho)+(1/4)rho^(-5/2)v.

Thus, after X=rho-32,

    v_(XX)+v_(YY)+[1+1/(4(32+X)^2)]v=0.                 (1.1)

For zeta=X+iY and eta=X-iY, rho=(64+zeta+eta)/2, so (1.1) becomes

    v_(zeta eta)+[1/4+1/{4(64+zeta+eta)^2}]v=0.

Substitute zeta=8e^alpha and eta=8e^beta only in a presently available
local complex germ. Multiplying by zeta eta gives the coefficient c_hat
in S.md. This computation asserts no continuation of the germ yet.
On the real slice the equation is

    F_(tt)+F_(theta theta)+c(t,theta)F=0,
    c(t,theta)=4c_hat(t+i theta,t-i theta).               (1.2)

There are no first-order terms. The coefficient c is real analytic and
real valued for real t,theta. Its exact value is

    c(t,theta)=64e^(2t)
                   [1+1/{4(32+8e^t cos(theta))^2}].       (1.3)

The circle of minor radius 8 is t=0. The known exterior field defines
F for 0<=t<L, and native be009316fe50f7a8, proof section 1, gives the
matching analytic germ for a small negative t uniformly around the circle.
In particular this germ vanishes at t=0. That native fact supplies no
numerical depth, and none is inferred from it.

For later complex estimates, the known real field on each compact exterior
strip 0<=t<=T_1<L has a common positive holomorphic neighborhood and finite
sup norm. One may see this without an interior continuation assumption:
away from t=0 use the actual source identity of edce6d1507222d53,

    U_B(x)=p(x)-integral_(boundary B) Phi_k(x-y)q_B(y)dS_y,

only for exterior x. On a compact set separated from the wall, choose the
square root in Phi_k(z)=exp(ik sqrt(z dot z))/(4pi sqrt(z dot z)) near its
positive real value. Its power series and every fixed derivative converge
uniformly in the boundary integration variable. This gives the exterior
holomorphic extensions. Near t=0 use the paid be009 collar. Local extensions
agree on real open overlaps and hence on smaller complex overlaps.
A finite cover of one compact angular period supplies a common width.
Translating by angular periods gives a periodic extension in a sufficiently
small neighborhood of that real strip. The same construction applies to
its first and higher fixed derivatives.

## 2. Product charts and ordinary kernel

On |Re a|,|Re b|<L one has |8e^a|,|8e^b|<14 and

    |64+8e^a+8e^b|>36,
    |c_hat(a,b)|<=64e^(2L)(1/4+1/(4*36^2))=M.           (2.1)

Every D_c is a convex rectangle; -D_c is its reflected rectangle. Its
diameter is d_0, independent of c. The diagonal b=-a lies in E_c.
Both source P and evaluation Z below range over E_c, independently.

For fixed P define on holomorphic f

    (T_P f)(a,b)=integral_(a_P)^a ds
                         integral_(b_P)^b d tau c_hat(s,tau) f(s,tau).

All integrals here and below are over straight complex segments. They
remain in the declared rectangles. Set

    R_P=sum_(n=0)^infinity (-T_P)^n 1.                   (2.2)

For any bounded f, integration along the two segments gives by induction

    |T_P^n f(a,b)| <= ||f||_infinity
         M^n |a-a_P|^n |b-b_P|^n/(n!)^2.               (2.3)

To check the induction, parameterize the outer integrals by s=a_P+
sigma(a-a_P) and tau=b_P+lambda(b-b_P), with sigma,lambda in [0,1].
The inductive powers of |s-a_P| and |tau-b_P| contribute sigma^n and
lambda^n, each with integral 1/(n+1). This proves (2.3).
In particular the series converges absolutely and uniformly on E_c x E_c,
and its norm is at most sum A^n/(n!)^2<=exp(A).

Each term is jointly holomorphic in the two source and two field variables:
parameterize every segment on [0,1] as just done; its endpoints are
holomorphic functions of those variables and its integration path remains
in the coefficient domain on every compact parameter set. Differentiation
under these bounded integrals proves holomorphy. Locally uniform convergence
then proves holomorphy of R_P and convergence of derivatives on smaller
products by the Cauchy integral formula.

Equation R_P=1-T_P R_P gives its two characteristic data and, by one
derivative in each field variable, its differential equation. Conversely,
integrating that equation twice with the two data gives this integral
equation. For uniqueness on an open chart no boundedness assumption at
its boundary is needed: choose a smaller open rectangle D' with closure
inside D_c that contains a_P, -b_P, a and -b. Use D' x (-D') for the field
variables, and its compact closure for the sup norm of the difference.
Convexity retains every ordinary and reflected segment, including every
later moving endpoint; source and evaluation points remain in the interior.
Their difference E obeys E=(-T_P)^n E; (2.3) tends to zero. Every point
admits such a rectangle, so the solutions agree everywhere.

This is precisely the zero-first-order Riemann kernel: both complex
adjoint and original operators equal partial_a partial_b+c_hat.

## 3. Reflected kernels and the moving endpoint estimate

Put a_c=-b_P and b_c=-a_P; these belong to D_c and -D_c, respectively.
Define boundary data

    h_2(P;a)=R_P(a,-a),       h_1(P;b)=R_P(-b,b).

They are jointly holomorphic and bounded by exp(A). The compatibility
values are h_2(P;a_c)=1 and h_1(P;b_c)=1, by the ordinary kernel's
characteristic data.

For the second reflected kernel use

    (T_2,P f)(a,b)=integral_(-a)^b d tau
                           integral_(a_c)^a ds c_hat(s,tau) f(s,tau),
    V_(2,P)=sum_(n=0)^infinity (-T_2,P)^n h_2(P;.).        (3.1)

The first lower endpoint moves with a; the second remains a_c. All
endpoints stay in their rectangles: -a,b are in -D_c, and a_c,a are
in D_c. No assertion of nested intervals in the tau variable is made.
The estimate that is sufficient is instead

    |T_2,P^n f(a,b)| <= ||f||_infinity
                       (M d_0)^n |a-a_c|^n/n!.          (3.2)

For n=0 this is the definition of the sup norm. Suppose the estimate is
known for n. In the next application, the tau integration has length
|a+b|<=d_0. Along s=a_c+sigma(a-a_c), the inner value T_2,P^n f(s,tau)
is bounded by ||f|| (M d_0)^n sigma^n |a-a_c|^n/n!, uniformly in tau.
Integrating ds yields |a-a_c|/(n+1). Multiplication by M d_0 gives (3.2)
with n replaced by n+1. This proves the complete bound despite the
moving endpoint -s that occurs inside the next iterate.

Consequently (3.1) converges locally uniformly jointly in all four
variables, with |V_(2,P)|<=exp(A)exp(A)=exp(2A). Holomorphy follows
from segment parameterization and uniform convergence exactly as in
section 2, with no fixed-source restriction in the parameterization.

The resulting equation is

    V_(2,P)(a,b)=h_2(P;a)-T_2,P V_(2,P)(a,b).             (3.3)

At b=-a it gives the diagonal trace. At a=a_c the integral vanishes and
h_2(P;a_c)=1, giving the whole reflected characteristic datum. Differentiating
first with respect to b gives

    partial_b V_(2,P)(a,b)
             =-integral_(a_c)^a c_hat(s,b)V_(2,P)(s,b)ds.

Differentiating this identity with respect to a gives the PDE, with no
unaccounted derivative of a moving endpoint. Conversely, the PDE and
constant datum V_(2,P)(a_c,b)=1 give this last derivative identity by
integration in a. Integrating in b from -a to b then gives (3.3).
The same compact-rectangle uniqueness argument, now with (3.2), proves
uniqueness among all holomorphic solutions of these data. Explicitly, on
D' x (-D') the difference E has zero diagonal and characteristic data,
so E=-T_2,P E. Iterating n times and applying (3.2) to the finite sup norm
on the compact closure gives E(a,b)=0 as n tends to infinity. The fixed
endpoint remains -b_P at every iteration. The argument for V_1 uses
the fixed endpoint -a_P and (3.5).

For completeness the first kernel is constructed, not inferred from
symmetry of the coefficient. Define

    (T_1,P f)(a,b)=integral_(-b)^a ds
                           integral_(b_c)^b d tau c_hat(s,tau)f(s,tau),
    V_(1,P)=sum_(n=0)^infinity (-T_1,P)^n h_1(P;.).        (3.4)

The s integration has length |a+b|<=d_0. Parameterizing the tau segment
from the fixed endpoint b_c gives, by the same one-variable integration,

    |T_1,P^n f(a,b)|<=||f|| (M d_0)^n |b-b_c|^n/n!.      (3.5)

Thus this series is jointly holomorphic with norm at most exp(2A).
It has diagonal trace h_1(P;-a)=R_P(a,-a) and characteristic value 1 on
b=b_c. Differentiating its integral equation first in a gives
partial_a V_(1,P)=-integral_(b_c)^b c_hat(a,tau)V_(1,P)(a,tau)d tau;
differentiating in b gives the PDE. Conversely these integrations recover
the integral equation, and (3.5) proves uniqueness.

On a smaller product chart with four-variable boundary distance eta,
the Cauchy formula on a polydisc of radius any eta'<eta gives the derivative
bounds in (S4) with eta' in place of eta. Letting eta' increase to eta
gives the displayed bounds. The products contain both source variables;
in particular this pays the requested holomorphic source dependence.

No density from Savina's auxiliary substitution has been left unsolved:
in the present zero-first-order case the displayed integral equation for
V itself is equivalent to her density equation, with density -c_hat V.
The integrals are the lifted version of (4.38), with the same diagonal
and characteristic data. Estimates (3.2) and (3.5) prove their convergence
on each entire bounded chart, regardless of the size of A.

## 4. Compatibility of charts and of angular periods

If two angular rectangles overlap, their intersection D is again convex
and -D is the intersection of their negatives. For P,Z in D x (-D), all
the defining segments, diagonal evaluation points and their iterates remain
in this common product. The ordinary series is therefore literally the
same on both charts. Its two diagonal traces are the same; both reflected
series are then literally the same there. This proves joint compatibility
without appealing to a loop of analytic continuation.

Let delta_deck=2pi i. The coefficient is unchanged by a->a+delta_deck,
b->b-delta_deck. Shift P and Z in this way and shift the chart center by
2pi. Every ordinary segment translates into the corresponding ordinary
segment. For V_2 the fixed endpoint transforms as
-b_P -> -b_P+delta_deck, and the moving endpoint -a transforms as
-a -> -a-delta_deck; both are exactly the required shifted endpoints.
For V_1, -a_P -> -a_P-delta_deck and -b -> -b+delta_deck give the same
statement. The diagonal and the Riemann data also translate. Term by term,
all three kernels satisfy the simultaneous deck covariance stated in S.md.

These claims concern the jointly holomorphic R,V_1,V_2 on compatible lifted
charts. They impose no independent winding identification on a logarithmic
fundamental solution. In particular no unjustified global branch of such
a fundamental solution is needed.

## 5. The local formula being used, with exact hypotheses

External reference SAV10 is Tatiana Savina, *On non-local reflection for
elliptic equations of the second order in R^2 (the Dirichlet condition)*,
arXiv:1009.1262v1 (2010), Theorem 3.1, equations (3.2)-(3.3), together
with its definitions (2.6)-(2.8) and proof section 4. The primary text
read is the project's 25-page arXiv version. Its submission history lists
only v1. The later title-page typesetting date does not define a new version.

The complete specialization used here is this LOCAL assertion. Let
f(x,y) solve f_xx+f_yy+c(x,y)f=0 in a neighborhood of a segment of x=0,
where c is real analytic, and suppose f=0 on that segment. Put z=x+iy,
w=x-iy and C(z,w)=c((z+w)/2,(z-w)/(2i))/4. Let R_P solve the complex
adjoint Goursat problem with characteristic values 1 through P=(z_P,w_P).
Let V_1,V_2 solve that same adjoint equation with diagonal trace R_P on
w=-z, and characteristic values V_1(z,-z_P)=1,
V_2(-w_P,w)=1. Then for P near the segment, with Q=(-x_P,y_P),

    f(P)=-f(Q)+(1/(2i)) integral_E^Q
          [(f V_x-V f_x)dy-(f V_y-V f_y)dx],
    V(P;z,w)=V_1(P;z,w)-V_2(P;z,w),                     (5.1)

where E is on the segment and the path is contained in a sufficiently
small valid neighborhood. Derivatives in the integral are in the FIELD
variables; P is held fixed. For complex f apply the real theorem to its
real and imaginary parts and add. The coefficient c_0 of (3.3) is exactly
1 because both first-order coefficients vanish.

In the present application x=t, y=theta. The line t=0 is nonsingular,
algebraic, and noncharacteristic; its Schwarz functions are w=-z and
z=-w, both with nonzero derivative -1. Equations (1.2)-(1.3) give exactly
the required analytic real coefficient, including the rho potential.
The native matched germ supplies a genuine solution on both sides of
the line, and its Dirichlet datum is zero. Section 2 is precisely (2.8)
with A=B=0. Section 3 constructs the exact reflected data of Theorem 3.1.
Uniqueness proved there identifies these kernels with the local kernels
in that theorem. Thus every local hypothesis of (5.1) is met.

Only (5.1) near t=0 is imported. Lemma 4.1 of the paper proves local
convergence; its section 4.3 retains logarithmic branching. The assertion
after (4.38) is not used as a global theorem or as our convergence estimate.
Yu's abstract and Melenk's ordinary representation theorem are not used
as reflection premises.

## 6. An exterior-only expression throughout the required depth

Fix an angular chart and -L<t<0, with theta in its real angular interval.
Let f denote the actual exterior F, and put

    P(t,theta)=(t+i theta,t-i theta),
    Z_r(theta)=(r+i theta,r-i theta),
    D_theta^Z=i(partial_a-partial_b),
    V=V_1-V_2.

Define a new function exclusively from the known exterior field by

    f^-(t,theta)=-f(-t,theta)
       -(1/(2i)) integral_0^(-t)
          [f(r,theta) D_theta^Z V(P(t,theta);Z_r(theta))
                -V(P(t,theta);Z_r(theta)) f_theta(r,theta)]dr.          (6.1)

This is the full formula (5.1) along the radial path (r,theta) from
E=(0,theta) to Q=(-t,theta); dy=0 and dx=dr. No integral term is dropped.
All physical input points obey 0<=r<=-t<L, so are in the known exterior
or on its paid analytic boundary germ. All source and field coordinates
are in E_c, with positive margins on every smaller strip.

To verify real analyticity of (6.1) at any point, write r=-lambda t,
0<=lambda<=1. Then the second term is

    (t/(2i)) integral_0^1
      [f(-lambda t,theta) D_theta^Z V(P;Z_(-lambda t))
                     -V(P;Z_(-lambda t))f_theta(-lambda t,theta)]
                                                               d lambda. (6.2)

The compact real path of exterior arguments has a common small holomorphic
neighborhood by section 1. A small complex polydisc in (t,theta) keeps
every path argument inside it, and keeps the four kernel arguments inside
their product chart. The integrand is holomorphic there, uniformly bounded
for lambda in [0,1]. Differentiation under this fixed real integral proves
holomorphy on that polydisc. In particular f^- is real analytic on the
entire connected real rectangle (-L,0) x I_c.

For negative t sufficiently near zero, (5.1) says f^- equals the original
matched germ. Hence the real-analytic residual

    f^-_(tt)+f^-_(theta theta)+c(t,theta)f^-

vanishes on a nonempty open subset of that connected rectangle. It vanishes
on the whole rectangle: for a real-analytic function the set of points
with zero full Taylor jet is closed by continuity and open by its convergent
power series; starting from the open zero set propagates zero through a
connected rectangle. This applies to the real and imaginary parts.
Thus (6.1) solves the required PDE at every depth -L<t<0.

This identity argument does not assume a continuation at the desired
depth. Formula (6.1) has already constructed an everywhere analytic
function there from the paid exterior data and the convergent kernels.
Only its local identification used the shallow germ.

## 7. Fixed-order bounds, an explicit common analytic margin

Set T=log(400/237), T_1=(T+L)/2 and

    nu=(1/8) min(L-T,1/8)>0.

Use the 32 centers theta_m=m pi/16, 0<=m<32, and all their translates
by 2pi. The smaller intervals |theta-theta_m|<1/8 cover the real circle:
the distance to the closest center is at most pi/32<1/8. The wider
intervals of radius 1/4 define the kernel charts. For every real pair
-T<=t<=0 and theta in one of these smaller intervals, the source and
every radial evaluation point have coordinate distances at least 8nu
from their respective chart boundaries.

By section 1 choose epsilon_e>0 and B_e<infinity such that f is
holomorphic and bounded by B_e on the complex epsilon_e neighborhood
of [0,T_1] x the angular circle, and also of the wall at t=0.
Distances in (t,theta) are coordinatewise; angles are taken in local
lifts and matched by periodicity. Shrink epsilon_e if necessary so that
this is one matched extension. On its epsilon_e/2 neighborhood,
|f_theta|<=2B_e/epsilon_e by a Cauchy circle.

Choose

    epsilon=min(nu,epsilon_e/4,(T_1-T)/4)>0,
    K_0=2exp(2A),        K_1=2K_0/nu,
    H=B_e[1+(T_1/2)(K_1+2K_0/epsilon_e)].                (7.1)

Perturb t,theta in a complex polydisc of radius epsilon around any of
the stated real points. Each of the four kernel coordinates changes by
at most 2epsilon, leaving at least 6nu of margin. For every lambda the
exterior argument (-lambda t,theta) lies in the epsilon_e/2 neighborhood
of the original compact exterior strip. Also |t|<=T+epsilon<T_1.
Thus |V|<=K_0 and |D_theta^Z V|<=K_1 by source/field Cauchy estimates,
and (6.2) gives |f^-|<=H on this polydisc. Cauchy's formula therefore gives

    |partial_t^a partial_theta^b f^-(t,theta)|
                         <=a! b! H epsilon^(-a-b)        (7.2)

for every pair of nonnegative integers a,b at every point with
-T<=t<=0. The derivative here includes the moving endpoint and all
source dependence, because it differentiates the full holomorphic
expression (6.2). The same estimates hold for both complex components.

This proves fixed-order control using only finite constants of the actual
exterior field. The constants need not be small or economically useful.
They are independent of the chosen housing radius b.

## 8. Whole-circle gluing, original Cauchy data, and the physical domain

On overlaps of real angular intervals, section 4 identifies both kernels;
the exterior data and the path in (6.1) are also identical. The values
f^- therefore agree there. Under theta->theta+2pi, the simultaneous deck
covariance of the kernels and the actual exterior periodicity leave (6.1)
unchanged. Consequently the negative strip carries one single-valued
2pi-periodic real-analytic solution. Near t=0 it agrees with the paid
germ, so it joins analytically to the original field for t>=0.

For rho>0 and s=sqrt((rho-32)^2+Y^2) in (8e^(-L),8), set

    u_new(rho,Y)=rho^(-1/2) f^-(log(s/8),arg((rho-32)+iY)).             (8.1)

The angle is taken modulo 2pi; the preceding periodicity makes (8.1)
single-valued. Here rho>=32-s>24, so its square root is unambiguous and
positive on the real meridian. Equations (1.1)-(1.2) reversed show that
u_new solves the axisymmetric Helmholtz equation. It agrees with the
original u on the common analytic collar of s=8. Set it equal to u
everywhere outside s=8, including all points near the rotation axis.
Only the new region is defined through (8.1); no singular meridian
coordinate is introduced near that axis.

Rotating this matched field around d and scaling back by k defines W
on the union of the complete known exterior, the original analytic collar
(including s=8), and the whole layer 8e^(-L)<s<8. Since
8e^(-L)=32/7<237/50, restriction gives all of G_(b_*).
The agreement in the analytic collar guarantees (Delta+k^2)W=0 across
the original wall, W=0 there, and its full normal derivative is the
original q_B. In particular, by native edce6d1507222d53, this density is
the actual partial_nu p-Lambda_B(p|boundary B). It was never a selectable
datum. The outgoing condition and complete FF4 at infinity are unchanged
because W=U_B on the entire original exterior.

The new field and W_old agree in that same collar and in G_(8/k).
Their overlap contains the connected complete old exterior G_(b_initial),
so analytic uniqueness makes them equal on it. The complement of a solid
torus with minor radius <32/k is connected; the elementary meridian-path
argument in be009's proof section 1 applies to b_* as well. Any two
continuations on G_(b_*) agreeing in G_(8/k) therefore agree everywhere,
by the analytic uniqueness argument recalled in section 6.

## 9. All housing walls and the exact limit of this result

The function

    x -> sqrt((k sqrt(x_1^2+x_2^2)-32)^2+(k x_3)^2)

equals k times the Euclidean distance to the core circle of radius 32/k
in the plane x_3=0. Distance to any fixed set is 1-Lipschitz: apply the
triangle inequality before taking the infimum. Therefore, if b is in
[19/(4k),b_initial] and dist(x,boundary C_b)<=1/(400k), then x belongs
to K_h in S.md. Its lower radial bound is 1899/400, strictly larger
than 237/50=1896/400; its upper bound is 3201/400<14. This proves compact
containment in the domain just constructed, with a positive uniform
margin from its inner edge.

The field is real analytic on a neighborhood of that entire compact set.
It consequently has bounded Cartesian derivatives of every fixed order
there. More constructively, (7.2) controls its negative-t portion, the
known exterior field controls its small positive-t portion, and the maps
rho, s, log(s/8), local angle and rho^(-1/2) have bounded derivatives of
every fixed order on a finite atlas of K_h. Their denominators are bounded
away from zero since s>=1899/400 and rho>=32-3201/400>0. The finite chain
and product rules give constants M_j as in (S1), including the physical
k factors. These constants are chosen once, before b varies.

For the claimed common holomorphic neighborhood, use polydiscs in the
same complex Cartesian coordinates associated to (e1,e2,e3), centered at
real points of K_h, on which W extends holomorphically. Take each real
box inside the real analytic domain, where its extension equals W.
Choose a finite subcover of K_h. If two polydiscs intersect, each pair of
their coordinate discs intersects. Their centers are real, so the
corresponding real open intervals intersect. Their product gives a real
open box inside the complex intersection. Both extensions equal W there;
successive one-variable identity theorems give equality on a complex open
box, and then throughout the connected intersection of the polydiscs.
Thus they define one holomorphic function on their finite open union O.
Compactness gives dist(K_h,C^3\O)>0. Choose tau>0 smaller than half this
distance. The closed complex tau-neighborhood of K_h is compact in O;
the extension is bounded there. This supplies the additional assertion
of S.md in the physical Cartesian variables, with no monodromy assumption.

The constructed part of the shell lies inside the material of B. It is an
analytic continuation of the original field, not automatically physical
fluid for a second body. This proof makes no claim that its trace on a
deeper C_b has independent real phases or a useful source Gram. It gives
no real-row/passive-load or route construction, no controlled motion of
either original wall, no target price, no input class for first reuse,
and no original distinct equal-FF4 pair. Those are subsequent mathematical
obligations, not consequences of the present domain proposition.

===== END ACCEPTED PROOF =====

===== BEGIN TERMINAL VERIFICATION REPORT =====

{
  "verification_report": {
    "summary": "Verified the statement and Sections 1–9 sequentially using text-only reasoning. The fact-graph statements and relevant proof sections of be009316fe50f7a8 and edce6d1507222d53 supply the stated original field, shallow matched collar, exterior uniqueness, regularity, and source conventions. Their use introduces no unproved residual-narrowing premise. Section 1 correctly derives axisymmetry and the transformed equation, including the inverse-square potential. Sections 2–3 establish the ordinary and reflected kernels: the ordinary iterates have two factorial denominators, while each reflected operator retains a fixed-endpoint ordered variable giving the required single factorial. These estimates prove convergence, uniqueness, joint source/field holomorphy, and bounds (S2)–(S4). Section 4 correctly establishes chart compatibility and simultaneous angular-period covariance. ArXiv theorem searches returned no matching statements; subsequent web retrieval verified the exact local specialization of Theorem 3.1, equations (2.6)–(2.8), (3.2)–(3.3), and the cited local-convergence statement in Lemma 4.1 against [Savina, arXiv:1009.1262v1](https://arxiv.org/pdf/1009.1262v1). The reflection sign, reflected characteristic data, coefficient normalization, and local hypotheses agree. Section 6 constructs an analytic function from exterior data before using the analytic identity theorem to establish its equation throughout the negative strip; this is not circular. Section 7 supplies positive uniform margins and valid derivative estimates, including source dependence. Section 8 glues the periodic meridian continuation into the physical domain, reaches 32/(7k) < b_*, preserves the complete original Cauchy data and exterior field, and proves agreement with W_old and uniqueness on the connected exterior. Section 9 correctly places every specified wall neighborhood in K_h, whose inner bound 1899/400 exceeds 237/50 = 1896/400, and obtains (S1) by compactness. Its overlapping real-centered polydisc argument also establishes a bounded single-valued holomorphic extension on one positive complex neighborhood of K_h. No critical errors, gaps, or applicable hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

===== END TERMINAL VERIFICATION REPORT =====

This acceptance pays the analytic-domain input for one fixed original field.
It does not create common physical fluid or prove deep source/phase/Gram,
passive-load, real-row, route, positive-scale corridor or operational-class
claims. It is not a new H or exact CB-pair theorem. R30's independent firstH
and any conditional R46 source consumer keep their own scopes and statuses.
The original Goal is untouched; this is one bounded round with no successor.
