# closuredeep round1 complete author packet

AUTHOR_UNVERIFIED. No fact_submit authorized or performed. The following are the complete frozen files, not excerpts. Direct native predecessors be009316fe50f7a8 and edce6d1507222d53 at the scopes stated in S/P; essential external reference SAV10 local Theorem3.1 only.

===== BEGIN S.md =====

# Actual original torus continuation by lifted reflection

execution_backend: PHAROS. Worker closuredeep, round 1, 2026-10-23.
Status: **AUTHOR_UNVERIFIED**. This is one complete proposition candidate.
The current expansion contract forbids a worker fact_submit. No acceptance,
original equal-data pair, or first-reuse H is claimed.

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

===== END S.md =====

===== BEGIN P.md =====

# Proof of the actual deep-domain candidate

execution_backend: PHAROS. AUTHOR_UNVERIFIED; no native gate in this round.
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
its boundary is needed: restrict any two candidate solutions to a compact
smaller rectangle containing the source, evaluation point and all segments.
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
uniqueness among all holomorphic solutions of these data.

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
on the union of the complete known exterior and the whole layer
8e^(-L)<s<8. Since 8e^(-L)=32/7<237/50, restriction gives all of G_(b_*).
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

For the claimed common holomorphic neighborhood, take local complex
polydiscs centered at real points of K_h on which these analytic coordinate
formulas and W extend. Choose their real restrictions inside the analytic
real domain and a finite subcover. When two such polydiscs intersect,
their real coordinate intervals also intersect, so their intersection
contains a real open box; the extensions coincide there and hence throughout
the connected complex intersection. Shrinking the resulting open union
slightly around the compact K_h gives a single-valued complex neighborhood
of positive Euclidean width, and a still smaller closed neighborhood gives
a finite sup bound. This supplies the additional assertion of S.md.

The constructed part of the shell lies inside the material of B. It is an
analytic continuation of the original field, not automatically physical
fluid for a second body. This proof makes no claim that its trace on a
deeper C_b has independent real phases or a useful source Gram. It gives
no real-row/passive-load or route construction, no controlled motion of
either original wall, no target price, no input class for first reuse,
and no original distinct equal-FF4 pair. Those are subsequent mathematical
obligations, not consequences of the present domain proposition.

===== END P.md =====

===== BEGIN RESULT.md =====

# Result: complete author candidate for the actual deep domain

execution_backend: PHAROS. Status: AUTHOR_UNVERIFIED.

The assigned analytic-domain question has an affirmative complete proof
candidate in S.md/P.md. It constructs a single periodic continuation of
the ACTUAL original unit-plane U_B on all of G_(C_(237/(50k))), matched
to native be009's collar and the original q_B. It supplies one fixed
1/(400k) neighborhood of every whole housing wall
19/(4k)<=b<=b_initial and common finite bounds of every fixed C^j order.

The new carrying estimate is

    |T_2^n f(a,b)| <= ||f|| (M diam D)^n |a+b_P|^n/n!,

and its first-kernel counterpart ordered in b. The endpoint in the other
variable can move because its integration length stays bounded by diam D.
This establishes the reflected kernels on full convex lifted charts, with
joint source holomorphy, Cauchy derivative bounds and deck covariance.
The ordinary kernel is separately constructed with the double-factorial
bound. No potential smallness is assumed.

The full LOCAL Savina reflection formula acts on the actual known exterior
field and its derivative. Its right side is then explicitly analytic
throughout the required negative log strip. Local equality to the paid
germ forces its PDE residual to vanish on the entire connected strip.
Overlap and deck compatibility give the whole-circle field. Division by
sqrt(rho), rotation and equality on the collar give the complete 3D W.

No native fact_submit was made: PARALLEL12_COMMON.md explicitly reserves
the sole gate for the main agent after these bounded author probes. Thus
this is NOT a verified fact and cannot be cited as one downstream.

Route worth continuing: **yes**, through one independent whole-proof read
and, if the main agent releases it, one whole native verification. The
analytic input should not be consumed as accepted until that succeeds.
There is no remaining internal estimate marked as a hypothesis in this
candidate; its correctness still requires independent assessment.

