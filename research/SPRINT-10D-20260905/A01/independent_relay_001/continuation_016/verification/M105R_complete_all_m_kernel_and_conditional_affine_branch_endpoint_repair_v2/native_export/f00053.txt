# Complete endpoint repair for the unchanged all-m theorem

AUTHOR REPAIR, not a fresh verifier verdict. The original M105 submission and its actual wrong / one critical error / zero gaps result remain preserved. Its report is provenance, not a mathematical premise. This supplement proves the correction directly.

For integers j>=m>=0 define

    kappa_j^(m)=(j-m)(j-m-1)/[2(m+1)(2j+1)].          (R1)

The globally correct inequality is

    0<=kappa_j^(m)<=j(j-1)/[2(2j+1)]<=j/4.           (R2)

The final comparison is strict for every j>=1. At j=m=0 all three quantities in (R2) are zero. This covers every permitted index, without excluding an endpoint from the theorem.

Proof. Put h=j-m in {0,...,j}. For integer h the product h(h-1) is nonnegative, including h=0 and h=1. It is at most j(j-1): the function n(n-1) is nondecreasing on the nonnegative integers, with equal values at0 and1. Since m+1>=1 and 2j+1>0,

    0<=h(h-1)/[2(m+1)(2j+1)]<=j(j-1)/[2(2j+1)].

Finally the difference between the last target bound and this upper bound is exactly

    j/4-j(j-1)/[2(2j+1)]=3j/[4(2j+1)].              (R3)

It is zero for j=0 and positive for j>=1. If j=0, the allowed range forces m=0. Thus (R2) and its complete strictness/equality assertion are proved.

At the zero-numerator cases j=m and j=m+1, kappa itself equals zero. For j=m>=1 its comparison with j/4 is strict; for j=m=0 it is equality; for j=m+1 it is always strict because j>=1. Accordingly the sentence immediately following equation(11) of the original proof is replaced, not merely the printed sign. The full corrected PROOF includes (R2)--(R3)'s reasoning at the point of use.

The subsequent radial estimates apply this bound only for j>=128. Hence there the strict comparison remains available, and the original conclusions

    |p_j^(m)|<=4j E_j,
    |t_j^(m)|<=4(j+6)E_(j+2)

are unchanged. The finite heads use the exact formula (R1), so none of their coefficients or interval inequalities changes. The separate monotonicity difference in the order parameter, the equalities kappa_m=kappa_(m+1)=0, the complete Fourier kernel classification and the eta-squared source formula are not modified. This correction establishes the same full theorem at all its original indices; it neither narrows the theorem nor adds a hypothesis.

The complete STATEMENT is copied byte for byte from the submitted public author candidate. All original finite code and all seven reports are also copied byte for byte and source-bound; no arithmetic has been rerun in this repair task. ADVERSE_CHECKS retains its original17 items and appends an explicit endpoint check. The original proof, adverse text, pre-terminal endpoint note and exact differences are preserved separately.

The corrected all-m inverse/kernel and exact QTAIL-invariance claims remain candidates for a new complete fresh review. Actual selected QTAIL failure is still only the explicit hypothesis of the final branch corollary. No M104 outcome, original fixed-plane uniqueness theorem, physical counterpair, or new acceptance is inferred here.
