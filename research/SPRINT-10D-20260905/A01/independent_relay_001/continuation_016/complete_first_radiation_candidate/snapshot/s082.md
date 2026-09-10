# A sharper error for the unchanged local path approximants

# lemma path:layerwise-bound

## statement

Under the actual recurrence and PT estimates reconstructed in AUDIT.md, let l>=260 and m=floor(l/4). The prescribed path expression P_m(l), with exactly the same coefficients, forcing and depth as the root, satisfies
|x_l-P_m(l)| <= B prod_{s=0}^{m-1} eta(l-2s),
eta(j)=16(j+6)eps_{j-2}, B=sup_{j>=128}|x_j|.
For every 0<d<3/8 there is a finite C_d, independent of l and of the outer output index N, such that
|x_l-P_m(l)| <= C_d exp(-d l^2 log l).

## proof

The PT bounds give |D_j-1|<1/2 for j>=130 and
|p_{j-2}/D_j|+|t_j/D_j|<=eta(j).
The explicit ratio eps_{j+1}/eps_j<1/1000 shows eta(j) decreases on j>=130.

At path depth s the current index is at least l-2s. Consequently the sum of the absolute extension weights at that layer is at most eta(l-2s), times the existing total absolute path weight. Induction and the bounded endpoints give the product bound. This is stronger than applying the worst final-layer bound at every layer. No all-down-path domination of signed weights is assumed; only their total absolute weight is estimated.

The elementary estimate eps_k<=16*64^k/(k!)^2 and
log(k!)>=k log k-k give
log eta(j)<=-2(j-2)log(j-2)+O(j+log j).
Here every j=l-2s lies between l/2+O(1) and l. Write
log(j-2)=log l+log((j-2)/l).
The second logarithm is uniformly bounded on this range, so its summed contribution is O(l^2). Exactly,
sum_{s=0}^{m-1}(l-2s-2)=m(l-m-1)=3l^2/16+O(l).
Therefore
log prod_{s=0}^{m-1}eta(l-2s)
<=-(3/8)l^2 log l+O(l^2).
The strict slack 3/8-d absorbs the O(l^2) term for large l, and a finite increase of C_d handles the remaining indices. The constant includes B; if B=0 the error is identically zero.

# theorem path:improved-complete-transfer

## statement

For the SAME x^[N,delta] and Psi^[N,delta] as the root, for every fixed delta>0 and every 0<kappa<delta^2/8,
||Psi^0-Psi^[N,delta]||_{b+1/N}
<=C_{delta,kappa} exp(-kappa N^{2/3}log N)
for sufficiently large N, and
|N!k_N^central-N![w^N]Psi^[N,delta]|
<=C_{delta,kappa} b^N exp(-kappa N^{2/3}log N)
for sufficiently large even N.

## proof

The previous lemma replaces c<1/4 by d<3/8 in the actual input error while changing no sequence values. Every audited linear, angular, product and radial map is identical. The whole-degree majorant still costs only exp(4l log l+O_delta(l)), so it absorbs into any strict d-d' slack.
Choose 3kappa/delta^2<d'<d<3/8.
Then L_delta^2 log L_delta/(N^{2/3}log N)->delta^2/3 gives the norm bound after the fixed polynomial factors. Extraction and the fixed F_3 central bridge are exactly as in AUDIT.md. This proves the coefficient estimate for the complete central sum.

## Limitations and first unsupported extension

This improves an upper error bound for the actual fixed approximants. It is not a lower for their signed values and does not remove possible cancellation. It remains a fixed-delta theorem: constants and threshold can depend on delta. No moving delta, changed depth, complex contour estimate or physical alternative is asserted.

Reproducibility: the proof is elementary and uses the exact audited PT bounds. new_exact_tests.json checks the integer index-sum formula in representative residue classes; those finite tests are not premises of the all-l identity.

