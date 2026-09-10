# M98: complete fixed-argument, recurrence, and mixed-error candidate

This is a request to assess the following six complete mathematical groups and
all of their supplied load-bearing proofs in a single fresh review. It is not
a claim that the original inverse-obstacle problem is resolved. The complete
FINAL_SCOPE at the beginning of the proof and repeated at the final boundary
defines the exact review scope. Complete original definitions, statements,
proofs, code and reports are accompanying input; no earlier verdict is used.

The Gamma function is defined on Re z>0 by Euler's integral and then by its
meromorphic continuation. Positive real argument powers use the real logarithm.
The full reciprocal-Gamma, reflection, recurrence and Euler-limit conventions
are stated in AUTHOR_DEFINITIONS. Cylindrical J is its convergent Gamma series,
Y is the J connection quotient with removable integer-order limits, and
spherical order l corresponds to cylindrical order l+1/2. P_l(1)=1 fixes
Legendre polynomials. The radial endpoints a,b are the first two positive
zeros of j_1, isolated by the supplied exact root intervals, with
4<a<4.5 and 7.7<b<8. Write alpha=a/b and beta=b^2/a. The incident field
in the original context is unchanged; auxiliary shell fields do not purport
to be two original same-data obstacles.

## Group 1: fixed positive argument and complex Bessel order

Accept precisely the complete v1 STATEMENT and complete v2 STATEMENT appended
below, together with every conclusion under their stated quantifiers and
domains in the complete proofs. The v2 extension supplements the full v1
argument; it does not replace it. The proof uses direct J/Gamma series and
the Y connection formula, with removable singularities explicitly treated.
No large-argument theorem or real-order-only asymptotic supplies a missing
complex-order bound. Constants may depend only on the fixed parameters as
specified in those sources.

## Group 2: bounded same-forcing head influence

Accept the complete final H1--H3 STATEMENT appended below and its full proof,
including its explicit exclusions and the all-tail residual countertest.
The actual residual eta being eventually zero is UNESTABLISHED. PT may be
instantiated only by its full proof in the native group and included upstream
mathematics. Common tail forcing and boundedness are essential. Linear
order-zero head influence does not imply order-zero mixed products.

## Group 3: minimum modulus and type of one product

For an entire F set M_F(R)=max_{|z|=R}|F(z)| and
tau(F)=limsup_{R->infinity} log(max(1,M_F(R)))/R. If G is nonzero entire
and for some fixed 0<p<1 and C>0 satisfies
log(max(1,M_G(R)))<=C(1+R^p) for all R>=0, then there are finite C1,R1
such that for every R>=R1 some r in [R,R+1] satisfies
min_{|z|=r}|G(z)|>=exp(-C1 R^p log R). Consequently tau(FG)=tau(F)
for every entire F of finite exponential type. This includes polynomial
and constant G. It is not a type assertion for a sum or difference.
The entire product-type source, including zero counting, finite Blaschke
division, Harnack bound, radius selection and limsup argument, is supplied.

## Group 4: finite local parametrix

Fix integers l and N>=1 and coefficients on the finite same-parity interval
l-2N,...,l+2N. Suppose |x_j|<=B there and, at every interior index,
x_j=f_j+a_j x_(j-2)+b_j x_(j+2), with |a_j|+|b_j|<=eta.
For a length-t path of steps +-2 starting at l, let its weight be the
product of the corresponding a or b coefficients. Define P_N(l) as the
sum, over path lengths 0,...,N-1, of weight times the endpoint load f.
Then x_l-P_N(l) is exactly the length-N path sum of weight times endpoint
x, and |x_l-P_N(l)|<=B eta^N. The coefficient sum already counts both
branches; no extra 2^N is needed.

For each FIXED N, if all shifted a(nu+2s),b(nu+2s),f(nu+2s), |s|<=N-1,
are holomorphic on the same open set Omega, the finite expression P_N(nu)
is holomorphic there. No interpolation of x is claimed. For the full
PT-normalized recurrence in the complete source, bounded x and exact forcing,
N=floor(l/4) gives |x_l-P_N(l)|<=C_c exp(-c l^2 log l) for every
0<c<1/4 and all sufficiently large l. The full source's explicit finite
index range, normalized diagonal and eta bound are part of the statement.

## Group 5: complete native complex-order and actual-source reduction

Accept all rigorous conclusions of the final unchanged native blueprint
(SHA256 6619f258bd30b884d606513fd7087d7d2f89880c2e9b8bee28cc9f6f3c5fe414),
Lemma 1, Theorem 2, Corollary 3, Lemmas 4--5, Theorem 6 and the rigorously
proved assertions of Proposition 7. Their complete formulas and every proof
are included, and their complete external mathematical dependencies are also
included for review in this same request. In particular:

* The exact J/Y/H normalization and series identities, integer-order
  removability, Gamma-product bound, and complete growing-order remainder
  have the precise cone x=Re nu>=1024, |Im nu|<=2x and 0<r<=8 where
  stated. With t=x-1/2, 128<=N<=t/2, the explicit remainder is
  2(32/t)^N/N!+5 B(t)exp(16/t),
  B(t)=pi t^(1-2t)exp((6+log16)t+6). The normalized Y and H factors
  lie within 1/16 of 1. All branch, pole cancellation and uniformity
  assertions are exactly those in the complete native formulas.
* The corresponding high complex-order radial quotients and their even
  shifted differences are nonzero on the stated domains, with the explicit
  bounds in Corollary 3. The complete radiation difference is retained.
  The discarded cotangent term cannot be replaced by an unqualified formal
  Y series near integer cylindrical orders.
* The actual M02 sequence has the full finite-inverse and infinite-tail
  proof supplied. The actual solution's high real comparison is the exact
  real-radial Bessel quotient, with the stated factorial-cubed errors in
  the actual radiation components. The comparison's holomorphic expression
  and normally convergent commutator interpolation are proved on their
  specified cones. This does not interpolate the actual radiation blocks.
  The appended author clarification supplies high y sign and the exact
  logarithmic-derivative recurrence estimates.
* The entire quotient, even rotated source, exact angular conversion,
  complete radial multiplier and complete central/overflow sums use the
  literal conventions in the source. The reduction replaces only U,D by
  U0,D0 while retaining actual V,T. Thus its discarded products are all
  factorial-cubed times factorial-cubed, rather than improperly discarding
  factorial-cubed times positive-type terms.
* In the rotated derivative basis S_l'(w), S_l(w)=i^(-l)P_l(iw), the
  exact multiplier Q_l=y_l(b)/y_l(a), l>=1, is defined including the
  proved finite inner divisors. Its polynomial Newton formula, infinite
  Taylor extension, spectral identification and factorial-cubed class
  preservation apply to the whole operator, with all lower-mode leakage.
  The complete central mismatch differs from the comparison-based entire
  mismatch by a factorial-cubed error in the precise coefficient convention
  of Theorem 6. No central or overflow summand is dropped.
* The finite Lagrange-interpolated signed contour identity in Proposition 7
  is exact, and its sufficient transfer criterion is a conditional theorem.
  The formal complex saddle asymptotic, noncancellation and the necessary
  actual lower bound are not established conclusions of this candidate.

All exact computational sources and full original reports are inputs for
inspection and reproduction, not substitutes for these infinite proofs.
The radial sample report applies a theorem-derived enclosure and hence
depends on the complete proof of Theorem 2 within this same review.

## Group 6: entire mixed-error transfer and every fixed positive cutoff fraction

Use exactly the actual sequences and full source definitions in the native
group, and define ||f||_s=sum_(m>=0) m!|[w^m]f|s^(-m).
The root mixed proof and fixed-delta addendum are supplied completely.
Accept the following results with all of their precise source hypotheses:

(a) If |F_q|<=C R^q(q+1)^A/q!, with fixed integer A>=0 and s>R,
then the complete product obeys
||Fe||_s<=C_A C [s/(s-R)]^(A+1)
                 sum_(m>=0)|e_m|(m+A)!/(s-R)^m,
with the harmless fixed source constant understood as in its full proof.
The accompanying upper-triangular angular/radial leakage estimate controls
all Taylor degrees, including low degrees created by high Legendre inputs.

(b) For output N retain the exact actual x_l below L=floor(N^(1/3)) and
use the finite P_floor(l/4)(l) at and above L. This gives the explicitly
defined entire approximant Psi^[N]. Its finite retained head is not assumed
known in closed form or negligible. There is no interpolation of a moving
integer cutoff. The true coefficient errors above L obey
C_c exp(-c l^2 log l), uniformly with respect to this cutoff, for 0<c<1/4.

(c) The exact comparison U0,D0 have the sharp full Taylor upper rates
gamma_a=beta and gamma_b=b with polynomial prefactors as proved in the
source. For |Q_l|<=M alpha^(l+1) the complete radial operator satisfies
||Qf||_(alpha s)<=M alpha^2 exp(s^2/5)||f||_s.
Combining these with the complete product-gap estimate, for every
0<kappa<1/12 and all sufficiently large N,
||Psi0-Psi^[N]||_(b+1/N)
   <=C_kappa exp(-kappa N^(2/3)log N).
