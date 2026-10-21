# Arithmetic part of the C003 bounded certificate

This is author evidence, not an independent verification report. It applies
to the supplied finite coefficient file and the specific 1280-by-24 residual
calculation. It does not infer a continuum bound from floating agreement.
The analytic continuum conversion is in PERSONAL_CONSTRUCTION_003.md.

## A. Machine arithmetic boundary and local twofold lemma

The arithmetic model is ordinary binary64 round-to-nearest for +,-,*,/,
with gradual underflow, and exact integer/bit operations for BigInt and
DataView. No accuracy assumption on host sin, cos, log, or Bessel functions
is used: none are used for numerical values in the certificate evaluator.
The actual returned host sqrt seeds and log2 exponents are checked below.
This is a numerical certificate in this explicit arithmetic model, not a
formal proof of the JavaScript engine or hardware.

Write u=2^-53. A twofold [h,l] denotes the exact real h+l, with
|l|<=u|h| outside the negligible underflow range. TwoSum as implemented in
dd_source_003.js is the error-free sum of its two binary64 inputs. Dekker's
split uses 2^27+1. In the normal range its returned two words sum exactly
to the product of its two binary64 inputs. The high and low splitting
identities follow by separating the significand into its leading 26 bits
and remaining bits; all products of the separated significands fit in the
53-bit significand. Substitution into the four-term product proves the
error-free identity.

For two normalized inputs a,b the implemented operations satisfy the following
deliberately loose LOCAL bounds, before propagated input errors:

    add/sub: |err| <=256 u^2 (|a|+|b|),
    multiply: |err| <=256 u^2 |a b|,
    divide: |err| <=256 u^2 |a/b|.

Here the magnitudes may be replaced by any proved positive upper bounds.
For addition, TwoSum leaves an exact low residual; the two subsequent low
additions have errors bounded by 8u^2(|a|+|b|), and the final TwoSum is exact.
For multiplication, expand a_h b_h+a_h b_l+a_l b_h+a_l b_l; the first product
has its exact twofold expansion, and the remaining products and additions
cost less than 32u^2|ab|, allowing the low-word normalization factors.
For division, let q0=fl(a_h/b_h). Then |q0-a/b|<4u|a/b|. The computed
residual a-b q0 has absolute error <100u^2|a| and exact size <5u|a|.
Replacing b by b_h in its correction quotient costs <6u^2|a/b|;
rounding that quotient and adding it to q0 cost <30u^2|a/b|. The 256 bound
therefore covers every term. These estimates require no relative accuracy
for a cancelled final result.

Underflow can violate an error-free product identity, but contributes only
an absolute term. Charging 2^-950 per affected scalar operation is more than
the minimum-normal-scale loss in these formulas. There are fewer than 10^5
scalar operations in one kernel, with error amplification below 10^30 in the
stated ranges, so a 1e-60 total allowance dominates all such losses. There
is no overflow: the largest split intermediates are below 1e20. The
positive-error budget includes this underflow allowance. No flush-to-zero
assumption is used.

The recurrence in round_majorants_003.js applies these local bounds to
absolute term majorants. For example, if |a|<=A, |b|<=B and their errors
are E_a,E_b, a product is charged

    B E_a+A E_b+E_a E_b+256u^2 A B,

with the harmless factor for perturbed magnitudes absorbed by the large
slack. Additions use E_a+E_b+256u^2(A+B). Exact positive integer divisors
use E_a/n+256u^2 A/n. All the reported majorants are then evaluated by
directed BigInt fixed-point arithmetic, not rounded decimal comparison.

## B. Exact constants and special functions

The constant file independently bounds the supplied twofold pi, gamma,
log 2, and b. In particular the Newton-computed twofold b is NOT treated as
the exact Bessel zero: its actual error is below 1e-30 and is propagated
as a geometric error. The initial erroneous typed decimal bracket failed
the root-sign test and was replaced by sign bisection, with both attempts
preserved.

