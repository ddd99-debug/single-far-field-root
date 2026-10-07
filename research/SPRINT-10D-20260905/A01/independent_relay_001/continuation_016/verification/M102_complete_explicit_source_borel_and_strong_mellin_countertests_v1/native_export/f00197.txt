# Independent author cross-check of the analytic-germ countertest

This review found no mathematical error in the exact statement and proof
as written. No repair is required. This is a bounded independent AUTHOR
cross-check, not a fresh verifier verdict and not a conclusion about the
prescribed Bessel source or either physical alternative.

The complete 9363-byte source was read in tool 1ecb4a and copied unchanged
to SOURCE_PROOF.md. Its SHA-256 is
0989bbd0d56abb345a7952b76a506f3f1bc24bf8179497c24f99d6e8d2512189.
Only this self-contained mathematical proof is a premise of the review.
The preceding all-orders example and prior verifier labels are unnecessary.
Every estimate needed below is reconstructed from the displayed series.

## 1. Precise scalar-germ quantifiers and exact identities

Fix tau,d,b>0 and 1/8<q<1. All conclusions keep these parameters fixed.
Write u_n=(-q)^n for n>=1. The full finite heads are a_0=1, w_0=0;
for positive degrees,
a_n=tau^n(1+u_n)/(n!)^3 and
w_n=-d tau^n/[n(n!)^3]. Since 1+u_n>=1-q>0, no denominator or
positivity exception is hidden at a low odd degree.

For every fixed 0<t<t0=-log q, q^n<=exp(-tn). Thus the alpha symbol
has exactly polynomial P=1, kernel K=0 and error u_n. The ratio obeys

  r_n=-d/n+d u_n/[n(1+u_n)].

The integral for the single entire kernel K=-d is
-d(1-exp(-tn))/n. Subtracting it from r_n leaves

  d u_n/[n(1+u_n)]-d exp(-tn)/n,

whose absolute value is at most
[d/(1-q)+d] exp(-tn), already for every n>=1. For the normalized w
symbol the first summand is absent. This proves the stated one-P,
one-K representation for every permitted fixed cutoff. Constants do not
need to be uniform as q approaches 1. Exponential decay also proves every
fixed inverse-power remainder; the statement does not claim a particular
uniform Gevrey constant as the expansion order grows.

The important boundary is local cutoff membership. An entire kernel does
NOT automatically extend the error estimate to every t>0. For alpha,
keeping P=1,K=0 gives error exactly (-q)^n, which is not O(exp(-tn))
for t>-log q. This is fully consistent with the source's explicit
existence of t0 followed by all fixed t<t0. The source does not assert
the stronger global-cutoff statement, so this attack finds no gap.
The two pairs have the same specified local germs as the unperturbed
pair, not identical full geometric remainder sequences.

## 2. Entire convergence, order and type

The defining factorial series converge normally on each compact set.
For x>=0 and s=x^(1/3), the diagonal terms in the positive triple product
exp(s)^3 give Phi(x)<=exp(3s). The proposed lower is also valid for
every s>=1: with n=floor(s)>=1, monotonicity of log gives
log(n!)<=n log n-n+1+log n. Hence the nth term has logarithm at least

  3n log(s/n)+3n-3-3 log n >= 3s-6-3 log s.

The first term on the left is nonnegative, 3n>=3s-3, and
-log n>=-log s. This proves
Phi(s^3)>=exp(-6)s^-3 exp(3s), including the interval 1<=s<2.
Division by n<=s gives
J(s^3)>=exp(-6)s^-4 exp(3s); J(x)<=Phi(x) is immediate for x>=0.

For A, each positive-degree coefficient lies between
(1-q)tau^n/(n!)^3 and 2tau^n/(n!)^3. Therefore positive evaluation is
both a maximum-modulus lower and, by the triangle inequality, a matching
upper. Constants and a finite polynomial do not alter the limiting
coefficient of R^(1/3) in log M_A(R). The bounds give
log M_A(R)=3 tau^(1/3)R^(1/3)+O(log R) in the two-sided sense needed,
and similarly for W. Thus the exact order is 1/3 and its order-1/3 type
is 3 tau^(1/3). No signed-ray lower is being inferred from a coefficient
bound here; the lower is a positive-axis maximum-modulus test.

For V, set V_0=V_1=0 and
V_(n+2)=a_n/[(n+1)(n+2)]. The coefficient ratio against (n+2)!^-3
contains precisely the polynomial (n+1)^2(n+2)^2, which is bounded
by a fixed geometric factor. The fixed tau normalization can be absorbed
in the constant. All V coefficients are nonnegative, normal convergence
legitimates two derivatives, and V''=A with its complete constant head.
No extra equation for V beyond this asserted one is implied.

## 3. Whole oscillatory series and negative-ray comparison

The complete torus identity is correct. In the product of
exp(s exp(iu)), exp(s exp(iv)), and exp(-s exp(-i(u+v))),
absolute uniform convergence on the compact torus permits multiplication
and integration. Its Fourier constant term forces all three indices to
be equal and is (-1)^n s^(3n)/(n!)^3. Thus no angular truncation is
used to represent Phi(-x).

The phase estimate is also valid globally:
cos u+cos v-cos(u+v)=2c h0-2c^2+1
with c=cos((u+v)/2), h0=cos((u-v)/2). Bounding h0 in [-1,1] gives
at most 2|c|-2c^2+1<=3/2. The variables' possible dependence cannot
invalidate this upper bound. It follows that
|Phi(-x)|<=exp(3x^(1/3)/2) for all x>=0.

