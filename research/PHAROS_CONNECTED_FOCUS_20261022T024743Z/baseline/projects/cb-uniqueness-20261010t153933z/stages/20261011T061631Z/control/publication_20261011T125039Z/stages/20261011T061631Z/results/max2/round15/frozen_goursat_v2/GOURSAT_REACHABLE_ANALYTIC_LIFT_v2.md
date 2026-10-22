# Full circular analytic synthesis and convergence rigidity from angular data

Status: COMPLETE AUTHOR DERIVATION, UNVERIFIED. Not in the round11 native
submission. This is one coherent analytic reconstruction/lifting result,
not a claim of convergence of a normalized formal seed. The MAIN12
Goursat argument was seen before this author proof; no independent review
or novelty claim is made. The only fact-graph premises are
9186596065d1c965 (original circular PDE) and c3b12ad171482057 (complete
strict-cone formal classification). All analytic estimates below are
proved internally. No external theorem is imported.

## Statement and definitions

Let k,kappa>0, let theta belong to T=R/(2pi Z), and regard z=X+iY and
w=X-iY as independent complex variables. Put

 P V=4 partial_z partial_w V+
 [k^2+kappa^2(1-kappa(z+w)/2)^(-2)(partial_theta^2+1/4)]V.

A formal transverse series has smooth complex periodic coefficients in
theta. Its pure projection pi keeps exactly the monomials for which
at least one of the z,w exponents is zero, counting the constant once.
Write its pure data as

 H=h_0(theta)+sum_(q>=1)[h_q^+(theta)z^q+h_q^-(theta)w^q].

For a Taylor/Fourier series F=sum f_(a,b,ell)z^a w^b exp(iell theta),
with a,b nonnegative integers and ell an integer, define

 ||F||_(rho,tau)=sum |f_(a,b,ell)| rho^(a+b) exp(tau|ell|),
 rho>0, tau>=0.

A finite norm defines the corresponding coefficient l1 Banach space;
its pure subspace is closed. Let

 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
 c_ell=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F),
 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                 (1)

The notation T in (1) is a synthesis operator, not the theta circle.
For 0<rho<1/kappa set

 A_rho=(1-kappa rho)^(-2),
 sigma_rho=kappa rho/(1-kappa rho).

The following assertions hold.

1. The sum (1) is well-defined formally, pi T H=H, and P T H=0.
Every formal solution of P V=0 equals T(pi V). For tau>sigma_rho,

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau).               (2)

The constants are independent of any leading transverse order and of
all truncation degrees. The two variables are both integrated at every
step; no wall-preserving projection is used. A formal PDE solution
converges as a jointly holomorphic germ along T times {(0,0)} if and
only if its pure data do, after smaller positive radii and strip widths.
Here a germ along the circle means one represented on a product of a
positive theta strip and a positive transverse polydisc.

2. Fix alpha in {pi/3,2pi/3}, real a_1,a_2,epsilon, and a positive
integer r. Set g(theta)=epsilon cos(r theta), phi_1=0, phi_2=alpha,
g_1=0, g_2=g, and f_i(theta,t)=a_i t^4+g_i(theta)t^5. The complete
local walls in complex coordinates are

 z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i), i=1,2.

If tau'=tau-sigma_rho>0 and s>0 satisfies

 s+|a_1|s^4<=rho,
 s+|a_2|s^4+|epsilon| exp(r tau')s^5<=rho,              (3)

then the exact wall maps M_i H=(T H)(theta,z_i,w_i) satisfy

 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (4)

Their simultaneous kernel is closed in the specified pure-data Banach
space. At the level of germs, this kernel parametrizes exactly the
analytic full-PDE germs with both complete zero wall traces, with the
radii chosen as above. At the formal level the same equations are
exactly equivalent, without deleting any later compatibility equation
or homogeneous periodic kernel. The explicit coefficient equations are
(9)-(10) below.

3. Now impose precisely the additional hypotheses of fact
c3b12ad171482057. Namely eta=cos(3alpha), zeta=sin(alpha),
D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and n is a positive multiple of three
such that mu(n) is a positive integer. Suppose delta>0 and
mu'(x)>=r/3+delta for every x>=n. Let V be ANY complete compatible
formal solution vanishing below degree n, including arbitrary later
seed coefficients of both signs. Let H=pi V. For every degree d>=n,
all angular frequencies in V_d, and hence in h_d^+,h_d^-, obey

                         |ell|<=mu(d).                 (5)

Put beta=sqrt(b), c_b=3beta/2+1/2, and

 chi_rho=b sigma_rho^2/4,
 D_(rho,n)=k^2 rho^2/[4(n+1)]+sigma_rho^2/[8(n+1)]+2chi_rho.

For every tau>=0 and 0<rho<1/kappa, whenever its right side is finite,

 ||T H||_(rho,tau)
 <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).             (6)

