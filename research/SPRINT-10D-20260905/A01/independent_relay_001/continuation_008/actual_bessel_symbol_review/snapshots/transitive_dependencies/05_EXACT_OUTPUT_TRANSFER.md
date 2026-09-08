# Exact output transfer, two carrier corrections, and a radiation test

Author: finite_span_attack, GPT-6 Astra/ultra. 2026-09-09.
Status: complete bounded mathematical candidate; no native verification run.

This note acts on the completed product, in the output basis P_l'. It
does not move the transfer to individual input factors. Its new conclusions
are an exact entire carrier kernel, an all-tail two-term transport expansion,
a matching-phase mixed-radiation transport theorem, and an exact obstruction
to an unrestricted reflected-ray inference. None proves noncancellation of
the actual second-order defect N.

## 1. Definitions and precise conclusions

Let 0<a<b, put xi=a/b and D=b^2-a^2, and let y_l,j_l,h_l=j_l+i y_l
be the spherical Neumann, regular Bessel, and outgoing Hankel functions.
Choose an integer l_0 sufficiently large that y_l(a),y_l(b)<0 for
l>=l_0. Define the real sequence

    nu_l=y_l(b)/y_l(a), l>=l_0,

and choose any fixed finite real values at the remaining indices.
In the actual application a,b are the first two positive j_1 zeros;
the low values are Re[h_l(b)/h_l(a)], as in the frozen M35 comparison.
No conclusion below is uniform in changing the radii, the finite values,
or the fixed positive carrier parameter z.

Write C_n=C_n^(3/2)=P_(n+1)' and expand an entire function of exponential
type as f=sum_(n>=0) f_n^G C_n. Define

    V f=sum_(n>=0) nu_(n+1) f_n^G C_n.                 (1.1)

This is exactly V_1 in the actual output equation. The removed l=1
component of N is a constant; it can be removed after applying (1.1).

The following statements are proved in full below.

**A. Exact carrier kernel.** Put

    E_nu(w,t)=sum_(n>=0) nu_(n+1) w^n/[2^n(3/2)_n]
                    0F1(n+5/2;w^2/4) C_n(t).        (1.2)

This is entire jointly in w,t, and equals V(exp(wt)). If
f(t)=sum a_m t^m has exponential type and B_f(w)=sum m!a_m/w^(m+1),
then on any positively oriented circle lying outside the convergence
radius of this last Laurent series,

    V f(t)=(1/(2 pi i)) integral B_f(w) E_nu(w,t) dw. (1.3)

Thus (1.3) is an exact Borel-kernel action on a completed product f.
It does not assume a complex-degree interpolation or an endpoint germ.

**B. Two transport corrections.** For each fixed z>0, as T tends to
positive infinity,

    (V exp(-izt))(iT)=xi^2 exp(z xi T)
                     [1+c_1/T+c_2/T^2+O(T^-3)],     (1.4)

where

    c_1=(1-xi^2)(b^2-z^2)/(4z xi),
    c_2=c_1^2/2+[D+3z^2(1-xi^2)]/(8z^2 xi^2).       (1.5)

In particular the first correction vanishes at z=b, but then

    c_2=(1-xi^2)/(2xi^2)>0.                         (1.6)

All finitely modified modes contribute only a polynomial and do not
alter (1.4). Reflection and conjugation give the corresponding growing
ray statement for exp(+izt) at -iT. No claim on its decaying ray iT is
implicit in (1.4).

**C. Actual radiation mixed-carrier test.** Suppose

    R(t)=i gamma sum_(l>=2) (-i)^l b^(3l)(1+epsilon_l)
                P_l''(t)/[(2l-3)!!(2l-1)!!(2l+1)!!], (1.7)

where gamma>0 and epsilon_l=O(1/l), allowed to be complex. Then for
every fixed z>0,

    (V[exp(-izt)R(t)])(iT)
           /[xi^2 exp(z xi T)R(i xi T)] ->1.         (1.8)

The denominator is nonzero for every sufficiently large T. In particular,

    log |V[exp(-izt)R(t)](iT)|
      =z xi T+(3b/4^(1/3)) xi^(1/3) T^(1/3)
                      +o(T^(1/3)).                 (1.9)