Termwise integration of the entire series, or a compact uniform
majorant after removing its constant coefficient, proves
J(z)=integral_0^1(Phi(tz)-1)dt/t. On v in [0,1],
|(Phi(-v)-1)/v| is bounded by the convergent sum of 1/(n!)^3.
On [1,x], the complete torus bound yields
|J(-x)|<=C(1+log x)exp(3x^(1/3)/2), x>=1.
The apparent dt/t singularity is removable; no infinite integral
interchange requires an unproved conditional-convergence argument.

Now put x=tau r, s=x^(1/3), h=q^(1/3). The exact complete expression is
A(-r)=Phi(-x)+Phi(qx)-1, a real number. The positive summand has lower

  exp(-6)(hs)^-3 exp(3hs),

while the combined adverse contribution is at most exp(3s/2)+1.
Because q>1/8 means h>1/2, their ratio tends to zero. For all
sufficiently large s the positive summand therefore exceeds twice the
adverse bound, yielding exactly the proposed half-factor lower.
Combining it with the J bound gives the displayed upper for
r|W(-r)|/A(-r), after absorbing fixed tau,d,h into C.
The exponent 3h-3/2 is strictly positive and defeats every stated
polynomial or logarithm. This establishes the limit on the whole
eventual ray, not merely some zero-avoiding sequence.

The q=1/8 boundary cannot be covered by this argument, since the strict
exponential gap disappears. The proof expressly makes no equality-case
or optimality claim. For q=1 some odd a_n vanish and the ratio is undefined;
that is outside the stated range. At q close to either boundary there is
no uniform threshold in r being asserted.

## 4. Both reflected terms and their finite heads

Replacing w by -w proves evenness of both M and Rtest directly. Their
definitions retain both terms. On positive r, A(r)>0 and the just-proved
A(-r)>0 eventually, so Rtest(r)>=exp(br)A(-r)>0. The triangle inequality
then gives exactly the two terms displayed in the source for |M|/Rtest.

The first term tends to zero by the preceding whole-ray estimate.
For the second, |W(r)|<=d exp(3s), while the denominator has the positive
lower from Section 3. Its logarithm is bounded by
-2br+O(r^(1/3))+O(log r), so it tends to minus infinity because b>0.
There is no cancellation assumption in this upper bound. Lastly the exact
linear head W(z)=-d tau z+O(z^2), together with evenness, gives
M(w)=2d tau w^2+O(w^4). Thus M is not zero. Removing d>0 would lose
this conclusion, but the statement does not do so.

These facts show relative domination of this Rtest over this M, not
cancellation of M+Rtest and not absence of positive exponential type.
The source consistently keeps those distinct conclusions separate.

## 5. An additional exact whole-remainder test

The scalar error can be propagated explicitly in this example, providing
a direct counterattack to any attempt to discard it. Define the inverse
Euler operator with the constant removed by

  I[A](z)=integral_0^1(A(tz)-1)dt/t.

Normal convergence and the removed constant imply
I[A](z)=J(tau z)+J(-q tau z). Consequently the COMPLETE identity is

  W(z)=-d I[A](z)+d J(-q tau z).

Indeed the Taylor coefficient of the last term is precisely
(r_n+d/n)a_n=d(-q tau)^n/[n(n!)^3]. Thus the exponentially small
scalar-symbol error becomes a fully specified entire geometric
remainder. On z=-r that remainder is the positive quantity dJ(q tau r),
whose elementary lower has exponential scale 3q^(1/3)s. It can therefore
dominate the bound for |W(-r)| at scale 3s/2. It exactly removes the
corresponding J(-q tau z) component contributed by the constant kernel.
This is not a claimed cancellation of M+Rtest; it is the explicit scalar
operator identity explaining this example.

For each finite cutoff the exact remainder of the K=-d integral can
likewise be retained:
W(z)+d integral_0^t(A(exp(-s)z)-1)ds
equals dJ(-q tau z)-dJ(tau exp(-t)z)-dJ(-q tau exp(-t)z).
Every finite head and geometric term is visible. No contradiction with a
theorem that includes these full terms has been obtained.

The required same-carrier endpoint theorem concerns a specified complete
action on its whole carrier, with its exponential component and all
operator errors controlled. The coefficient ratio between A and W alone
does not provide that action after multiplication by exp(bw), reflection,
and formation of the complete signed source. The present example does
not claim otherwise. In particular it proves nothing about the actual
Bessel D1/D2 recurrence or the prescribed complete Psi1.

## 6. Actual finite diagnostic and scope

The independent exact_checks.py uses only fractions and integer
factorials, with fixed tau=5/4, d=3/2, b=7/6 and q=1/4,1/2,3/4.
It checks the scalar identities and bounds for 80 degrees at each q
using eta=(1+q)/2=exp(-t), the exact V'' relation through degree 32,
both reflected parities and the leading coefficient of M, and formal
torus constant terms through total degree 12. Actual tool 36658f exited 0:
240 scalar cases, 99 derivative-coefficient cases, 96 parity equalities,
and 39 formal Fourier coefficient cases. The output contains every finite
input and exact rational result. This is a diagnostic only; it is not
used to prove an asymptotic statement or infer anything about actual Psi1.

No failed mathematical test or source correction occurred in this audit.
No new model/native/verifier, web source, installation, formal build,
public modification or proof-source change was made. The original
candidate remains AUTHOR, with no error found under its explicitly local
scalar-germ definition and fixed-parameter hypotheses.

