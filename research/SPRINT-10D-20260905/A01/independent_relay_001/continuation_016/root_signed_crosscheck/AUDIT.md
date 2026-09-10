# Bounded independent audit of the completed signed-transform proof

Status: **AUDIT_FINDING_ONLY / ROOT CANDIDATE CROSSCHECK**. No native model, helper, verifier or Lean process was launched. No original source, public packet or candidate was changed. This report is private and does not accept the entire native dependency chain or resolve the obstacle problem.

Audited final source: `.runtime/generation/results/relay001/continuation_016_signed_transform/PROOF.md`, 26,777 bytes, SHA256 `620f6d01c84b715147f086e29f41f34bc75de5e086a2249a65c163a7b0c0f934`. This equals the root-supplied preterminal hash prefix; the actual full hash was checked after the reported terminal. I do not infer an additional final-only revision that the bytes do not show. The full final proof, METHOD and necessary code were read before the independent finite check.

**Finding:** I found no false assertion or unclosed infinite-index step in Theorem 5 or Proposition 6 under Lemmas 0-3's stated input estimates. The two most important checks are (i) an explicit global proof of (28), including all factorial shifts and n=0, and (ii) an explicit summation of the full j>=1 radial correction in (34). Both close. The complete alternating sum remains expressly unestimated from below; the final text does not promote the matched summand's sign to a QTAIL conclusion.

Theorem 5 assigns order at most 1/3 to the **overflow function only**. It asserts that the central function is entire of finite exponential type and has positive type exactly when the full mismatch does. It does not assert that the central function has order at most 1/3. Any summary attributing that small-order bound to both central and overflow would be stronger than this proof and unsupported.

## 1. Scope and inherited premises

This is a line-level check of the new transforms and estimates, using the explicit factorial/cubic-factorial and uniform asymptotic premises in final Lemmas 0-1. Those premises are substantive: they refer to the selected forced infinite M02 solution, its radial derivative, its commutator, and lower/upper large-degree comparisons. I have not rerun or freshly verified the complete infinite M02 inverse, all its joining terms, all original source provenance, or the physical second-order jet derivation in the older dependencies. This limitation is not a newly discovered gap in Theorem 5 or Proposition 6.

The inspected exact interval code provides a separate finite low-y prerequisite; the unsigned asymptotic proof supplies the high-degree prerequisite. Checking saved signs and hashes is not a substitute for an independent full interval-arithmetic verification. The relevant fractional code checks performed here are explicitly listed below.

The entire input is G_r=g_r/rho, followed by t=iw and taking its even part. Thus the resulting even function encodes odd Legendre-derivative degrees, with phase i^(l-1). It is not the non-entire square-root factor rho itself. The final Lemma 2 states this convention correctly.

## 2. Exact identities and radial divided differences

Writing S_l=i^(-l)P_l(iw), the finite Rodrigues coefficients are positive and give

    [w^n]S_(n+2s)=L_n (n+1/2)_s/s!.

For example n=0,s=1 gives [1]S_2=1/2; these lower monomials matter. The s>=2 majorant used for U in Lemma 1 is also exact:

    (n+1/2)_s/(n-1/2)_(2s)
      =1/[(n-1/2)(n+s+1/2)_(s-1)] <=(n-1/2)^(-s), s>=1.

This is a uniform bound over all s, not just fixed s. For V,T the successive two-degree ratios O(n^-6) combine with the angular rising factors to give an exponential-series bound with parameter C/n^5, again uniformly over all s. These observations support the relative errors used in (11), conditional on the stated actual-sequence ratios.

The original-variable product 2 Im(conj(E)B)/A, rotated and evenized, gives the four terms in (12). The coefficient of degree n even is precisely (14); the derivative sign from evaluating F'' at -w is (-1)^(m-2)=(-1)^m. Reindexing the other cross product produces (q+2)(q+1)u_(q+2)t_(m-2), including the endpoint m=2. No m=0 or m=1 derivative term survives to create an omitted boundary term.

For radial nodes x_h=lambda_(n+2h+1),

    |x_h-x_k|=2|h-k|(2n+2h+2k+3)
                >=(4n+10)|h-k|, h!=k.

The minimum h+k for distinct nonnegative integers is one. Therefore the barycentric formula, together with |Q_l|<=M alpha^(l+1), gives exactly

    |delta_(n,j)|<=M alpha^(n+2)
                  (1+alpha^2)^j/[(4n+10)^j j!].

