# M006 — global extension notation repair and hidden common-patch source test

AUTHOR_RESEARCH. Original M004 bytes are preserved.

## Exact notation correction

In M004's source comparison, the globally defined object is sigma1=-S1q1=W1-p. Only on G1 is sigma1 the physical scattered field s1. Inside D1, sigma1=-p is a mathematical layer/zero-extension identity, not a physical continuation of s1. Replace the global symbol 's1' in that comparison by sigma1; the physical conclusion s1=0 is drawn only in G1. The source signs, outgoing argument and support conclusion are unchanged. A009/C008/B008 independently identified and reconstructed the same distinction as AUTHORS, not nonauthor reviewers.

An equivalent proof avoids a layer dependency altogether: V_A-(W1-p) is an entire homogeneous outgoing H1loc field. Complete regular/outgoing spherical uniqueness makes it zero. Its restriction to G1 compares V_A to the actual s1.

## Actual same-side hidden patch

Let P be a nonempty relatively open patch where both entire smooth walls coincide and their material sides agree. Restrict to a smaller ambient ball meeting no other sheet. Let nu be their common material-to-fluid normal. Each actual Uj has zero value on P; on the common fluid side,
  V=U1-U2, partial_nu V=q1-q2,
and on the common material side V=0. Distributionally in the ball,
  L V=(q1-q2)delta_P.
If q1-q2 were identically zero on any nonempty subpatch, choose a ball localized inside that subpatch. There L V=0 across the wall. Elliptic regularity and unique continuation from the open material side give V=0 in the ball. Thus U1=U2 in a nonempty fluid collar, and by analyticity on the actual common-fluid component J containing it. This is a derived equality on THAT J, not an inference from far fields to every hidden component.

The old C033 tangent-sheet/common-height proof now applies locally along the common wall with that known equality component J. The clopen common-patch set and entire-boundary connectedness imply D1=D2, as detailed in A004. Therefore a DISTINCT same-plane CB pair cannot have q1-q2 identically zero on any such open subpatch, including a same-side patch adjacent to a bounded hidden J. Pointwise zeros remain allowed; no quantitative lower bound follows.

This is an adaptation of the old common-patch proof. Exact C097 E explicitly assumed access to E; this source test first supplies local equality in J and repeats the complete local argument. It is not a direct application of E's printed statement to an arbitrary hidden patch.

## Opposite sides are a different interface

If nu2=-nu1 on a common open patch, there is no common fluid in that small two-sided chart. V is U1 on its own G1 side and -U2 on its own G2 side. With a fixed normal into G1, the derivative jump is still q1-q2. Conditional equality of those densities would remove L V locally, but would NOT supply an open zero set for V: the two sides carry their actual nontrivial fields. Thus the preceding zero-extension continuation argument has no starting zero side. We make no assertion that such cancellation is actually realized by a same-data pair, and no claim ruling it out solely from the printed support theorem.

## Scope of this improvement

The candidate refinement is whole-wall non-silence, hidden same-side relative-source non-silence, and connected closed support. It provides no new state, source-range incompatibility, geometric uniqueness region, connected interior, positive-width bridge or legal regrouping. C007 and M003 explicitly leave a connected, nonzero compact defect compatible with all paid norm/Green identities.

