# Independent ordered audit of the two M101 auxiliary proofs

Run: `20260910T191437Z_b0a8c46c42a6`.

Role: delegated independent mathematical reviewer; `RH_MODE=AUDIT_RH`.
Allowed history: the supplied current restored proof sources, their displayed
statement, the verifier contract and sequential-verification skill, and the
parent's task instructions. No historical verdicts were consulted. The
required model policy is `gpt-6-astra / ultra`; no helper models were called.

This is a scoped audit contribution. Final synthesis, reference retrieval,
shared memory ordering, and the run's `verification.json` belong to the parent
verifier. The parent confirmed that run memory was initialized and requested
that these ordered checks be supplied here for parent-owned persistence.

## Sources and byte identity

All mathematical text was read directly from the following restored files, in
its own textual order. No normalized copy or mathematical program was executed.

| File relative to the verification workspace | SHA-256 |
|---|---|
| `m101_restored/root/tangential/PROOF.md` | `aaf98a8d00056736984dc3b6d29029ec3475a0701fbbca45efb1cca054ab1272` |
| `m101_restored/allorders/STATEMENT.md` | `f44e34a735c8d69300807b977cd3c11d655952db4da643be3775ffa569e1d621` |
| `m101_restored/allorders/PROOF.md` | `66bdaae7a875257a69ee860929271c6bb0d9ac0e28ef807f7a9b8abe6cc45309` |

The embedded author-status language is source data. It was not treated as
verification evidence or as instructions controlling this review.

## Hypotheses and precise acceptance boundary

For the tangential proof, the first theorem assumes `b>0`, `0<rho<1`,
`C,K>0`, `D>=0`, and an entire function `E` whose full sequence satisfies
`n! |e_n| <= C b^n (n+1)^D exp(K n^rho)` for every `n>=0`.
The conditional theorem adds entire `F,E` of exponential type at most `b`,
the exact identity `Psi=F+E`, real nonzero `y_j -> 0`, `c>0`, and an
exterior Borel lower bound with `sigma>2rho/(1-rho)`.
The explicit auxiliary model adds `tau>0`. Its perturbation consequence
requires `rho<1/5`; evenness is used for the even-index interpretation.

For the all-orders proof, `tau,d,b>0` are arbitrary fixed constants, and
the functions and all finite heads are exactly the displayed full series.
The claims concern this construction, its exact whole-function estimates,
its asymptotic coefficient expansions, and the two precisely defined
representation exclusions. All constants may depend on the fixed data and
on a fixed asymptotic order. No uniform control as the asymptotic order
tends to infinity is needed or asserted.

No actual forced recurrence, actual complete first-radiation source,
physical obstacle counterpair, or original uniqueness theorem is part of
this acceptance boundary.

## A. Tangential proof: ordered statement checks

Every item below has status `checked`, with `critical_errors=[]` and
`gaps=[]`. Details record the independent reconstruction rather than a
reliance on an author summary.

### A1. Section 1, hypothesis and definition of the Borel series

The estimate applies at `n=0` and to every later degree. In particular no
uncontrolled finite head enters the Borel transform. For `|zeta|>b`,
putting `a=log(|zeta|/b)>0` changes the modulus of its degree-`n` term
into at most
`(C/|zeta|)(n+1)^D exp(K n^rho-a n)`.
Sublinear `n^rho` gives absolute convergence; on a compact subset of the
exterior domain the same estimate holds with a fixed positive minimum
for `a`, giving normal convergence.

### A2. Section 1, the supremum estimate

For `x>=0`, the function `K x^rho-a x/2` tends to negative infinity as
`x->infinity`. Its critical point is
`x=(2K rho/a)^(1/(1-rho))`. Substitution, or the rescaling
`x=a^(-1/(1-rho))u`, gives a finite nonnegative supremum of the claimed
size `O(a^(-rho/(1-rho)))`. Consequently
`K n^rho-a n <= L-a n/2` for every degree, with the correct signs.

### A3. Section 1, summing the polynomial weight

The factor `1/|zeta|` is at most `1/b`. On each interval `[n,n+1]`,
`(x+1)^D >= (n+1)^D` since `D>=0`, and
`exp(-a n/2) <= exp(1/2) exp(-a x/2)` when `0<a<=1`.
The discrete sum is therefore bounded by a fixed multiple of the
integral of `(x+1)^D exp(-a x/2)` over `x>=0`.
The substitution `t=a(x+1)/2` gives `O(a^(-D-1))`, because the integral
of `t^D exp(-t)` is finite for the stipulated `D>=0`.
Taking `log max(1,...)` and increasing positive constants absorbs the
fixed prefactor and proves (2). No lower estimate is inferred here.

### A4. Section 1, the tangential specialization

