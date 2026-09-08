# Uniform cubic-sector asymptotics with the complete shifted angular kernel

Author: final_scope_audit, GPT-6 Astra/ultra, A-only continuation 008.
This is a bounded analytic result for the ideal kernel and a precise
localized-symbol corollary. It proves no actual completed N contrast or
physical obstacle pair. No native verifier is invoked by this author.

## 1. Definitions and complete claims

Let

    F(X)=sum_{n>=0} X^n/[n!(1/2)_n(3/2)_n],
    theta=X d/dX,    A_F=1/(4 sqrt(3)),
    P(n)=2n^4-(7/2)n^2+(3/2)n
        =n(n-1)(2n-1)(2n+3)/2.

Fix epsilon in (0,pi). On the closed sector

    |arg X|<=pi-epsilon,       w=X^(1/3),

use the principal cube root. All assertions below are uniform there as
|X| tends to infinity, and hold on a slightly larger open sector when
needed for differentiation. For every fixed nonnegative integer m,

    theta^m F(X)=A_F e^(3w) w^(m-1)
       [1+(-5/36+m(m-3)/6)/w+O(|w|^-2)].        (1.1)

The remainders after removal of the displayed exponential and power
are holomorphic functions of w. Every fixed j-th w derivative of the
O(|w|^-2) remainder is O(|w|^(-2-j)). In particular these are actual
asymptotic expansions, not formal solutions of a differential equation.

Now fix chi>0 and gamma>0, put D_l=(2l-1)!!,
d_l=l(l-1)/[2(2l+1)], and for l>=4 set

    g_l=gamma d_(l-2) chi^(3(l-2))
                     /[D_(l-3)D_(l-2)D_(l-1)].

For a fixed delta in (0,1) and sigma in [delta,1], define the entire
complete shifted angular kernel

    K_sigma(t)=sum_{l>=4}(-i)^l g_l sigma^l P_l''(t),
    X_sigma=-i chi^3 sigma t/4,  w_sigma=X_sigma^(1/3).

Restrict t so that |arg X_1|<=pi-epsilon. The same branch defines all
w_sigma=sigma^(1/3)w_1. Uniformly in sigma in [delta,1],

    K_sigma(t)=-2 gamma sigma^2 A_F e^(3w_sigma)w_sigma^3
                       [1+19/(36w_sigma)+O(|w_sigma|^-2)].    (1.2)

The exact sum of the leading Taylor monomials of all P_l'' is

    Ktilde_sigma(t)=-gamma sigma^2 P(theta)F(X_sigma).        (1.3)

It is only a comparison, not the full angular kernel. We prove the
stronger angular error

    K_sigma/Ktilde_sigma=1+O(|w_sigma|^-5).       (1.4)

Both denominators in these ratios are nonzero for all sufficiently large
t in the stated sector. For every fixed m, (t d/dt)^m K_sigma has (1.2)
with w_sigma^3 replaced by w_sigma^(m+3) and the first correction replaced by

    19/36 + m(m+5)/6.                           (1.5)

Normalized remainder derivatives have the same Cauchy bounds as above.
In particular K_sigma'/K_sigma=O(|t|^-2/3), uniformly in sigma.

The exact scaling ratio, still for the complete angular kernel, is

    K_sigma(t)/K_1(t)
       =sigma^3 exp(3w_1(sigma^(1/3)-1))
          [1+19/(36w_1)(sigma^(-1/3)-1)+O(|w_1|^-2)].       (1.6)

Consequently, for every fixed delta, there are c,C>0 such that

    |K_sigma/K_1|<=C exp(-c |t|^(1/3)(1-sigma)),
    |K_1(t)|>=c |w_1|^3 exp(3 Re w_1),

uniformly on the same sector and delta<=sigma<=1. The constants may
depend on epsilon,delta,chi,gamma. In particular no estimate on an
unassumed smaller scaling interval is needed. One may first choose any
sufficiently small fixed delta, then use these estimates on that interval.