The next mathematical obligations after acceptance would concern the
actual deep trace, full source Gram, original passive load and real rows,
routes and positive-scale geometry, common physical fluid, and an
independently specified whole-wall input class. The continued shell is
inside B's material; the present result supplies none of those physical
objects or prices. H, a first actual reuse class and an exact distinct
equal-FF4 pair remain open. No automatic successor is started here.

===== END RESULT.md =====

===== BEGIN SELF_AUDIT.md =====

# Whole-candidate self-audit

AUTHOR_UNVERIFIED. An author audit is not independent verification.
No computation, auxiliary agent or verifier was used.

1. Actual input: native be009's B has major radius 32/k and minor radius
   8/k, its plane is exp(ik x_3) with coefficient one, and its collar
   fixes the original normal derivative. No interior real-layer evaluation
   is used. Native edce's actual layer formula appears only in the exterior
   to explain its known complex regularity.
2. Gauge: differentiating rho^(-1/2)v leaves the positive term
   v/(4rho^2). The conformal log factor is 64e^(alpha+beta). Neither
   term is discarded. All first-order coefficients are exactly zero.
3. Domain: |64+8e^alpha+8e^beta|>36 on the product strips. The needed
   target has T<L because 1600<1659. Each reflected endpoint belongs to
   its convex rectangle, including every endpoint in later iterates.
4. Ordinary/reflected distinction: R has two characteristic data and a
   (n!)^-2 estimate. Each V_j also carries its full diagonal R trace.
   Equations (3.1) and (3.4), not the R estimate, pay their convergence.
5. Moving endpoint: a_c=-b_P is fixed throughout T_2 iteration. Although
   the lower tau endpoint changes from -a to -s, its length is always
   <=diam D. Integrating sigma^n over the retained ordered a segment
   gives 1/(n+1). T_1 retains the ordered b segment. This does not require
   an invalid ordering of both variables or a contraction constant <1.
6. PDE/data equivalence: for V_2 differentiate first in b, then a.
   For V_1 differentiate first in a, then b. This removes the moving
   endpoint before the second derivative. The characteristic corner
   compatibility equals 1 by the correct Riemann datum.
7. Source dependence: the series terms are jointly holomorphic in all
   four variables, and the uniform majorants include moving source
   endpoints. The derivative bounds are four-variable Cauchy bounds.
8. Local theorem only: SAV10 Theorem 3.1 is used on the straight algebraic
   line t=0 and with the exact zero-first-order operator. The complete
   reflected integral remains. The global sentence after (4.38), the
   book it cites and the inaccessible Yu theorem are not premises.
9. No circular continuation: the right side of (6.1) uses f at r>=0.
   Its analyticity is proved before applying identity to its PDE residual.
   Real-analytic identity propagates zero for that already constructed
   residual; it does not assume the unknown continuation exists.
10. Gluing: chart restrictions use identical segment series on their
    convex intersections. The simultaneous deck transformation changes
    both source and field arguments. Exterior f is actually periodic.
    No independent logarithmic winding is quotiented out.
11. Physical domain: only the toroidal layer uses the meridian formula;
    near the rotation axis the old complete exterior field is retained.
    The joining collar is an open equality region, so the PDE and
    original Cauchy data persist across the original wall.
12. Uniform housing bounds: distance to the fixed core circle is
    Lipschitz. The entire r_*=1/(400k) wall neighborhoods belong to one
    fixed compact set separated from the new inner boundary by 3/(400k).
    Constants depend on the actual fixed exterior analytic norm and can
    be very large. No useful small control price is asserted.

## Counterexample-oriented sign and variable-potential test

This is a hand calculation that tests (6.1); it is not an extra predecessor.
Take the scalar equation f''(t)+lambda t f(t)=0, f(0)=0, f'(0)=1, with
no theta dependence. Its analytic Taylor solution is

    f(t)=t-lambda t^4/12+O(lambda^2 t^7).

For P=(-x,-x) in characteristic coordinates, x>0, the test coefficient
is C(a,b)=lambda(a+b)/8. At the field point Z=(r,r), first-order iteration
of the displayed V_2 equation gives

    (V_2,a-V_2,b)(r,r)
       = integral_(-x)^x [C(s,-r)-C(s,r)]ds +O(lambda^2)
       =-lambda r x/2+O(lambda^2).