This also covers n=0,j=0. The denominator is not 4n+6: that would use an inadmissible h=k=0 pair. The native bound is correct.

The bidiagonal operator proof of (16) uses only finite interpolation of node values, not interpolation in complex Bessel degree. Absolute summation of (17) gives the stated entire majorant. The spectral identification can also be made explicit: an antiderivative of each Taylor polynomial has uniformly bounded lth derivative on [-1,1] by C T^(l-1)e^T; Rodrigues integration then bounds its Legendre coefficients by C(2l+1)T^(l-1)e^T/(2^l l!). These are the derivative-basis coefficients of the original polynomial. They are dominated by a common factorial sequence, so the spectral partial sums and the Taylor-defined operator have the same compact limit. No new interpolation regularity is needed.

## 3. A completely explicit proof of the global shifted bound (28)

Fix one wall and choose A>0 and B>=1 so that for every nonnegative s,

    |u_s|,|d_s|<=A B^s/s!,
    |v_s|,|t_s|<=A B^s/(s!)^3.

Such A,B are exactly the global factorial assumptions of Lemma 1, with finite head values absorbed. Set k=m+q-2>=0 and z=m(m-1), m>=2,q>=0. Dividing the absolute bound for k!J(m,q) by binom(k+2,m)/(m!)^2 gives, for its first and second products respectively,

    A^2 B^(k+2) z/[(k+1)(k+2)],
    A^2 B^(k+2) z^3/[(k+1)(k+2)].

The second expression accounts exactly for the shift (m-2)! in the cubic-factorial t coefficient and the cancellation of (q+2)(q+1) against (q+2)! in the u coefficient. There is no remaining q-dependent factorial loss. Since z<=(k+1)(k+2), their sum is at most

    A^2 B^(k+2) {1+[(k+1)(k+2)]^2}.

The elementary induction (k+1)(k+2)<=2*3^k for k>=0 yields

    1+[(k+1)(k+2)]^2<=5*9^k.

Consequently (28) holds for every permitted pair with the explicit choices

    C0=5 A^2 B^2, H=9B,
    k!|J(m,q)|<=C0 H^k binom(k+2,m)/(m!)^2.            (A)

At k=0,m=2,q=0 the factorial ratio is exactly five, so this bound includes the smallest index without an asymptotic convention.

## 4. Complete reindexing, entire convergence and overflow order

Substituting (14) into (21) yields a double sum over j>=0 and 2<=m<=n+2j+2. For a fixed m the second restriction becomes j>=max(0,ceil((m-n-2)/2)). This is exactly the lower limit in (25). The outer-wall term exists only when m<=n+2. The signs (-1)^m are unchanged. This proves the formal identities (25),(26); the following bounds justify their absolute reordering.

For overflow m>n+2, one has m>=n+3, so (m!)^-2<=((n+3)!)^-2. Using (A), sum_m binom(k+2,m)<=2^(k+2), k=n+2j, and the preceding delta bound gives

    |n! k_n^overflow|
      <= (8 C0 M alpha^2/|A_a|)
         (2H alpha)^n/((n+3)!)^2
         exp(4H^2(1+alpha^2)/(4n+10)).                 (B)

The last exponential is bounded above by exp(4H^2(1+alpha^2)/10), independent of n, including n=0. Dividing by n! and using (n+3)!>=n! proves (27), with explicit finite constants. No fixed-j or large-m cutoff is hidden in (B).

Removing the overflow restriction and using (m!)^-2<=1 gives an absolute coefficient bound C K^n/n! for the whole inner-wall transformed contribution. The outer-wall product has the same type of bound. Summing in n against |w|^n shows absolute convergence on compact sets before the n,j,m reorderings, not only at each fixed Taylor coefficient. The matched expression therefore represents the actual entire transform defined in Lemma 4.

The overflow majorant sums to

    C sum_n (K|w|)^n/(n!)^3 <= C exp(3(K|w|)^(1/3)).

The inequality follows by retaining the equal-index terms in the positive triple product of exp((K|w|)^(1/3)). It proves entire order at most 1/3. The restriction to even n only decreases this majorant. The central series is the full entire function minus this entire overflow, hence entire.

Furthermore limsup |n!k_n^overflow|^(1/n)=0. If one of the full and central coefficient sequences has strictly positive nth-root limsup, subtracting an nth-root-zero sequence cannot change that limsup: along a subsequence growing faster than any fixed smaller positive base, the error is eventually less than half the chosen term. The reverse triangle inequality gives the lower inequality; the ordinary triangle inequality gives the upper inequality. This proves the exact scope of the positive-type equivalence. It does not prove rapid QTAIL weights and does not authorize dropping the overflow from a positive-QTAIL proof.