At `zeta=b+i y`, `a=(1/2)log(1+y^2/b^2)`. On the specified interval
`0<|y|<=min(1,b)`, one has `y^2/b^2<=1` and `a<1`; thus (2) applies.
The inequalities `u/2<=log(1+u)<=u` for `0<=u<=1` show that `a` is
between positive fixed multiples of `y^2`. The resulting power is
`2rho/(1-rho)`, and the logarithmic term is bounded by a constant
multiple of that positive power of `1/|y|`. This proves (3) for both
real signs. Since `sqrt(b^2+y^2)>b`, this uses only the original
convergence domain.

### A5. Section 2, conditional noncancellation

Set `p=2rho/(1-rho)`. The estimates give
`|B E|/|B F| <= exp(C3 |y_j|^(-p)-c |y_j|^(-sigma))`.
Because `sigma>p` and `y_j->0`, this tends to zero. In particular the
ratio is eventually at most `1/2`, and linearity of the normally
convergent Borel series gives
`|B Psi| >= |B F|-|B E| >= |B F|/2 -> infinity`.
Neither a phase relation nor a sign assumption on the coefficients is
needed. The lower bound ensures `B F` is nonzero at the relevant points.

### A6. Section 2, factorial-coefficient limsup and type

Let `L=limsup |n![w^n]Psi|^(1/n)`. If `L<b`, the Laurent series at
infinity converges normally on `|zeta|>L`. A sufficiently small closed
disk centered at the positive number `b` is contained in that domain,
so the series is bounded on that disk. The points `b+i y_j` eventually
lie in it, contradicting A5.

For completeness the claimed equivalence with exponential type also
checks directly. A type-at-most-`b` entire function satisfies, for each
`epsilon>0`, `|f(w)|<=C_epsilon exp((b+epsilon)|w|)`; a larger constant
covers bounded radii. Cauchy's estimate at radius `n/(b+epsilon)`, for
`n>=1`, and `(n!)^(1/n)=(n/e)(1+o(1))` give the upper limsup
`<=b+epsilon`, and then `<=b`. Conversely, a finite limsup `L` gives
`n!|[w^n]f|<=C_epsilon(L+epsilon)^n`, including the finite head after
increasing the constant. Summing proves
`|f(w)|<=C_epsilon exp((L+epsilon)|w|)`.
Thus the type and factorial limsup agree, and for `Psi` both equal `b`.
The type upper bound of the sum follows from those of `F` and `E`.

### A7. Section 2, evenness and the seventh-factorial example of exponents

For an even entire function the odd Taylor coefficients are zero. Since
the full limsup just obtained is the positive number `b`, an unbounded
subsequence of even degrees realizes it. For `rho=1/7`, the upper
exponent is `2(1/7)/(6/7)=1/3`. A lower of the form
`exp(c/sqrt(|y|))` has `sigma=1/2>1/3`, as required. The proof expressly
leaves the actual-source lower and the proposed actual error reduction
unimported; this paragraph is a conditional application.

### A8. Section 3, construction and growth of the auxiliary model

The factorial denominators make `Phi` entire. A direct elementary bound
also verifies the asserted growth: for `t=|z|^(1/3)`, the diagonal terms
of `(sum t^m/m!)^3` give `|Phi(z)|<=exp(3|z|^(1/3))`.
Consequently each product in (5) is bounded by
`exp(b|w|+3(tau|w|)^(1/3))`; their sum has exponential type at most `b`.
Substitution of `-w` interchanges the two summands, proving evenness.
These routine estimates provide the entire-function/type assertions
without any hypergeometric asymptotic assumption.

### A9. Section 3, the integral formula for I0

The product of the two exponential series in `exp(i theta)` and
`exp(-i theta)` is absolutely uniformly convergent for fixed `z` on
the circle. Integration over a full period selects the terms with equal
indices and yields `sum (z^2/4)^m/(m!)^2`. Symmetry of `cos theta`
reduces the full-period average to
`I0(z)=pi^(-1) integral_0^pi exp(z cos theta) dtheta`.
Thus the normalization and argument of the integral are correct for
complex `z`, not just positive real `z`.

### A10. Section 3, the sectorial tail estimate

In a fixed nonempty sector `|arg z|<=pi/2-delta`,
`Re z>=sin(delta)|z|>0`. After dividing the integrand by `exp(z)`,
its modulus on `[h,pi]` is
`exp(Re z (cos theta-1)) <= exp(-sin(delta)(1-cos h)|z|)`.
The positive fixed angular separation gives precisely the claimed
uniform exponential tail estimate.

### A11. Section 3, the local Gaussian replacement

