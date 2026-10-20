# R014 coordinator 012 — authored complete-contour certificate and its limits

2026-10-20 UTC. AUTHOR / COMPUTER-ASSISTED; no independent acceptance yet.
This is the certificate for the actual a=2,b=6 symbol in coordinator010.
No physical input is added. `coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json`
contains the exact rational intervals, all polynomial coefficients, bounds,
polygon crossings, two actual mesh attempts, and the executed script hash.

## Constants and the untruncated actual sources

All interval operations before contour evaluation use Python Fraction,
hence exact integer/rational operations. After a source coefficient is
computed, its interval is widened to decimal endpoints with denominator
10^50; this is outward rounding, not truncating the uncertainty.

The pi interval is Machin's identity 16 atan(1/5)−4 atan(1/239) with
alternating-series remainder intervals (50 and 16 terms). The identity
follows by the tangent addition formula, with the indicated angles in
their positive principal ranges. Logarithms use

    log x=2 sum_(j≥0) t^(2j+1)/(2j+1), t=(x−1)/(x+1),

with positive remaining tail bounded by
2 t^(2N+1)/[(2N+1)(1−t²)]. Log3 uses 110 terms and log10 uses 400.

For Euler's constant use H_n−log n−1/(2n)<gamma
<H_n−log n−1/(2n)+1/(12n²), n=10000. This inequality can be proved without
an asymptotic remainder theorem. For each j, the trapezoidal excess

    t_j = (1/j+1/(j+1))/2 − log(1+1/j)

is positive and less than [1/j²−1/(j+1)²]/12. Put x=1/(2j+1);
the first expression is 4 sum_(m≥1) m x^(2m+1)/(2m+1), while the upper
expression is (4/3)sum_(m≥1)m x^(2m+1). Comparing coefficients and summing
j≥n gives the displayed bound. Log10000=4 log10. No decimal gamma value
is assumed as an exact constant.

The complete integer-order J/Y formulas are those stated in C002 (4.2)–(4.3).
For r=2,6 and n=0,...,40, the first 81 regular terms are summed exactly.
Writing x=r/2, the absolute next term of J is t_next. Subsequent ratios
are bounded by rho=x²/[(N+2)(n+N+2)]<1, so the full J error is bounded
by t_next/(1−rho). In the harmonic-number series for Y, use
H_j+H_(n+j)≤n+2j; its remaining absolute tail is bounded by

    2(n+N+2)t_next/(1−rho)².

The complete negative-power finite sum in Y is retained, including n=0's
empty case. The interval formula

    Y_n=[−finite +2(log x+gamma)J_n
                    −sum_j(H_j+H_(n+j)) term_j]/pi

then encloses every omitted regular term. The exact actual q is
−2i i^n/[pi r(J_n+iY_n)]; interval denominators J_n²+Y_n² are strictly
positive in the executed calculation. Negative q orders equal positive
orders for these actual disk data.

## All source tails beyond order 40

For n≥41, r≤6, the leading negative-power Y term is
L_n=(n−1)!(2/r)^n/pi. The remaining negative-power terms have its same
sign. The absolute regular/logarithmic contribution divided by L_n is at most

    (n+24)e^9 9^n/[n!(n−1)!]
       < (n+24)3^9 9^n/[n!(n−1)!] <1/2.

The last exact bound is checked at n=41 and decreases thereafter: its
successive ratio is 9(n+25)/[(n+24)n(n+1)]<1. To obtain the first bound,
sum the absolute regular J series by exp(x²), use log3+gamma<3 and
H_j+H_(n+j)≤n+2j. Also e<3 follows from its positive factorial series.
Consequently |H_n(r)|≥L_n/2 and

    |q_r,n| ≤ (4/r)(r/2)^n/(n−1)!.

For moments of order s=0,1,2, the omitted q2 tail and the omitted shifted
q6 tail are bounded by positive series with z=1 and z=9 respectively.
Their first term at n=41, including both signs, is

    (8/r) n^s z^n/(n−1)!.