The negative-imaginary Stokes ray for K is excluded. For K#(t)=K(-t),
replace X_sigma by +i chi^3 sigma t/4. This gives exactly the reflected
one-root sector used for W# in the working actual-contrast calculation.

## 2. Exact compact beta representations

For a,b>0 let Beta(a,b) denote the probability measure with density
u^(a-1)(1-u)^(b-1)/B(a,b) on (0,1). Its nth moment is
(a)_n/(a+b)_n, by the elementary beta integral. Define

    B_*(X)=sum_{n>=0} X^n/[n!(1/3)_n(2/3)_n].

The elementary product identity
(3n)!=3^(3n)n!(1/3)_n(2/3)_n proves

    B_*(X)=(1/3) sum_{omega^3=1} exp(3 omega X^(1/3)).        (2.1)

The right side is single-valued entire: only powers divisible by three
survive its exponential series.

Let U_1,U_2 be independent beta variables with parameters
(1/3,1/6) and (2/3,5/6). Taking their moments in (2.1) gives exactly

    F(X)=E B_*(X U_1 U_2).                     (2.2)

All such series converge locally uniformly, so this identity follows
by termwise integration against finite probability measures.

For the complete angular kernel introduce an independent
U_3~Beta(1,1/2), and put

    P_7(n)=n(n-1)(2n-1)(n+1)(n+2)(n+3)(n+4)/48,
    H(Z)=P_7(Z d/dZ) E B_*(Z U_1 U_2 U_3).

Let dmu(u)=8(1-u^2)^(3/2)du/(3pi), -1<=u<=1. It is a probability
measure with even moments (1/2)_r/(3)_r. Expanding its generating
function, or comparing these moments, gives the exact polynomial identity

    P_(n+2)''(t)=3(5)_n/n!
                    integral [t+u sqrt(t^2-1)]^n dmu(u).    (2.3)

Its odd moments vanish, so the expression is independent of the square
root and polynomial even at t=+/-1. Indeed the generating calculation
uses (5)_(2r)(1/2)_r/[(2r)!(3)_r]=(5/2)_r/r! and produces
3 C_n^(5/2)(t), which equals P_(n+2)''.

The coefficient identity

    d_n(2n-1)(5)_n/(1/2)_n
                  =P_7(n)(1)_n/(3/2)_n,
    D_(n-1)D_n D_(n+1)
                  =8^n(1/2)_n^2(3/2)_n/(2n-1)

then gives, with all l>=4 terms and all lower angular powers retained,

    K_sigma(t)=-3 gamma sigma^2 integral
       H(-i chi^3 sigma[t+u sqrt(t^2-1)]/8) dmu(u).          (2.4)

The zeros of P_7 at n=0,1 remove exactly the two absent initial terms.
The factor sigma^2 comes from l=n+2. The sign comes from
(-i)^(n+2)=-(-i)^n. This verifies every scaling and phase in (2.4).

Replacing sqrt(t^2-1) by t in (2.4) retains just the leading monomial
of each P_l''. That leading coefficient times the three factorial
denominators is exactly

    4^-n P(n)/[n!(1/2)_n(3/2)_n].

Thus the replaced integral is precisely (1.3). Section 5 below estimates
the difference from the original complete angular integral; it is not
silently set to zero.

## 3. A uniform complex endpoint calculation for F

Write w=|w|e^(i alpha). Our sector gives
|alpha|<=pi/3-epsilon/3. Hence Re w>=c_epsilon|w|>0. There is also
g_epsilon>0 such that for omega!=1,

    Re w-max(0,Re(omega w))>=g_epsilon|w|.       (3.1)

For example one may use the minimum of cos((pi-epsilon)/3) and
sqrt(3)sin(epsilon/3). Thus in (2.2) the two other root integrals are
exponentially small relative to e^(3w) times any fixed inverse power
of w. This uses their complete compact integrals, not an alternating
sum estimate. Fixed derivatives introduce only polynomial factors.

