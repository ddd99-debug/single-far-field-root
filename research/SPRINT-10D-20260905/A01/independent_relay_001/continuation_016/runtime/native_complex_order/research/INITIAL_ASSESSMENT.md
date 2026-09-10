# Initial assessment — saved before matching-reference access

Problem: relay001/continuation_016_complex_order
RH_MODE: RETHLAS_ONLY. Visibility: original task, native AGENTS.md, local skill instructions and this lane's fresh work; matching references have NOT yet been opened. One lead; no helpers, other models, or verifier. Required configured model gpt-6-astra/ultra; effective backend identity UNVERIFIED.

## Original alternatives and exact quantifiers
A asks injectivity for every bounded open smooth obstacle with connected exterior at the one already fixed positive k and direction d, using the full complex far field of the coefficient-one incident plane wave. Boundary and obstacle may be disconnected. B asks one pair of distinct such obstacles at those same k,d with exactly equal far fields. Neither a class-restricted uniqueness statement nor an asymptotic/numerical pair suffices.

## Immediate assessment from the original statement alone
Subtracting two physical total fields cancels the prescribed incident field on the common exterior. The difference is an outgoing homogeneous Helmholtz field with zero far field under data equality. The usual Rellich/unique-continuation route would imply equal fields in the unbounded common component, but this is currently a prospective external dependency, not yet source-checked or used as a proved premise. Even if established it does not identify the two boundaries: the key geometric question is whether one such complex total field can support two admissible zero-boundary obstacle realizations. Real and imaginary parts must vanish on the same surface, so solving one real nodal equation or using an arbitrary incident wave cannot substitute.

Three genuinely different mechanisms worth distinguishing: (1) prove that the shared physical field cannot have two admissible enclosing zero surfaces; (2) explicitly construct such a field and two surfaces while proving the incident-plus-outgoing decomposition and coefficient-one normalization; (3) prove a route-specific analytic obstruction in an exact scattering/spectral identity, then prove its relation to (1) or (2). The assigned central signed sum, as yet unread, belongs only to route (3) until all source definitions and bridges are checked. I will pursue the assigned analytic route without importing acceptance.

## Concrete first counterattack
Before accepting a critical claim 'small pointwise remainder implies small signed sum', compare its error after the absolute binomial norm with the cancellation scale. For an illustrative auxiliary functional T_n f = sum_j (-1)^j binom(n,j) f(j/n), T_n 1=0 but unrestricted pointwise errors bounded by epsilon can have |T_n e|=2^n epsilon by choosing e(j/n)=epsilon(-1)^j. Thus arbitrary fixed algebraic-order control is insufficient for an exponentially cancelling transform. This is an exact adverse example for a generic implication, not an assertion about the unread actual sum. A complex-order or growing-order mechanism must constrain the remainder analytically across the whole contour/saddle range, including endpoints and singularities, before interchanging truncation and summation.

## Proposed scrutiny and scope
Read the actual signed-sum definitions and selected proofs only after this file and native assessment memory are saved. Derive an exact complex-degree interpolation or growing-order expansion of the actual object; locate poles/branch points and test whether the claimed uniform region crosses them. Check mode normalization, range of indices, saddle branches, zeros versus poles, and whether an exponentially small discarded component becomes decisive after cancellation. Exact or arbitrary-precision tests will be diagnostic unless separately justified as exact computations/certificates. No inherited acceptance, final verification, or physical endpoint is claimed.

First open arrow at this pre-reference stage: a proved uniform analytic/growing-order remainder for the actual signed sum => a justified quantitative signed-sum conclusion on its original index range. Its definition and the relation to A/B remain to be read and checked.

