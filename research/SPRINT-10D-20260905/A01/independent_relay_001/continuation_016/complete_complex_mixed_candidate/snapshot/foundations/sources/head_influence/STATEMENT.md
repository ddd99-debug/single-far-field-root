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