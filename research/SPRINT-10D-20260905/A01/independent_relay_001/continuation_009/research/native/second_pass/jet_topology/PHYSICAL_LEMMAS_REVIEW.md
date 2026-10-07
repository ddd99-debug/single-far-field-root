# Focused review of the new physical-families packet

RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra. At the root's explicit
request, after completing the independent jet report, this role read the new
PHYSICAL_FAMILY_ATTACK.md and inspected Lemmas 4--8. This is an author-side
cross-check, not a blind or native-service verification. The original problem
remains **CHECKPOINT**.

No unsupported implication was identified in those inspected arguments.

* Lemma 4's constant is correct: half the Fourier mass in radius sqrt(2) k,
  combined with the L-infinity Fourier bound, gives
  |Omega| >= 3 pi^2/(2 sqrt(2)) k^-3.
* Lemma 5's amplitude cutoff has compact support inside the discrepancy
  component because the continuous field vanishes on its entire boundary.
  Bounded spatial gradient and the zero-set argument justify H1 convergence.
  Thus no smoothness assumption on the discrepancy boundary is inserted.
* In Lemma 7, assuming the stated C1 rational polynomial approximation, levels
  q=+/-a lie in the signed-distance collar. Their derivative along each normal
  is at least 3/4, while the C0 error locates a crossing on every normal. This
  proves unique normal graphs and excludes stray level components away from
  the collar. The cube clipping contributes no boundary faces. Ambient
  equivalence preserves exterior connectedness. Rational coefficients, rational
  a and integer cube size produce a genuinely countable set of envelope pairs;
  selecting the admissible ones needs no algorithmic membership test. Each
  fixed fiber has at most one member per pair by Lemma 6.
* In Lemma 8, the counted C are full nodal components of Re U_D, not connected
  pieces produced by cutting a nodal set with the ball. Since these full
  components are bounded, the same cutoff gives their spectral volume lower
  bounds. A component meeting the open shell E minus closure(D) cannot leave
  E without crossing a point of its zero boundary in G_D. Thus its whole
  component is selected. Nonzero points are dense in the open shell, and
  regular openness of E recovers E from D and those selected components.
  This proves the stated finite subset bound. The argument depends essentially
  on D being contained in E.

The cited polynomial-approximation paper was not independently reread during
this bounded review, and this role did not verify the shape derivative source
for Lemmas 1--2. No conclusion about two arbitrary nonnested fiber members or
the full uniqueness alternative follows from this review.