For sufficiently large even N this also gives the actual full central error
|N! k_N^central-N![w^N]Psi^[N]|
   <=C_kappa b^N exp(-kappa N^(2/3)log N).
The fixed factorial-cubed correction is used at the Nth coefficient,
not asserted to vanish in the entire weighted norm.

(d) For every FIXED real delta>0, replacing the cutoff by
L_delta(N)=floor(delta N^(1/3)) gives the identical two bounds with the
exactly defined Psi^[N,delta] and any 0<kappa<delta^2/12. Constants and
starting thresholds may depend on delta. Neither uniform delta->0 estimates
nor a delta depending on N is claimed. These are the full addendum's ranges.

(e) A lower bound of size b^N exp(-C N^(1/3)) for the corresponding
approximant's coefficient on an unbounded even subsequence would transfer
to a positive exponential-type lower bound of the actual central mismatch.
That lower bound for the approximant remains a separate unproved hypothesis.
Neither the complete signed-sum lower bound nor a physical endpoint follows
from the unconditional upper-error estimates alone.

All proof assertions must be read with their full definitions and hypotheses;
the complete source text controls any abbreviated notation here. Earlier
author findings and verifier labels are not acceptance premises. The original
problem appended below is context only and is still OPEN.


# Complete source statement: BESSEL_V1_STATEMENT

# 固定正实自变量、复阶 Bessel 基础候选

TERMINAL_VERDICT = CHECKPOINT
STATUS = AUDIT_FINDING_ONLY / AUTHOR_MATHEMATICAL_CANDIDATE
RH_MODE = RETHLAS_ONLY
DEVICE = A
ROLE = configured GPT-6 Astra / ultra; effective backend identity UNVERIFIED

这是独立基础引理，不是原障碍问题、实际强迫序列插值、QTAIL 或有符号总和的结论。
未调用 native、helper、fresh verifier、Horizon/Lean。完整作者证明见 PROOF.md。

固定实数 0<A<=B<infinity，r in [A,B]，x=r/2，z=x^2，Z=B^2/4。
所有 x^nu 使用实 log x。J、Y、H^(1) 是标准圆柱 Bessel/Hankel 函数。
定义

    F(nu,r)=Gamma(nu+1) x^(-nu) J_nu(r),
    G(nu,r)=-pi x^nu Y_nu(r)/Gamma(nu),
    K(nu,r)= i pi x^nu H_nu^(1)(r)/Gamma(nu).

## J：不需要限制虚部的直接界

若 Re nu>=0，tau=Z/|nu+1|，则

    |F-1| <= exp(tau)-1,
    |F-1+z/(nu+1)| <= tau^2 exp(tau)/2.

因此 Re nu>=0 且 |nu+1|>Z/log 2 是对所有 r in [A,B]
同时成立的 J_nu(r) 无零区域。

## Y/H：任意固定右扇区，含正整数阶

固定 T>=1，设

    C=2+T^2,
    S=max{16(1+Z), 4 exp(C/2) sqrt(1+Z), 8(C+4)}.

对所有

    s=Re nu >= S+1/2,  |Im nu| <= T s,

令 u=s-1/2。统一于全部 r in [A,B]，W=G 或 K 都满足

    |W-1| <= E1(u):=4Z/u+2 exp(-u/4) < 1/2,
    |W-1-z/(nu-1)| <= E2(u):=3Z^2/u^2+2 exp(-u/4).

尤其 Y_nu(r)、H_nu^(1)(r) 均无零。E2=O(s^(-2))，常数只依 B,T。
取 T=max{1,tan theta} 即覆盖每个固定 |arg nu|<=theta<pi/2；
没有把 theta=pi/2 或整个右半平面纳入结论。

具体地，对任意 0<A<=r<=8，可取 T=sqrt(3)、S=272。因此

    Re nu >= 545/2,  |Im nu| <= sqrt(3) Re nu

同时给出三个函数的无零与上述余项，覆盖 arg nu=+/-pi/3。
这是 r<=8 的基础陈述；应用到指定 a,b 时仍须使用实际已证的 b<8。

## 两半径商

在同一扇区、A<=r1<=r2<=B，对 Q=Y 或 H^(1)，

    Q_nu(r2)/Q_nu(r1)
       =(r1/r2)^nu [1+(r2^2-r1^2)/(4(nu-1))+R],

其中 d=Z/(s-1)，

    |R| <= 4 E2(u)+2d[d+E2(u)].

