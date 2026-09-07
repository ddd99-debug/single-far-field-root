# Candidate 001 finding and complete dependency repair

Actual finding: one gap, no critical errors. Source:
feedback/candidate_001/verification.json. The rejected files are unchanged.

| Item | Effect of the finding | Repair or dependency check |
|---|---|---|
| Standalone L4 | Its original H¹₀ and continuity hypotheses did not justify pointwise boundary zero | Explicitly assume U=0 at every boundary point; the compact phase test now uses exactly that condition |
| L2 | No defect found; it separately establishes pointwise boundary zero by physical continuity and equality on Ω | Preserve that geometric argument, then prove H¹₀ by truncation; never reverse this implication |
| Physical L1–L4 conclusion | Depends on applying L4 to L2 chambers | L1 gives independence, L2 gives finite energy and explicit pointwise zero, so all repaired L4 hypotheses hold without a new obstacle assumption |
| X0 | New direct demonstration of the rejected inference | Cut off the explicit zero-ball eigenfunction near an interior nonzero point; squared gradient error is O(ε), proving H¹₀ on the punctured ball |
| L4 winding illustration | A ball at a later Bessel zero contains further zero spheres | Specify the first positive zero ball, or a shell between consecutive zeros |
| L5, L6, IC, TR | No reliance on the invalid H¹₀-to-pointwise implication | Preserve their separate UCP, ODE, Wronskian, radiation and transformation arguments; expand IC sufficiency under genuine full-exterior existence |
| GL and X4 | Later topology/gluing results were outside the older request | Include full polynomial critical-value/escape-path and entire-field gluing proofs in the new bundle |
| X5 and X6 | Later auxiliary kernel and incoming-density results were outside the older request | Include the reciprocity identity and harmonic proof of unique δ_d density; distinguish distributional incidence from L² density |
| X7 | Later heat-kernel construction was outside the older request | Include complex-neighborhood convergence, injectivity on distributions, Gram positivity and exact distributional nullspace |
| X8 | Later unitary construction was outside the older request | Include analytic exponential-kernel convergence and bounded invertibility of Q(A) on L²; extend to distributions as I+K |
| Original A/B | The finding neither proves nor refutes either alternative | Keep the physical geometric incoming-data compatibility obligation explicitly unproved |

All these statements, not just the corrected paragraph, are in the frozen
SCOPED_STATEMENT.md and SCOPED_PROOF.md submitted as candidate_002. The
new X0 is a counterexample to an inference, not a counterexample to the
phase-winding conclusion and not a physical scattering counterexample.

The corrected amplitude cutoff has compact support for the following exact
reason. A sequence in a fixed nonzero component V with |U|≥ε has a limit
in compact closure(C). Continuity and explicit boundary zero exclude ∂C
and the internal zero set. A nonzero interior limit has a small connected
ball where U≠0; because it meets V, that ball lies in V. Thus the limit is
in V. This is the needed compactness and does not assume any trace theorem
or regularity of the chamber boundary.

Actual outcome: candidate_002 accepted this entire repaired chain with
verdict correct, zero critical errors and zero gaps. Original A/B remain
unresolved. The exact response is preserved without mathematical edits.