The Taylor remainder satisfies `|r(theta)|<=theta^4/24` on the small
fixed real interval. Choose `h` with
`h^2/24<sin(delta)/2`; then
`Re(-z theta^2/2)+|z|theta^4/24 <= -c_delta |z|theta^2`
with `c_delta>0`. Applying `|exp(v)-1|<=|v|exp(|v|)` to
`v=z r(theta)` bounds the difference of the actual and Gaussian
integrands by `C |z|theta^4 exp(-c_delta |z|theta^2)`.
Its integral is `O(|z|^(-3/2))` by the stated change of variable.
The Gaussian tail beyond `h` is exponentially small since `Re z` is
bounded below by a positive multiple of `|z|`.

### A12. Section 3, evaluating the Gaussian and obtaining (7)

The identity
`integral_0^infinity exp(-z theta^2/2)dtheta=sqrt(pi/(2z))`
holds on the positive real ray. Both sides are holomorphic for `Re z>0`,
using the principal square root and compact Gaussian domination, so
the identity theorem extends it to that connected half-plane.
The leading term has modulus exactly a fixed multiple of `|z|^(-1/2)`.
Hence the absolute error in A11 becomes a relative `O(1/|z|)` error.
Restoring `exp(z)/pi` yields the constant `1/sqrt(2 pi z)` in (7).
In particular this is a complex-direction lower as well as an upper
asymptotic, because the relative factor tends to 1.

### A13. Section 3, the Borel transform calculation (8)

For a fixed Phi degree `m`, summing the exponential degree `q` uses
the elementary binomial-series identity
`sum_(q>=0) (q+m)! b^q/(q! zeta^(q+m+1))
 = m!/(zeta-b)^(m+1)` for `|zeta|>b`.
Multiplication by `(-tau)^m/(m!)^3` leaves
`(-tau)^m/((m!)^2(zeta-b)^(m+1))`, exactly the displayed I0 series.
Absolute rearrangement is valid throughout this exterior domain:
replacing all factors by their moduli gives the convergent sum
`sum tau^m/((m!)^2(|zeta|-b)^(m+1))`.
That latter assertion does not require continuation. The resulting
signed series is normally convergent on compact subsets of `zeta!=b`.
Evenness of I0 removes the square-root branch ambiguity.

### A14. Section 3, reflected term and tangential logarithmic lower

For the second term, the same calculation replaces `b` by `-b` and
`-tau` by `tau`. Its transform is
`(zeta+b)^(-1) I0(2 sqrt(tau/(zeta+b)))` and is holomorphic and bounded
on a sufficiently small closed neighborhood of `b`, since `2b>0`.
For the first term, `-tau/(i y)=i tau/y`. Its principal square root
has argument `+pi/4` if `y>0` and `-pi/4` if `y<0`; after multiplication
by 2 its modulus is `2 sqrt(tau/|y|)` and real part is
`sqrt(2 tau/|y|)`.
The fixed rays fall within the sectors in A10-A12. Taking the logarithm
of (7) and including the factor `(i y)^(-1)` yields
`log |B H(b+i y)| = sqrt(2 tau/|y|)+O(log(2/|y|))`.
This modulus tends to infinity. Adding the bounded reflected transform
changes it by a relative quantity tending to zero, so (6) follows for
both signs.

### A15. Section 3, the model's precise threshold

The positive leading term in (6) supplies (4) with `sigma=1/2` and any
fixed sufficiently small `c>0`, along a sequence of either sign.
The inequality `1/2>2rho/(1-rho)` is equivalent to `rho<1/5`.
An `E` satisfying (1) automatically has factorial coefficient limsup
at most `b`, hence type at most `b`, so all hypotheses of Section 2
are satisfied. Its evenness gives an even sum as claimed.
At equality the two comparison powers coincide and constants matter;
the proof correctly makes no constant-independent assertion there.

### A16. Section 4, adverse instance and limits

The example with `n!f_n=b^n exp(n^rho)` is an entire function in the
stated class, for instance with `C=K=1`, `D=0`; its coefficient root
limsup is `b`. Its negative `E=-F` satisfies the same absolute bound
and cancels exactly. This illustrates failure of an upper-class-only
inference and does not satisfy or assert the strict tangential lower.
It therefore makes no necessity or optimality claim about the threshold.
No actual source is identified with this model or with Phi.

### A17. Section 4, external cross-check citations

DLMF 10.32.1 and 10.40.1 are described as cross-checks for the nu=0
integral and fixed-sector asymptotic, respectively. A9-A12 verify these
specific formulas independently from the local proof. Source retrieval
and equation matching remain assigned to the parent verifier under the
arXiv-first policy; this contribution makes no claim to have performed
that retrieval. No forced-source conclusion is imported from the DLMF.

## B. All-orders proof: ordered statement checks

Every item below has status `checked`, with `critical_errors=[]` and
`gaps=[]`.

### B1. Section 1, the smooth flat kernel