For the omega=1 term let v_j=1-U_j. Its exponent is
3w[(1-v_1)(1-v_2)]^(1/3). The beta endpoint parameters are
b_1=1/6,b_2=5/6, with b_1+b_2=1; the other parameters are
a_1=1/3,a_2=2/3. Put L=v_1+v_2. On L<=eta for fixed small eta,

    3[(1-v_1)(1-v_2)]^(1/3)
       =3-L+Q_2(v)+O(L^3),
    Q_2(v)=(-v_1^2-v_2^2+v_1 v_2)/3,

and the non-power part of the beta density is

    (1-v_1)^(a_1-1)(1-v_2)^(a_2-1)
       =1+(1-a_1)v_1+(1-a_2)v_2+O(L^2).

These Taylor bounds have fixed constants. Choose eta so small that
the absolute correction C|w|L^2 is at most half the damping
c_epsilon|w|L. Taylor's exponential remainder then bounds the omitted
integrand after removing e^(3w-wL) by

    C[L^2+|w|L^3+|w|^2L^4]
                       exp(C|w|L^2).

Multiplication by v_1^(b_1-1)v_2^(b_2-1) and integration gives an
absolute error at most C e^(3 Re w)|w|^(-b_1-b_2-2)
=C e^(3 Re w)|w|^-3. To see this without a formal rescaling, use
the bound exp(-c_epsilon|w|L/2), integrate each monomial on the
positive quadrant, and apply the real gamma integral. All the errors
listed have exactly the required extra two inverse powers.

The omitted portion L>eta of the original compact integral is
exponentially small: [(1-v_1)(1-v_2)]^(1/3) is uniformly less than
one there, and the beta density is integrable. Extending the retained
monomial Laplace integrals to the whole positive quadrant also changes
them by exponentially small terms. The complex gamma integral, valid
for Re w>0, evaluates these retained integrals exactly.

The leading coefficient is

    A_F=Gamma(1/2)Gamma(3/2)/[3 Gamma(1/3)Gamma(2/3)]
       =1/(4 sqrt(3)).

For completeness the last simplification follows from the Gaussian
gamma value, its recurrence, and
Gamma(1/3)Gamma(2/3)=B(1/3,2/3)=3 integral_0^infinity (1+s^3)^-1 ds
=2pi/sqrt(3), obtained by partial fractions. The beta-gamma identity
itself follows by the positive change of variables in the double gamma
integral. No asymptotic constant is fitted to numerical values.

The linear density terms contribute

    [(1-a_1)b_1+(1-a_2)b_2]/w=7/(18w).

The exponent correction contributes

    [-b_1(b_1+1)-b_2(b_2+1)+b_1 b_2]/(3w)
       =-19/(36w).

Their sum is -5/(36w). Including (3.1) proves the actual uniform
expansion

    F(X)=A_F e^(3w)w^-1[1-5/(36w)+O(|w|^-2)].   (3.2)

## 4. Derivatives and polynomial theta operators

The normalized remainder in (3.2), as a function of w, is holomorphic
on the open sector. Apply the same proof with epsilon/2 instead of
epsilon. Around each sufficiently large w in the smaller sector, a
disk of radius c|w| stays in the larger one and has |w'| comparable
to |w|. Cauchy's formula therefore gives

    R^(j)(w)=O(|w|^(-2-j))

for every fixed j, where R is the normalized remainder in (3.2).
This is why differentiating the expansion is valid; no derivative
estimate is inferred solely from a bound on one ray.

Since theta=(w/3)d/dw, applying it to
e^(3w)w^p[1+b/w+O(w^-2)] gives

    e^(3w)w^(p+1)[1+(b+p/3)/w+O(w^-2)].

Starting from p=-1 and b=-5/36 and iterating proves (1.1). For a
fixed polynomial Q(theta)=q_m theta^m+q_(m-1)theta^(m-1)+... with
q_m nonzero, this also proves

    Q(theta)F=A_F q_m e^(3w)w^(m-1)
      [1+(-5/36+m(m-3)/6+q_(m-1)/q_m)/w+O(w^-2)].            (4.1)

