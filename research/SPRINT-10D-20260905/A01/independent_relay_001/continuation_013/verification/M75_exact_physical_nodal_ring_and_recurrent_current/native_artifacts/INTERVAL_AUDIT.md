# Root audit of exact data, interval implementation, and certificate arithmetic

RH_MODE=RETHLAS_ONLY. DEVICE=A. Current input and fresh work only.
Requested/configured model: gpt-6-astra / ultra; effective backend UNVERIFIED.

No critical error or gap was found in the supplied interval implementation or
its application to this certificate. This is a mathematical enclosure audit,
not acceptance of a process status. All three unmodified programs were run in
a new isolated directory, and every parsed output equals its supplied JSON,
including every long rational numerator and denominator. The recorded evidence
is in REPLAY_EXECUTION.json, REPLAY_COMPARISONS.json and the complete stdout and
stderr files. The Python interpreter was the expressly allowed installed one.

## Exact inputs and real interval primitives, in source order

1. I(a,b) uses Decimal(str(a)) without applying a context. All certification
   inputs are integers, Decimal endpoints, or the supplied decimal strings;
   no binary floating value enters the validated mathematical computations.
   Exponent notation in the coefficient strings specifies exact rationals.
   There are exactly 102 complex coefficients, a=3, c=8, N=50; the square and
   preconditioner match the statement. Diagnostic floats in the sphere output
   are not used by any inequality.
2. Addition takes downward lower sums and upward upper sums. Negation uses
   copy_negate (exact) and reverses endpoints. Subtraction therefore encloses.
3. Multiplication takes min/max over all four endpoint products with the proper
   directed rounding. This encloses the product of arbitrary real intervals.
4. Division excludes denominators containing zero. Reciprocal endpoints are
   1/b and 1/a for both positive and negative zero-free intervals; multiplying
   by this interval encloses division. The assertions succeeded at every use.
5. Nonnegative integer powers are repeated enclosing products; dependency
   overestimation is harmless. sq uses zero as its lower endpoint when its
   argument crosses zero and otherwise the smaller squared endpoint; its
   upper bound is the squared maximum magnitude rounded up.
6. Decimal sqrt returns a correctly rounded root, not necessarily a directed
   one. The code expands by an adjacent representable value in both directions
   and clamps the lower bound at zero. That is sufficient here. More strongly,
   every one of the 208 encountered sqrt results was independently checked by
   exact rational squaring: 0 <= output.lo, output.lo^2 <= input.lo and
   output.hi^2 >= input.hi. No claim rests on the misleading inference that
   the context rounding direction alone directs sqrt.
7. Magnitudes use exact copy_abs and comparisons, without the ambient Decimal
   context. Endpoint strings are not rounded during JSON conversion.

