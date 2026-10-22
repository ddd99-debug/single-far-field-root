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

