# Author scope review, not independent verification

CHECKPOINT. This document records the author's checks and limitations; it
does not replace the root's independent verification or nonauthor audit.

The original fixed k,d, coefficient-one, arbitrary smooth obstacle
statement is preserved in the final target section of blueprint.md.
The work changed neither incident field nor hypotheses and makes no
physical endpoint claim.

The main new exact identities were checked in two forms: direct rational
complex-polynomial multiplication versus the rotated product; and spectral
polynomial multiplier application versus its divided-difference and
central/overflow expansions. These tests cover algebra, not the infinite
asymptotics. The latter are proved by explicit summable majorants in
PROOF.md (18),(28),(34).

The crucial indexing checks are:

- S_l' has eigenvalue l(l+1) and monomial degree l-1. This gives the
  nodes lambda_(n+1), lambda_(n+3), ... in the Taylor coefficient formula.
- The internal coefficient ratio is (n+1/2)_s/s!, not a discarded leading
  Legendre monomial. Low Taylor coefficients include higher input degrees.
- In the product reindexing q=n+2-m, so the radial amplitude factor is
  Q_m Q_q/Q_(n+1) asymptotic to alpha^2, not to one.
- The transformed J convention is the negative of the prior H convention;
  therefore Proposition 6 has -Lambda/m.
- The all-j inner correction is bounded before signed m summation. This
  does not give a relative error estimate for the signed sum.
- The overflow bound (27) controls an entire function of order <=1/3,
  not merely a finite collection of coefficients. It is harmless for a
  positive-exponential-type test, but remains part of any positive QTAIL
  proof obligation.

New finite radial denominator evidence is supplied rather than assuming
y_l(a)!=0 in low degrees. The annular continuation uses actual radial
series and analytic bounds; the root-specialized numerical Bessel routine
was never used at an interior radius.

Neither positive exponential type nor its failure has been proved. The
Borel continuation in the suggested next approach is an unproved
requirement, not an imported theorem. Large finite values and agreement
between cutoffs do not fill this gap. The w=20 cutoff sign failure is
preserved and explicitly reported.

Exactly one first open arrow is carried forward: PROOF.md (35), positive
exponential type of the exact central signed transform. No solver result,
formal proof, independent verification JSON or terminal original-target
success is claimed.