The actual R_rad=K_b-V_2 K_a satisfies (1.7), with gamma=a C and
C=xi/[2b^2(1-xi^2)], by the complete exact first-order/M35 derivation
recorded in Section 8. Statement C is a test on this specified function,
not an assertion that it is an uncanceled summand of actual N.

**D. Reflected-ray countertest.** Even within the allowed finite
conventions of M35, the high-degree real Neumann tail does not determine
a universal relative decaying-ray law

    (V exp(+izt))(iT) ~ xi^2 exp(-z xi T).           (1.10)

Two permissible choices can differ by a nonzero polynomial on this ray.
This exact test identifies why (1.4) must not be reflected to a decaying
ray without retaining the finite modes and the complete kernel.

## 2. Projection onto the derivative-Legendre output basis

The leading coefficient of C_n is

    L_n=2^n(3/2)_n/n!,

and its squared norm with weight 1-t^2 on [-1,1] is
2(n+1)(n+2)/(2n+3). Rodrigues' formula, followed by n integrations
by parts, shows that the coefficient of C_n in t^(n+2r) is

    beta_(n,r)=L_n^-1 (n+2r)!/
                    [n! 4^r r! (n+5/2)_r], r>=0.  (2.1)

The endpoint terms in those integrations vanish because the
Rodrigues factor is (1-t^2)^(n+1). To check the ratio without relying
on normalization conventions, divide the r-th integral by the r=0
integral. The derivative contributes (n+2r)!/[n!(2r)!], and the
beta integral contributes

    integral t^(2r)(1-t^2)^(n+1) dt /
    integral (1-t^2)^(n+1) dt
                =(2r)!/[4^r r! (n+5/2)_r].

For r=0 the coefficient is L_n^-1 by degree and leading coefficient.
This proves (2.1). Opposite parity gives zero, and degrees below n
give zero by orthogonality.

If f(t)=sum a_m t^m has exponential type, its output coefficient is
therefore exactly

    f_n^G=L_n^-1 sum_(r>=0) a_(n+2r)(n+2r)!/
                   [n!4^r r!(n+5/2)_r].            (2.2)

Taylor convergence on [-1,1] justifies integration term by term.
Substitution of a_m=w^m/m! proves (1.2). In particular the full
alternating sum for exp(-izt) is retained in 0F1, rather than
replaced with its leading term before its tail is bounded.

For fixed compact sets of w and t, the 0F1 term in (1.2) is bounded
by exp(|w|^2/[4(n+5/2)]). The absolute polynomial coefficient sum
of C_n is bounded by a fixed geometric factor times a polynomial
in n; this follows either from the Legendre recurrence and one
derivative, or directly from its finite formula. The denominator
(3/2)_n grows at least as n!, while |nu_(n+1)|<=C xi^(n+2) by
Section 3. Thus (1.2) converges locally uniformly on C^2.

The Laurent series B_f converges uniformly on any larger circle.
The standard coefficient-extraction integral
f(t)=(2 pi i)^-1 integral exp(wt)B_f(w)dw follows from uniform
convergence there. Formula (2.2), or uniform integration on [-1,1],
then permits projection under the contour integral. The joint local
uniform convergence of (1.2) permits summing those projected terms.
This proves (1.3) for every complex t. In particular one must first
form f=fg when applying this representation to a product; (1.3)
does not factor into two such integrals with separate multipliers.

## 3. Radial coefficient expansion with a controlled whole tail

For large l the exact power series is

    -R^(l+1)y_l(R)/(2l-1)!!
             =0F1(1/2-l;-R^2/4).                    (3.1)

One elementary derivation uses j_l(R)=sqrt(pi/(2R))J_(l+1/2)(R),
the power series for J, and y_l=(-1)^(l+1)j_(-l-1), verified by
the spherical recurrence and its l=0 values. The initial series
coefficient and the gamma half-integer recurrence give exactly
(3.1). Its parameter is a noninteger half-integer, so no denominator
vanishes.

Set l=n+1. For m<=floor(n/2), each factor in
(-n-1/2)_m has modulus at least n/2. Thus the terms with 3<=m
in this range are bounded by the tail of exp(R^2/(2n)), of order
O(n^-3). For m>floor(n/2), retain the first floor(n/2) factors
of size at least n/2 and bound every remaining factor below by 1/2.
The entire absolute tail is then at most

    n^(-floor(n/2)) exp(R^2/2),