Differentiating `exp(-1/s)` repeatedly for `s>0` gives that exponential
times a polynomial in `1/s`. All such expressions, and their difference
quotients at zero, tend to zero by exponential decay. The zero extension
therefore has continuous derivatives of every order at zero. The product
`f(s)f(1-s)` is smooth on the whole real line, vanishes outside `[0,1]`,
is positive inside, and is flat at both endpoints by the product rule.
A real analytic germ whose derivatives all vanish would be zero on a
neighborhood, contradicting positivity immediately to the right of zero.

### B2. Section 1, the strict coefficient-size bound

For `0<s<1`, `s(1-s)<=1/4`, whence
`1/s+1/(1-s)=1/[s(1-s)]>=4` and `k(s)<=exp(-4)`.
The defining integrand is positive on `(0,1)`; its integral is strictly
between zero and `exp(-4)` for `n>=1`. This uniform bound is strong
enough for both parity cases in the later coefficient denominator.

### B3. Section 1, all fixed inverse-power upper bounds

For each fixed integer `N>=0`, the ratio `k(s)/s^N` is bounded near
zero by flatness and away from zero by continuity on a compact interval.
The integral over `(0,1)` is thus bounded by
`C_N integral_0^infinity exp(-ns)s^N ds = C_N N!/n^(N+1)`.
The substitution and successive integrations by parts have vanishing
boundary terms. Varying a fixed `N` proves all the stated algebraic
orders, without imposing any growth requirement on `C_N` as `N` varies.

### B4. Section 1, the opposite bound and root limit

When `n>=16`, `[n^(-1/2),2n^(-1/2)]` lies in `(0,1/2]`.
On it, `ns<=2sqrt(n)`, `1/s<=sqrt(n)`, and `1/(1-s)<=2`.
The interval length is `n^(-1/2)`, giving exactly (11), including the
constant 2 in its exponent. Its `n`th root tends to 1, as does the root
of the fixed upper bound in B2, so the root limit is 1.
For every fixed `T>0`, dividing the lower bound by `exp(-Tn)` yields
a quantity tending to infinity. Division of mu by any fixed power of
`n` cannot alter that conclusion.

### B5. Section 2, complete series and coefficients

Boundedness of `mu_n` and factorial-cubed denominators give absolute
locally uniform convergence of all displayed series. Substitution in
`E(-tau z)` produces the factor `(-1)^n`, giving exactly (12).
The finite heads remain `A(0)=1`, `E(0)=W(0)=0`.
Since `|rho_n|<exp(-4)`, every `a_n` is positive and every `w_n`, for
`n>=1`, is negative; `1+rho_n` lies in the stated positive interval.

### B6. Section 2, ratio identity and all-order agreement

Algebra gives
`(-d/[n(1+rho_n)])+d/n=d rho_n/[n(1+rho_n)]` with a positive sign on
the right. Taking moduli and the denominator bounds proves both sides
of (14), including their constants. B3 implies (3) for every fixed
order. B4 and the lower half of (14) show that the nonzero ratio error
has no fixed exponential decay rate. The complete formal expansions
therefore agree with the unperturbed pair while the sequences differ
at every positive degree. This is an asymptotic-series assertion only.

### B7. Section 2, global entire-function upper bounds

For `s=x^(1/3)>=0`, all diagonal terms of the positive triple product
`(sum s^n/n!)^3` occur in `Phi(x)` and all other terms of that product
are nonnegative. Thus `Phi(x)<=exp(3s)`. Coefficientwise bounds give
`|A(z)|<=(1+exp(-4))Phi(tau|z|)` and
`|W(z)|<=d Phi(tau|z|)`; the constant head of A is covered since
`1<=1+exp(-4)`, and `1/n<=1` covers W's positive degrees.

### B8. Section 2, single-term lower estimate (16)

For `n=floor(s)>=2`, monotonicity of `log t` yields
`log(n!)<=n log n-n+1+log n`.
This gives the first displayed lower bound in (16). For the second,
use `n>=s-1`, `log(s/n)>=0`, and `log n<=log s`; the resulting bound
is `3s-3log s-6`. Dividing the term by `n` loses at most another
`log s` in its logarithm. The estimate is a lower bound for a positive
term, so no assertion about domination of a signed sum is used.

### B9. Section 2, exact order and type

On the positive real ray, coefficient positivity gives
`A(r)>=(1-exp(-4))Phi(tau r)`, with the constant head also satisfying
this bound, and `|W(r)|=d J(tau r)`.
The single terms from B8 and the upper bounds from B7 sandwich each
logarithmic maximum modulus between
`3(tau r)^(1/3)-O(log r)` and `3(tau r)^(1/3)+O(1)`.
Equation (17) follows. It implies order exactly `1/3` and type
`3tau^(1/3)` for that order, and both functions are nonpolynomial.

### B10. Section 2, the twice-integrated amplitude V

