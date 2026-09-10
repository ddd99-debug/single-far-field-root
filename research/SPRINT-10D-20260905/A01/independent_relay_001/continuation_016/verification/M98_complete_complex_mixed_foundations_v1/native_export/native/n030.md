# Complete proof: head-only propagation and its exact limits

This proof uses ordinary complex modulus, not a componentwise rectangle norm. The abstract part is unconditional. The application to the specific candidate is conditional on the stated (PT) estimates and on identifying two sequences with the SAME tail operator and forcing. The original sources are byte-bound in SOURCE_BINDING.json. There is no reliance on an upstream PASS or on the unfinished M97R review.

## 1. The tail maximum argument, without assuming a maximum is attained

Work in one parity. For l>=L define

    M_l = sup_(k>=l,same parity)|z_k|.

All M_l are finite because z is bounded. We have the exact identity

    M_(l-2) = max(|z_(l-2)|, M_l).

For every k>=l in this parity the recurrence and the definitions of A_l,B_l imply

    |z_k| <= A_l M_(l-2) + B_l M_l.

Taking a supremum is legitimate even if no index attains it. Hence

    (1-B_l)M_l <= A_l max(|z_(l-2)|,M_l).

Set r_l=A_l/(1-B_l). The assumption A_l+B_l<1 implies 0<=r_l<1. If M_l>|z_(l-2)|, the displayed inequality gives M_l<=r_l M_l, impossible for positive finite M_l. Therefore M_l<=|z_(l-2)| and substitution gives M_l<=r_l |z_(l-2)|. This proves H1, including the zero-boundary case. Iteration uses |z_(l-2)|<=M_(l-2) and gives the stated product. There is no convergence-of-z premise besides boundedness and no positivity assumption on the complex coefficients or sequence.

The term involving the forward neighbor must be absorbed through 1-B_l. Dropping it or treating a forward recurrence as a stable initial-value recursion would not prove this result.

## 2. Fully elementary smallness of the displayed epsilon sequence

For integer j>=1,

    (2j-1)!! >= j!,    (2j+1)!! >= j!,
    eps_j <= 16*64^j/(j!)^2,
    eps_(j+1)/eps_j = 64/[(2j+1)(2j+3)].             (2.1)

The factorial comparisons are termwise: 2v-1>=v. For j>=128, the last ratio is at most64/(257*259)<1/1000, because64000<66563.

A transparent non-numerical bound suffices at the starting degree. Split the factors of128! into the blocks 2^m+1,...,2^(m+1), m=0,...,6. Each block contains2^m factors at least2^m. Thus

    128! >= 2^(sum_(m=0)^6 m*2^m) = 2^642,
    eps_128 <= 16*64^128 / 2^1284 = 2^-512.          (2.2)

These inequalities are proved here, not imported from a stored certificate. In particular no interval root calculation or finite matrix inverse is used to establish the abstract tail contraction.

The sequences j eps_j and (j+8)eps_(j+2) decrease for j>=128. For example the ratio of their polynomial factors at consecutive degrees is less than2, while the epsilon ratio is less than1/1000. This also proves that every same-parity upper envelope below is bounded by its first displayed term.

## 3. Normalize signed Eq (8) and verify every constant

Subtract the two equations with identical F_l and set

    D_l = 1-t_(l-2)+p_l.

This D_l denotes the diagonal entry only; it is not the candidate's radial determinant or its d_j. For l>=130, (PT) gives

    |D_l-1| <= (8l+16)eps_l.                         (3.1)

Indeed |t_(l-2)|<=4(l+4)eps_l and |p_l|<=4l eps_l. The right side decreases from l=130, and is at most1056 eps_128<2^11*2^-512<1/2. Consequently |D_l|>1/2. Division yields

    z_l = a_l z_(l-2) + b_l z_(l+2),
    a_l=p_(l-2)/D_l,     b_l=-t_l/D_l,
    |a_l|<=8(l-2)eps_(l-2),
    |b_l|<=8(l+6)eps_(l+2).                          (3.2)

By Section2 these right sides decrease. Thus the same-parity envelopes satisfy

    A_l<=8(l-2)eps_(l-2),
    B_l<=8(l+6)eps_(l+2).