up to an inessential fixed factor. This is smaller than every
fixed power of n^-1. Consequently (3.1), including its full
infinite tail, gives

    -R^(n+2)y_(n+1)(R)/(2n+1)!!
      =1+R^2/(4n)+(R^4/32-R^2/8)/n^2+O(n^-3).       (3.2)

This also proves negativity and nonvanishing for large n. Division
of the two expansions gives

    nu_(n+1)=xi^(n+2)
      [1+D/(4n)+(D^2/32-D/8)/n^2+O(n^-3)].           (3.3)

The remainder constants depend only on the fixed radii. Finitely
many prescribed values preserve the global geometric upper bound.
There is no assertion that all low y_l(a) are nonzero.

The positive-parameter 0F1 series has the simpler uniform tail bound
obtained from (n+5/2)_m>=n^m. Hence, for fixed z,

    0F1(n+5/2;-z^2/4)
      =1-z^2/(4n)+(5z^2/8+z^4/32)/n^2+O(n^-3).      (3.4)

Multiplication of (3.3) and (3.4) gives

    xi^(-n-2)nu_(n+1) 0F1(n+5/2;-z^2/4)
          =1+A/n+B/n^2+O(n^-3),                    (3.5)

where

    A=(D-z^2)/4,
    B=(D-z^2)^2/32+(5z^2-D)/8.                     (3.6)

This coefficient asymptotic will be used only within the full-tail
argument below, not on a possibly alternating reflected sum.

## 4. All-index angular bounds and Poisson summation

At iT, T>0, every term in the finite formula for C_n has phase i^n.
Writing

    C_n(iT)=i^n L_n T^n E_n(T),

one has E_n(T)>=1. Its r-th lower-power term divided by the preceding
term is

    (n-2r+2)(n-2r+1)/[4r(n-r+3/2)T^2]
                                             <=n/(4rT^2). (4.1)

The inequality follows by expansion, or from
(n-2r+2)(n-2r+1)<=n(n-r+3/2) for 1<=r<=floor(n/2).
Therefore

    1<=E_n(T)<=exp(n/(4T^2))                         (4.2)

for all n, not merely in a bounded saddle window. Its first two
lower-power terms are

    n(n-1)/[4(n+1/2)T^2],
    n(n-1)(n-2)(n-3)/[32(n+1/2)(n-1/2)T^4].         (4.3)

The terms after these are bounded by
exp(n/(4T^2))(n/(4T^2))^3/6.

Let mu=z xi T and let X have Poisson distribution of mean mu.
Apart from finitely many initial polynomial terms, formulas (1.2)
and (3.5) give the normalized expression in (1.4) as

    E[(1+A/X+B/X^2+O(X^-3)) E_X(T)].                 (4.4)

The expression with inverse powers is used only for sufficiently
large X. For all other indices the original exact coefficient is
used. They have exponentially small normalized contribution.

Here is the full-tail justification of (4.4). The normalized exact
radial coefficient in (3.5) is uniformly bounded at all indices;
(4.2) supplies exp(X/(4T^2)) as an all-index angular bound. The
Poisson generating identity E exp(sX)=exp(mu(exp(s)-1)) and fixed
positive/negative choices of s show that X outside [mu/2,2mu]
has exponentially small contribution, also with this angular weight.
This follows directly from exponential Markov bounds, adjusting s
by 1/(4T^2). The same holds for fixed initial modes. Thus a uniform
asymptotic estimate in the central interval can be summed with a
rigorously negligible entire complement.

On that interval, (4.3) and its remainder give

    E_X(T)=1+X/(4T^2)-3/(8T^2)
                           +X^2/(32T^4)+O(T^-3).   (4.5)

For example, the error in the first rational coefficient is
O(1/(XT^2)), that in the second is O(X/T^4), and all higher
terms are O(X^3/T^6); these are O(T^-3) there.

The needed Poisson identities, with any fixed low indices omitted,
are

    E X=mu, E X^2=mu^2+mu,
    E(1/X)=1/mu+1/mu^2+O(mu^-3),
    E(1/X^2)=1/mu^2+O(mu^-3).                       (4.6)