J_0,J_1,Y_0,Y_1 use their integer-order entire/harmonic series through term
80. For .025<r<17.3 the positive-term recurrence gives arithmetic errors
below 1.1e-21 for J and 2.9e-20 for Y. The first omitted positive term and
its geometric tail are below 1e-80, including harmonic factors. The
allowances used in the subsequent geometric budget are enlarged to 1e-20
for J and 1e-19 for Y before perturbing their input distance.

The log routine first multiplies by an exact power of two and uses
2 sum_(j=0)^63 z^(2j+1)/(2j+1), z=(a-1)/(a+1). Every actual floor(log2)
return agrees with the exponent extracted from the binary64 bits in the
range audits. A possible one-ulp rounding across a power of two changes
the reduced interval only by O(u). Thus |z|<=1/3+2u and the omitted tail
is <1e-60. Even an exponent off by one would have |z|<.601 and tail <1e-28,
still below the charged 1e-26 log error. The finite positive-operation
recurrence bounds the arithmetic by that same allowance.

The sine/cosine routine reduces by a computed integer multiple of the
twofold 2pi and sums 32 Taylor corrections. Every argument used in the
residual and transforms has a reduced magnitude <3.142. Including an
argument error of 1e-27, full_round_budget_003.js gives 2.575e-26 for
the sum of the two errors, enlarged to 1e-25. Its Taylor remainder is
below 1e-57. For the physical phase p=exp(i x_1), the error in x_1 is
charged separately using the real-axis Lipschitz bound one.

## C. Square roots are checked, not assumed accurate

For each positive twofold input a=[a0,a1], the audit reconstructs exactly the
same input used by the evaluator. Let x be the host sqrt seed and y=fl(x*x).
The audit checks

    |a1|<=u a0,       |y-a0|<=4u a0.

The subtraction y-a0 is exact by Sterbenz once this inequality holds;
the right side is a power-of-two scaling and exact in these ranges.
The rounding error in x*x is at most u x*x. Hence
|x^2-a|<7u a and the relative seed error is <4u. One Newton correction
x+(a-x*x)/(2x), carried out in twofold arithmetic, therefore has an absolute
error below 4096u^2 sqrt(a), apart from propagated input error.

arithmetic_range_audit_003.js reconstructs all 24*1280 geometry speeds and
all 24*1280*1279 off-diagonal chord inputs. Its final output records:

    off-diagonal pairs 39,290,880;
    square-root initializers checked 39,321,600;
    largest |fl(x*x)-a0|/(u a0) <2.000001;
    chord distances strictly between .02656 and 17.242;
    maximum log2 exponent discrepancy 0.

The finite comparisons are separated from the continuum geometric bounds.
They verify implementation ranges, not the omitted continuum modes.
The separate angle audit covers all 1,637,120 off-diagonal angular
differences, the diagonal log inputs through the geometry audit, all
Chebyshev transform arguments, and all FFT-table sizes.

## D. Geometry, Jacobians, diagonal and close pairs

The exact quantities obey R<=8.63, |R'|<=6.42, |R''|<=25.68,
5.41<=speed<=10.8 and |nu|=1. Using the local lemma and the enlarged
trigonometric error, full_round_budget_003.js propagates errors in R,R',R'',
speed, each component of x, and each component of nu. The source speed
always belongs to y, whereas the normal belongs to x.

For the chord norm one uses the Euclidean norm's Lipschitz inequality,
followed by the relative rounding bound for its two squares. This avoids
combining a maximal chord numerator with a minimal chord denominator.
The resulting distance error is valid for every close pair. For
d=(x-y) dot nu_x the product error is propagated separately, and the
ratio d/r uses the audited r>.025 and exact |d/r|<=1.

At a computed real distance, the derivatives needed to perturb Bessel
inputs obey |J_n'|<=1, |Y_0'|<=80 and |Y_1'|<=3300 on this interval.
For integer n, differentiating the elementary integral
J_n(r)=(1/(2pi)) integral_0^(2pi) exp(i(n s-r sin s))ds gives the first
bound. The other bounds follow from the real-axis bounds in the main proof
and Y_0'=-Y_1, Y_1'=Y_0-Y_1/r.