The first-kernel expression gives +lambda r x/2. Hence V=V_1-V_2
satisfies D_theta^Z V=i lambda r x+O(lambda^2), and V(r,r)=0 by the
interchange symmetry of the two displayed equations. Formula (6.1) then
has correction

    -(1/(2i)) integral_0^x r (i lambda r x)dr
                       =-lambda x^4/6.

Together with -f(x)=-x+lambda x^4/12+O(lambda^2 x^7), this yields
-x-lambda x^4/12+O(lambda^2 x^7)=f(-x), with the correct sign and factor.
The naive point-to-point odd reflection would already fail at this order.
For C=0 the same equations give R=V_1=V_2=1 and recover odd reflection.
These tests did not refute the candidate; they do not prove it.

## Remaining risk and release boundary

The substantial new step is a simple but global majorant. Its ordered
variable, its exact equivalence to the two Cauchy-Goursat problems, and
the use of the local formula are the priority independent-review points.
Nothing has been promoted to the fact graph in this round. Author status
is preserved throughout all publication and report files.

===== END SELF_AUDIT.md =====

===== BEGIN PARAMETER_COST_LEDGER.json =====

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED",
  "order": [
    {"name":"k,d,p,B,U_B,q_B", "choice":"Original fixed physical data; p=exp(ik d.x) with coefficient one, B major32/k minor8/k", "depends_on":"Original problem and be009316fe50f7a8, edce6d1507222d53"},
    {"name":"L", "value":"log(7/4)", "purpose":"Coefficient product strips; denominator strictly larger than36"},
    {"name":"b_star,T", "value":"237/(50k), log(400/237)", "inequality":"T<L since1600<1659"},
    {"name":"D_c", "value":"|Re a|<L, |Im a-theta_c|<1/4", "purpose":"Convex charts for source and field variables; partner is -D_c"},
    {"name":"M,d0,A", "value":"M=49(1+1/1296), d0=2sqrt(L^2+1/16), A=M*d0^2", "cost":"|R|<=exp(A), |V_j|<=exp(2A); no smallness"},
    {"name":"kernel_derivatives", "value":"gamma!*eta^(-|gamma|)*exp(2A)", "domain":"Four-variable source/field products at distance>=eta from chart edges"},
    {"name":"angular_cover", "value":"32 centers m*pi/16, m=0,...,31; smaller radius1/8; larger radius1/4", "inequality":"pi/32<1/8"},
    {"name":"T1,nu", "value":"T1=(T+L)/2; nu=min(L-T,1/8)/8", "purpose":"Positive common kernel margins"},
    {"name":"epsilon_e,B_e", "choice":"Positive holomorphic width and finite sup norm of actual exterior f around [0,T1] times the whole angular circle", "depends_on":"Fixed actual U_B, matched native collar and off-wall source representation", "warning":"No numeric lower bound or economical norm bound asserted"},
    {"name":"epsilon", "value":"min(nu,epsilon_e/4,(T1-T)/4)>0", "purpose":"Every source, integration point and actual field argument remains in its paid domain"},
    {"name":"K0_kernel,K1_kernel,H", "value":"K0_kernel=2exp(2A); K1_kernel=2K0_kernel/nu; H=B_e[1+T1(K1_kernel+2K0_kernel/epsilon_e)/2]", "cost":"|partial_t^a partial_theta^b f_minus|<=a!b!H epsilon^(-a-b)"},
    {"name":"r_star,K_h,M_j", "value":"r_star=1/(400k); radial shell[1899/400,3201/400]; finite physical Cartesian C^j bounds", "depends_on":"Fixed k, actual field norm, kernel constants, finite coordinate atlas", "uniform_over":"Every b in[19/(4k),b_initial]", "not_uniform_over":"Other bodies, new source families or changing designs"}
  ],
  "physical_control_costs": "Not supplied. This is a continuation-domain result, not an executed shape path or H."
}

===== END PARAMETER_COST_LEDGER.json =====

===== BEGIN EXTERNAL_REFS.json =====

