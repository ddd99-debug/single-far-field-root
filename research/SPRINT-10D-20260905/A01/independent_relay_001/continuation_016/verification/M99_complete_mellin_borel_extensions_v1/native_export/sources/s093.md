# Exact adverse examples and checks

These are analytic examples with complete arguments, not numerical scans.
They test the theorem's quantifiers and proposed extensions. None is a
physical inverse-obstacle counterpair.

## A1. A prescribed radius cannot replace the selected radius

Let P(z)=product_{n>=1}(1-z/2^n). The reciprocal zero sum is finite,
so the elementary product argument in PROOF Section3 makes P entire,
with zeros exactly 2^n. For R>=2 split log M_P(R) at
N=ceil(log_2 R). The first N terms log(1+R/2^n) are each at most
log(1+R), while the remaining sum is at most
sum_{n>N}R/2^n<=1. Thus log M_P(R)=O((log R)^2), which is O(R^p)
for every fixed p>0. Yet every circle of radius 2^n contains a zero.
This is an exact failure of an all-radii assertion inside the class.
It does not contradict the selection r in [R,2R].

## A2. The strict inequality q<1-p is essential in this generality

Fix ANY 0<p<1. For a fixed small lambda>0 consider

    P_lambda(z)=product_{n>=1}(1-z/(lambda n^(1/p))).

This is entire by absolute reciprocal convergence. For R>0 the
decreasing nonnegative function

    f_R(t)=log(1+(R/lambda)t^(-1/p))

satisfies sum_{n>=1} f_R(n)<=integral_0^infinity f_R(t)dt. Changing
variable t=(R/lambda)^p s gives the exact upper bound

    log M_(P_lambda)(R)<=I_p (R/lambda)^p,
    I_p=integral_0^infinity log(1+s^(-1/p))ds<infinity.

The integral is finite: near zero its integrand is at most
log 2-(log s)/p, and for s>=1 it is at most s^(-1/p).
Thus the example obeys exactly the stated growth form with exponent p.

For r in [R,2R], let n=floor((r/lambda)^p), positive for large R.
Then a_n=lambda n^(1/p)<=r<a_(n+1). The mean-value theorem bounds

    a_(n+1)-a_n <=(lambda/p)(n+1)^((1-p)/p)
       <=(lambda/p)((2R/lambda)^p+1)^((1-p)/p).

After division by R^(1-p), the last expression tends to
lambda^p 2^(1-p)/p, uniformly as a bound for all r in [R,2R].
Choose lambda so that this limit is less than 1/2. For all sufficiently
large R, every r in that interval is within R^(1-p) of the real zero
a_n. If P_lambda(r)=0, the circle already fails zero-freeness. Otherwise
take z=r and h=a_n-r: the denominator is nonzero but the numerator is
zero and |h|<R^(1-p). Hence there is NO zero-free full shift tube at
ANY such r for q=1-p. The same failure holds for larger q.

This directly establishes sharpness of the strict exponent range for
the zero-free-tube assertion, without asserting optimality of the
logarithmic factor inside the valid range.

## A3. An infinite family is not covered, even with common upper bounds

Take G_n(z)=1-z/n for all integers n>=1. Every function is a polynomial,
G_n(0)=1, and |G_n(z)|<=1+|z|; therefore a single growth constant works
for any fixed p>0. For every large R and every r in [R,2R], choose a
positive integer n with |r-n|<=1/2. At z=r and h=n-r, |h|<=R^q and
G_n(z+h)=0. Thus no common good radius exists for the whole countably
infinite collection. Finite cardinality in T3 is a substantive assumption.

## A4. Normalization prevents a family-uniform minimum-modulus constant

The nonzero constants G_T(z)=exp(-T), T>0, all satisfy the same upper
growth bound. If both K and R0 in (2) were independent of T, fixing
any R>=R0 and taking T>K R^p log R would violate (2). Each fixed
function is covered, but the lower-bound constants cannot be chosen
from p and the upper constant alone without a normalization hypothesis.

## A5. A product-ratio conclusion is not an individual-ratio argument

For G_1(z)=z-1 and G_2(z)=z+1, take z=2 and h=-4. Their individual
ratios are -3 and -1/3, although the product ratio is exactly 1.
These polynomials are in the growth class; this isolated example
refutes the bare algebraic implication, not the large-radius theorem.
The actual finite-family proof controls a sum of absolute reciprocal
distances for the UNION of zeros, then each individual logarithmic
derivative. It never infers a factor estimate from a possibly cancelling
sum of logarithmic derivatives or from the product ratio alone.

## A6. The annulus may have nontrivial winding

For G(z)=z, every large zero-free annulus has winding number one, so
there is no single-valued holomorphic log G on the whole annulus.
Nonetheless the exact segment integral (19) gives
G(z+h)/G(z)=1+h/z and the claimed bounds hold. This checks why the
proof uses a logarithm of a zero-free quotient on the plane only in
the factorization step, and a one-dimensional ODE in the shift step.

## A7. Multiplicities, constants and the order-one boundary

A fixed monomial c z^m has no nonzero zeros: E_R=J_R=[R,2R], the
logarithmic derivative is m/z, and the minimum-modulus estimate holds
for fixed c!=0,m. Empty and finite products therefore do not create
exceptions. An identically zero function is excluded because its
ratios are undefined.

The absence of a nonconstant exponential factor uses p<1. For e^z,
whose order is one, the fixed shift h=1 gives ratio e rather than a
limit of 1. This is an outside-hypothesis warning; q<1-p has no
positive solution at p=1, so it is not a counterexample to T1--T4.

## A8. Order, type, scales and an actual-source family

An order bound rho<1 permits use of any FIXED p with rho<p<1 by
the definition of order, after enlarging the growth constant and
threshold. Order<=p alone at an endpoint need not supply the exact
finite-type bound (H); an epsilon in the exponent must be accounted
for. In particular a FIXED entire function of order zero permits
any p>0, and hence any fixed q<1 with p chosen so p+q<1.

A scale c=0 with G(0)=0 makes the composed function identically
zero. Nonzero fixed scales are covered by T4, but varying scales
or functions G_R are not: the constants and zero count can vary.
An actual retained-head approximant indexed by R or N therefore
needs new uniform hypotheses before this fixed-function theorem
can be invoked. It is not enough to know that each individual
member is entire, or even that every member has order zero.
