# Independent author review: exterior tangential Borel comparison

Status: AUTHOR CROSS-CHECK, not a native/fresh verifier verdict.
The complete original PROOF (8812 bytes, SHA57ea1751f822bde79f5f2c23f24c52809607956ba18458dbe569ce4b869b7ef5)
was read in c3950c and snapshotted in SOURCE_PROOF.md. After a specific
Section4 wording objection was reported, root archived that version and
revised only the offending paragraph. The complete revised text was read
in1bb07c; FINAL_SOURCE_BINDING and SOURCE_REVISION.diff bind both versions.

Within the exact hypotheses of Sections1--3, I found no mathematical error.
The original Section4 phrase “equality-threshold example in (1)--(4)” was
unsupported because the example did not establish (4). The revised version
correctly says that it proves only cancellation for an error class containing
F, and proves neither necessity nor optimality of the exponent threshold.
No further mathematical repair is required for the revised scoped statement.

This review does not read the active endpoint_residual or M100 work, use
native memory as a premise, or establish a lower for the actual first
radiation source, full Psi, QTAIL, or any physical obstacle alternative.
The claimed seventh-factorial application remains explicitly conditional.

## 1. The coefficient hypothesis and exact optimization

Write p=rho/(1-rho)>0. For a>0, the maximum in Section1 can be computed:
x_*=(2K rho/a)^(1/(1-rho)) and
L=(1-rho)K(2K rho/a)^p.
The derivative vanishes only at x_*, the value at0 is0, and the expression
tends to minus infinity as x tends to infinity. Thus the asserted bound
is a genuine global upper, not an unproved saddle approximation.

For every integer n>=0,
K n^rho-a n <= L-a n/2.
Also, with a=log(|zeta|/b),
|zeta|^(-n-1)b^n=|zeta|^(-1)exp(-a n)<=b^(-1)exp(-a n).
Consequently
|BE(zeta)| <= (C/b)e^L sum_(n>=0)(n+1)^D e^(-a n/2).
This retains n=0 and every finite head.

Here is an explicit integral justification of the weighted sum, including
noninteger D>=0. For x in[n,n+1],
(n+1)^D e^(-a n/2) <= e^(a/2)(x+1)^D e^(-a x/2).
Integrating over that unit interval and summing gives
sum <= e^(a/2) integral_0^infinity (x+1)^D e^(-a x/2)dx
     <= e^a (2/a)^(D+1) Gamma(D+1).
For 0<a<=1 this is <=e Gamma(D+1)(2/a)^(D+1).
Gamma(D+1) is the ordinary convergent positive integral of t^D e^-t.
Taking logarithms and enlarging fixed positive constants proves(2), including
log max(1,|BE|). A possibly negative log(C/b) causes no difficulty.

For a compact set inside |zeta|>b, the positive minimum of
log(|zeta|/b) supplies a convergent common majorant. Hence BE is a normally
convergent holomorphic series there. No formal manipulation at the
convergence boundary has occurred. In fact(1) itself already implies
entireness of E and type at most b, since exp(K n^rho)(n+1)^D is subexponential
in n. Assuming E entire separately is harmless.

## 2. The tangential path is genuinely exterior

For real y!=0, |b+iy|=sqrt(b^2+y^2)>b. Put t=y^2/b^2.
On 0<|y|<=min(1,b), one has0<t<=1 and
t/2<=log(1+t)<=t. Thus
y^2/(4b^2)<=a=(1/2)log(1+t)<=y^2/(2b^2),
and a<=log2/2<1 as required in(2).

Substitution gives a^-p<=C_b,p |y|^-2p. The extra logarithm is also
bounded by a constant times |y|^-2p because p>0 and |y|<=1.
This proves the exact exponent2rho/(1-rho) in(3).
For rho=1/7 it equals1/3. The factor2 comes from the quadratic radial
distance of this particular exterior tangent path; replacing it by a
linear distance would be an error, but the source does not do that.

The boundary point b itself is never evaluated through the defining
series. Both signs of y lie in the same legitimate exterior domain.
No slit-plane continuation, unproved branch choice, or knowledge of
the source's interior singularities is needed for this upper bound.

## 3. Type versus factorial coefficients, including type zero

