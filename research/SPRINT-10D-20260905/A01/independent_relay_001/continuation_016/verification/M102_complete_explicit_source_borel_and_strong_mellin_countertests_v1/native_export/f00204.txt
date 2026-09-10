# Analytic scalar Mellin germs do not imply negative-ray relative control

ROOT AUTHOR CANDIDATE; not fresh verified. This is a new exact auxiliary
counterexample. It is not a solution of the forced source equations, an
equal-far-field obstacle pair, or a proof of original uniqueness. It sharpens
the earlier all-orders diagnostic by satisfying the scalar analytic-germ
hypothesis itself. No old verification verdict is a premise.

## Complete statement

Fix tau,d,b>0 and 1/8<q<1. Define the entire functions, with their complete
finite heads, by

    Phi(z) = sum_{n>=0} z^n/(n!)^3,
    J(z) = sum_{n>=1} z^n/[n(n!)^3],
    A(z) = Phi(tau*z) + Phi(-q*tau*z) - 1,
    W(z) = -d*J(tau*z).

Write a_n=[z^n]A, w_n=[z^n]W and, for n>=1,

    alpha_n = (n!)^3*a_n/tau^n = 1+(-q)^n,
    r_n = w_n/a_n = -d/[n(1+(-q)^n)].                 (1)

Here alpha_n is a scalar coefficient sequence, not a radial scaling factor.
In this document a sequence c_n belongs to the local analytic Mellin class
if there are ONE polynomial P, ONE kernel K holomorphic on a neighborhood
of 0, and t0>0 such that, for every fixed 0<t<t0 and all sufficiently large
integers n,

    c_n = P(n) + integral_0^t exp(-n*s)*K(s) ds + e_n(t),
    |e_n(t)| <= C_t*exp(-t*n).                       (2)

The same P and K must work for every such cutoff; no uniformity as t tends
to zero is asserted. Finite changes do not affect this definition. The
kernels below are entire, so there is no ambiguity about their domain or
integrability on a finite positive interval.

Assertions:

1. Both alpha_n and r_n satisfy (2), respectively with (P,K)=(1,0)
   and (P,K)=(0,-d), and the common t0=-log(q). Their complete Poincare
   inverse-power expansions are respectively 1 and -d/n. The normalized
   sequence (n!)^3*w_n/tau^n=-d/n also satisfies (2).
2. a_0=1, w_0=0, a_n>0 and w_n<0 for n>=1. A and W have exact order
   1/3 and order-1/3 type 3*tau^(1/3). There is an entire factorial-cubed
   function V with nonnegative Taylor coefficients and V''=A.
3. On the whole positive ray A(-r)>0 eventually, and

    r*|W(-r)|/A(-r) -> 0.                           (3)

   More explicitly, set s=(tau*r)^(1/3), h=q^(1/3). For sufficiently
   large r,

    A(-r) >= (exp(-6)/2)*(h*s)^(-3)*exp(3*h*s),
    r*|W(-r)|/A(-r)
        <= C*r*s^3*(1+log r)*exp(-(3*h-3/2)*s).     (4)

4. The COMPLETE even functions

    M(w)=w*exp(b*w)*W(-w)-w*exp(-b*w)*W(w),
    Rtest(w)=exp(b*w)*A(-w)+exp(-b*w)*A(w)

   satisfy M not identically zero, Rtest(r)>0 eventually, and
   |M(r)|/Rtest(r)->0 on the whole positive ray.

These are counterexamples to deducing negative-ray relative smallness
from the displayed scalar germs and coefficient expansions. They do not
assert cancellation of M+Rtest or failure of a positive exponential-type
lower. They do not refute a theorem with a SINGLE entire carrier and a
specified complete operator representation.

## 1. Exact analytic germs and all inverse-power orders

Put u_n=(-q)^n. Since |u_n|<=q<1 for n>=1,

    |1+u_n| >= 1-q,
    r_n + d/n = d*u_n/[n*(1+u_n)].                  (5)

For every fixed 0<t<-log q, q^n<=exp(-tn). Thus alpha_n has (2) with
P=1, K=0, e_n(t)=u_n. For the ratio use the exact identity

    integral_0^t (-d)*exp(-ns) ds
        = -d/n + d*exp(-tn)/n.

Subtracting this identity from (5) leaves

    e_n(t)=d*u_n/[n*(1+u_n)]-d*exp(-tn)/n,

whose modulus is at most [d/(1-q)+d]*exp(-tn) for n>=1. This is one
and the same entire kernel K=-d for every permitted cutoff. Removing
the first term gives the assertion for the normalized w_n sequence.
For every fixed integer N>=1, exponential decay implies q^n=O_N(n^-N).
Equations (1) and (5) therefore prove every asserted inverse-power
expansion, with all coefficients beyond those displayed equal to zero.
No identity or expansion is being inferred from finite samples.

## 2. Entire order, type, and an exact negative-axis bound

For x>=0, putting s=x^(1/3), the diagonal terms in
(sum_{j>=0}s^j/j!)^3 show

    Phi(x) <= exp(3s).                             (6)

An elementary factorial estimate supplies a sufficient matching lower.
For n>=1, monotonicity of log x gives

    log(n!) <= integral_1^n log x dx + log n
             = n*log n-n+1+log n.

With n=floor(s) and s>=1, the single n term of Phi(s^3) consequently
has logarithm at least

    3*n*log(s/n)+3*n-3-3*log n >= 3*s-6-3*log s.