For completeness, expand 1/X about mu to the cubic term on the
central interval. Its remaining exact term is
(X-mu)^4/(mu^4 X). The identities
E(X-mu)=0, E(X-mu)^2=mu, E(X-mu)^3=mu,
E(X-mu)^4=3mu^2+mu, obtained by differentiating the generating
function, bound the remainder by O(mu^-3). The exponentially
small tails justify using full centered moments. A quadratic
expansion proves the second inverse-moment identity in the same
way. This proves (4.6) without a formal saddle approximation.

Multiplying (3.5) and (4.5), then using (4.6), yields

    c_1=A/(z xi)+z xi/4,
    c_2=(A+B)/(z^2 xi^2)-3/8+z^2 xi^2/32+A/4.        (4.7)

Substitution of (3.6) gives (1.5), and z=b gives (1.6).
All omitted terms have expectation O(T^-3) by the central bounds
and the controlled complement. This completes the proof of B.

## 5. A phase-controlled transfer lemma for completed functions

We first prove a reusable lemma. Suppose c_n>0 satisfy

    (n+1)c_(n+1)<=K c_n,                            (5.1)

and let d_n/c_n ->1, possibly with complex d_n. Put

    F(t)=-i sum_(n>=0)(-i)^n d_n t^n,
    C(s)=sum_(n>=0)c_n s^n.

Assume C(s) dominates every fixed polynomial as s tends to positive
infinity. Then

    (V F)(iT)/[-i xi^2 C(xi T)] ->1.                (5.2)

In particular F(i xi T)/[-i C(xi T)] ->1, so one can replace the
denominator in (5.2) by xi^2 F(i xi T).

**Proof.** Formula (2.2) gives the exact coefficient

    F_n^G=-i(-i)^n L_n^-1
       sum_(r>=0)(-1)^r d_(n+2r)(n+2r)!/
                      [n!4^r r!(n+5/2)_r].         (5.3)

By (5.1), c_(n+2r)/c_n<=K^(2r)n!/(n+2r)!.
Since |d_m|<=C_0 c_m at all m, the absolute contribution of every
r>=1 in (5.3), divided by c_n, is at most

    C_0[exp(K^2/[4(n+5/2)])-1]=O(1/n).             (5.4)

Thus, after controlling the full alternating tail,

    F_n^G=-i(-i)^n L_n^-1 c_n(1+o(1)).              (5.5)

Multiply by nu_(n+1)=xi^(n+2)(1+O(1/n)) and evaluate with (4.2).
The unperturbed positive sum is between C(xi T) and
C(xi T exp(1/(4T^2))). Differentiating its positive series and
using (5.1) gives C'(s)<=K C(s) for s>=0. The ratio of these
two bounds is therefore at most

    exp(K xi T[exp(1/(4T^2))-1])=1+O(1/T).          (5.6)

For the o(1) coefficient errors, discard a fixed finite set and
make the remaining relative errors arbitrarily small. The finite
part is polynomial and is negligible by the assumed growth of C;
the remaining absolute error is bounded by the same positive sum.
This proves (5.2). The assertion for F follows by the identical
positive-series argument without E_n. QED.

This lemma explicitly controls the alternating projection in (5.3).
It is not valid just because a spectral sequence has a pointwise
O(1/n) asymptotic: its positive Taylor comparison and factorial
ratio (5.1) are load-bearing assumptions.

## 6. Application to the exact radiation model

Let R be (1.7), first set all epsilon_l=0, and write

    R_0(t)=-i sum_(n>=0)(-i)^n a_n t^n, a_n>0.

The finite Legendre formula shows explicitly that

    a_n=gamma sum_(r>=0) b^(3l)/
           [(2l-3)!!(2l-1)!!(2l+1)!!]
           (2n+4+2r)!/[2^(n+2+2r)r!(n+2+r)!n!],
    l=n+2+2r.                                      (6.1)

There are no alternating summands in (6.1): the Legendre sign
(-1)^r cancels the phase gained by shifting l by 2r. The actual
Taylor coefficient is a_n(1+eta_n), where eta_n is a positive
weighted average of epsilon_(n+2+2r). Consequently eta_n=O(1/n).