At the common starting lower degree130, A_l+B_l is at most

    (8*128+8*136)eps_128 =2112 eps_128 < 2^-500.

The estimate also covers the odd sector starting131 and every later degree. It follows that B_l<1/2 and A_l+B_l<1. H1 now gives

    M_l <= A_l/(1-B_l)|z_(l-2)|
         <=16(l-2)eps_(l-2)|z_(l-2)|,

proving the exact H2 product for d=128 or129. All index shifts in this calculation are essential: the first lower coupling uses p_128, whereas the first upper coupling uses t_130.

For existence with fixed boundary values, divide the common equation by D_l and write the unknown tail as u=K u+g on the Banach space of bounded complex sequences with l>=130. At l=130,131 insert the prescribed values at128,129 into g. Elsewhere both neighboring unknowns are tail variables. By (3.2), ||K||<=2^-500<1. If F is bounded, then g is bounded because |D_l|>1/2. The series sum_(m>=0)K^m g converges in sup norm; multiplication by I-K telescopes to g, proving existence. If two bounded tails solve the equation, their difference w=K w gives ||w||<=||K|| ||w|| and w=0. The solution is linear in the full load g. Holding F fixed, its dependence on the two head boundary values is affine, and differences depend linearly on their boundary differences. This is a statement about the tail boundary problem, not additional solutions of a globally fixed invertible system.

## 4. Convert the exact product into a quadratic logarithmic exponent

If the relevant head difference vanishes, H2 gives a zero tail and the conclusion is immediate. Otherwise take logarithms of the upper product. From (2.1) and the integral lower bound log(j!)>=j log j-j,

    log(16 j eps_j)
      <= -2 j log j + (log64+2)j + log j + log256.    (4.1)

For fixed d=128 or129 and l=d+2N, elementary integral comparison for the increasing function x log x gives

    sum_(j=d,d+2,...,l-2) j log j
       = (l^2/4)log l + O(l^2),
    sum j = O(l^2),       sum log j = O(l log l).      (4.2)

For clarity, integrate x log x over consecutive intervals of length2 immediately before and after the listed indices. This sandwiches the sum between one half of two integrals whose endpoints differ by2. The antiderivative is (x^2/2)log x-x^2/4. The endpoint shift costs O(l log l), and the fixed lower endpoint is a constant. This proves (4.2), with no asymptotic summation theorem imported.

Summing (4.1) proves

    log product_(j=d,d+2,...,l-2)(16 j eps_j)
       <= -(l^2/2)log l + C_0 l^2                  (4.3)

for some fixed finite C_0, simultaneously for both parities. No unspecified quantity depending on the unknown solution enters C_0; only the fixed starting indices and explicit epsilon majorant enter it. The factor |z_d| is the sole solution-dependent factor in H2. For any c<1/2, eventually C_0< (1/2-c)log l; enlarge C_c to cover finitely many remaining l. This proves H3-H4.

No positive lower bound for z_l, nonzero tail, or sharp actual asymptotic equivalence is claimed. An upper bound does not become an equality by this argument.

## 5. Entire Legendre and Taylor transforms, including lower angular monomials

First prove an elementary uniform polynomial bound. The Legendre recurrence gives

    |P_l(w)| <= (2|w|+1)^l.                          (5.1)

To check the induction, put K=2|w|+1. The recurrence bounds the next term by [2|w|K+1]K^(l-2), and 2|w|K+1<=K^2. The initial cases P_0=1,P_1=w satisfy the bound. A unit-radius Cauchy estimate then gives, for every fixed s>=0,

    |P_l^(s)(w)| <= s!(2|w|+3)^l.                   (5.2)

Rotation by i and multiplication by a unit complex phase do not change these estimates.

The quadratic-logarithmic decay implies, for every integer N>=1 and every fixed D,q, a bound

    |m_l z_l| <= C_N/(l!)^N                         (5.3)

after including the finite head in C_N. Indeed N log(l!)+l log D+q log(l+1) grows like O(l log l), dominated by c l^2 log l. Thus (5.2) proves absolute local uniform convergence, and the same estimate for s plus any fixed derivative proves termwise differentiation.