For precision define the nonnegative exponential type of an entire g by
tau(g)=inf{t>=0: for every epsilon>0,
 |g(w)|<=A_epsilon exp((t+epsilon)|w|) for all w}.
This agrees with limsup_R log max(1,M_g(R))/R. The zero function and
polynomials have type0. Put mu=limsup_(n->infinity)|n!g_n|^(1/n).

If t>tau(g), a global bound A_t exp(tR) follows, after absorbing a compact
disk into A_t. Cauchy on R=n/t gives
n!|g_n|<=A_t n!(e t/n)^n.
The elementary log(n!)=n log n-n+O(log n) implies
limsup (n!|g_n|)^(1/n)<=t. Taking t down to tau(g) proves mu<=tau(g).
This also handles tau(g)=0 by using arbitrary t>0.

Conversely, for every t>mu there is A_t such that n!|g_n|<=A_t t^n for
all n>=0, including the finite exceptions and g_0. Summing gives
|g(w)|<=A_t exp(t|w|), so tau(g)<=mu. Thus equality holds under the
finite-type hypotheses used here. No assertion of boundedness by
C exp(bR) exactly at type b is needed.

The source's coefficient/type equivalence is therefore correct. Its
reference to Stirling can be replaced by the elementary logarithmic
factorial estimate just used; no refined asymptotic is necessary.

## 4. Exact noncancellation and the endpoint contradiction

Let beta=2rho/(1-rho). From(3)--(4),
log(|BE|/|BF|) <= C3 |y_j|^-beta-c |y_j|^-sigma -> -infinity
because sigma>beta. Equation(4) in particular ensures BF is nonzero on
the selected points and tends to infinity in modulus. For large j,
|B(F+E)|>=|BF|-|BE|>=|BF|/2.

Linearity here is an equality of normally convergent exterior Borel
series. It is not a heuristic decomposition of continued branches.
The entire sum has type at most b. If its factorial coefficient limsup
were some mu<b, choose mu<t<b and then a disk around b with |zeta|>t.
The corresponding Borel series converges uniformly on the closure of a
smaller such disk, hence is bounded there. The sequence b+iy_j eventually
lies in that disk, a contradiction. Therefore mu=b and the type is b.

No assumption that BF alone has a pole or isolated singularity is used.
Unboundedness along the specified sequence suffices. When Psi is even,
all its odd coefficients vanish. Since b>0, mu=b forces arbitrarily high
nonzero even coefficients and a subsequence of even indices realizing the
same limsup. Requiring F and E even is stronger than needed for this last
inference, but is consistent with the source.

## 5. The model is an entire even function of type at most b

The series Phi(z)=sum z^m/(m!)^3 is entire. The diagonal terms of
exp(x)^3, for x=(tau R)^(1/3), give
sum (tau R)^m/(m!)^3 <= exp(3(tau R)^(1/3)).
Therefore |F0(w)|<=2 exp(b|w|+3(tau|w|)^(1/3)), which proves the upper
type b without any lower theorem. Direct substitution w->-w exchanges
the two summands, proving evenness. Finite heads, especially Phi(0)=1,
are retained.

This model-specific calculation is independent of any statement about
the actual W. Eventual signs or factorial-cubed bounds do not identify
another entire amplitude with Phi.

## 6. Full Borel rearrangement and the signs

Let H(w)=exp(bw)Phi(-tau w). Its coefficient Borel double series is
sum_(q,m>=0) (q+m)! b^q(-tau)^m /
 [q!(m!)^3 zeta^(q+m+1)].
For |zeta|>b, the sum of absolute values can be evaluated by summing q:
sum_q (q+m)! b^q/[q!|zeta|^(q+m+1)]
    =m!/(|zeta|-b)^(m+1).
It follows that the full double absolute sum is
sum_m tau^m/[(m!)^2(|zeta|-b)^(m+1)]<infinity.
On any exterior compact set the same expression with the minimum positive
|zeta|-b gives uniform domination. This is a complete Tonelli/Fubini and
normal-convergence argument for every exterior zeta, not merely for a
formal large-zeta expansion.