Compare each r-th summand at n+1 with the same summand at n.
Its exact ratio is

    b^3(2n+5+2r)/
       [(n+1)(2l-1)(2l+1)(2l+3)]
                   <=b^3/[4(n+1)^3].               (6.2)

Indeed 2n+5+2r<=2l+1 and
(2l-1)(2l+3)>=(2n+3)(2n+7)>=4(n+1)^2.
Summing the positive terms proves

    a_(n+1)<=A a_n/(n+1)^3, A=b^3/4.               (6.3)

For z>0 define

    c_n=sum_(m=0)^n z^(n-m)a_m/(n-m)!,
    d_n=sum_(m=0)^n z^(n-m)a_m(1+eta_m)/(n-m)!.

These are exactly the Taylor comparisons for exp(-izt)R(t).
From (6.3), differentiation of exp(zs)sum a_m s^m gives
(n+1)c_(n+1)<=(z+A)c_n. Also d_n/c_n ->1. To see the latter
without assuming a saddle formula, fix M. After factoring z^n/n!,
the numerator weight from m<=M is O(n^M), whereas the single
positive term m=M+1 in c_n is bounded below by a positive
constant times n^(M+1). Thus the proportion at every fixed
finite set of m tends to zero. The remaining eta_m are uniformly
small when M is large. This proves the claimed ratio.

Finally C(s)=exp(zs)sum a_n s^n>=a_0 exp(zs), so it dominates
every polynomial. The lemma of Section 5 now proves (1.8), acting
on the full product exp(-izt)R rather than on its separate factors.

For completeness the exact growth of R used in (1.9) can be checked
directly. In the imaginary-ray sum, let c_l=(2l)!/[2^l(l!)^2] be
the leading coefficient of P_l. Apart from gamma and T^-2, the
positive ideal coefficient is

    l(l-1)c_l/[(2l-3)!!(2l-1)!!(2l+1)!!]
       =4^-l r_l/(l!)^3,
    r_l=l(l-1)(2l-1)/(2l+1) *16^l/binom(2l,l)^2.

For l>=2 the elementary central-binomial bounds give
(3/10)l^2<=r_l<=9l^4. The exact differentiated-Legendre lower
terms at iT have the same phase and a multiplier between 1 and
exp(l/(2T^2)). Thus, with x=b^3T/4, the ideal positive sum has
logarithm 3x^(1/3)+o(T^(1/3)): the term l=floor(x^(1/3)) gives
the lower bound by log(l!)=l log l-l+O(log(l+1)); for the upper
bound absorb a polynomial in l into exp(epsilon l) and use
sum x^l/(l!)^3<=exp(3x^(1/3)), then let epsilon decrease to zero.
The all-index extra factor exp(l/(2T^2)) replaces x by
x exp(1/(2T^2)) and has no effect on the limit. The complex
epsilon_l errors tend uniformly to zero in the tail, so rotating
by i leaves an eventually positive real part bounded below by
half of that tail. The finitely many discarded terms are polynomial.
Hence R(iT) is eventually nonzero and

    log|R(iT)|=(3b/4^(1/3))T^(1/3)+o(T^(1/3)).       (6.4)

Combining (6.4) with (1.8) proves (1.9).

## 7. Exact reflected-ray obstruction from permissible finite modes

The growing-ray theorem cannot be converted into a relative statement
on the opposite ray by discarding low modes. Here is a test using
precisely the conventions allowed by the frozen comparison.

For every sufficiently large l, the regular Bessel power series gives
j_l(a)>0,j_l(b)>0, and

    nu_l j_l(a)/j_l(b)=xi^(2l+1)(1+O(1/l))<1.

The Wronskian-free algebraic identity

    Re[h_l(b)/h_l(a)]-nu_l
       =[j_l(b)-nu_l j_l(a)]j_l(a)/|h_l(a)|^2        (7.1)

is therefore strictly positive at every sufficiently large l.
Choose two valid cutoff conventions whose l_0 values differ by one
at such an index l_*. Their V operators differ only by the nonzero
scalar (7.1) at that degree.