For t>=0 and integer N, expand [exp(t^(1/N))]^N. Its nonnegative terms with all N indices equal yield

    sum_(l>=0) t^l/(l!)^N <= exp(N t^(1/N)).         (5.4)

Equations (5.2)-(5.4) imply M(R)<=C_N s! exp[N(2R+3)^(1/N)] for each N. Hence the growth order is at most1/N for every N, and is zero in the convention in H3. The corresponding ordinary Taylor series has the same conclusion using t=R. Finite polynomials do not alter it.

This proof retains every lower Legendre monomial. For a stronger coefficient statement, Cauchy's inequality on |w|=1 applied to (5.2) gives

    |[w^n]P_l^(s)(w)| <= s!5^l,

and the coefficient is zero when l<n+s. For any c<c_1<1/2, combine H3 with the exponential multiplier and sum over l>=n+s. The positive majorant C exp(-c_1 l^2 log l) eventually has successive-term ratio below1/2, so its whole tail is at most twice its first term. Absorbing the factor5^l and finite constants into the slack c_1-c yields the stated C_c exp(-c n^2 log n) Taylor bound. The same proof applies to the rotated basis.

More generally, if |K_(n,j)|<=C D^j(j+1)^q for j>=n, the sum sum_(j>=n)K_(n,j)z_j satisfies the same Gaussian-logarithmic class. This follows from exactly the same positive majorant; it does not assume cancellations in a parity sum.

For a fixed compact annulus0<r0<=r<=r1, the supplied Hankel upper/lower bounds give

    |h_l(r)/h_l(a)| <= C(r0,r1)(a/r0)^(l+1).

Thus linear radial transport fits (5.3). Fixed radial derivatives add at most polynomial factors: use h_l'=l h_l/r-h_(l+1), with B_(l+1)/B_l=2l+1, and iterate or use the radial ODE. The same reasoning shows h_l'(r)/h_l(r)=O(l+1) for fixed positive r. Linear commutator coefficients formed from polynomial factors and upper parity tails therefore preserve the class WHEN their exact linear formula applies with the common high-degree incident terms canceling. This conditional linear statement does not assume that arbitrary altered head data satisfy all original low wall equations.

## 6. Countertests and the first place a misuse would occur

### 6.1 An all-tail factorial-cubed residual is not head influence

Keep any coefficients satisfying (PT), including the candidate coefficients if that bound is accepted. On high indices set

    v_l=1/(l!)^3,      y_l=0,
    r_l=-p_(l-2)v_(l-2)+(1-t_(l-2)+p_l)v_l+t_l v_(l+2).

Then v,y are bounded, but their right sides differ by the EXACT r_l. Division by v_l gives

    r_l/v_l = 1-t_(l-2)+p_l
      -p_(l-2)[l(l-1)]^3
      +t_l/[(l+1)(l+2)]^3  -> 1.                   (6.1)

All error terms tend to zero by (PT) and (2.1). Thus r_l is eventually nonzero and of factorial-cubed size; it is not finitely supported. The difference v_l does NOT obey H3, since -3 log(l!) is asymptotic to -3l log l, much larger than -c l^2 log l.

The ordinary entire function sum v_l w^l has order exactly1/3. Upper order follows from (5.4) with N=3. For a lower bound on the positive axis choose n=floor((R/8)^(1/3)); n!<=n^n gives R^n/(n!)^3>=8^n, and hence log M(R)>=c R^(1/3) for large R. The rotated Legendre transform sum v_l i^(-l)P_l(iw) likewise has order1/3. Indeed S_l=i^(-l)P_l(iw) obeys l S_l=(2l-1)w S_(l-1)+(l-1)S_(l-2), with S_0=1,S_1=w. Its coefficients are nonnegative, and its leading coefficient is (2l-1)!!/l!>=1. These facts supply the same lower bound, while (5.1) supplies the upper bound. This is an exact abstract forcing-difference countertest, not a physical counterpair.

### 6.2 Boundedness cannot be discarded