[
  {
    "key": "SAV10",
    "authors": ["Tatiana Savina"],
    "title": "On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition)",
    "arxiv": "1009.1262v1",
    "year": 2010,
    "paper_id": "1009.1262v1",
    "theorem_id": "Theorem 3.1",
    "cited_for": "Only the local reflection identity specialized in P section5 to a zero-first-order planar operator and the line t=0. Definitions2.6-2.8 and full section4 read; all global domain and convergence estimates are proved internally.",
    "primary_url": "https://arxiv.org/abs/1009.1262v1",
    "grounding": "Matlas query for Savina non-local reflection returned irrelevant results. Exact primary arXiv record, primary PDF/text and theorem were read as fallback; submission history lists only v1. No abstract-only theorem is used."
  }
]

===== END EXTERNAL_REFS.json =====

===== BEGIN SOURCE_READ_LEDGER.md =====

# Actual reading and dependency ledger

execution_backend: PHAROS. This records this worker's reads, not another
reader's claimed scope. No worker-private sibling file was opened.

| Source | Actual scope and use |
|---|---|
| TASK.md | Complete current assignment. |
| activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PARALLEL12_COMMON.md | Complete. Located after two wrong-path read attempts; no parent scan. Author-only, one bounded round, no fact_submit, no automatic successor. |
| PROBLEM.md | Complete 74-line original target and direction overrides. No target changed. |
| OPERATOR.md | Current opening lines1-40. |
| expert_guidance/GUIDANCE.md | Current opening1-32 and do-not-cite376-386. Targeted keyword locator output was truncated and is not a whole-file read. |
| materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md | Complete file read; combined-display omission in sections4.1-4.3 restored by bounded reads102-124,118-177,140-164. FirstH and physical-scope limits retained. |
| subagents/sub65/DEEP_REFLECTION_METHOD_ADVICE.md | Complete including exact-source ledger. Method advice only; no unverified theorem adopted. |
| GM ece47e9c92666e96 | Full plan retrieved. Source/parameter/deck-gluing obligations retained. |
| GM 1a5288a045f75c9b, d1c2c6b5a40b0949, d37650b17d92e9f2, 7849734b3496753f | Search summaries only, except the complete new method advice just listed. R44 spectral packet not claimed fully read or used as a predecessor. |
| Native be009316fe50f7a8 | Fresh fact_get with proof. Original statement object definitions and complete proof section1 read, including actual collar construction; proof section2 symmetry discussion also displayed. Remaining construction is not needed or claimed fully read. Historical AUTHOR wording in native payload does not change native fact status. |
| Native edce6d1507222d53 | Fresh fact_get with proof. Statement one-obstacle assertions1-4 and proof section0 exterior uniqueness/regularity/analyticity read. Source formula and actual conormal convention are used at their native statement scope. No two-wall claims used. |
| literature/papers/1009.1262v1.txt | Primary lines1-108 and175-1056 read in bounded displays. This includes definitions2.6-2.8, Theorem3.1, and FULL section4: local series, local convergence, branching, contour deformation, and global discussion4.37-4.38. The initial extra read1060-1210 was not needed as a premise. Unread portions109-174 and1211-end are not claimed read. |
| Savina primary arXiv record | Fresh version history: only v1,7Sep2010. Exact title/theorem source checked. Narrow correction search found no relevant correction; not a proof none exists. Journal revision not used. |
| literature/papers/Melenk_1997_07_Bergman_Vekua.txt | Lines1170-1325, section3.1 and opening3.2. Ordinary Riemann product-domain/Volterra background only; no theorem from it is a carrying reflection premise. |
| Yu1971 DOI10.1137/0120038 | Not retrieved or used by this worker. Advice's primary-abstract-only limitation respected; another helper owns that full-text audit. |
| Worker skills | query-memory, obtain-immediate-conclusions, direct-proving, search-math-results, verify-proof and construct-counterexamples read. Direct proof and source-reading methods applied; no verifier call because current task explicitly reserves the sole gate. |

Searches: native gm_search recalled current route, obstacles and verification
traces; native fact_search ran before the subgoal, with no equivalent lifted
continuation fact found. Matlas query "Savina Non-local reflection of elliptic
equations Theorem 3.1 reflection Cauchy Goursat" returned unrelated statements,
so primary arXiv/web fallback was used. No failure of retrieval was treated
as mathematical nonexistence. Public queries contained no private proof.

Direct proposed fact predecessors: be009316fe50f7a8 and edce6d1507222d53 only.
Essential external reference: SAV10, local Theorem3.1 only, with structured
metadata in EXTERNAL_REFS.json. All domain estimates, reflected kernels,
source holomorphy, matching, periodicity and physical consumer are proved
inside P.md. No mathematical computation was required.