## 5. Proposition 6: leading coefficient and all-j uniform remainder

Let q=n+2-m and assume m,q are large, m<=n/2. Then q>=n/2 and q>=m. Write W=m(m-1)v_(a,m)u_(a,q), eventually positive. The leading Taylor asymptotic follows directly from (4),(11):

    u_(a,s)=C_a beta^(s-2)(2s-1)/s! [1+O(1/s)].        (C)

The relative error in (C) is bounded uniformly for every sufficiently large integer s. Thus for all j>=0, after choosing one constant C_u,

    u_(a,q+2j)/u_(a,q)
      <=C_u beta^(2j)(1+2j/q)q!/(q+2j)!.              (D)

This is a direct comparison of the two uniformly bounded relative factors in (C), so it does not require an asymptotic expansion uniform in a growing quotient j/q. The shifted linear factor is accounted for explicitly.

For the local leading expression, (4),(11) give (30). The ratio of the leading coefficients L_(m-2)/L_m is exactly m(m-1)/[(2m-1)(2m-3)], which gives (31). The bounded O(q^-2) remainder in the U expansion suffices for its adjacent difference; no differentiability of an O-term in the index is assumed.

After dividing J by m(m-1)v_m u_q, the inner-wall derivative term has leading 2 beta^2/(a m), while d_q/u_q=O(q^-1), giving the negative first line of (32). At b the derivative term has constant -2b(1-c)/c and first correction +2b/(c m); its constant cancels that of d_q/u_q. The remaining sign is negative, giving the second line. Both errors are O(m^-2+q^-1), including the q-factor (2q+3)/(2q-1).

The radial Taylor ratios in (33) follow with uniform errors from the angular correction bounds: the v correction is O(m^-5), and the u correction is O(q^-1). Because m+q=n+2,

    alpha^((m+1)+(q+1)-(n+2))=alpha^2=c.

Therefore the j=0 matched coefficient, normalized by Q_(n+1)W, is

    -2b/(A_b m)+2 beta^2/(a A_a m)
      +O(m^-2+q^-1)
      =-Lambda/m+O(m^-2+q^-1).

This verifies the sign and the factor alpha^2; neither can be dropped.

For the full radial remainder, set s=q+2j. The inner-wall estimates give |d_s/u_s|<=C/s and (s+2)(s+1)|u_(s+2)/u_s|<=C for all s>=q. Meanwhile (31) and the inner T ratio imply

    |t_(m-2)|/[m(m-1)v_m]<=C/m.

Because s>=q>=m, both parts of J obey

    |J_a(m,q+2j)|/W<=C/m * u_(a,q+2j)/u_(a,q).         (E)

This is the needed uniform-in-j statement; it is stronger than checking each fixed j separately.

The factorial transport factor satisfies the exact product inequality

    (n+2j)!q!/[n!(q+2j)!]
      =prod_(s=1)^(2j)(n+s)/(q+s)
      <=(n/q)^(2j)<=4^j.                               (F)

Here n>=q for m>=2; the n=q case is included. For large n, Q_(n+1)>=c_Q alpha^(n+2)>0. Combining (D)-(F) with (18), the j>=1 part of (25), divided by Q_(n+1)W, is at most

    C/m sum_(j>=1) (D0/n)^j(1+2j/q)/j!,

where D0 is fixed and can be chosen proportional to beta^2(1+alpha^2). For x=D0/n the sum is exactly

    e^x-1+(2x/q)e^x <= x e^x(1+2/q)=O(1/n).           (G)

Thus the complete radial remainder is O(1/(mn)), uniformly over all j and all sufficiently large m,q in the specified range. This fits within O(m^-2+q^-1). It proves (34) independently of the rounded j<=20 experiment.

On a fixed window delta n^(1/3)<=m<=C n^(1/3), the error in (29), divided by Lambda/m, is O(m^-1+m/q)=O(n^-1/3). Positivity of Q,W,Lambda then gives negativity of each matched amplitude for sufficiently large n. It gives no sign for sum_m(-1)^m M_n(m).

## 6. The QTAIL arrow and the final-only material