Therefore

    Phi(s^3) >= exp(-6)*s^-3*exp(3s).               (7)

The same single term, divided by n<=s, gives
J(s^3)>=exp(-6)*s^-4*exp(3s), while J(x)<=Phi(x) for x>=0.
Since (1-q)*tau^n/(n!)^3 <= a_n <= 2*tau^n/(n!)^3 for n>=1,
positive coefficients and (6)--(7) prove the exact order and type of A.
The analogous bounds for J prove those of W. In particular these are
statements about the entire maximum modulus, not a claim about one
complex ray's indicator.

For clarity, the crucial oscillatory bound is proved in full. Absolute
uniform convergence of the three exponential series on the compact
two-torus justifies termwise integration in

    Phi(-x) = (2*pi)^(-2) integral_0^(2*pi) integral_0^(2*pi)
      exp(s*(exp(i*u)+exp(i*v)-exp(-i*(u+v)))) du dv. (8)

Indeed integration forces all three indices to coincide, leaving exactly
(-1)^n*s^(3n)/(n!)^3. The real part of the phase divided by s is
cos u+cos v-cos(u+v). If c=cos((u+v)/2) and h0=cos((u-v)/2), then it equals
2*c*h0-2*c^2+1 <= 2*|c|-2*c^2+1 <= 3/2. Hence

    |Phi(-x)| <= exp(3*s/2).                        (9)

The entire identity J(z)=integral_0^1 [Phi(t*z)-1] dt/t follows from
absolute convergence of the power series near t=0 and then on [0,1].
Equivalently, for x>0,
J(-x)=integral_0^x [Phi(-v)-1] dv/v. On 0<=v<=1 the integrand is
bounded by sum_{n>=1}1/(n!)^3, using v^n<=v. On 1<=v<=x, (9) bounds
its integral in modulus by log(x)*(exp(3*s/2)+1). Thus, for x>=1,

    |J(-x)| <= C*(1+log x)*exp(3*s/2).              (10)

All integrals are complete. No dominant angular mode or Taylor head
has been dropped in obtaining the upper bound.

To produce V, set V(0)=V'(0)=0 and
[z^(n+2)]V=a_n/[(n+1)(n+2)]. Its coefficients are nonnegative. The
shift of the factorial-cubed bound changes it only by a fixed polynomial
and a fixed geometric factor; explicitly, (n+2)!^3/(n!^3*(n+1)*(n+2))
=(n+1)^2*(n+2)^2. Such a polynomial is bounded by a fixed geometric
factor. This proves the stated class and V''=A by normal convergence.

## 3. The whole-ray contradiction to relative control

For x=tau*r=s^3 the COMPLETE expression is

    A(-r)=Phi(-x)+Phi(q*x)-1.

Apply (7) to q*x=(h*s)^3 and (9) to x. Because h=q^(1/3)>1/2,
3*h>3/2. The lower (7) for Phi(q*x) therefore dominates
exp(3*s/2)+1 for all sufficiently large s. This proves the first
inequality in (4), including eventual positive real sign. Equation
(10), followed by division by that positive lower, proves the second
inequality. Its exponential factor beats every displayed power and
logarithm since 3*h-3/2>0. This proves (3) along EVERY sufficiently
large positive radius, not only a selected good-radius sequence.

Both reflected terms remain in M and Rtest. Since A has nonnegative
coefficients, A(r)>0 for r>=0, so Rtest(r)>=exp(br)*A(-r)>0 eventually.
Consequently

    |M(r)|/Rtest(r)
      <= r*|W(-r)|/A(-r) + r*exp(-2br)*|W(r)|/A(-r).

The first term tends to zero by (3). For the second, (6) gives
|W(r)|<=d*exp(3s), whereas (4) gives the denominator's positive lower;
thus its logarithm is at most -2br+O(r^(1/3))+O(log r), tending to
minus infinity. The conclusion follows. Finally W(z)=-d*tau*z+O(z^2)
implies M(w)=2*d*tau*w^2+O(w^4), so M is nonzero. Evenness follows
directly by replacing w with -w in the exact formulas.

## 4. What this result does and does not eliminate

The normalized coefficients and their ratio have the SAME analytic
germs as the unperturbed pair (Phi(tau*z),-d*J(tau*z)). Nevertheless
the exponentially small degree perturbation becomes the large positive
term Phi(q*tau*r) on the negative ray. The strict threshold q>1/8
in this example follows from its two proved exponential bounds; no
optimality at equality is claimed.

The earlier all-orders example with a smooth flat kernel lay outside
the scalar analytic Mellin class. This example lies inside that class,
so membership in the class ALONE does not repair the proposed relative
comparison. A valid actual-source argument must additionally retain
and control the complete geometric remainders in the relevant complex
directions, or establish a suitable JOINT source representation. In
particular a same-carrier endpoint theorem is not contradicted: no
representation of the two whole amplitudes by its required single
carrier is supplied here.

The fixed actual Bessel recurrence, the actual radial operator and the
two exact wall equations are not satisfied by these freely defined
functions. No assertion about their actual complete Psi1 follows.
The first original-source obligation remains a rigorous signed lower
for that prescribed complete function, or an exact admissible physical
counterpair. The original smooth obstacle problem remains UNRESOLVED.

All estimates used in this proof were derived above from convergent
series, elementary factorial bounds and compact integrals. No external
paper, numerical calculation, previous PASS or unverified asymptotic
formula supplies a missing step. No computation or formal build is
claimed for this candidate.