In fact (6) holds for arbitrary pure data vanishing below n whose
degree-q frequencies obey |ell|<=mu(q), whether or not those data
satisfy the wall equations. Applying it to the wall kernel uses (5).
Thus on the reachable data space, exponential transverse coefficient
growth at real theta already controls positive angular strips; no
separate a priori Fourier analyticity assumption is needed. The effective
transverse radius change is rho -> rho exp(chi_rho+beta tau).

4. Here is a quantitative short-arc consequence. Retain all hypotheses
of assertion 3 and let J be a closed angular interval of length
0<L<=pi, contained in a nonempty open arc of the real circle. Suppose
there are M,R>0 such that, for every d>=n,

 sup_(theta in J)|h_d^+(theta)|+
 sup_(theta in J)|h_d^-(theta)|<=M R^(-d).              (7)

Define A_J=2pi exp(1)/L, Q_J=A_J^(2beta). For any rho,tau satisfying
0<rho<1/kappa, tau>=0 and

 x=Q_J rho exp(chi_rho+beta tau)/R<1,

the full solution converges and obeys the explicit estimate

 ||V||_(rho,tau)
 <=M A_J^(2c_b) exp(D_(rho,n)+c_b tau) x^n
   [(2beta n+2c_b+1)/(1-x)+2beta x/(1-x)^2].           (8)

There always exist rho>0 and tau>0 satisfying this inequality.
Consequently a complete formal jet in this strict-cone regime that has
an analytic pure-data representative on ANY nonempty angular arc has
a jointly analytic representative around the entire circle, at a
smaller transverse radius. A full analytic PDE representative on an
arc is sufficient, because its pure data satisfy (7) on a smaller arc
and polydisc. The global representative agrees with that local one
where both are defined. The bound applies to the entire compatible
series, retaining every seed parameter; it does not assume finitely
many resonances or Fourier modes overall.

If an actual analytic PDE field is given on a connected, safe full-circle
fluid sector and already agrees with the arc representative on a nonempty
open part of that sector, its equality with the constructed germ extends
through their connected common sector. This is an equality only on that
explicit common fluid set; no values in material or hidden fluid are
identified by the assertion.

5. In assertion 4 the interval J may be replaced by ANY compact set E
contained in a closed interval of length at most pi and having positive
Lebesgue measure |E|. In (7) take the two suprema over E; in (8) replace
L by |E|, A_J by A_E=2pi exp(1)/|E|, and Q_J by A_E^(2beta).

In particular define the pointwise pure-data convergence set

 C(H)={theta in T: both sum_(d>=n)h_d^+(theta)z^d and
                    sum_(d>=n)h_d^-(theta)w^d
                    have a positive ordinary radius of convergence}.

This set is measurable. There is a dichotomy: either the full compatible
formal solution V has a jointly analytic full-circle germ, in which case
C(H)=T, or C(H) has Lebesgue measure zero. Positive radii need not be
uniform in theta in the hypothesis; positive measure of C(H) suffices.
This is a restriction on the convergence of the complete reachable data,
not a proof that either alternative holds for an individual normalized
seed. It also does not prescribe the coefficients of any physical field.

This is a radius-losing analytic lifting result. It is NOT a fixed
L2 short-arc lower bound, a closed restriction range in L2, automatic
convergence of every normalized formal seed, a common radius for an
uncontrolled infinite family, or a relation on general smooth X geometry.
The required initial arc estimate (7) has not been deduced from the
physical hypotheses of general CB uniqueness.

