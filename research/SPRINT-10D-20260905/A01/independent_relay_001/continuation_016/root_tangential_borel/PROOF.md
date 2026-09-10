# Tangential Borel comparison with a strictly weaker factorial remainder

NEW ROOT AUTHOR CANDIDATE. Not fresh verified. The general theorems below
are proved here; the lower estimate for the actual complete first-radiation
source is an explicit missing premise, not a conclusion. No original
obstacle uniqueness or physical counterpair is claimed.

## 1. Exact hypothesis and upper estimate

Fix b>0, 0<rho<1 and constants C,K>0,D>=0. Let E(w)=sum e_n w^n be
entire and suppose, for every integer n>=0,

    n! |e_n| <= C b^n (n+1)^D exp(K n^rho).                 (1)

There is no discarded finite head: enlarging C covers any prescribed
finite set. Define B E(zeta)=sum n! e_n/zeta^(n+1) for |zeta|>b.
For 0<a=log(|zeta|/b)<=1,

    log max(1, |B E(zeta)|)
        <= C1 a^(-rho/(1-rho)) + C2 log(2/a).             (2)

Here and below constants depend only on the fixed data, not on zeta.

Proof. Put L=sup_{x>=0}(K x^rho-a x/2). Differentiation or rescaling gives
L<=C_rho,K a^(-rho/(1-rho)). Consequently the absolutely convergent series
is at most (C/b) exp(L) sum_(n>=0)(n+1)^D exp(-a n/2).
The last sum is bounded by C_D a^(-D-1) for 0<a<=1: on each [n,n+1]
compare (n+1)^D exp(-a n/2) with a fixed constant times
(x+1)^D exp(-a x/2), and then substitute t=a(x+1)/2 in the integral.
The Gamma integral of t^D exp(-t) is finite for D>=0. Taking logs proves
(2). This argument also proves normal convergence in |zeta|>b.

In particular, for real 0<|y|<=min(1,b),

    log max(1, |B E(b+i y)|) <= C3 |y|^(-2rho/(1-rho)). (3)

Indeed a=(1/2)log(1+y^2/b^2), which lies between fixed positive multiples
of y^2 on this interval. The logarithmic term in (2) is absorbed in (3).
This entire path remains in the original convergence domain |zeta|>b.
No continuation across a radial cut or unknown singularity is assumed.

## 2. Conditional full-source noncancellation

Let F and E be entire functions of exponential type at most b, with E
satisfying (1), and set Psi=F+E exactly. Suppose there are y_j real nonzero
tending to zero, c>0 and

    sigma > 2rho/(1-rho)

such that their EXTERIOR Borel sums satisfy

    log |B F(b+i y_j)| >= c |y_j|^(-sigma).              (4)

Then |B E|/|B F| tends to zero along this sequence, B Psi is unbounded
there, and Psi has exponential type exactly b. Its factorial coefficients
satisfy limsup_(n->infinity) |n![w^n]Psi|^(1/n)=b.

Proof. Equations (3)--(4) give the asserted ratio and, for all sufficiently
large j, |B Psi|>=|B F|/2. If the factorial coefficient limsup were less
than b, the defining Borel series would converge normally on a full
neighborhood of b, hence would be bounded there. This contradicts the
last inequality. The upper type of the sum gives limsup<=b. For
completeness, exponential type <=b implies this coefficient upper by
Cauchy's estimate on radius n/(b+epsilon), followed by Stirling and
epsilon decreasing to zero. Conversely a factorial coefficient bound
C_epsilon(b+epsilon)^n bounds the entire sum by
C_epsilon exp((b+epsilon)|w|). Thus the coefficient limsup equals the
exponential type, including type zero. This proves all claims.

If F,E,Psi are even, the same limsup is necessarily realized along an
unbounded subsequence of even indices. No parity projection is omitted.

For the proposed seventh-factorial radiation error, rho=1/7, so (3)
has exponent 1/3. Any proved actual lower (4) with sigma>1/3 would suffice.
In particular a lower of size exp(c/sqrt(|y|)) would dominate this error.
The proposed actual seventh-factorial reduction was seen only as a live
author derivation in native memory; its full final proof and fresh verdict
are NOT imported here. This paragraph is a conditional application.

## 3. An exact auxiliary model where the tangential lower holds

Fix tau>0 and define the entire factorial-cubed series

    Phi(z)=sum_(m>=0) z^m/(m!)^3,
    F0(w)=exp(bw) Phi(-tau w)+exp(-bw) Phi(tau w).       (5)

Then F0 is even, has type at most b, and for y->0 through either real
sign its exterior Borel sum obeys

    log |B F0(b+i y)| = sqrt(2 tau/|y|)+O(log(2/|y|)).  (6)

Consequently F0+E has exact type b for EVERY entire even E satisfying
(1) with rho<1/5. For rho=1/5 the exponents are equal and no assertion
independent of the constants follows from this comparison. For rho=1/7
the strict inequality holds.