The subsequent ratio is at most z(n+1)^s/n^(s+1)<1, so a geometric majorant
encloses the entire infinite tail. The script records these rational bounds.
Product Leibniz bounds combine them with the finite q moments to enclose the
symbol tail and its first two angular derivatives. Neither source tail nor
the original plane sequence is set to zero.

## Exact finite polynomial and the contour comparison

For the retained source coefficients, the Laurent coefficient at l is

    s_l = sum_(j+m=l) 3^j Im(conjugate(q6_j) q2_m),
       −80≤l≤80.

The coefficients are REAL intervals for these disk sources. Let c_l be
their rational midpoint. Multiplication by z^80 yields the degree-160
real-coefficient polynomial P(z). The sum of interval radii plus the
infinite source tail gives an exact uniform error E_source for
P(e^(i theta)) versus e^(80i theta)a_+(theta). Corresponding first-derivative
errors and a full second-derivative bound are included.

Sample the upper semicircle using two quarter-circle families

    z_j=(N²−j²+2ijN)/(N²+j²),   j=0,...,N,

and i z_j on the next quadrant. These nodes are EXACTLY on the unit circle;
their adjacent angular spacing is at most 2/N. The lower semicircle is the
conjugate reflection, legitimate because every polynomial coefficient is real.
No transcendental trigonometric evaluation determines these nodes.

Horner evaluation is binary64, with a declared arithmetic model, rather
than exact Fraction evaluation at every node. The implementation requires
radix two and mantissa length 53 and uses finite normal-sized operands.
For degree d=160 and C=sum of absolute rational coefficients, its budget is

    E_Horner = 1024(d+1)² 2^(−53)(C+1).

The same budget with the derivative coefficients is applied separately.
This is deliberately much larger than the standard forward accumulation:
each exact rational node has modulus one, its rounded node differs by <4u,
each coefficient conversion incurs ≤u times its size, and each complex
multiply/add uses at most a fixed number of rounded real operations.
With d u<10^(−12), the usual telescoping error recurrence is bounded by
64(d+1)u(C+1), already below the stated budget. The +1 also dominates
any tiny absolute underflow term. Bounds assembled from positive quantities
are rounded outward by nextafter. This is a transparent hardware-arithmetic
assumption, not a claim of machine-checked formal semantics.

For a node value v and derivative approximation v', let h=2/N. Every point
of the true complete contour on the adjacent arc, and the straight segment
between adjacent computed vertices, is in the ball centered at v of radius

    R = 2 E_total
        +( |Re v'|+|Im v'|+E_derivative ) h
        +(1/2) M_second h².

The derivative and errors here concern P=e^(80i theta)a_+, including all
monomial derivatives. The exact certificate verifies max(|Re v|,|Im v|)>R
at every needed node. Since this maximum is at most |v|, these balls exclude
zero. Linear homotopy within them connects the COMPLETE contour to the
computed polygon without crossing zero. The use of a second-derivative
bound is necessary: the earlier crude first-derivative diagnostic did not
certify nonvanishing.

The first mesh N=4096 failed this sufficient comparison (margin about −1.40)
and is retained as a failed bound. N=8192, 32768 full-circle vertices, passed
with minimum margin greater than 2.0146. The polygon's winding is computed
by exact Fraction.from_float determinants and signed crossings, not by
floating angle unwrapping. It is 86. Subtracting the monomial winding 80
gives the complete source symbol's winding 6.

## Failure, review and scope

The first 011 script stopped with an actual TypeError after source interval
construction: a helper omitted its return statement. The original script,
empty result directory and observed failure receipt remain. The corrected
012 script and separate output directory preserve that history. It ran
successfully; its exact hash is bound in the JSON certificate.

This is a mature authored certificate ready for a targeted nonauthor
challenge of the tail estimates, arithmetic budget, polygon homotopy and
operator-index connection. No such challenge is pre-recorded. It certifies
neither a nonlinear physical solution nor the actual right side's failure
to satisfy the surviving cokernel conditions. The conditional consequence
in coordinator010 is index −12 for one desmoothed REAL phase operator, not
general uniqueness or a counterexample.