Choose z=a. By (2.2), the coefficient of P_(l_*)' in exp(+iat) is
nonzero for large l_*: the 0F1 factor is 1+O(1/l_*) and its
prefactor is nonzero. The difference of the two transferred fields
is thus exactly a nonzero constant times P_(l_*)'(t). At iT this
is a nonzero polynomial, whose magnitude has polynomial growth.
If both cutoffs obeyed (1.10), their difference would be
o(exp(-a xi T)), a contradiction. This proves statement D.

This is not an assertion about which of the two complete transforms
has which additional asymptotic component. It is an exact obstruction
to inferring a universal relative reflected-decay law from the common
infinite tail. Finite polynomials themselves satisfy the order-1/2
necessary bound, but multiplying them by standing carriers can matter
in the actual quadratic defect. The finite conventions cancel between
the full standing and radiation decomposition only when every term
is retained; the countertest does not change actual N.

## 8. Actual dependencies, use, and unresolved point

The kernel and pure-carrier statements A, B, D above depend only on
the fixed radial functions and have been proved here without M33 or
M34 verdicts. The radiation statement C is proved for the explicit
class (1.7). Its actual application uses the following mathematical
identities from the complete frozen first-order proof and M35:

    Y_l=C(-i)^l (b^2/a)^l/(2l-3)!! [1+O(1/l)],
    rho_l=h_l(b)/h_l(a)-y_l(b)/y_l(a)
       =i a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)],
    R_rad=sum_(l>=2)rho_lY_l P_l''.

Their product is (1.7) with gamma=aC. The first identity is a
consequence of the actual bounded solution HS=q and its entire
analytic tail estimate, not a fit to computed coefficients. The
second follows by the exact expression
rho_l=[j_l(b)-nu_l j_l(a)]/h_l(a), the regular Bessel series and
(3.2). The complete carrying source texts are:

- continuation_006/shape_incidence_continuation/
  COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, SHA-256
  7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11.
- The same directory/HIGHER_ORDER_ASYMPTOTIC_NOTE.md, SHA-256
  ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3.
- continuation_006/actual_noncancellation_followup/
  TRIPLE_FACTORIAL_DECOMPOSITION.md, SHA-256
  c31e8ec896c57355bd94135cb20a3cc98fff9a04a1123ab69ec6e7b1fb48a03f.
- The same directory/ENDPOINT_RESEARCH_BOUNDARY.md, read in full.
- continuation_006/second_order_independent_attack/
  SECOND_ORDER_RANGE_AUDIT.md, SHA-256
  a91253e626e5fb8b5ba34dfc1d0ab2ccd9bf376bbb3e4fa9349f8c8c6053fd65.

In that exact application the completed load is

    q_R=-[K_R P_R+(1-t^2)K_R# L_R
               -K_R# P_R#-(1-t^2)K_R L_R#]/(2i kappa_R),
    N_nu=sum_(l>=2)[nu_l q_(a,l)-q_(b,l)]P_l'.

Formula (1.3) applies to q_a as written. Statement C supplies one
rigorously transported mixed radiation carrier, but q_a has not
been decomposed into a sum for which that carrier has a uniquely
nonzero coefficient at an isolated endpoint. In particular its
counterpropagating factors, finite polynomial cross terms, and
possible equal-endpoint cancellation with q_b remain present.
The matching-phase hypotheses of Section 5 have not been proved
for the actual completed q_a or N_nu. No assertion of actual N
growth follows from the present results.

No complex angular-order interpolation or unproved Mellin inversion
was used. A separately communicated identity for integer-order radial
coefficients has a positive integral part and a finite-segment correction;
it is not a proved finite-measure Mellin representation of the ratio
nu_l. The other investigation reports exponential growth at the zero
endpoint of a proposed normalized-y generating-function cut, so a
finite-measure or quotient-Mellin bridge has not been established.
Neither that report nor a contour displacement, quotient-zero estimate,
or vertical-growth estimate is a premise here. The explicit carrier
kernel (1.2) avoids those assumptions, at the cost of retaining a
complete spectral sum in its endpoint analysis.

No original same-data pair, nonlinear plane endpoint, all-orders
continuation, or unrestricted physical uniqueness theorem is claimed.
No frozen source, repository control file, Goal, B, native process,
or publication was changed or started by this bounded task.
