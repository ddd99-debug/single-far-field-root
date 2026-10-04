# Exact outgoing sharpness and the nearest full prior

AUTHOR_RESEARCH, Attack-prior, C109. No nonauthor acceptance is asserted.

## A. A genuine physical test fixes both the critical width and the inverse order

Take Phi(w)=B w, B>0, fixed k>0 and 0<Q<1. These are concentric spheres of radii BQ and B. In the prescribed regular gauge the actual normalized outgoing transfer is diagonal:

    K_l=Q^(-l-1/2) h_l(kB)/h_l(kBQ).

Every finite harmonic input is the trace of its unique actual outgoing Helmholtz solution on the entire exterior of the inner sphere. This is an all-input operator test, not an original-p double-zero construction. No arbitrarily assigned radial Riccati solution is used.

Here is a complete exact high-degree calculation, including its convergence justification. Set d_l=(2l-1)!! and

    h_l(z)=-i d_l z^(-l-1) z_l(z),
    z_l(z)=exp(iz) sum_(j=0)^l alpha_(l,j)(-iz)^j/j!,
    alpha_(l,j)=product_(q=0)^(j-1) 2(l-q)/(2l-q).

These follow by reversing the finite outgoing spherical Hankel polynomial. Extend alpha_(l,j)=0 for j>l. For fixed j,

    l(1-alpha_(l,j)) -> j(j-1)/4.

Indeed each factor is 1-q/(2l-q), and multiplying finitely many factors gives the limit. For j<=l, the product inequality 1-product(1-u_q)<=sum u_q gives

    0<=l(1-alpha_(l,j))<=sum_(q<j) q<=j^2.

For j>l the same upper bound follows from l<j. The summable majorant j^2 Z^j/j! on every complex disk |z|<=Z therefore permits dominated convergence of the COMPLETE exponential series. Consequently

    l(z_l(z)-1) -> -exp(iz)/4 sum_j j(j-1)(-iz)^j/j! = z^2/4,

uniformly on compact complex disks. Thus, with the original fixed k,B,Q,

    K_l=sqrt(Q) [1 + k^2 B^2(1-Q^2)/(4l) + o(1/l)].

The real positive-axis h_l have no zeros: their Wronskian satisfies r^2 Im(conj(h_l)h_l')=1, which a zero would contradict. Their finite initial ratios therefore cause no inverse singularity. The formula implies

    (K_l)^(-1)=Q^(-1/2)[1-k^2 B^2(1-Q^2)/(4l)+o(1/l)].

The coefficient is NONZERO for k>0 and Q<1. Both forward and inverse scalar remainders gain precisely one polynomial order: they are bounded A_sigma^p -> A_sigma^(p+1), while a gain of 1+epsilon for any epsilon>0 is impossible. A normalized single harmonic tests this by multiplying the nonzero asymptotic by (l+1)^(1+epsilon). This proves that a general claimed two-order remainder is already false in a legal physical geometry. It supports the lead's proposed one-order conclusion and fixes its sharp scope.

The same ratio h_l(kB)/h_l(kBQ)=Q^(l+1)(1+o(1)) gives the exact critical angular gain D=log(1/Q). With any strictly smaller gain the transfer is compact, with any strictly larger gain it is unbounded on the weighted single-harmonic sequence, and at D it is an isomorphism. Thus subcritical regularity alone cannot substitute for the exact C1 width in a subsequent normalized inverse argument.

## B. Earlier non-small physical inverse already exists with a different certification burden

The complete C037 A proof is staged as inputs/c107/corpus_text/1c2a7b3f76f9db7ebae46a7612f3db2cd6011840.txt. The BLOB_INDEX identifies commit ec9e31a37ca6b0828bf0b77c3e1655e1c89e9a47, original path continuation_037/native_phase_023/A.md, SHA256 a42d425e9fc44999c5f08afa54e8d3d05a84f33905397581cf89e4d00df249c3. Actual hash matches; all 170 lines, including all six sections, were read. It is author evidence, not an inherited verdict.

This prior already proves the gauge, real collar correction, actual outgoing inverse, and non-small increasing-width Fredholm/isomorphism mechanism. Its additional requirement is a complex-rotation variational certificate at an outer width H_old strictly above T=sigma+log(1/Q). The proof interpolates a real order-zero DtN difference with an analytic order-one bound, leaving beta=1-T/H_old>0 of compact gain. Some positive H_old exists locally, but the proof explicitly does not prove H_old>T for an arbitrary fixed shell.

Therefore neither “non-small outgoing isomorphism” nor physical injectivity alone is a new C109 contribution. The lens route has a distinct prospective contribution only if its far-real-level/geometric hypotheses yield the exact tent bound without the complex-rotated exterior inverse certificate, and yield the full one-order remainder. It trades a certification burden for a farther actual fluid surface and wider global meridian domain. It has not been shown to cover every geometry admitted by the older theorem, or conversely. The classes must not be declared ordered without proof.

## C. Moving widths are a different, actual but auxiliary, obstruction

The index also locates the complete 285-line J14 moving-width proof at inputs/c107/corpus_text/581590388b33f6ff83e74c2655da0d5f41d08e81.txt, SHA256 af58064d348cfbfe09f37e1e4816c651565d0ab8b8b5491c481330058f0e1244. The exact BLOB_INDEX gives minimal locatable commit 2d302df43d5a094ed948416cc5b43ecae66d6dc1 and pre_C106_reachable=false; it is not counted as a reachable C106 predecessor. Full proof was read, and its actual hash matches.

It constructs actual outgoing monopole perturbations of an auxiliary degree-zero/degree-three incidence. Its real-root candidate spheres move together, so D_delta=log((b+delta)/(a+delta)) changes. A frozen exponential gain fails on one side by unboundedness and on the other by compactness. The imaginary residuals generally do not vanish, and its incidence is not p. Its conclusion does not refute a fixed-geometry exact lens estimate, nor does it justify retaining one fixed Q weight along an unknown moving-geometry state branch. The latter issue must be handled explicitly by geometry-dependent spaces or a demonstrated equivalent reformulation.

## Dependencies, limitations and reproduction

Part A uses the elementary exact spherical Hankel polynomial and Wronskian, with all asymptotic reasoning supplied above. The same radial identities are proved in the full C037 and J14 texts; no numerical certificate is imported. Parts B and C compare exact read proofs rather than their verdicts. No search hit is proof evidence by itself.

Reproduce Part A by finite polynomial reversal, the elementary product inequality, and dominated convergence of the displayed exponential series. No executable mathematics, floats, truncation experiment or model test was run. This file does not establish the full lens theorem, a reflected real-wall inverse, the allowed zero-control core, or a larger actual C105 state region. Those remain separate arrows.