The official [Python decimal documentation](https://docs.python.org/3.12/library/decimal.html)
was read for constructor, context, directed-rounding and adjacent-number
semantics. The exact Fraction checks below also validate the encountered
results directly. Full retrieval returns are retained in decimal_*.json.

## Sine, cosine, and complex primitives

8. In sincos, mid is the downward-rounded midpoint. It is at most the true
   midpoint and hence at most b. When mid >= a, both distances used for rad
   are nonnegative and upward-rounded. When mid < a, b-mid is the larger
   endpoint distance and is upward-rounded. Thus [mid-rad,mid+rad] contains
   [a,b] even for a singleton whose midpoint rounding moves outside it. All
   317 encountered radius enclosures were checked with exact Fraction values.
9. The loop adds 120 terms: sine degrees 1,3,...,239 and cosine degrees
   0,2,...,238. The recurrence denominators update to the correct factorials.
   Every term and partial sum is enclosed by interval arithmetic. Taylor's
   theorem on the real segment from 0 to mid bounds remainders by
   |mid|^240/240! and |mid|^239/239!, respectively, because all derivatives
   of real sine/cosine have magnitude at most one. The interval power/division
   bounds those remainders upwards. Adding rad uses their real Lipschitz
   constant one. Therefore the resulting intervals enclose the functions on
   the whole input interval, including negative inputs. No unvalidated call
   to a machine sine or cosine is used.
10. C performs rectangular complex addition/multiplication with real interval
    operations. Division uses conjugation and the positive real denominator
    re^2+im^2; division is executed only when the computed denominator excludes
    zero. The resulting rectangle encloses the complex quotient. l1mag is an
    upper bound on complex modulus. Its 204 encountered sums were separately
    checked as rational inequalities.
11. expi assembles (cos,sin). The outgoing spherical initial values are
    h0=-i exp(ir)/r and h1=-exp(ir)(1+i/r)/r. The recurrence is
    h_(l+1)=(2l+1)h_l/r-h_(l-1), consistent with the independently reconstructed
    finite outgoing polynomial. Upward recurrence may overestimate interval
    width; it does not lose inclusion. The certificate's widths still suffice.
12. The Legendre value recurrence is correct. In the derivative recurrence,
    the just-appended value list makes p[-2]=P_l, while dp[-1]=P_l' and
    dp[-2]=P_(l-1)'. Thus the derivative is exactly the differentiated
    Legendre recurrence; no index shift or finite difference is hidden.

## Geometry and finite evaluation

13. For each center, r=sqrt(rho^2+(z-center)^2) is strictly positive and
    mu=(z-center)/r. The derivatives used are r_rho=rho/r, r_z=mu,
    mu_rho=-mu*rho/r^2, mu_z=(1-mu^2)/r. The code's ur and uz implement these
    chain rules exactly. h0'=exp(ir)(1/r+i/r^2) and
    h_l'=h_(l-1)-(l+1)h_l/r for l>=1. The plane-wave derivative is i exp(iz).
14. On sphere j, z=center_j+3mu and the other radius squared is
    9+(center_j-center_other)^2+6(center_j-center_other)mu. This is the exact
    formula; no trigonometric-identity interval narrowing is assumed. The
    self term is exactly b_jl P_l(mu). Chebyshev nodes are enclosed using the
    independently certified pi enclosure and the enclosing cosine routine.
15. eps is the maximum outward l1 upper endpoint for all 102 node residuals.
    Replacing it by a singleton upper bound is legitimate because it is
    subsequently used only as a positive error bound. The same observation
    applies to M, which upper-bounds both ellipse estimates. |b| is bounded
    by l1mag; |h_l(3)| has a certified positive lower bound from sq and sqrt.
    The finite recurrence for A_l majorizes the complex Legendre polynomial.
    The analytic proof of the ellipse and full-boundary interpolation is
    independently reconstructed in helpers/analytic/REPORT.md.
16. Interval derivatives on the full Cartesian meridional square produce B.
    Its matrix infinity norm is the maximum row sum of interval magnitudes.
    fn is a componentwise enclosure for A F_N(x0). an is computed exactly
    from the fixed decimal-rational entries of A. All radius-square tests
    hold on the whole box, not only at its center.

## Infinite estimates and postprocessing

17. The three extension-bound finite sums were independently rebuilt using
    the coefficient recurrence obtained from the radial ODE, rather than the
    author's factorial implementation. The tails were rebuilt using Euler
    derivatives D=q*d/dq of q^(N+1)/(1-q). With j=l+1, the scalar weight is
    2j-1 and the gradient weight is (2j-1)+(4j^3-4j^2+j)/r^2. This different
    construction reproduces all four rational fields (finite, tail, total,
    positive margin) of each supplied record exactly. The general identities
    have been proved analytically; exact convolution checks for l=0,...,100
    provide an additional check on the outgoing-polynomial convention.
18. The Machin identity is independently justified: if t=atan(1/5), then
    tan(2t)=5/12 and tan(4t)=120/119. Subtracting atan(1/239) gives tangent
    exactly one, with the angle in (0,pi/2). Hence 4t-atan(1/239)=pi/4.
    Alternating-series partial sums bound both arctangents in the required
    directions, and the exact comparisons certify the written pi endpoints.
19. The e upper bound sums terms 0,...,5 and bounds the tail beginning at 6
    by (1/6!)/(1-1/7). It is <11/4. Exact integer comparisons give
    (11/4)^3<21 and (11/4)^9<10000, hence e^3<21 and e^(9/4)<10.
    Also e<3 gives the stated tail exponential bounds. These are not numeric
    transcendental estimates accepted from printed output.
20. The postprocessor uses Fraction for all comparisons. Its record-name loop
    alone would not detect an absent bound, so the root independently checked
    the actual three expected records, parameters, full source outputs, and
    their reconstruction. All are present and equal; this generic parser
    limitation is not a gap in this fixed input certificate.
21. The entire chain was reconstructed: eta bounds 102eps+4M*2^-50;
    E0=84eta <1.4e-10; E1=132eta <2.2e-10;
    kappa=bn+2an E1 <0.026; fn+bn delta+an E0 <2.6e-7<delta;
    and det A>0. All five final rational output quantities equal the
    independently recomputed ones. The positive margins are retained.

## Exact runtime enclosure check and evidence boundary

check_runtime_enclosures.py executes byte-identical copies of the supplied
finite verifier, wrapping interval operations only with independent Fraction
assertions. There were 916,613 successful checks: 548,088 multiplications,
222,296 additions, 122,926 divisions, 22,574 square operations, 208 square roots,
317 trigonometric midpoint/radius bounds, and 204 complex l1 upper bounds.
The resulting finite JSON again equals the supplied one exactly. The only
Decimal flags set were Inexact and Rounded; no underflow, subnormal, overflow,
clamping, division-by-zero or invalid-operation flag occurred. Subtraction,
negation and reverse operations reduce to the audited primitives as described
above. RUNTIME_ENCLOSURE_CHECKS.json and full raw output retain these facts.

This check covers the operations encountered in the supplied calculation;
it is not advertised as a formal verification of Python or arbitrary future
inputs. Taylor remainder validity, recurrence identities and analytic error
transfer are mathematical arguments, separately checked above. No Lean or
axiom-audit claim is made. No execution failure occurred in these fresh runs;
the author-described earlier v1 failure is not part of the arithmetic premise,
and no unavailable historical failure log was fabricated.

First unsupported line in the scoped certificate: none found. The unresolved
original arrow remains exclusion or exact realization of a bounded full
complex-Dirichlet discrepancy region for an equal-data physical obstacle pair.