For m=0 the formula is interpreted directly without q_(-1).
In particular theta^3 F/theta^4 F=1/w+O(w^-2), and

    [4theta^4-4theta^3-theta^2+theta]F
        /[2theta^4-(7/2)theta^2+(3/2)theta]F
            =2[1-1/w+O(w^-2)].                  (4.2)

All denominators are nonzero for sufficiently large w in the sector
by their nonzero leading asymptotic. These are ideal polynomial-kernel
ratios only; (4.2) by itself asserts no identity for an actual angular
Q or D transform.

## 5. Full angular error: relative O(w^-5)

It suffices to compare (2.4) with the same integral having sqrt(t^2-1)
replaced by t. Let

    q(t)=sqrt(1-t^-2),
    s=(1+u)/2,   s_t=(1+u q(t))/2,
    X=X_sigma,  w=X^(1/3),  V=U_1 U_2 U_3.

For |t|>2 use the branch q(t)=1+O(t^-2). On u>=0, s>=1/2 and

    s_t/s=1+O(t^-2),
    w V^(1/3)(s_t^(1/3)-s^(1/3))
                        =O(|w||t|^-2 V^(1/3))              (5.1)

uniformly. All fractional powers of s_t are taken by their continuation
from positive s, which is legitimate in this small relative neighborhood.

There is a fixed degree-seven polynomial Pi_7 such that

    P_7(Z d/dZ)exp(3 omega Z^(1/3))
       =Pi_7(omega Z^(1/3))exp(3 omega Z^(1/3)).

Using (5.1) and the elementary derivative bound for this polynomial
times an exponential, its change under s->s_t is bounded by

    C |t|^-2 (1+|w|)^8
       exp(3 Re(omega w)(sV)^(1/3)+C|w||t|^-2).             (5.2)

This bound is valid also when V=0, by continuity, with no inverse
power of a beta variable.

For the main root, the compact positive comparison integral satisfies

    E integral exp(3 Re w (sV)^(1/3)) dmu(u)
                         <= C e^(3 Re w)|w|^-4.             (5.3)

Here s=(1+u)/2 has Beta(5/2,5/2) distribution. Together with U_1,
U_2,U_3, its four upper-endpoint parameters sum to
5/2+1/6+5/6+1/2=4. An elementary bound proves (5.3): for four
numbers in [0,1], 1-(product)^(1/3) is at least one twelfth the sum
of their deficits from one. Each beta integral against
exp(-c|w|(1-U)) is O(|w|^-b), where b is its upper-endpoint
parameter. On U<=1/2 use exponential decay and integrability; on
U>=1/2 use the ordinary gamma integral. This proves the full bound,
including all ends of all compact probability integrals.

Integrating (5.2) for omega=1 and u>=0 therefore gives an error
at most C |t|^-2 |w|^4 e^(3 Re w). For omega!=1, (3.1) makes
the complete integral exponentially smaller, even with its polynomial
prefactors. The harmless factor exp(C|w||t|^-2) is uniformly bounded.

It remains to justify the whole u<0 part, since (5.1) cannot be used
relatively near u=-1. Define h(Z)=3 max_{a^3=Z} Re a. The exact
three-root representation gives

    |H(Z)|<=C(1+|Z|)^(7/3) exp(h(Z)).

Moreover h(Z+eta)<=h(Z)+3|eta|^(1/3): for any root a of Z+eta,
the product of its distances from the three roots of Z has modulus
|eta|, so one distance is at most |eta|^(1/3). This proves the
inequality without a branch hypothesis.

On u<0, 0<=s<1/2 and s_t=s+O(t^-2). Thus

    h(X s_t)<=3 Re w 2^(-1/3)+C|w||t|^(-2/3).

The last term is O(|w|^-1), uniformly for sigma in [delta,1], since
|t| is a fixed positive multiple of |w|^3/sigma. Both the original
and replaced u<0 integrals are consequently exponentially smaller
than e^(3 Re w) times any fixed power of w. No near-zero angular
endpoint has been omitted.