On one reindexed parity n=0,1,..., take a_n=0 and b_n=exp(-(n+1)^2). The homogeneous recurrence z_n=b_n z_(n+1) has the unbounded solution

    z_n=exp(sum_(j=1)^n j^2).

Its coefficients are arbitrarily small at high n, yet the sequence grows. H1 does not apply because its finite supremum premise fails. This is why an arbitrary forward recurrence initialization is not a substitute for the bounded tail boundary problem.

### 6.3 Forward contraction is a real premise

If a_n>0 tends rapidly to zero but b_n=1-a_n, then z_n=1 is a bounded homogeneous solution with no decay. Here A_n+B_n is not strictly below1; the forward term cannot be dropped. The actual (PT) bounds do imply the required strict contraction, as Section3 proves.

### 6.4 The actual x-x0 remainder is outside the theorem

In TAIL_COMPLETE_PROOF Proposition4, x0 uses Q_j=y_j(b)/y_j(a) in place of q_j=h_j(b)/h_j(a), and x0_l=f0_(l-2)-f0_l. The exact subtraction displayed there is

    x_l-x0_l=(f_(l-2)-f0_(l-2))-(f_l-f0_l)
       +p_(l-2)x_(l-2)+(t_(l-2)-p_l)x_l-t_l x_(l+2).

The formula contains terms indexed throughout the tail. Their presence alone does NOT prove that their sum is nonzero, or that exact cancellation cannot make the comparison solve the same tail equation. To state the exact required interface, let A be the original left-side operator and F_l=f_(l-2)-f_l. Then R=x-x0 satisfies A R=eta, where, for sufficiently large l,

    eta_l = F_l-(A x0)_l
      = (f_(l-2)-f0_(l-2))-(f_l-f0_l)
        +p_(l-2)x0_(l-2)+(t_(l-2)-p_l)x0_l-t_l x0_(l+2).  (6.2)

To apply H2 to R, one must prove eta_l=0 for EVERY sufficiently large l, along with the stated boundedness. This identity has not been established here. A bound abs(eta_l)<=C K^l/(l!)^3 would not establish it, as the fully proved countertest6.1 demonstrates. Conversely the form of(6.2) alone does not establish eta_l!=0; no such conclusion is used.

The upstream Proposition4 proposes a nonzero radiation remainder of exact order1/3. If that full lower-bound claim were accepted as a separate additional hypothesis, it would be incompatible with H3 for R and would exclude a homogeneous common-forcing tail. That is a conditional implication only. This package neither freshly verifies that upstream claim nor uses it as an accepted premise. The present applicability conclusion is strictly that the same-forcing condition for the actual comparison is UNESTABLISHED, so the head-influence lemma cannot currently be applied to it.

Changing only finitely many coefficients of x0 BY DEFINITION produces a polynomial change of its transform; that is an elementary finite-support fact. It is distinct from changing head data and then resolving the SAME infinite recurrence. H2 addresses the latter case, under its precise hypotheses.

### 6.5 Nonlinear products and cutoffs remain open

The order-zero function H(w)=1 multiplied by E(w)=exp(w) has positive exponential type1. Thus an order-zero perturbation in a linear input can create a positive-type mixed term. In the quadratic expression E*B-E B*, changing E,B creates mixed products with the unchanged full positive-type factors; H3 alone does not make these products order0 or preserve their signed indicator/cancellation structure.

Likewise a truncated numerical solution does not satisfy the unchanged forcing beyond its cutoff; padding it by zero leaves a nonzero high forcing residual. A changed upper boundary at a finite cutoff is not the half-infinite boundedness condition. A change of radii changes q,p,t and generally F in all degrees. None of these operations is silently classified as a head-only perturbation.

## 7. Precisely proved endpoint and remaining arrow

The theorem proves a linear same-forcing sensitivity bound with an explicit product and order-zero angular transforms, conditional only on the stated interface (PT) for application to the candidate. For fixed forcing the tail family has affine dimension at most two. It does not decide whether the actual nonlinear two-wall signed sum has positive exponential type, whether its mixed head terms cancel, whether a nonzero Borel singularity exists, or whether actual QTAIL holds. Those questions require an additional exact nonlinear argument. No statement here resolves either original obstacle alternative.