定义球函数 q_lambda(r)=sqrt(pi/(2r)) Q_(lambda+1/2)(r) 后，
同一商前因子为 (r1/r2)^(lambda+1)，修正分母为 4(lambda-1/2)。
这里不声称任何复阶共轭操作、强迫递推的解或插值唯一性。

## 更宽断言的反例

固定任意正整数 N 和任意 r>0，沿 nu=N+i t、t->+infinity，

    |G(nu,r)| -> infinity,  |K(nu,r)| -> infinity.

所以即使把 Re nu 的固定下界取得任意大，整个右半平面内的
G=1+O(1/|nu|) 或 K=1+O(1/|nu|) 仍是错误的。
这是对统一主项断言的反例，不是该区域实际存在零点的证明。

## 接口

首个未覆盖箭头：将实际无穷强迫系数解构造成所需复阶解析函数，
并证明其全混合余项及有符号增长估计。该箭头不是本引理假设或结论。


# Complete source statement: BESSEL_V2_STATEMENT

# V2: growing inverse-falling-factorial truncation

TERMINAL_VERDICT=CHECKPOINT
STATUS=AUDIT_FINDING_ONLY / AUTHOR_MATHEMATICAL_CANDIDATE

The complete V1 statement/proof and actual failed numerical attempt are
preserved byte-for-byte under ../v1_frozen/. This is an additional new author
claim, not an assertion that V1 already stated a growing-order theorem.
No native/helper/fresh/Lean call accompanies it.

Use all V1 definitions, in particular T>=1, Z=B^2/4, C=2+T^2,

    S=max{16(1+Z),4 exp(C/2)sqrt(1+Z),8(C+4)},
    s=Re nu>=S+1/2, |Im nu|<=T s, u=s-1/2,
    m(u)=floor(u/2), K0=exp(C)(1+Z).

For any integer 1<=q<=m(u), define the FINITE RATIONAL sum

    P_q(nu,z)=sum_(k=0)^(q-1) z^k/[k! product_(j=1)^k(nu-j)].

For either complete normalized W=G or W=K from V1, and all r in [A,B],

    |W(nu,r)-P_q(nu,z)| <= B_q(u)+L(u)+D(u),              (V2.1)

where all three terms are explicit:

    B_q(u)=exp(2Z/u)(2Z/u)^q/q!,
    L(u)=exp(4Z)(2Z/u)^m(u)/m(u)!,
    D(u)=6 pi exp[Z/(u+1)+C] u [K0/u^2]^u.

This includes integer nu. The quantifier allows q to grow with the evaluation
point, but the maximum-modulus proof holds q fixed on each disk. The full
finite sum has no poles in that disk: its only possible poles are integers
1 through q-1, far below the disk center. No coefficient-level pole estimate
is substituted for the already-cancelled W.

In particular put

    U=max{S,16,(8eZ)^2,32Z,K0}.

For u>=U and q=m(u),

    |W-P_m| <= 3 exp[-(u/2)log u].                        (V2.2)

The thresholds are deliberately conservative and depend only on B,T.
This is an inverse-falling-factorial rational expansion. It is not called an
inverse-power Gevrey theorem, and no such rearrangement is inferred.

For J an independent immediate statement holds: Re nu>=0,
tau=Z/|nu+1|, and any integer q>=1 imply

    |F(nu,r)-sum_(k<q)(-z)^k/[k!(nu+1)_k]|
        <=exp(tau) tau^q/q!.                             (V2.3)

There is no artificial fixed-q restriction in (V2.3).

The lemma is still only about Bessel functions of fixed positive argument.
No actual forced-sequence interpolation, other denominator zero exclusion,
mixed-angular continuation, actual signed-sum lower bound or QTAIL conclusion
is asserted.


# Complete source statement: HEAD_STATEMENT

# Same-forcing head influence in the actual parity recurrence

Independent author lemma, NOT_FRESH_VERIFIED. This is a conditional interface to the already supplied high-degree coefficient bounds, with a self-contained abstract proof. It is not a verifier verdict, a QTAIL decision, or a result about the original obstacle alternatives. No M97R active output is used.

## H1. Abstract one-sided supremum lemma

Fix one parity and a first tail index L. Suppose a bounded complex sequence z is defined at L-2,L,L+2,... and satisfies

    z_l = a_l z_(l-2) + b_l z_(l+2),    l=L,L+2,... .

Define A_l=sup_(k>=l,same parity)|a_k|, B_l=sup_(k>=l,same parity)|b_k|. If A_l+B_l<1 for every such l, then

    sup_(k>=l,same parity)|z_k|
        <= [A_l/(1-B_l)] |z_(l-2)|.                  (H1)

