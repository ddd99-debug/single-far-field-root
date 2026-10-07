# Localized Mellin transfer of the complete actual defect

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Bounded continuation008 research. No native verification was run here.

This is an unconditional new representation of the actual four-channel
defect, with an arbitrarily small exponential-type error in addition to
the already known order-1/3 error. It uses a local Mellin density and a
Volterra resolvent, not a nonexistent full finite-measure Mellin transform.
The integral acts on each completed product. A separate exact test shows
that the strict entire-amplitude endpoint class proposed in M40 is not
preserved even by transfer of a pure carrier. Neither result proves that
the final actual defect is nonzero at its largest endpoint.

## 1. Fixed actual definitions and dependencies

Use k=1, d=e_z and the two specified positive j_1 roots a<b. Set
xi=a/b, beta=b^2/a, h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), and
kappa_R=j_1'(R). All these are the fixed quantities in the complete M33
first-order construction, not freely adjustable model parameters.

For an entire function f, f#(t)=conj(f(conj(t))),
Im_# f=(f-f#)/(2i), Ev f=(f(t)+f(-t))/2. Pi removes the constant
coefficient in the basis P_l', l>=1. Define

    T(P_l')=Re(tau_l)P_l',  V(P_l')=nu_l P_l',

where nu_l=y_l(b)/y_l(a) for all sufficiently large l, and the finite
initial real values are exactly the fixed M35 values. They are not changed.

The complete actual data and standing comparison are

    K_R=sum alpha_(R,l)P_l'',
    L_R=sum lambda_(R,l)alpha_(R,l)P_l'',
    P_R=sum lambda_(R,l)(B bar(alpha_R))_lP_l+G_R,
    alpha_(a,l)=Y_l, alpha_(b,l)=tau_l Y_l,
    lambda_(R,l)=h_l'(R)/h_l(R),
    G_R=sum [-i(2l+1)i^l/(R^2h_l(R))]P_l,
    (Bu)_j=-j(j-1)u_j+2(2j+1)sum_(l>j,l=j mod 2)u_l.

The exact Y is the unique bounded solution-derived sequence in the full
M33 construction. In particular the coefficient-one plane residual G_R
is retained. The complete M35 proof supplies standing K_R^0,L_R^0,P_R^0
and proves that their three differences are entire of order at most 1/3.
Let E_s mean a bound C exp(A(1+|t|)^(1/s)) with finite constants.

Put, exactly as in the full M40 reduction,

    E_R=K_R-K_R^0,
    H_R=P_R-(1-t^2)L_R#,
    H_R^0=P_R^0-(1-t^2)(L_R^0)#,
    h_R=H_R-H_R^0,
    X_R^0=K_R^0 H_R^0,
    X_R^1=E_R H_R^0,
    X_R^2=K_R^0 h_R,
    X_R^3=E_R h_R.

All X_R^j are entire of exponential type and X_R^3 is E_3. The load is

    q_R=-Im_#(K_R H_R)/kappa_R,
    N=Pi(T q_a-q_b).

Define the completed inner and outer sums

    A=(X_a^0+X_a^1+X_a^2)/kappa_a,
    B=(X_b^0+X_b^1+X_b^2)/kappa_b.                 (1.1)

The exact carrying reduction is

    N=-Im_# Pi(V A-B)+R_3,  R_3 in E_3.          (1.2)

Here R_3=-Im_#Pi[V X_a^3/kappa_a-X_b^3/kappa_b]
+Pi(T-V)q_a. For the even part one may replace A,B by

    A_e=Ev[(X_a^1+X_a^2)/kappa_a],
    B_e=Ev[(X_b^1+X_b^2)/kappa_b],               (1.3)

and R_3 by Ev R_3. These are four actual completed mixed products.
No factor in any X is transferred separately.

The full proofs of these carrying facts are the frozen M33 construction,
M35 decomposition, M34 range audit and M40 completed-channel reduction.
The latter includes a finite-data load countermodel. That countermodel
remains valid and is not used as though it obeyed the actual load law.
No verifier verdict is a mathematical premise.

## 2. Localized Mellin formula for normalized Neumann coefficients

For R>0 define, at each integer l>=0,

    u_l(R)=-R^(l+1)y_l(R)/(2l-1)!!,
    A_R=R^2/4.

The symbol A_R in this section is a scalar, unrelated to (1.1).
The exact elementary Bessel series proved in the full M37 text is

    u_l(R)=sum_(m>=0)(-A_R)^m/[m!(1/2-l)_m].      (2.1)

For 0<x<1 set

    f_R(x)=sum_(m>=1) A_R^m x^(-m-1/2)(1-x)^(m-1)
                                      /[m!(m-1)!]
          = R I_1(R sqrt((1-x)/x))/(2x sqrt(1-x)). (2.2)

The series defines I_1 here: I_1(2sqrt z)/sqrt z
=sum_(j>=0)z^j/[j!(j+1)!]. Thus (2.2) requires no choice of square
root in its series definition. The function is positive for real 0<x<1
and is analytic through x=1, with f_R(1)=A_R. It grows too quickly at
x=0 to give a full finite-measure moment representation.

**Theorem 2.1.** For every fixed 0<delta<1 there is a finite constant
C_(R,delta), independent of the integer l, such that

    u_l(R)=1+integral_delta^1 f_R(x)x^l dx+e_(R,l),
    |e_(R,l)|<=C_(R,delta)delta^l,  l>=0.         (2.3)

The error is not asserted to vanish. It includes the complete portion
of (2.1) beyond m=l. This formula is local near the moment endpoint 1.

**Proof.** For 1<=m<=l the summand of (2.1) is positive, and the beta
integral, evaluated by m-1 integrations by parts, gives exactly

    (-A_R)^m/[m!(1/2-l)_m]
       = A_R^m/[m!(m-1)!]
              integral_0^1 x^(l-m-1/2)(1-x)^(m-1)dx. (2.4)

Indeed the last integral is
(m-1)!/[(l-m+1/2)(l-m+3/2)...(l-1/2)].
All factors are positive, including when m=l.

The missing integral over [0,delta] in the sum of (2.4) is at most

    sum_(m=1)^l A_R^m delta^(l-m+1/2)
                   /[m!(m-1)!(l-m+1/2)]
       <=2sqrt(delta)delta^l
                   sum_(m>=1)(A_R/delta)^m/[m!(m-1)!]. (2.5)

This has the required bound, with a convergent explicit constant.

It remains to bound two tails, neither of which is silently omitted.
Writing m=l+s, s>=1, one has

    |(1/2-l)_(l+s)|=(1/2)_l(1/2)_s.

Since (l+s)!>=l!s!, the absolute tail of (2.1) satisfies

    sum_(m>l)|(-A_R)^m/[m!(1/2-l)_m]|
      <= A_R^l/[l!(1/2)_l]
                   sum_(s>=1) A_R^s/[s!(1/2)_s].  (2.6)

The last sum is finite. Also (1/2)_l>=l!/2^l, so the prefactor is
at most (2A_R)^l/(l!)^2, smaller than C delta^l for every fixed delta.

On [delta,1], uniform convergence in (2.2) permits termwise integration.
The portion with m>l is bounded by

    delta^(-1/2) sum_(m>l)(A_R/delta)^m/[m!(m-1)!]. (2.7)

It too is bounded by C delta^l: for any D>0 the series in (2.7)
has a factorially decreasing tail, and this follows directly by
bounding the term ratio D/[m(m+1)] by, for example, delta/2 beyond
a fixed index and absorbing the preceding finite indices into C.
Equations (2.5)--(2.7) prove (2.3), including l=0 after increasing C.
QED.

No limiting contour at x=0 and no finite-part integral is involved.
The fact that delta can be arbitrarily small does not assert uniform
control of C_(R,delta) as delta tends to zero.

## 3. The quotient is a local Volterra resolvent

Put x=e^(-y) and define the real analytic function on 0<=y<infinity

    rho_R(y)=e^(-y)f_R(e^(-y))
       =A_R exp(y/2) sum_(j>=0)[A_R(exp(y)-1)]^j/[j!(j+1)!]. (3.1)

The last series is entire in complex y; in particular its apparent
value at y=0 is removable. The first values are

    rho_R(0)=R^2/4,
    rho_R'(0)=R^2/8+R^4/32.                       (3.2)

Fix L>0. Ordinary additive convolution on [0,L] is
(f*g)(y)=integral_0^y f(y-v)g(v)dv. There is a unique real analytic
solution m=m_(a,b) of

    m+rho_a*m=rho_b-rho_a                         (3.3)

on every finite interval, with consistent restrictions as L changes.
In fact it is entire in complex y, using the series construction below.
For completeness its locally uniformly convergent formula is

    m=sum_(n>=0)(-1)^n rho_a^{*n}*(rho_b-rho_a),  (3.4)

where the n=0 term is rho_b-rho_a. If both input functions have
supremum at most M on [0,L], the n-th term is bounded by
2M^(n+1)y^n/n!. On each complex disk the same bound holds with |y|,
convolutions taken along the segment from 0 to y, and the supremum of
the entire input functions on that disk. This proves entire analyticity.
Uniqueness follows
by iterating the homogeneous convolution equation and using the same
factorial bound. In particular no reciprocal complex-degree function
and no unknown zeros of such a reciprocal are used.

**Theorem 3.1.** For every L>0, at all integer l>=0,

    nu_l=xi^(l+1)[1+integral_0^L m(y)e^(-ly)dy]
                   +r_(L,l),
    |r_(L,l)|<=C_L (xi e^(-L))^l.                (3.5)

The finite initial values of nu remain the actual fixed ones; their
contribution is part of r_(L,l). The first density values are exactly

    m(0)=(b^2-a^2)/4,
    m'(0)=(b^2-a^2)/8+(b^2-a^2)^2/32.             (3.6)

**Proof.** Write A_l=integral_0^L rho_a(y)e^(-ly)dy,
B_l=integral_0^L rho_b(y)e^(-ly)dy, and
M_l=integral_0^L m(y)e^(-ly)dy. Theorem 2.1 gives
u_l(a)=1+A_l+O(e^(-lL)) and u_l(b)=1+B_l+O(e^(-lL)).
Multiplying the two finite Laplace integrals and splitting the square
[0,L]^2 at y+v=L gives, by (3.3),

    (1+A_l)(1+M_l)-(1+B_l)
       =integral_{0<=y,v<=L, y+v>L}
                         rho_a(y)m(v)e^(-l(y+v))dy dv. (3.7)

Its absolute value is at most C_L e^(-lL). The errors from replacing
1+A_l,1+B_l by u_l(a),u_l(b) have the same bound, since M_l is bounded
uniformly in l. Further, u_l(a) tends to 1 by (2.3), so its absolute
value is bounded below by 1/2 for large l. Division yields
u_l(b)/u_l(a)=1+M_l+O(e^(-lL)). At these indices,
nu_l=xi^(l+1)u_l(b)/u_l(a). This proves (3.5) in the tail; any fixed
finite initial differences have the displayed bound after increasing
C_L. Finally evaluating (3.3) and its first derivative at zero yields
m(0)=rho_b(0)-rho_a(0) and
m'(0)=rho_b'(0)-rho_a'(0)-rho_a(0)m(0). Substitution of (3.2) proves
(3.6). QED.

For example, integration by parts near y=0, with the remaining interval
bounded exponentially, gives the legitimate integer asymptotic

    xi^(-l-1)nu_l
       =1+(b^2-a^2)/(4l)
          +[(b^2-a^2)/8+(b^2-a^2)^2/32]/l^2+O(l^-3).

Replacing l by n+1 reproduces both radial coefficients of the complete
M37 proof. Unlike a mere inverse-degree expansion, (3.5) retains the
whole density on a finite interval and an exponentially small remainder.

## 4. Exact geometric Gegenbauer transfer and its angular integral

For 0<s<1 let

    S_s f=sum_(n>=0)s^(n+2) f_n^G C_n^(3/2),
    f=sum f_n^G C_n^(3/2),  C_n^(3/2)=P_(n+1)'.

It acts on the coefficients of the completed f. Define its coefficient
generator

    J_f(z)=sum_(n>=0) [(3)_n/n!] f_n^G z^n.      (4.1)

This is entire for every f of exponential type. For all complex t,
and either choice of sqrt(t^2-1),

    S_s f(t)= (2s^2/pi) integral_-1^1 sqrt(1-u^2)
                   J_f(s[t+u sqrt(t^2-1)])du.     (4.2)

The independence of the square-root choice follows by u -> -u. Thus
(4.2) is a single-valued entire expression despite its convenient
square-root notation. There is no angular contour crossing problem.

The generator is explicitly determined by the Taylor coefficients a_m
of the completed f, without an inverse angular problem:

    J_f(z)=sum_(n>=0) (3)_n z^n/[2^n(3/2)_n]
        sum_(r>=0) a_(n+2r)(n+2r)!
                   /[n!4^r r!(n+5/2)_r].         (4.3a)

This is the exact derivative-Legendre projection, followed by (4.1).
The bounds below justify both sums locally uniformly. In particular
each a_m in (4.3a) is obtained from the fully multiplied actual X, not
from moving the output transform through its two factors.

Here is an elementary verification. For the probability measure
dmu(u)=(2/pi)sqrt(1-u^2)du, its even moments are
E u^(2r)=(1/2)_r/(2)_r and its odd moments vanish, by a beta integral.
The polynomials

    p_n(t)=[(3)_n/n!] E[t+u sqrt(t^2-1)]^n

therefore have the integral generating function
sum p_n(t)z^n=E[1-z(t+u sqrt(t^2-1))]^-3.
Expanding in the u term and inserting the moments gives

    [1-zt]^-3 sum_(r>=0) (3)_(2r)/(2r)!
         (1/2)_r/(2)_r [z^2(t^2-1)/(1-zt)^2]^r
       =[1-2tz+z^2]^-3/2.

For the last equality, (3)_(2r)(1/2)_r/[(2r)!(2)_r]
=(3/2)_r/r!. This is exactly the Gegenbauer generating series and
proves p_n=C_n^(3/2). Uniform convergence then proves (4.2).

We record estimates needed for the complete error, not just individual
terms. If f is entire of exponential type, for some B,C its ordinary
Taylor coefficients satisfy |a_n|<=C B^n/n!. The exact projection
formula from M37 gives

    |f_n^G|<= C B^n/[2^n(3/2)_n]
                                  exp(B^2/[4(n+5/2)]). (4.3)

It follows that J_f has exponential type at most B/2, with an inessential
polynomial factor absorbed by replacing B by any larger number. Formula
(4.2), or absolute summation of its coefficients, shows that S_s f has
type at most B s, in the same enlarged-constant sense. More generally,
if diagonal coefficients d_(n+1) obey |d_(n+1)|<=C_0 s^n, then

    Df=sum d_(n+1) f_n^G C_n^(3/2)

is entire of type at most B s. Indeed the integral polynomial bound is
|C_n^(3/2)(t)|<=[(3)_n/n!](2|t|+1)^n; insert (4.3) and absorb the
polynomial ratio (3)_n/(3/2)_n in an arbitrarily small geometric factor.
All these statements are uniform on the full complex t plane for fixed
f,s. They do not suppose its spectral coefficients have a common phase.

## 5. Application to the complete actual channels, with a small-type error

Combining (3.5) with the definitions in Section 4 gives the exact identity
for every entire completed f of exponential type:

    V f=S_xi f+integral_0^L e^y m(y)S_(xi e^-y)f dy+R_L f,
    (R_L f)_l=r_(L,l)f_l.                         (5.1)

The factor e^y is necessary: e^y(xi e^-y)^(l+1)
=xi^(l+1)e^(-ly). Every coefficient and factor in (5.1) is fixed.
The integral is a Bochner integral of entire functions on each compact
t set, justified directly by the uniform series bounds in Section 4.
By (3.5),(4.3), for every epsilon>0 one may choose L large enough that

    |R_L f(t)|<=C_epsilon exp(epsilon |t|)         (5.2)

for all complex t. The constant may depend on epsilon, f and the fixed
physical radii. Finite-mode conventions are included in R_L f; their
polynomial contributions also satisfy (5.2).

**Theorem 5.1 (actual complete defect).** For every epsilon>0 choose L
so that (5.2) holds for the actual A of (1.1). Then exactly

    N(t)=-Im_# Pi{
       S_xi A(t)+integral_0^L e^y m(y)S_(xi e^-y)A(t)dy-B(t)
                         }+R_3(t)+r_epsilon(t),  (5.3)

where R_3 is the actual explicit E_3 remainder in (1.2), r_epsilon
is real-entire, and |r_epsilon(t)|<=C_epsilon exp(epsilon|t|).
The same formula for Ev N uses exactly the actual four completed
products (1.3), Ev R_3 and an even real-entire r_epsilon.

**Proof.** Substitute (5.1) for V A in the exact identity (1.2), and
set r_epsilon=-Im_#Pi R_L A. The error estimate holds globally and
therefore also after # and Pi. The even identity follows from the
corresponding exact carrying reduction and the real parity-preserving
operators. This proves the theorem without an assumed endpoint factorization.
QED.

In particular, on the positive imaginary ray, the first term in braces
in (5.3) is the explicit double integral obtained by substituting

    S_s A(iT)=(2s^2/pi) integral_-1^1 sqrt(1-u^2)
                   J_A(i s[T+u sqrt(T^2+1)])du     (5.4)

into its finite y integral. To apply Im_# one also retains the identical
formula with A replaced by A#. It is not the numerical imaginary part
of (5.4). Formula (5.4) is also valid for the actual four-product A_e.
The generator J_A is formed after those products, using the exact
projection (4.3) before taking its bound. It is not a product of
generators of K and H.

This is a legal global representation, hence a legal formula on every
closed sector. Its continuous endpoint density m is explicit through
(2.2),(3.3), including the first two endpoint coefficients (3.6). It
keeps all orders of the transfer and supplies a total controllable
small-type remainder. It does not yet give the large-argument asymptotic
of the actual completed generator J_A near the endpoint u=1.

For this reason (5.3) is a concrete alternative to the overly rigid
entire-amplitude ansatz; it is not already a proof that its two-radius
and #-completed endpoint coefficient is nonzero. Choosing epsilon<b
does, however, separate the exact remaining integral from an error that
cannot by itself carry type b. No assertion that the error is E_2 follows
from arbitrarily small exponential type, and none is used.

## 6. Why the strict entire-amplitude endpoint class fails under actual V

The density's first two coefficients can also be checked at the actual
output endpoint, rather than just in a coefficientwise asymptotic. The
angular projection and all-tail Poisson argument in M37, with an exactly
geometric multiplier s^(l+1), give, uniformly for s in the fixed compact
interval [xi e^-L,xi] and every fixed z>0,

    S_s(exp(-izt))(iT)=s^2 exp(zsT)
              [1+g_1(s)/T+g_2(s)/T^2+O(T^-3)],
    g_1(s)=z(s^2-1)/(4s),
    g_2(s)=g_1(s)^2/2+3(1-s^2)/(8s^2).           (6.0)

Uniformity follows from precisely the same bounds: the Poisson mean is
zsT, bounded above and below by positive multiples of T, and every
angular remainder is uniformly bounded in that compact interval.
No radial asymptotic is needed for (6.0), since its multiplier is exactly
geometric. In the integral term of (5.1) make the exact substitution
u=1-e^-y. Its prefactors cancel: e^y s^2 dy=xi^2 du. After dividing by
xi^2 exp(zxi T), the resulting integrand is

    m(-log(1-u)) exp(-zxi T u)
         [1+g_1(xi(1-u))/T+g_2(xi(1-u))/T^2+O(T^-3)].

Expand only on a fixed small u interval. The complement is exponentially
small; the first interval has an O(u^2) Taylor remainder bounded by a
constant, which integrates to O(T^-3). Thus the integral contributes

    m(0)/(zxi T)
      +[m'(0)/(z^2xi^2)+g_1(xi)m(0)/(zxi)]/T^2+O(T^-3).

Choose L so that R_L(exp(-izt)) has type strictly below zxi. This is
possible by (5.2), and makes its normalized contribution exponentially
small. Adding (6.0) at s=xi therefore gives the exact full-tail
coefficient identities

    c_1=g_1(xi)+m(0)/(zxi),
    c_2=g_2(xi)+m'(0)/(z^2xi^2)+g_1(xi)m(0)/(zxi).

Equations (3.6) recover
c_1=(1-xi^2)(b^2-z^2)/(4zxi) and
c_2=c_1^2/2+[(b^2-a^2)+3z^2(1-xi^2)]/(8z^2xi^2).
This verifies the continuous output density, its e^y factor and both
endpoint shifts against the complete carrier transport. It is a
calculation for that explicit test function, not a substitution of it
for the actual completed A in (5.3).

This is an exact test of the proposed representation class, with the
same a,b,xi,nu and V as in (5.3); it is not a replacement for actual A.
The full M37 pure-carrier calculation proves

    V(exp(-ibt))(iT)
       =xi^2 exp(aT)[1+c_2/T^2+O(T^-3)],
    c_2=(1-xi^2)/(2xi^2)>0.                       (6.1)

All spectral tails and angular corrections are included in that formula.
It therefore contains no inference from a formal alternating sum.

**Proposition 6.1.** There are no entire F,G,Z_0 such that

    V(exp(-ibt))=exp(-iat)F+exp(iat)G+Z_0,         (6.2)

with F,G bounded by C exp(A(1+|t|)^sigma), sigma<1/2, and Z_0 in E_2.

**Proof.** First note the following stronger form of the slit-plane
lemma: an entire function of order bounded by sigma<1/2 which is bounded
on one ray is constant. Rotate the ray to the negative real axis, choose
sigma<s<1/2 and use the branch z^s with argument in (-pi,pi). On the slit
plane Re z^s>=cos(pi s)|z|^s. The maximum principle for
F(z)exp(-eta z^s) on a cut annulus makes the outer boundary tend to zero,
while the slit is bounded and the small circle tends to |F(0)|. Let
eta decrease to zero; F is bounded entire and hence constant by Cauchy's
derivative estimate.

If (6.2) held, divide its value at iT by exp(aT). Formula (6.1) would
give F(iT)=xi^2[1+c_2/T^2+O(T^-3)]+O(exp(-aT+O(sqrt T))), since G
has sublinear growth. Thus F is bounded on that ray, hence constant;
its limiting value is xi^2. But then (6.2) would make the difference
between the left side of (6.1) and xi^2 exp(aT) at most
exp(O(sqrt T))+exp(-aT+O(T^sigma)). Formula (6.1) makes the same
difference asymptotic to xi^2 c_2 exp(aT)/T^2, a contradiction. QED.

Even permitting finitely many isolated endpoint poles in amplitudes
does not by itself specify how actual branch or continuous-density
contributions are to be represented. Proposition 6.1 proves only the
failure of the strict entire-amplitude class (6.2). It does not prove
that actual N has such a contribution after all cancellations.

## 7. Exact new result and remaining calculation

The new affirmative conclusions are the localized moment theorem (2.3),
the quotient resolvent (3.5) and its application (5.3) to the fixed actual
six/four completed channels. These give an executable local endpoint
calculus with arbitrary small-type total error and no complex-degree
interpolation. The density coefficients (3.6) recover the M37 radial
corrections and provide checks on shifts and the factor e^y.

The final noncancellation has not been proved. More precisely, the
unresolved calculation is now the joint large-T behavior of the exact
generators J_A and J_(A#) in (5.4), and comparison with B and B#, after
the finite real y integration in (5.3). This calculation retains the
actual fixed-plane load law. The old finite-data load countermodel
cannot be substituted for A,B; conversely, the fact that large finite
actual coefficients are known does not supply this joint asymptotic.

The failed hypothesis retained here is closure of the strict M40 entire
endpoint-amplitude class under V. Proposition 6.1 disproves that closure.
It does not turn failure of that representation into an actual N
nonrange conclusion. The continuous local density in (5.3), rather than
a newly assumed entire endpoint amplitude, is the supplied alternative.

No native, Git/GitHub, Goal, B, installation, paid operation, or recursive
team was used. All new files are confined to the authorized c008 directory.
The unrestricted original fixed-plane obstacle Goal remains unresolved
by the bounded results here.