The geometric-derivative identity
sum_q(q+m)! t^q/q!=m!/(1-t)^(m+1), |t|<1,
now yields exactly
BH(zeta)=sum_m (-tau)^m/[(m!)^2(zeta-b)^(m+1)].
This is1/(zeta-b) times I0(2sqrt(-tau/(zeta-b))).
Although the notation uses sqrt, the displayed ordinary series in
(zeta-b)^-1 has integer powers, so it is single-valued and holomorphic
off b. The second reflected summand is
1/(zeta+b) I0(2sqrt(tau/(zeta+b))), with the positive tau sign.
It is holomorphic and bounded on a sufficiently small closed disk about
b, since b>0 and its only possible finite puncture is -b.

A useful parity check is B[H(-w)](zeta)=-BH(-zeta), which gives exactly
the source's second formula. This confirms that no reflected minus sign
has been dropped.

## 7. The complex I0 Laplace proof has a relative error

The constant Fourier coefficient of
exp((z/2)e^(i theta))exp((z/2)e^(-i theta))
is sum(z^2/4)^m/(m!)^2. Uniform absolute convergence on the compact theta
circle justifies the integral. Symmetry reduces the full-circle integral
to pi^-1 integral_0^pi exp(z cos theta)dtheta.

Take a fixed sector with0<delta<pi/2 and |arg z|<=pi/2-delta.
Then Re z>=sin(delta)|z|. The interval[h,pi] has
cos(theta)-1<=cos(h)-1<0, so after factoring exp(z) its integral is
bounded in modulus by pi exp(-sin(delta)(1-cos h)|z|).
The potentially competing stationary point at pi is included in this
bound; it cannot contribute a term comparable to exp(z) in this sector.

On[0,h], write u=-z theta^2/2 and v=z r(theta).
Taylor's remainder gives |r(theta)|<=theta^4/24.
Choose h>0 with h^2/24<=sin(delta)/4. Then
Re u+|v|<=-sin(delta)|z|theta^2/4.
Using |e^v-1|<=|v|e^|v| gives
|e^(u+v)-e^u|<=|z|theta^4 exp(-c_delta|z|theta^2)/24.
Integration to infinity bounds the error by C_delta |z|^-3/2.
The Gaussian tail[h,infinity) has an exponentially small bound by the
same fixed-sector domination.

The complex Gaussian integral is sqrt(pi/(2z)) on Re z>0.
It holds on positive real z by the real Gaussian integral; compact
domination by exp(-epsilon theta^2/2) and its derivative variants gives
holomorphy on Re z>0, permitting the identity theorem. The principal
square root is holomorphic there. Crucially its modulus is exactly
sqrt(pi/2)|z|^-1/2. Dividing the absolute O(|z|^-3/2) error by this
nonzero complex leading term produces relative O(1/|z|).
This establishes(7) with a sector-uniform relative error, and excludes
zeros of I0 there once |z| is sufficiently large.

Allowing delta to shrink with z would require new uniform estimates.
No such claim is made, and the model arguments stay on the two fixed
rays arg z=+/-pi/4, safely inside one fixed admissible sector.

## 8. Tangential model lower and the exact threshold supplied

For zeta=b+iy,
-tau/(zeta-b)=i tau/y.
Its principal square root gives z=2sqrt(-tau/(iy)) with
arg z=sign(y)pi/4, |z|=2sqrt(tau/|y|), and
Re z=sqrt(2tau/|y|). Thus both signs use the established fixed-sector
asymptotic, not an unproved Stokes-line rule.

More precisely, the proof gives the stronger expansion
log|BH(b+iy)|
 =sqrt(2tau/|y|)+(3/4)log(1/|y|)
       -(1/2)log(4pi sqrt(tau))+O(sqrt(|y|)).
The bounded reflected term has exponentially small ratio to BH, so
the same formula, hence(6), holds for the complete BF0.
The logarithm is legitimate because the leading relative asymptotic
ensures nonvanishing for all sufficiently small nonzero y.

Choosing any c<sqrt(2tau) supplies(4) with sigma=1/2 along every
sufficiently small real y. The strict comparison condition becomes
1/2>2rho/(1-rho), equivalently rho<1/5.
For rho=1/7, the error exponent is1/3 and the main exponent1/2.
Every fixed C,K,D is allowed because the exponent gap dominates constants.