Primary bytes checked in this round:

- Savina PDF SHA-256: 0e63b73f682052255740eab9faff69618bf3b924561dcf996edff86988e828d5.
- Savina text SHA-256: 5bd94ecdf523e7b071a68fba161ea76c47f75ae710fee75293fdde3e75d551d3.
- Melenk text SHA-256: d57200d154bd8356ada178a9b45b3cc98ffef1be1d225d961f4e73144241ed43.

===== END SOURCE_READ_LEDGER.md =====

===== BEGIN STATE_DELTA.json =====

{
  "execution_backend":"PHAROS",
  "worker":"closuredeep",
  "round":1,
  "status":"AUTHOR_UNVERIFIED_COMPLETE_CANDIDATE",
  "assignment":"Actual original U_B continuation to G_C_(237/(50k)) with common finite C^j bounds near all assigned whole housings",
  "new_mechanism":"One retained ordered characteristic variable gives a factorial majorant for each reflected kernel despite the other moving endpoint",
  "completed_in_candidate":["ordinary kernel", "both reflected Cauchy-Goursat kernels", "joint source holomorphy", "fixed-order bounds", "overlap and deck covariance", "full local reflection formula applied to actual exterior field", "global analytic expression and PDE identity", "actual collar and q_B matching", "physical rotation and complete exterior gluing", "common whole-housing neighborhoods"],
  "native_fact_submit":false,
  "reason":"Explicit PARALLEL12 common contract reserves the sole gate for main after author probes",
  "route_worth_continuing":"yes",
  "next_step":"Independent complete S/P review, then main-controlled whole gate if released; no downstream fact use before acceptance",
  "unpaid":["common physical fluid corridor", "deep trace phase/Gram margins", "original passive load and real rows", "routes and positive-scale geometry", "operational whole-wall input class", "H", "exact distinct equal-FF4 pair"],
  "automatic_successor":false
}

===== END STATE_DELTA.json =====

===== BEGIN DEPENDENCY_GRAPH.mmd =====

flowchart TD
    B[be009: actual original torus and shallow matched collar] --> C[One complete AUTHOR continuation candidate]
    E[edce: actual exterior, source and uniqueness] --> C
    S[Savina 1009.1262v1 Theorem3.1: local formula only] --> C
    I[Internal ordered Volterra estimates, holomorphy and deck compatibility] --> C
    C --> W[Claimed actual W on G_C_237/50k and common fixed-order housing bounds]
    W -. acceptance required .-> G[Main-controlled whole verification]
    G -. separate mathematical work .-> P[Physical corridor, source family and operational class remain unpaid]

===== END DEPENDENCY_GRAPH.mmd =====

===== BEGIN CHECKSUMS.sha256 =====

e24f5d20334a3874ed707400f2fef52e776f5597c151d2cdbbbb17aef5f02e7f  round1/S.md
d6a126d60048ab40b1cde2e3d27eda5cf3dd997b84b4d90928a7719f1b963599  round1/P.md
1f99fe7dbbbafb710b24c6ed88b5369d6ade04dc3bae4621bdc501f2a79a08e0  round1/RESULT.md
400b4da179f0d1469b899e258a7b43eb05290a03cfa7747c1ce1e89f3236489e  round1/SELF_AUDIT.md
6e90c8c93b186deb8e553b71accd6f03419447357dc656a1a18cb3ee65301c1c  round1/PARAMETER_COST_LEDGER.json
999ca4a635e5e2f8ae4bd3e46161f494175d835f1bb53ffcc78181a68cac040f  round1/EXTERNAL_REFS.json
ebbddef3dbf8eb88e7040f3cdb9f01e715e14cc9872a7e4c703410d6935c3a09  round1/SOURCE_READ_LEDGER.md
980d4d038c086da9f63c0a53ccb0daca3f0477cc0dcd2dd53540bc813fcdf3cb  round1/STATE_DELTA.json
c24790081fa88ffc0d9e2e3c7d6cb8488c93da4a4933ab94b9232a51058e201b  round1/DEPENDENCY_GRAPH.mmd

===== END CHECKSUMS.sha256 =====