Locally, the proof uses QTAIL only through its stated rapidity condition and the resulting necessary coefficient estimate (24). The exact entire-transform identity, the finite degree-126 head, and the small-order overflow do not replace QTAIL by a finite truncation. The Borel reformulation is also consistent: if B(zeta)=sum A_n/zeta^(n+1), then B(1/z)/z=sum A_n z^n. A single-valued holomorphic extension of B to every zeta!=0 is equivalent to this Taylor series being entire, since its germ is already holomorphic at z=0. It is therefore equivalent to limsup |A_n|^(1/n)=0, not evidence that the extension actually exists.

The author explicitly leaves (35), the full central signed sum's positive-type lower bound, open. Theorem 5 would transfer that lower bound to the actual mismatch, and the stated necessary QTAIL estimate would then be contradicted. No assertion of (35), no actual nonzero Borel singularity, and no physical endpoint pair is supplied. No hidden substitution of one matched term or a fixed number of Legendre/radial degrees was found in this local chain.

The final generic example also checks out: a_n=(1+(-1)^n exp(-sqrt(n)))/n! for n>=1 remains positive, has all inverse-power asymptotics of 1/n!, yet at -x its extra series has positive terms. The n=floor(x) term has logarithm x-sqrt(x)-O(log x). The choice a_0=1 is consistent with the displayed exact identity. This warning tests an inference and is not presented as a physical source.

The saved final PROOF hash is the same full 620f6d... value checked above. This audit covers the actual final Theorem5/Proposition6 and their appended warning, regardless of when those paragraphs were added. It does not assert a byte diff against an unavailable earlier snapshot.

## 7. Necessary code and actual independent diagnostic

The complete inspected code includes transform_checks.py, reduction_checks.py, transform_diagnostics.py, matched_transform_diagnostic.py, quadratic_base.py, radial_head_check.py and certify_blocks.py. Their hashes and read events are in SOURCE_RECEIPT.json. No native script was executed or output overwritten.

The exact native transform checks are algebraic tests; the large-degree transform and j<=20 matched diagnostics are rounded finite-source computations. quadratic_base.py stops elementary series at 1e-225 and roots at 1e-210, even when Decimal precision is 400-600. It sets j_1 to zero because its callers here use the defining two roots. The proof's annulus continuation is analytic; these root-only numerical routines are not used to validate arbitrary interior radii. No infinite-tail enclosure is claimed for the rounded tables, and the N=180 sign change is retained in METHOD rather than promoted as an exact sign.

The private independent exact_attack.py imports no native module. It constructs the original-variable complex source directly, rotates/evenizes it, and applies the radial multiplier by exact diagonalization in a separately constructed Legendre-derivative basis. It compares that result with the central-plus-overflow formula using barycentric divided differences. It also checks exact factorial-shift ratios, radial factorial ratios and the formal 1/m coefficient at two rational parameter choices. Those formal radii are explicitly not physical roots.

The actual run is tool chunk 749f1a, exit 0. Complete exact rational rows, including nonzero overflow examples, are saved in exact_output.json. These finite identities support bookkeeping; Sections 2-5 above carry the general uniform proofs. No code execution failure or contradictory finite case occurred. This remains a bounded root cross-check, not a fresh native mathematical acceptance.

## 8. Short unproved route record requested after the check

The root noted that the first-field error from the exact real-radial comparison is factorial-cubed, so its individual transformed series has order at most 1/3. This is stronger than an arbitrary all-orders inverse-power error. A possible future test is to derive a Borel local singularity or a growing-order Gevrey remainder for the exact comparison's Bessel quotient, then control the actual correction in the same signed transform.

No such analytic continuation or remainder theorem is proved here. In particular a small-order first-field error is not automatically small-order after multiplication by a positive-type factor: e^z times a constant already has positive type, and products with nonconstant order-1/3 entire functions can do likewise. The actual odd source is assembled from exactly such mixed products. Thus the factorial-cubed fact alone does not justify dropping the correction or asserting stability of a signed lower bound. The needed hypothesis would control the complete transformed mixed error relative to a nonzero main term on an unbounded contour or coefficient subsequence. This is only an unproved, testable route record.

## Disposition

No required mathematical repair to Theorem 5 or Proposition 6 was found in this bounded attack. For reviewability I recommend retaining the explicit distinction between central finite type and overflow order<=1/3, the complete summation (G), the original physical-source/QTAIL dependency boundary, and the fact that a matched summand sign is not a signed-sum lower bound. All original obstacle alternatives, actual QTAIL and the new central lower-bound arrow remain unresolved.