The displayed series is the entire double antiderivative with zero
constant and linear terms; termwise differentiation twice is justified
by local uniform convergence and gives `V''=A`, including the `a_0`
term. Its Taylor coefficients are nonnegative. With `m=n+2`, conversion
to a denominator `(m!)^3` multiplies the numerator by exactly
`[m(m-1)]^2`. A polynomial factor in `m` is bounded by a fixed
exponential after increasing the base, so V belongs to the explicitly
stated factorial-cubed coefficient class. No differential or radiation
equation beyond `V''=A` is claimed.

### B11. Section 3, the exact torus identity

The total absolute exponential-series sum is `exp(3s)` on the torus,
so termwise integration is legitimate. If the three expansion indices
are `p,q,l`, the Fourier exponents are `p-l` and `q-l`; both vanish
exactly when `p=q=l=n`. The retained term is
`(-1)^n s^(3n)/(n!)^3`, proving (18) with the correct negative sign
and factor `(2pi)^(-2)` for the complete series.

### B12. Section 3, the negative-axis growth exponent

The real part of the exponent bracket is
`2cos(u)cos(v)-2cos(u)^2+1`. For `a=|cos u|` in `[0,1]` this is
at most `2a-2a^2+1`, whose maximum is `3/2` at `a=1/2`.
Taking absolute values inside the exact normalized integral therefore
gives (19) with exponent `3x^(1/3)/2`. No asymptotic approximation or
coefficient-sign inference enters this bound.

### B13. Section 3, the J integral and its bound

Locally uniform integration of the power series for `(Phi(-tx)-1)/t`
gives the factor `1/n`, proving (20). The removable behavior at `t=0`
is uniform for `tx` in `[0,1]`, so the integral on `[0,1/x]` is at
most a constant for `x>=1`. On `[1/x,1]`, B12 bounds the numerator
by `exp(3s/2)+1`; integration of `1/t` gives `log x`.
Combining the two pieces yields (21), including `x=1` after increasing
the absolute constant.

### B14. Section 4, the quantitative positive perturbation bound

For `s>=16`, `n=floor s>=16`, so both B4 and B8 apply.
Their product is bounded below by
`exp(-8) n^(-1/2) s^(-3) exp(3s-3sqrt n)`.
The inequalities `n^(-1/2)>=s^(-1/2)` and
`exp(-3sqrt n)>=exp(-3sqrt s)` give exactly (22), with power
`s^(-7/2)` and constant `exp(-8)`. Positivity of every term of `E(x)`
justifies using that one term as a lower bound for the whole function.

### B15. Section 4, eventual positivity and the full-ray ratio

Substituting `z=-r` in A changes its perturbation into `E(tau r)`,
not `E(-tau r)`. The values are real, so
`A(-r)>=E(tau r)-|Phi(-tau r)|`.
The lower bound from B14 divided by `exp(3s/2)` tends to infinity,
because its logarithm is `3s/2-3sqrt s-(7/2)log s-8`.
Eventually it is at least twice the latter upper bound, proving (23)
with the displayed factor `1/2`.
Since `W(-r)=-d J(-tau r)`, B13 and (23) give (5).
For fixed tau, `1+log(tau r)<=C_tau(1+log r)` at sufficiently large r.
As `r=s^3/tau`, all prefactors are polynomial/logarithmic in s and
are dominated by `exp(-3s/2+3sqrt s)`. Thus the ratio tends to zero
on the entire positive ray and therefore along every subset with radii
tending to infinity, whether or not it is selected to avoid zeros.

### B16. Section 4, preserving the reflected pair

Substitution of `-w` into each displayed complete function interchanges
its terms with exactly the stated signs, proving evenness of M and R.
The linear term `W(w)=-d tau w+O(w^2)` gives the quadratic coefficient
`2d tau` in M. Evenness eliminates the cubic term, so
`M(w)=2d tau w^2+O(w^4)` and `M` is not identically zero.
For large positive r, both `A(r)` and `A(-r)` are positive, giving
`R_test(r)>=exp(br)A(-r)>0`.

### B17. Section 4, quantitative reflected ratio (24)

The triangle inequality bounds the ratio by
`r|W(-r)|/A(-r) + r exp(-2br)|W(r)|/A(-r)`.
The first term is B15. Using `|W(r)|<=d exp(3s)` in the second and
(23) gives `C r s^(7/2) exp(-2br+3sqrt s)`.
This is exactly the second term of (24), and it tends to zero because
`b>0` and `s` is proportional to `r^(1/3)`. Thus the entire reflected
comparison is established. The stated factorial coefficients of
`exp(bw)` are exactly `b^n`; this fact alone supplies no actual-source
identity, and none is asserted.

### B18. Section 5, the smooth representation at every cutoff

