# A divisor-sensitive real norm for the regular-branch source question

Main exposed derivation,2026-10-11 11:06UTC. UNVERIFIED advice; no new
fact, submission or reassignment. This follows a FULL reading of the
current max10 FULL_SOURCE_REMAINDER.md sections1--10, especially4--8,
and uses its exact physical regularizer, not a chosen model source.
Its accepted background is9777/ccec; the following new estimates are
not yet accepted. General source annihilation and pair exclusion remain
OPEN. This does not replace singular/isolated real divisor factors by
a regular branch.

## 1. The concrete question left by the author's L2 estimate

For an actual h in ker A, the author regularizes the real outer speed by
g_epsilon=-Re(bar(r)Vh)/(|r|^2+epsilon^2), giving the actual error

                   E_epsilon=epsilon^2 Vh/(|r|^2+epsilon^2).

The complete primitive remainder is unchanged while the L2 boundary
error and every fixed angular far-field norm tend to zero. Thus those
norms cannot prove exact divisibility. What stronger REAL norm would
detect it on an actual regular branch without demanding a fixed complex
domain that even this regularizer of a divisible source may not have?

Assume only on the chart under discussion that the ACTUAL factorization
is rho=e(s,t)t^m, m>=1, r=rho r0, with e and r0 nonzero on a compact
rectangle I x[-delta,delta]. Here e is real analytic, r0 complex analytic
on real variables, and Vh=r0 c_h with c_h real analytic. This is exactly
max10 section8's conditional regular stratum, not a hypothesis on all
outer zeros. Surface measure is J(s,t)dsdt with J>0 smooth.

## 2. Nondivisible source: the m-th normal derivative diverges

If c_h is not divisible by t^m, some coefficient below m is nonzero as
an analytic function of s. Shrink to a compact nonempty subinterval on
which the first such coefficient has constant nonzero magnitude bound.
Then c_h=t^ell beta(s,t), 0<=ell<m, with beta(s,0)!=0 there.
Put a_*(s)=|e(s,0)r0(s,0)|>0 and b_*(s)=r0(s,0)beta(s,0).
For t=epsilon^(1/m)u the exact error is

 E_epsilon(s,epsilon^(1/m)u)
 =epsilon^(ell/m)
   r0(s,epsilon^(1/m)u)beta(s,epsilon^(1/m)u)u^ell /
   [1+|e(s,epsilon^(1/m)u)r0(s,epsilon^(1/m)u)|^2 u^(2m)].

After m derivatives in t, local uniform convergence of the rescaled
derivatives gives the limit profile

 epsilon^(1-ell/m) partial_t^m E_epsilon
       -> b_*(s) partial_u^m [u^ell/(1+a_*(s)^2 u^(2m))].

It suffices for a strict LOWER estimate to integrate over a fixed finite
u interval. This avoids any unproved interchange on expanding tails.
The rational profile is not a polynomial of degree<m, so its m-th
derivative is not identically zero. By compactness in s, after shrinking
I further if necessary, there is a finite U0 and c>0 such that its
squared integral on I x[-U0,U0] is at least c. For small epsilon the
rescaled error has the same positive lower bound. Consequently

 ||partial_t^m E_epsilon||_L2(chart)^2
        >= c epsilon^((2ell-2m+1)/m).                     (1)

Since ell<=m-1, the exponent is negative. Hence E_epsilon cannot tend
to zero in H^m; its H^m norm actually diverges on this subchart. This
uses the fixed actual h and all its actual units, not an independently
specified nonzero remainder. It asserts no existence of such an h.

## 3. Divisible source: the same norm is small

If c_h=t^m beta, then with smooth bounded B=r0 beta and
A=|e r0|^2 bounded above/below away from zero,

 E_epsilon=epsilon^2 t^m B(s,t)/(epsilon^2+A(s,t)t^(2m)).

For any mixed derivative partial_s^a partial_t^j with a+j<=m,
differentiate the displayed rational expression by the ordinary product
rule. On |t|<=epsilon^(1/m) its absolute value is bounded by
C epsilon^(1-j/m): every t derivative costs at most epsilon^(-1/m),
whereas s derivatives cost only fixed coefficient bounds.
On epsilon^(1/m)<=|t|<=delta, factor out A t^(2m) in the denominator.
The same rule, using epsilon^2/|t|^(2m)<=1 and lower bounds for A, gives

 |partial_s^a partial_t^j E_epsilon|
                                      <= C epsilon^2 |t|^(-m-j).

Terms whose derivatives hit B or A are less singular and are absorbed
by enlarging C for the fixed rectangle. These bounds retain the actual
units and all mixed derivatives. Squaring and integrating the two
regions yields

 ||partial_s^a partial_t^j E_epsilon||_L2^2
                          <= C epsilon^(2+(1-2j)/m).

Since j<=m, summing all these finitely many terms gives

                  ||E_epsilon||_H^m(chart)
                                  <= C_h epsilon^(1/(2m)). (2)

Here C_h depends on finitely many actual quotient/coefficient bounds.
A uniform source-family constant requires corresponding uniform quotient
bounds; it is not asserted on the entire unproved phase kernel. On the
already compatible domain, accepted9777 supplies such bounds on fixed
smaller charts. H^m in the smooth surface metric and the coordinate
Sobolev norm are equivalent on the compact chart.

## 4. Exact local criterion and its limits

For a fixed actual phase-compatible h on this actual regular stratum,

    rho divides c_h locally
       iff E_epsilon ->0 in H^m on every smaller chart.     (3)

The reverse implication follows from (1) on any interval where a first
nonzero remainder coefficient exists; analytic identity then excludes
all such coefficients. The forward implication is (2). This makes a
concrete target for a real estimate: an H^m matching-error bound would
pay the regular-branch remainder arrow, whereas the existing L2 and
far-field estimates do not. Such an H^m bound for all actual ker A has
NOT been proved here. Equation (3) is a consumer/equivalence, not a new
source producer or a global uniqueness proof.

In particular, a requirement that E_epsilon converge in ALL C^N or in
a fixed holomorphic neighborhood would be unnecessarily strong for
this chosen regularizer: even for divisible c_h=t^m beta, its m-th
pointwise t derivative at t=0 can stay nonzero, while (2) still tends
to zero due to the shrinking real layer. A contour domain for E_epsilon
may shrink because of complex denominator zeros. Conversely no fixed
finite derivative threshold is supplied here for arbitrary isolated or
singular real factors; they remain under the complete accepted jet
criterion and max10's full source kernels.