## Proof

### A. Formal synthesis and exact all-order wall constraints

On every monomial 4 partial_z partial_w I is the identity. Each K_ell
raises BOTH exponents by at least one. Its j-th iterate raises total
degree at least 2j. Hence every coefficient in (1) is a finite sum,
with only finitely many angular derivatives of smooth coefficients.
The geometric-series identity gives V=H-I(c V), frequency by frequency.
The pure projection of the second term is zero. Applying 4partial_z
partial_w and using partial_z partial_w H=0 proves P V=0.
Conversely, integrating P V=0 gives V=pi V-I(c V); coefficient
induction gives the unique solution (1). No analytic convergence has
been invoked here.

For explicit coefficient use, write v_(a,b,ell) for the coefficient of
z^a w^b exp(iell theta). The pure coefficients are prescribed by H.
For A,B>=1 the mixed coefficients obey

 4AB v_(A,B,ell)=-k^2 v_(A-1,B-1,ell)
 -kappa^2(1/4-ell^2)
  *sum_(u=0)^(A-1)sum_(v=0)^(B-1)
   (u+v+1)binom(u+v,u)(kappa/2)^(u+v)
        v_(A-1-u,B-1-v,ell).                           (9)

The index v in these finite sums is an integer, while v with a tuple
subscript denotes the series coefficient. Formula (9) comes from
(1-t)^(-2)=sum_(h>=0)(h+1)t^h and the binomial expansion of (z+w)^h.
Each right-hand coefficient has smaller total degree.

For nonnegative integers a,b,p define

 E_(a,b,p)=i^p sum_(h=0)^p (-1)^(p-h)binom(a,h)binom(b,p-h),

with binomial coefficients zero outside their integer range. Put
v_(a,b)(theta)=sum_ell v_(a,b,ell)exp(iell theta). The COMPLETE
coefficient of t^N on wall i is

 sum_(a,b,p,u: a+b+3p+u=N, 0<=u<=p<=a+b)
  e^(i(a-b)phi_i) E_(a,b,p)binom(p,u)
             a_i^(p-u)g_i(theta)^u v_(a,b)(theta).       (10)

It must equal zero for every N>=0 and both i. The convention 0^0=1
in polynomial expansions is used. To verify (10), substitute the wall
in z^a w^b, factor t^(a+b), and expand
(1+i f_i/t)^a(1-i f_i/t)^b. The coefficient of (f_i/t)^p is E_(a,b,p),
and (f_i/t)^p=sum_(u=0)^p binom(p,u)a_i^(p-u)g_i^u t^(3p+u).
Every sum is finite at a fixed N. For i=2 the coefficient of exp(iell theta)
in g^u v_(a,b) is exactly

 (epsilon/2)^u sum_(h=0)^u binom(u,h)
                      v_(a,b,ell-(u-2h)r).

For i=1 only u=0 contributes. Thus (9)-(10) explicitly retain every
Fourier convolution, repeated wall displacement, and transverse order.
They are not equations with arbitrary independently prescribed forcing.

Because (9) is the same full PDE recursion, and (10) is the same full
wall extraction, their harmonic decomposition is exactly the triangular
system in fact c3b12ad171482057, proof (P2)-(P9). In particular its
resonant degree l+3 equation retains

 K_l T_l A_l=-R_l^0,
 K_l=cos(l alpha)kappa zeta l/[8(l+1)(l+2)],
 T_l=kappa^2(partial_theta^2+mu(l)^2),

with the entire residual and all actual zero-mode compatibility equations.
This comparison uses the accepted fact in its stated strict-cone setting;
the general formal equivalence of (9)-(10) does not require that setting.

### B. The two-factorial estimate for the full variable coefficient

For a fixed frequency ell and rho<1/kappa, absolute coefficient summation
gives exactly

 ||(1-kappa(z+w)/2)^(-2)||_rho
   =sum_(h>=0)(h+1)(kappa rho)^h=A_rho.

Consequently ||c_ell||_rho<=M_ell, where
M_ell=k^2+kappa^2(ell^2+1/4)A_rho.