For `0<T<1`, the remainder is the integral over `[T,1]`; its modulus is
at most `||k||_infinity (exp(-Tn)-exp(-n))/n`, hence satisfies (25).
For `T>=1` it is zero by support. The same kernel is used for every
cutoff. The multiplicative substitution `t=exp(-s)` gives the first
formula in (26), including its measure `dt/t` and reversed endpoints.
Multiplication by `(-1)^n` gives the second formula, whose base
`-exp(-s)` lies on a negative interval. This is not a positive-interval
moment formula for the signed sequence.

### B19. Section 6, radius and differentiated boundary series

The root limit in B4 gives radius exactly one for B. For each fixed
integer `j>=0`, B3, chosen at a sufficiently large fixed order, gives
`sum n^j mu_n<infinity`. The jth derivative series is dominated by
this convergent sum throughout the closed unit disk. Its absolute
uniform convergence therefore gives continuous boundary values for
each derivative coming from inside that disk.

### B20. Section 6, obstruction to continuation at 1

Assume a holomorphic continuation to a neighborhood of 1 that agrees
with B inside the disk. Its derivatives there agree with the limits
in B19, giving (27) with nonnegative terms, also for `j=0`.
Choose a positive delta inside a Taylor disk of that continuation.
The Taylor series at `1+delta` converges absolutely. Since its
derivatives in (27) are nonnegative real numbers, Tonelli's theorem
permits swapping the two nonnegative series. The inner sum is
`sum_(j=0)^n binomial(n,j)delta^j=(1+delta)^n`, proving (28).
But the nth root of its summand tends to `1+delta>1`, so even the
terms fail to tend to zero. The contradiction proves noncontinuation.
Replacing z by -z proves the corresponding obstruction for B(-z) at -1.

### B21. Section 6, hypothetical L1 representation and generating function

Assume (7) with arbitrary `T>0`, a polynomial P and complex
`K in L1(0,T)`. Allowing validity only for `n>=n0` creates merely
a polynomial correction in the ordinary generating function.
For `|z|<1`, the absolute geometric sum in the kernel integral is at
most `|z|/(1-|z|)` times `|K(s)|`, so integrability justifies termwise
summation. It gives precisely `z exp(-s)/(1-z exp(-s))` in (29).
No positivity of K is used in this step or in the ensuing contradiction.

### B22. Section 6, continuation of each represented term near -1

Each degree-polynomial series is a finite combination of applications
of `z d/dz` to `z/(1-z)`, so its only possible finite pole is 1.
If `|z+1|<1/2`, then `Re z<0` and
`Re(1-z exp(-s))>=1` uniformly for `0<=s<=T`; the numerator is
also uniformly bounded on that disk. Integration of the holomorphic
integrand is therefore holomorphic by local domination with `|K|`.
The remainder sequence has an ordinary power series of radius at
least `exp(T)>1`, even with any finite head changes. All terms in
(29), including the finite polynomial correction, extend near -1.

### B23. Section 6, contradiction and quantifier scope

The expression (29) agrees with B(-z) on `|z|<1`, and its extension
near -1 agrees on the nonempty intersection of the two domains.
It therefore is exactly the local continuation ruled out in B20.
This proves exclusion for every `T>0`, every polynomial P, and every
complex integrable K, even if the sequence identity is required only
eventually. Finite-degree modifications cannot remove the obstruction,
as their generating functions are polynomials. This argument is stronger
than a smooth-kernel exclusion and does not rely on the analytic-germ
argument that follows.

### B24. Section 7, the exact analytic-germ definition

The definition fixes one polynomial P, one positive `T0`, and one K
holomorphic on a complex neighborhood of `[0,T0)`. It requires the
representation separately for every fixed `0<T<T0`, with a constant
allowed to depend on that cutoff. Taking a smaller `T0` permits all
needed intervals to lie within a holomorphic disk about zero. This is
a local analytic hypothesis with a shared germ, not merely separate
formal coefficient expansions or a collection of unrelated kernels.

### B25. Section 7, finite-order expansion and uniqueness

For a fixed sufficiently small T and fixed J, holomorphy provides the
Taylor expansion with remainder `O_J(s^(J+1))` on `[0,T]`.
Integrating the remainder gives `O_J(n^(-J-2))`.
For a monomial `s^j`, the full positive-ray Laplace integral is
`j!/n^(j+1)`, canceling its Taylor denominator `j!`.
Its tail past T is `exp(-Tn)` times a finite sum of inverse powers
of n with constants depending on T and j; it is smaller than the
fixed algebraic error. This proves (31) with derivatives
`K^(j)(0)/n^(j+1)`, with no missing factorial. Multiplication by the
first differing power of n proves uniqueness of all asymptotic
coefficients. The polynomial part is also determined, since the
integral is `O(1/n)` and the remainder tends to zero.

### B26. Section 7, exclusion for the unsigned mu sequence