The angular logarithm has argument 4 sin^2((theta-s)/2). Its positive
minimum at the finite off-diagonal nodes exceeds 2.4095e-5; |log|<12.
The derivative of this log with respect to its sine factor costs less
than 1000. The log and trigonometric arithmetic errors are therefore
charged explicitly before multiplying the log amplitudes.

The full_round_budget table bounds errors in aV,aK and in the regular
remainders bV,bK. For the one diagonal entry, use the ACTUAL limits

    bV=-speed(log(speed/2)+gamma)/(2pi)+i speed/4,
    bK=-curvature*speed/(4pi), aK=0, aV=-speed/(4pi).

The curvature formula is (R^2+2R'^2-R R'')/speed^3. Its numerator is <380
and denominator >5.41^3. Propagating the displayed R,R',R'',speed errors
gives curvature error <1e-22. The diagonal's weighted contribution,
the physical right-side error and quadrature-weight arithmetic together
are covered by the 1e-22 allowance plus the conservative row allowances.

## E. Density evaluation, weights, sums, and residual transforms

The coefficient file defines an exact dyadic approximant. Its real-axis
coefficient sum is <6 and its Chebyshev degree is six. At a parameter node,
|T_l'|<=l^2 gives an input-perturbation charge below 216 times the node error.
The six-term recurrence's accumulated twofold error is smaller. The
mixed-radix inverse FFT has nine levels, maximum radix five, and its
twiddle tables have error <=1e-25 per component. Summing the positive
coefficient masses through its levels gives a density evaluation error
<1e-21, which is the allowance in full_round_budget_003.js.

For N=1280, direct harmonic summation in the exact formula for W_N gives

    sum_j |W_N(theta_i-theta_j)| <100,
    sum_j (2pi/N) <6.284.

The complex density has modulus <6. Applying these two weight bounds to
the log-amplitude and regular-kernel errors, and including density
evaluation, summation and right-side errors, the rational budget returns
a complex residual sample error <1.24e-16. The actual certificate charges
the much larger 1e-14. Thus small unretained arithmetic constants are not
being compared at the final target scale.

Finally the residual FFT and the 24-point Chebyshev transform act on the
computed residual values. Their total coefficient-to-function error is
charged 1e-15 and their theta-derivative error 1e-12. Here is a bootstrap
that avoids a large cancellation-dependent transform estimate. The row
quantities are bounded by 2e4 before cancellation. The normalized FFT has
nine levels, maximum radix five, and twiddle error <1e-25, giving initial
absolute error <1e-18 in EACH normalized Fourier coefficient. The final
integer checker verifies the sum of the moduli of the computed coefficients
in every row is <5e-11. Exact inversion of the discrete Fourier transform
therefore bounds each computed physical-grid residual value by
5e-11+1280e-18<1e-10. Repeating the same forward-error estimate with this
now-proved input bound makes the coefficient error <1e-32. The subsequent
24-point Chebyshev transform has similarly bounded inputs and errors.
Summing 30,720 coefficient errors and multiplying by at most 640 remains
far below the charged 1e-15 and 1e-12. The coefficient sums themselves are
recomputed as exact fixed-point intervals from the stored twofold words.

## F. Exact/interval versus discovery

The 256-node solves, raw residual arrays and their floating printed norms
are numerical discoveries. The finite approximant is an exact dyadic
object once its file is frozen. Its parameter remainder, all analytic
tails and all final budget inequalities are exact integer-interval
calculations. The full-program numerical error claim depends on the
explicit elementary arithmetic lemma and the range audits in this note;
it does not follow merely from the raw arrays.

The whole-chain claim remains AUTHOR evidence until the coordinator's
independent reconstruction. No model/service/Lean verification was run.