At rho=1/5 this particular upper/lower comparison has equal powers.
It can still work if the proved constants separate in the favorable
direction, but the present argument gives no conclusion uniform over
arbitrary constants. This observation proves no optimality or existence
of an actual cancellation at that threshold.

## 9. Concrete attacks on tempting extensions

(a) Pure upper-class membership cannot imply a lower: the revised
Section4 example has n!f_n=b^n exp(n^rho), hence entire type b, and
E=-F satisfies(1) while F+E=0. The example does not establish(4).
The original “in(1)--(4)” wording was therefore too strong; the final
revision resolves the issue without altering Sections1--3.

(b) One can also give a fully justified cancellation after removing
the exponent comparison altogether, without claiming equality sharpness.
For the existing explicit F0,
n!|[w^n]F0|
 <=2b^n sum_(m=0)^n (tau n/b)^m/(m!)^3
 <=2b^n exp(3(tau n/b)^(1/3)).
Here n!/(n-m)!<=n^m was used before summation.
Thus E=-F0 satisfies(1) with rho=1/3,D=0,C=2 and fixed
K=3(tau/b)^(1/3). F0 really has(4) with sigma=1/2, but the error
exponent is1, so the required inequality fails and the sum cancels.
This is a counterattack on dropping the comparison entirely, not on
its equality endpoint, and not a proposed actual scattering residual.

(c) Approaching b from inside |zeta|<=b does not permit use of the
original Borel series. The theorem avoids this issue exactly.
(d) A pointwise real-ray estimate for Phi or another F3 amplitude
does not replace the complex I0 sector estimate.
(e) A formal or all-orders coefficient expansion without uniform
signed-sum control does not identify the actual first-radiation Borel
germ with(8). No such inference appears in the revised theorem.

## 10. Actual bounded computations and their limited scope

The standard-library-only exact_attacks_v2.py uses Fraction arithmetic.
It checks243 Borel coefficient identities through degree80 at three
rational b,tau pairs. Separately it checks243 coefficient identities
for (w(d/dw-b))^3 H=-tau*w*H, and61 I0 cosine-integral coefficients.

For b=tau=1 and y=+/-1/T with T=4,16,64,256,1024, it evaluates finite
rational complex partial sums of the two complete Borel series.
For a series sum z^m/(m!)^2 truncated before m=N, the first omitted
term has l1 norm A_N and every subsequent ratio is at most
q=|z|_1/(N+1)^2<1. Therefore its full tail has l1 norm<=A_N/(1-q).
Both external factors and both reflected tails are included.
The code proves, by exact squared-modulus inequalities, that each
complete Borel value has modulus strictly greater than2^floor(sqrt T).
All partial real/imaginary values, tail bounds and positive gaps are
stored as exact hexadecimal integer numerator/denominator pairs.
These are ten rigorous finite-point bounds. They do not certify an
asymptotic statement or the actual scattering source.

Actual tool4aeaab exited0:
243 coefficient checks,243 independent ODE checks,61 I0 checks,
10 rational-tail tangential samples. EXACT_OUTPUT is97483 bytes,
SHA6594f5109df40158eadea736b74ed03061a0b21c1c219f28666b3efadcf477d2.

The original checker failed in9e844a because I transcribed its alternative
Borel coefficient with1/m! where1/(m!)^2 is required. The original source
proof already has the correct square factorial. The correction is exactly
recorded in CHECKER_REVISION.diff; original exact_attacks.py remains
unchanged. This is a real checker error, not a mathematical counterexample
to the source, and the failed attempt is preserved.

## 11. Source and acceptance boundary

No external DLMF page was read in this audit. The source identifies its
own DLMF cross-checks, but every integral and asymptotic used in this review
was reconstructed above from the source's complete formulas. Thus no
unread reference is promoted to a premise. The present task used only
the supplied local proof, its explicitly identified revision, elementary
complex analysis and exact standard-library arithmetic.

The revised abstract comparison and explicit Phi model survive this
bounded independent attack. This is an author review only. The actual
first-radiation exterior Borel lower remains a separate missing premise,
as does the actual seventh-factorial reduction until its final proof is
separately supplied and checked. Neither is silently imported here.