Combining the two u regions, and the prefactor in (2.4), proves

    |K_sigma-Ktilde_sigma|
       <= C sigma^2 |t|^-2 |w|^4 e^(3 Re w)
             +exponentially smaller terms.                 (5.4)

By (4.1), |Ktilde_sigma| is bounded below by a positive constant
times sigma^2 |w|^3 e^(3 Re w). Since |t|^-2 |w|=O(|w|^-5)
uniformly for sigma in [delta,1], (1.4) follows. Applying the larger-
sector Cauchy argument to the normalized error also proves its fixed
derivative bounds O(|w|^(-5-j)). This completes the necessary full
angular justification; a bound obtained by absolute summation at |t|
alone would not have given (5.4) in the reflected sector.

## 6. Complete kernel asymptotics, derivatives and scaling ratio

In P(theta), the leading coefficient is two, there is no theta^3 term,
and m=4 in (4.1). Its first correction is
-5/36+4(4-3)/6=19/36. Equations (1.2) and (1.4) follow, and the
relative angular error is much smaller than the two displayed inverse
powers needed here.

For fixed sigma, t d/dt=(w_sigma/3)d/dw_sigma. The normalized
derivative bound in Section 5 and the same induction as Section 4,
now starting with p=3, give (1.5). In particular

    (t K_sigma')/K_sigma
             =w_sigma+1-19/(108w_sigma)+O(|w_sigma|^-2).

Every fixed ordinary derivative has
K_sigma^(m)/K_sigma=O(|t|^(-2m/3)); this also follows by expressing
t^m d^m/dt^m as the falling-factorial polynomial in t d/dt.
The corresponding leading ordinary-derivative expansion is

    K_sigma^(m)/K_sigma
       =t^-m w_sigma^m
                [1+m(4-m)/(3w_sigma)+O(|w_sigma|^-2)].       (6.1)

All constants remain uniform for sigma in [delta,1]. If fixed scaling
derivatives are needed, the same bounds hold in a sufficiently small
complex neighborhood of that interval: keep sigma away from zero and
its argument small enough that X_sigma stays in a slightly larger
admissible sector. Cauchy's formula then gives fixed scaling derivatives
of the normalized remainders. No estimate is asserted at sigma=0.

Taking the quotient of (1.2) at sigma and one gives (1.6). Its bracket
is uniformly bounded and tends to one; sigma^3<=1, and

    1-sigma^(1/3)
       =(1-sigma)/(1+sigma^(1/3)+sigma^(2/3)) >= (1-sigma)/3.

Together with Re w_1>=c_epsilon|w_1|, this proves the uniform
exponential ratio bound in Section 1. The lower bound for K_1 follows
directly from its nonzero leading term. These statements hold for
every fixed delta in (0,1), so they supply the same-cutoff interface
required by the complete actual-symbol theorem on every fixed closed
subsector away from its Stokes ray.

## 7. First endpoint-density correction for a localized symbol

The following general corollary records exactly how much of the result
can be passed through the already supplied positive-support symbols.
It is not a completed quadratic-load theorem.

Suppose real coefficients c_l satisfy, for every sufficiently small
fixed delta>0,

    c_l/g_l=integral_[delta,1] sigma^l dmu_delta(sigma)
                       +O_delta(delta^l),

where mu_delta is a finite signed measure, has an atom of mass one
at sigma=1, and has a C^1 density rho(sigma) in a fixed neighborhood
of one, consistent across cutoffs. Assume the remainder away from that
neighborhood is a finite measure with support separated from one.
Allow any fixed finite angular polynomial, and put

    W(t)=sum_{l>=4}(-i)^l c_l P_l''(t)+that polynomial.

Then on every sector in Section 1,

    W(t)/K_1(t)=1+rho(1)/w_1+O(|w_1|^-2).       (7.1)

The normalized remainder has the same fixed derivative bounds. If a
further entire error bounded by C exp(A(1+|t|)^p), 0<=p<1/3, is added
to W, (7.1) and those derivative conclusions remain true.

The coefficient assumption for any one fixed delta bounds |c_l/g_l|
uniformly for large l. Thus W is entire by the factorial denominators.
The absolute form of (2.4), valid for every complex t, bounds both W
and K_sigma by C(1+|t|)^M exp(A(1+|t|)^(1/3)) for fixed constants.
Indeed |t+u sqrt(t^2-1)|<=2|t|+1 and the exact three-root formula
bounds H(Z) by C(1+|Z|)^(7/3)exp(3|Z|^(1/3)). This gives a global
order-at-most-one-third bound, not just a bound on the selected sector.
The permitted smaller-order entire addition preserves this global bound.

Here is the proof with the complete coefficient error retained. The
absolute angular series for O(delta^l)g_l is bounded by the positive
version of (2.4), at argument chi^3 delta(2|t|+1)/8. Consequently its
growth is at most a polynomial times
exp(3 delta^(1/3)|w_1|+o(|w_1|)). Choose delta so small that
delta^(1/3)<c_epsilon/2, using the slightly larger sector required
for derivatives if necessary. This error and the finite polynomial
are then exponentially small relative to the proved lower bound
for K_1. The choice is legitimate because the symbol representation
and the kernel ratio are available for every such fixed delta.

Interchanging the remaining finite measure and entire series on
compact t sets is justified by absolute convergence. Its atom gives
one exactly. On any closed interval below one, the proved ratio bound
makes its integral exponentially small. Near one put v=1-sigma.
Equation (1.6), the C^1 density, and Taylor expansion give

    sigma^3=1+O(v),
    3w_1(sigma^(1/3)-1)=-w_1 v+O(|w_1|v^2),
    rho(sigma)=rho(1)+O(v).

The first correction in the bracket of (1.6) is O(v/|w_1|), with a
uniform O(|w_1|^-2) remaining term. The same damped complex Laplace
argument used in Section 3 bounds the integrated difference from
rho(1)e^-w_1 v by O(|w_1|^-2). Extending the leading integral to
infinity gives rho(1)/w_1, with exponentially small endpoint error.
This proves (7.1) with its complete tail.

For derivatives, make this argument uniformly on the slightly larger
sector and apply Cauchy's formula to the normalized analytic remainder
as before. The added entire error of order p<1/3, and its Cauchy
derivatives, are exponentially small relative to K_1 there. In particular
W is eventually nonzero, and W'/W=O(|t|^-2/3) on the sector.

Thus a localized symbol changes the first normalized correction of
the complete kernel from 19/36 to 19/36+rho(1). This proves, with
actual remainders, why two such symbols with the same first endpoint
density have the same first correction. It does not by itself prove
that an actual transformed Q or D expression has the required same
ideal polynomial kernel; those angular identities are separate inputs.

## 8. Application boundary and exact counterchecks

For the fixed radii in the first-Born and actual-symbol packets, one
may substitute (chi_a,gamma_a) and (chi_b,gamma_b). Their complete
localized-symbol theorem supplies the hypotheses of Section 7 for
W_R^0, and their proved W_R-W_R^0 in E7 supplies the permitted
smaller-order addition. A full application must include those whole
proofs, rather than merely their hashes or native verdicts. Reflection
W_R#(t)=W_R(-t) changes the sign in X as specified in Section 1.

The present proof does not identify the full actual Q/D angular
transforms, control every standing-times-E7 product after completed
output transfer, or prove noncancellation of the actual two-radius/#
contrast. The working contrast formulas are motivations and test
inputs only. In particular the original obstacle Goal is not solved
by these ideal and localized-symbol estimates.

The separate exact Fraction countercheck verifies the first formal
coefficient using the differential equation
(theta^3-theta/4)F=XF, and verifies the polynomial derivative/ratio
coefficients. That check cannot choose the actual dominant exponential
or justify any asymptotic remainder: the beta integrals and whole
angular estimates above are the proofs of those facts.