We give the full model calculation, including the complex-direction
lower, so that (6) is not a numerical fit or an unproved sectorial rule.

Define I0(z)=sum_(m>=0)(z^2/4)^m/(m!)^2. For z in any fixed closed sector
|arg z|<=pi/2-delta, delta>0, as |z| tends to infinity,

    I0(z)=exp(z)/sqrt(2 pi z) * (1+O(1/|z|)).          (7)

The square root is the principal branch on the right half-plane. To
derive (7), first expand exp((z/2)(exp(i theta)+exp(-i theta))) in two
absolutely convergent series and integrate its constant Fourier mode.
This gives I0(z)=pi^(-1) integral_0^pi exp(z cos theta) dtheta.
Choose a small fixed h in (0,1). On [h,pi] the absolute value after
factoring exp(z) is at most exp(-c_delta,h |z|). On [0,h], write
cos theta=1-theta^2/2+r(theta), where |r(theta)|<=theta^4/24 and r is real.
Take h sufficiently small, uniformly for the fixed sector, that
Re(-z theta^2/2)+|z| theta^4/24 <= -c_delta |z| theta^2.
The inequality |exp(v)-1|<=|v| exp(|v|) bounds the difference between
exp(z(cos theta-1)) and exp(-z theta^2/2) by
C |z| theta^4 exp(-c_delta |z| theta^2). Its integral is O(|z|^(-3/2)),
by t=sqrt(|z|) theta. Extending the Gaussian integral from [0,h] to
[0,infinity) adds an exponentially small error. Finally
integral_0^infinity exp(-z theta^2/2)dtheta=sqrt(pi/(2z)) in Re z>0:
the identity follows first on positive real z by the elementary Gaussian
integral, and then throughout that half-plane by holomorphy and the
identity theorem (compact normal domination is immediate).
The leading Gaussian has magnitude comparable to |z|^(-1/2) in the
fixed sector, so the absolute O(|z|^(-3/2)) error is relative O(1/|z|).
Restoring exp(z)/pi proves (7) without importing an asymptotic theorem.

For H(w)=exp(bw) Phi(-tau w), direct absolutely convergent rearrangement
for |zeta|>b gives

    B H(zeta)=1/(zeta-b) * I0(2 sqrt(-tau/(zeta-b))).   (8)

To verify it, first take |zeta| large and sum the exponential index q:
sum_(q>=0) (q+m)! b^q/(q! zeta^(q+m+1))=m!/(zeta-b)^(m+1).
The remaining series is sum (-tau)^m/((m!)^2(zeta-b)^(m+1)), absolutely
normally convergent for every zeta!=b. The rearrangement is justified
initially by its absolute double sum for |zeta|>b, since replacing the
signs yields the same convergent I0 series with |zeta|-b in the
denominator. Thus (8) holds throughout that domain. Although the square
root notation appears in (8), I0 is even, so its right side is a
single-valued holomorphic function on the punctured plane.

Similarly the second summand in (5) has Borel transform
(zeta+b)^(-1) I0(2 sqrt(tau/(zeta+b))), holomorphic and bounded in a
fixed neighborhood of b. At zeta=b+i y, the first I0 argument has
absolute value 2 sqrt(tau/|y|), argument +pi/4 for y>0 and -pi/4 for
y<0, and real part sqrt(2 tau/|y|). Therefore (7)--(8) give (6);
the bounded reflected summand cannot change its logarithmic leading
term. Applying Section 2 with sigma=1/2 proves the model consequence.

## 4. Exact limits and an adverse instance

This comparison uses an exterior complex path, not an assertion that a
factorial-cubed function has a positive real-axis indicator at every ray.
The actual W and full first-radiation source are not identified with Phi.
Their eventual coefficient signs, coefficient logarithms and any merely
formal all-orders expansion do not establish (4). A complete actual
sectorial Borel calculation is the still missing mathematical task.

An upper error class alone cannot imply noncancellation if it contains
F itself: take E=-F. For an explicit example satisfying (1), fix any
rho in (0,1), define f_n=b^n exp(n^rho)/n!, and put E=-F. These entire
functions obey the stated error bound and cancel exactly. No tangential
lower (4) for this example is asserted. It therefore does not prove
necessity or optimality of the strict threshold in Section 2. That
theorem remains only the sufficient statement actually proved above.
The earlier draft's label 'equality-threshold example in (1)--(4)' was
too strong; PROOF_v1 preserves it and this paragraph records the precise
author-side correction before fresh verification.

The two primary literature checks made during this derivation were
NIST DLMF 10.40.1 (fixed-order modified Bessel expansion in a strictly
right-half-plane sector) and 10.32.1 (the I0 integral representation),
https://dlmf.nist.gov/10.40.E1 and https://dlmf.nist.gov/10.32.E1.
The present proof supplies the precise nu=0 arguments itself. Those
sources are a cross-check, not a theorem about the forced scattering
data. No full third-party webpage is copied into this candidate.