Consequently the tail is bounded by the product of these factors times |z_(L-2)|. If z_(L-2)=0, the whole tail is zero. Boundedness, the common operator, and exact equality of the tail forcing are essential assumptions.

## H2. Application to the coefficients in signed Eq (8)

Let p_j,t_j be the exact fixed coefficients of that equation, and assume its supplied high-degree modulus bounds

    |p_j| <= 4 j eps_j,
    |t_j| <= 4(j+6) eps_(j+2),       j>=128,
    eps_j = 2*8^(2j+1)/[(2j-1)!!(2j+1)!!].           (PT)

All statements in this paragraph require only (PT); they require no finite-head inverse certificate, actual-field asymptotic lower bound, or lower bound on p_j.

Let x,y be bounded on indices >=128. Suppose that, with the SAME fixed p,t and the SAME right side F_l, they satisfy

    -p_(l-2) x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)=F_l,

and the identical equation for y, for every l>=130. Write z=x-y and choose d=128 for the even parity and d=129 for the odd parity. Then for l=d+2,d+4,...,

    sup_(k>=l,same parity)|z_k|
        <= 16(l-2) eps_(l-2) |z_(l-2)|,
    |z_l| <= |z_d| product_(j=d,d+2,...,l-2) (16 j eps_j).  (H2)

In particular, for every 0<c<1/2 there is a finite constant C_c, depending on c and the two boundary differences, such that

    |z_l| <= C_c exp(-c l^2 log l),    l>=130.        (H3)

More precisely the explicit product has logarithm at most

    -(1/2) l^2 log l + O(l^2).                       (H4)

The product, rather than a fitted rate or sampled threshold, is the quantitative bound. If both z_128 and z_129 vanish, then z_l=0 for all l>=130.

For any prescribed two boundary values and any bounded common F, the normalized tail equations have one bounded solution, because their tail operator is a strict contraction. Thus differences of high tails depend linearly on the two boundary differences; for fixed forcing the family is affine with complex dimension at most two. This does not create multiple global solutions of the original fully specified system: if its complete forcing and all head equations are unchanged, its separately established global uniqueness may force z=0.

## H3. Linear angular transforms

Let z obey (H3), extend it by any finitely many low coefficients, and let |m_l|<=C D^l(l+1)^q, with fixed C,D>0 and q>=0. For every fixed nonnegative integer s, each of

    sum_l m_l z_l P_l^(s)(w),
    sum_l m_l z_l i^(-l) P_l^(s)(i w),
    sum_l m_l z_l w^l

converges locally uniformly, with every complex derivative, to an entire function of order zero in the following growth convention:

    limsup_(R->infinity) log log(max(e,M(R)))/log R = 0.

This convention includes finite polynomials and the zero function; nonpolynomiality or an exact positive growth lower bound is not asserted. For every c<1/2 their Taylor coefficients also satisfy C_c exp(-c n^2 log n) for sufficiently large n. The same conclusion holds after linear upper-tail sums with kernels bounded by C D^j(j+1)^q for j>=n.

In particular, fixed-radius Hankel transport and fixed linear radial/angular derivatives preserve this head-influence class under their stated at-most-exponential coefficient bounds. This is a LINEAR conclusion.

## Explicit exclusions

1. The actual-minus-real-radial comparison x-x0 in TAIL_COMPLETE_PROOF Proposition4 has not been proved here to satisfy a homogeneous common-operator tail equation. Its displayed residual contains all-tail terms; their form or factorial-cubed bounds alone do not prove either vanishing or nonvanishing after exact cancellation. H2 therefore does not currently justify an order-zero upgrade. The source's claimed nonzero order1/3 conclusion, if used to rule out homogeneity, is an explicit additional author-candidate dependency, not an accepted premise here.
2. A merely factorial-cubed bound on a forcing difference does not establish that it is head-only. The exact countertest in PROOF Section6 produces an order1/3 difference with such a forcing residual, even for coefficients satisfying (PT).
3. Changing a,b, q, the tail operator, or all high-degree forcing is outside H2. A finite truncation with an artificial upper boundary is not a bounded solution of the unchanged infinite-tail problem unless this is separately proved.
4. Products of an order-zero head influence with a positive-type entire factor can have positive type. No order-zero claim is made for mixed terms in the quadratic mismatch, no Borel singularity is controlled here, and no cancellation is excluded.

# Original problem, unchanged context and not an acceptance claim

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.