Consider a coefficient convolution path starting from z^a w^b and
using j factors of c_ell. Multiplication adds nonnegative exponents.
Before the h-th integration the exponents are at least a+h-1 and
b+h-1. The product of integration denominators is therefore at least
4^j(a+1)_j(b+1)_j, where (s)_j=s(s+1)...(s+j-1), with (s)_0=1.
Take absolute coefficients, sum over all j coefficient choices of c_ell,
and use their product l1 norm M_ell^j. This proves

 ||K_ell^j(z^a w^b)||_rho
 <=rho^(a+b)(M_ell rho^2/4)^j/[(a+1)_j(b+1)_j].       (11)

For arbitrary H_ell, since each rising factorial is at least j!,

 ||K_ell^j H_ell||_rho
 <=(M_ell rho^2)^j ||H_ell||_rho/[4^j(j!)^2].          (12)

The inequality binom(2j,j)<=4^j gives
sum_(j>=0) x^(2j)/[4^j(j!)^2]<=cosh(x)<=exp(x).
Also, by squaring or the triangle inequality for square roots of
nonnegative sums,

 rho sqrt(M_ell)<=k rho+sigma_rho/2+sigma_rho|ell|.

Sum (12) first in j, then in ell after multiplying by
exp((tau-sigma_rho)|ell|). This proves (2).

For each fixed ell the series converges absolutely at rho and satisfies
its integrated equation. Summing in ell is absolutely convergent by (2).
On any smaller theta strip multiplication of coefficients by ell or
ell^2 is bounded by a constant times the lost exponential margin; on
any smaller transverse polydisc the factors a,b,ab from derivatives
are bounded by the lost geometric margin. This justifies all first
and second derivatives term by term and the original PDE, without
interchanging any nonconvergent differentiated series. Multiplication
by c is analytic because kappa rho<1.

If V is already holomorphic along the full compact circle, select a
smaller uniform strip and polydisc on which it is bounded. Cauchy
coefficient formulas give geometric Taylor bounds and exponential
Fourier bounds from still larger radii and strip width. Their sums are
finite after a further reduction. The coefficient projection pi has
norm at most one. Hence pi V is analytic in this sense. Conversely,
finite pure-data norm at some positive radii and strip implies (2) at
a smaller rho for which sigma_rho is less than that strip width.
This proves the germ equivalence, including existence of positive
output margins.