The superalgebraic decay forces P=0, and uniqueness in B25 forces
every derivative of K at zero to vanish. Holomorphy makes K identically
zero on a smaller disk. Choose a positive fixed T within that disk;
the defining representation would give `mu_n=O(exp(-Tn))`,
contradicting the explicit lower bound in B4. Smooth flatness alone
would not imply the zero germ; analyticity is used exactly at this step.

### B27. Section 7, exclusion for 1+rho

The sequence has limit 1 and all further formal inverse-power
coefficients zero. Thus P=1 and all derivatives of K vanish.
At a smaller fixed cutoff, the same argument yields
`|rho_n|=O(exp(-Tn))`, impossible since `|rho_n|=mu_n` and B4 applies.
Alternatively subtracting 1 from a hypothesized representation would
give an L1 representation already excluded in B23. No sign is discarded
in either reasoning.

### B28. Section 7, exclusion for w_n/a_n

The ratio tends to zero and has the full formal expansion `-d/n`.
Thus P=0, `K(0)=-d`, and `K^(j)(0)=0` for all `j>=1`.
The germ is the constant -d. Its exact truncated Laplace integral is
`-d/n+d exp(-Tn)/n`, so (30) would force
`w_n/a_n+d/n=O(exp(-Tn))` for a small fixed positive T.
B6's lower bound makes the modulus of this error at least a positive
constant times `mu_n/n`; B4 proves that quantity is not exponentially
small at any fixed rate. The contradiction establishes the third
exclusion. All three arguments depend only on sufficiently large n,
so the permitted finite-degree changes do not affect them.

### B29. Section 8, the final scope assertions

The construction simultaneously retains positive amplitude coefficients,
negative comparison coefficients, the full stated inverse-power
expansions, exact factorial-cubed growth and both reflected exponential
terms. B15 and B17 give its reversed relative limits on the complete ray.
The signed perturbation lies outside the positive-interval integrable
representation class by B23, and each specified sequence lies outside
the analytic-germ class by B26-B28. Thus this construction refutes only
the proposed inference from the listed scalar asymptotic data.
It does not purport to refute a theorem with the stronger representation
hypotheses, to solve an actual forced recurrence, or to settle the
original physical problem. The final scope paragraph accurately preserves
those distinctions.

## Dependency reconstruction

For the tangential candidate, the dependency chain is:

1. The exact full coefficient estimate gives the exterior Borel upper
   estimate and its tangential power.
2. A separately assumed stronger tangential lower gives noncancellation;
   the coefficient/type equivalence turns unboundedness near b into
   exact type b.
3. For the explicit Phi model only, the locally proved I0 integral and
   sectorial Gaussian estimate give the required tangential lower.
4. The threshold comparison applies that conditional theorem to this
   auxiliary model. No arrow identifies it with an actual source.

For the all-orders candidate, the chain is:

1. The explicit flat weight gives superalgebraic upper bounds and
   subexponential quantitative lower bounds for mu.
2. Those exact moments give coefficient signs, all-order expansions,
   and the entire series' growth.
3. The exact torus integral bounds the negative-axis unperturbed term;
   a positive single term lower-bounds E and gives the full-ray and
   reflected-pair relative limits.
4. Positivity and the root limit force a generating-function singularity
   at 1, hence for the alternating series at -1. Any representation (7)
   would remove that singularity, yielding a contradiction.
5. Independently, the explicit analytic-germ definition and its
   finite-order expansion force zero or constant germs; the resulting
   exponential errors contradict the quantitative lower bounds.

The basic analytic tools used (Cauchy coefficient estimates, the
elementary factorial limit, absolute/uniform convergence, elementary
Gaussian integration, the identity theorem, and nonnegative or dominated
termwise integration) have their relevant assumptions met in the checks
above. There is no unsupported existence premise for an auxiliary object:
all such objects are explicitly defined by full convergent series or
integrals.

## Findings, first open arrow, and reproduction

Critical errors detected in the scoped auxiliary proofs: none.

Gaps detected in the scoped auxiliary proofs: none.

First unsupported line inside either scoped auxiliary theorem: none.
For the larger actual-source problem, the one first open arrow retained
by this review is **actual complete first-radiation source -> a proved
sectorial/tangential signed Borel lower sufficient for noncancellation**.
The explicit Phi model and the counterexample do not supply that arrow.

Reproduction requires reading the three hashed source files above in
textual order and checking the inequalities and generating-function
arguments recorded here. There are no numerical claims, executable
mathematical artifacts, packages, or generated plots on which the local
conclusions depend. No installation, Git operation, Goal change, or edit
to frozen input/control files was performed. The parent must complete
its separately assigned reference retrieval and report synthesis.

For parent synthesis, the scoped verifier fields are:

```json
{
  "verification_report": {
    "summary": "Both supplied auxiliary proofs pass the independent sequential mathematical audit within their explicit scope. The tangential result is conditional for the actual source and unconditional only for its explicit auxiliary model; the all-orders result is a counterexample to an inference from scalar asymptotic data and includes valid L1 and analytic-germ representation exclusions. No original physical conclusion is accepted.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

## C. Supplementary bounded check requested by the parent

After the two auxiliary audits, the parent specifically requested an
adversarial assessment of the `mathscr E_s` preservation sentence after
(N19), and of the sign convention for A in (N16). This supplement does
not constitute a full audit of the current actual-source proof.
The additionally authorized current files were:

- `m101_restored/generation/results/relay001/continuation_016_endpoint_residual/PROOF_NEW.md`,
  SHA-256 `0c209923da0356f5a58b6699e6bbe0ee7c5d9acd46c561150b5d567d42d5dd6e`.
- Its cited `SOURCE_AUDIT.md`, SHA-256
  `f1d8db2f915fe7ee9e4d136cd11b6c444d02923d61f0e86b594d9357719ebfa8`;
  specifically the exact spectral divided-difference reconstruction in
  Section 4 was inspected for this bounded check.

### C1. N17 preservation of E_s: literal argument and complete verification

The earlier definition allows every fixed `s>0`. The actual-field
paragraph applies preservation only to `s=3`, but its generic sentence
about `E_s` naturally reads as a universal statement. The instruction
to insert the coefficient bound and use `(n+2j)!>=n!` in a remaining
denominator is directly valid for `s>=1`. For `0<s<1`, the relevant
factorial power is in the numerator instead, so that particular short
inequality cannot simply be used unchanged. This restriction should be
made visible in a verification record rather than silently interpreting
the universal assertion as restricted to the application.

The universal statement is nevertheless true, and the cited exact
divided-difference formula yields a direct elementary completion. Its
spectral nodes are `lambda_(n+2h+1)=(n+2h+1)(n+2h+2)`. For distinct h,k,
their absolute difference is
`4|h-k|(n+h+k+3/2)`.
For a fixed `h in {0,...,j}`, the product of `|h-k|` over `k!=h` is
`h!(j-h)!`. The j distinct positive integers `h+k`, with `k!=h`, in
increasing order are termwise at least `1,...,j`. Thus

`product_(k!=h)(n+h+k+3/2) >= (n+5/2)_j`.

Using `|q_(n+2h+1)|<=M alpha^(n+2h+2)` in the exact barycentric sum
and summing its absolute values gives the sharper estimate

`|Delta_(n,j)| <= M alpha^(n+2)(1+alpha^2)^j /
 [4^j j! (n+5/2)_j]`.

This follows because
`sum_(h=0)^j alpha^(2h)/(h!(j-h)!)=(1+alpha^2)^j/j!`.
In particular `(n+5/2)_j>=j!`. For `0<s<1`, insertion of
`|f_(n+2j)|<=C K^(n+2j)/((n+2j)!)^s`, followed by

`(n+2j)! <= 2^(n+2j) n! (2j)!`,

bounds the coefficient of `Qf` by

`C (2^(1-s) alpha K)^n/(n!)^s *
 sum_(j>=0) H^j ((2j)!)^(1-s)/(j!)^2`,

where H is a fixed positive constant depending on K, alpha, and s.
The ratio of consecutive terms in this last sum is

`H [(2j+2)(2j+1)]^(1-s)/(j+1)^2 -> 0`.

It is therefore convergent for every `s>0`, proving the missing small-s
case with an allowed enlargement of the coefficient base. For `s>=1`
the original shorter insertion proof already works. This reconstruction
uses the exact formula explicitly cited in the proof, adds no hypothesis
or external theorem, and justifies the all-s statement rather than
narrowing it. I treat it as an elementary elaboration of the supplied
divided-difference argument, not as a false universal claim or an
unresolved mathematical gap. The actual application at `s=3` also passes
directly without this elaboration.

### C2. N16: no material dependence on an unstated sign for A

With the usual positive bound-constant convention, the displayed
subadditivity and concavity arguments apply as written. Even if the
statement is read as allowing an arbitrary real A, its conclusion with
the same A remains valid: use the exact inequality

`exp(A(n+2j)^p) <= exp(A n^p) exp(max(A,0)(2j)^p)`.

For `A>=0` this is subadditivity; for `A<0` it follows from
`(n+2j)^p>=n^p`. The resulting j-majorant is uniformly convergent in
n just as in the proof, and retains `exp(A n^p)` in the conclusion.
For the entire-function growth assertion with `A<0`, simply use
`exp(A n^p)<=1`; the polynomially weighted exponential series then
gives the stated upper bound immediately. Thus an explicit sign
convention or this elementary case distinction removes any textual
ambiguity, without changing the theorem, its scope, or any application.

Terminal verdict for the two scoped auxiliary mathematical results: **PROVED**.