The coefficient norm is a Banach algebra: convolution and
exp(tau|ell_1+ell_2|)<=exp(tau|ell_1|)exp(tau|ell_2|) give the norm
product inequality by absolute summation. At (s,tau'), each of z_i,w_i
has norm at most the corresponding left side of (3), because
||cos(r theta)||_(tau')=exp(r tau'). Thus the substituted monomial has
norm at most rho^(a+b). Summing proves (4). The wall maps are linear
and bounded in H for fixed geometry; their common kernel is closed.
Absolute convergence and (9)-(10) prove both analytic and formal
kernel equivalences. Composing first and differentiating later on
smaller domains is legitimate by the same margin estimates. No
Cauchy theorem for a two-wall boundary-value problem is being assumed.

### C. Reachable bandwidth from the accepted complete classification

Use fact c3b12ad171482057 with exactly the hypotheses in assertion 3.
It represents every compatible formal series above n as a
coefficientwise sum of both normalized seeds starting at admissible
orders q>=n. The degree d coefficient of a seed starting at q<=d is
supported at frequencies satisfying

 |ell|<=mu(q)+r floor((d-q)/3)
       <=mu(q)+(r/3)(d-q)
       <=mu(d)-delta(d-q)<=mu(d).

The penultimate inequality is the integral of the printed derivative
hypothesis over [q,d]. Only finitely many q contribute at any given d.
This proves (5), for arbitrary seed arrays and both independent complex
sign channels. Projection to pure monomials cannot enlarge support.
No seed is assumed to converge in this argument.

To improve synthesis on this support, start with a pure monomial of
degree q>=n. In (11) its denominators are j!(q+1)_j. Since
(q+1)_j>=(q+1)^j, absolute summation in j now gives

 sum_j ||K_ell^j z^q||_rho
 <=rho^q exp(M_ell rho^2/[4(q+1)]),                     (13)

and the identical bound for w^q. On |ell|<=mu(q),

 M_ell rho^2/[4(q+1)]
 <=k^2 rho^2/[4(q+1)]
   +sigma_rho^2[1/(8(q+1))+b(q+2)/4]
 <=D_(rho,n)+chi_rho q.                               (14)

Furthermore mu(q)^2=b(q+3/2)^2+(1-b)/4 implies
mu(q)<=beta q+c_b. Multiplying (13) by exp(tau|ell|), using (14),
and summing over all pure degrees and frequencies proves (6).
The argument is uniform for every partial sum of the input data and
all integrations. Its infinite limit follows from the finite right
side. In particular H needs only a finite norm at tau=0. This stronger
estimate is obtained from the correlated degree/frequency support of
the reachable data; it is not available for arbitrary analytic zero-wall
loads in the different projected inverse of the round10 counterexample.

### D. Elementary arc interpolation and full-circle analytic lifting

We prove the needed interpolation inequality explicitly. Let
p(theta)=sum_(ell=-N)^N p_ell exp(iell theta) be any trigonometric
polynomial of degree N>=1. Rotate J to start at theta_0 and take
m+1 points theta_j=theta_0+j L/m, j=0,...,m, where m=2N.
The polynomial P(z)=sum_(ell=-N)^N p_ell z^(ell+N) has degree at most m,
and |P(exp(i theta))|=|p(theta)| on the real circle.

For distinct j,h, since |theta_j-theta_h|<=L<=pi,

 |exp(i theta_j)-exp(i theta_h)|
 =2sin(|j-h|L/(2m))>=(2L/(pi m))|j-h|.

Lagrange interpolation at these distinct nodes yields, for |z|=1,

 |P(z)|<=sup_J|p| sum_(j=0)^m
   2^m/[(2L/(pi m))^m j!(m-j)!]
 =sup_J|p| (pi m/L)^m 2^m/m!
 <=sup_J|p| (2pi exp(1)/L)^m.                          (15)

For the last inequality, log(m!)=sum_(h=1)^m log h is at least
integral_1^m log t dt=m log m-m+1, so m!>=(m/exp(1))^m.
Every Fourier coefficient is the normalized integral of p against a
unit-modulus exponential. Hence

 sum |p_ell|<=(2N+1) A_J^(2N) sup_J |p|.               (16)

For N=0 the same inequality holds with both factors equal to one.
No theorem on restriction of an infinite angular space is invoked.

Apply (16) to h_d^+ and h_d^- with N=floor(mu(d)). By (5), these
are trigonometric polynomials even if the complete formal series
itself diverges. Their combined coefficient l1 norm h_d satisfies

 h_d<=M A_J^(2c_b)(2beta d+2c_b+1)(Q_J/R)^d.           (17)

Here A_J>1, N<=beta d+c_b, and (7) was used. Thus for any t<R/Q_J,
putting y=Q_J t/R gives

 ||H||_(t,0)<=M A_J^(2c_b)y^n
 [(2beta n+2c_b+1)/(1-y)+2beta y/(1-y)^2].             (18)

This follows by summing the geometric series and its derivative for
d>=n. Choose t=rho exp(chi_rho+beta tau) and combine (18) with (6).
This proves (8). For any fixed finite tau>0, chi_rho tends to zero
as rho tends to zero, so x<1 is possible. The series therefore
represents a joint holomorphic PDE germ on the entire circle and has
both complete wall traces by the formal/analytic equivalence already
proved.

A bounded pure-data holomorphic representative on an arc and a
transverse polydisc of radius R_0 gives, by the one-variable Cauchy
coefficient formula, (7) for a smaller closed arc and any R<R_0,
with a finite M. A bounded full PDE representative gives the same
bound for its axis restrictions and hence pure coefficients. The
constructed global germ has the identical Taylor coefficients there;
uniqueness of convergent power series proves equality on their common
polydisc. Finally two analytic fields agreeing on a nonempty open
subset of a connected common fluid sector agree throughout that sector:
the set of points with a zero germ of their difference is nonempty,
open, and relatively closed, the last assertion following from the
convergent Taylor series at any limit point. Connectedness completes
this elementary analytic identity argument. This statement uses only
the specified common sector and never crosses an unavailable fluid
branch.

### E. Positive-measure interpolation and the convergence dichotomy

Let E be compact, lie in an interval [a,a+pi], and have positive measure
L_E. Its distribution function F(t)=|E intersect [a,t]| is continuous
and satisfies |F(t)-F(s)|<=|t-s|. For each m>=1 choose m+1 points
theta_j in E with F(theta_j)=j L_E/m, j=0,...,m. For j=0,m use an
endpoint of E; for intermediate j continuity gives a point, and if it
lies in a complementary interval choose an endpoint of that interval.
The closedness of E ensures those chosen endpoints lie in E. These
points obey theta_h-theta_j>=(h-j)L_E/m whenever h>j.

Use these nodes instead of equally spaced nodes in (15). Their chord
separations are at least (2L_E/(pi m))|h-j| because they lie in a
semicircle. The entire calculation (15)-(16) remains valid with L_E
in place of L and sup_E in place of sup_J. With (7) over E, the
calculations (17)-(18) and (8) follow without any further change.

For the pointwise assertion set

 E_j={theta in T: |h_d^+(theta)|+|h_d^-(theta)|<=j^(d+1)
                         for every integer d>=n}, j=1,2,... .

Each E_j is closed, because every coefficient is a continuous
trigonometric polynomial and the displayed condition is a countable
intersection of closed conditions. Furthermore C(H)=union_(j>=1)E_j.
One inclusion follows by comparison with a geometric series. For the
other, positive radii of both scalar series give an exponential bound
on their coefficients; increase a positive integer j to dominate that
bound and all finitely many initial coefficients. The sum then obeys
j^(d+1) at every d. This also proves measurability.

If C(H) has positive measure, some E_j has positive measure. Cover the
circle by two closed semicircles and intersect E_j with one having
positive measure. This produces a compact E of the required form,
on which (7) holds with M=2j and R=1/j: each of the two
suprema is at most j^(d+1), so their sum is at most 2j^(d+1). The measurable-set version
of (8) gives the full-circle analytic germ. Conversely a full-circle
analytic germ gives uniform exponential bounds for its pure coefficients
at all real angles by Cauchy's formula, so C(H)=T. These two implications
establish the dichotomy.

## What this advances and what remains unpaid

The full unflattened PDE has a lawful analytic synthesis map with a
proved all-order norm bound. Its complete two-wall system is an explicit
bounded trace kernel. The strict-cone classification adds two genuinely
analytic consequences: (6), a degree/frequency-sensitive synthesis bound
using only real-angular input norms, and (8), a full-circle convergence
criterion from one angular arc with an explicit exponential radius cost.
The latter is an analytic lifting mechanism for the entire reachable jet,
including all growing-order resonances. It is not simply the formal
recurrence renamed.

Assertion 5 strengthens that result: pointwise pure-data convergence on
any positive-measure angular set already gives a global analytic germ.
Thus any failure of global convergence in this compatible class forces
zero transverse radius at almost every real angle. This conclusion uses
the actual all-seed bandwidth from the accepted strict-cone theorem and
the explicit full-PDE integration bound. It is not inferred from a
divergent majorant.

The initial arc estimate (7) remains an actual assumption. Analyticity
of a field at interior fluid points does not imply a uniform polydisc
through the circle, which lies on the walls. Nor does a Gevrey-one
majorant establish (7). We have not proved that normalized seed pure
data meet (7), or that arbitrary seed arrays with exponential size make
all pure coefficients exponentially bounded. The two bounded maps M_i
alone provide no coercive estimate on their simultaneous kernel.

The interpolation constant grows exponentially with degree. Thus (8)
does not give a degree-independent short-arc L2 lower bound, a fixed
angular slice space, or C076's L2 restriction-closed propagation.
Original smooth general-X walls, an initial analytic edge arc, safe-fluid
continuation for the physical field, and a consumer for the prescribed
unit plane remain distinct interfaces. General N/X/CB/SC stay OPEN.
