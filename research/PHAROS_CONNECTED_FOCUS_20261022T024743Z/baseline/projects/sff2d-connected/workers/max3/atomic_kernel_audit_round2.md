# Continuation audit of the finite-atomic kernel candidate

Status: author audit only, not a verifier verdict. The theorem in `atomic_kernel_candidate.md` and GM `d9b40bac07708544` remains unverified. No new theorem is claimed by this file. `atomic_kernel_submission.json` contains the same complete statement and proof in the native submission schema; it has not been submitted.

## Recall and scope

The current TASK remains the 2026-10-21 12:05 UTC O assignment. It authorizes the finite-atomic test of universal angular-kernel regularity, forbids an original single-plane-wave counterexample search, and withholds a native verification turn until an updated TASK grants it. The first-round report is `worker_report/max3/20261021T122025Z.md`. Its proof was recovered rather than recreated. The native fact search found no accepted version of this construction.

The supplied R017 history already contains the complete two-step time-reversal closure and a nonphysical reciprocal unitary operator model. It does not contain the present actual-obstacle quadrature construction. This round read the detailed sections 5–6 of R017 `results/frozen/R_001/R001/PERSONAL_DERIVATION.md`, at the supplied root commit a3331d9111f12cbdccee1ec8171929016b26866d. The purpose was to avoid presenting the already recorded rank argument as new progress.

## Checks made on the existing candidate

1. **Radial input.** The integral and series definitions agree by an explicit constant-term integral. Positive zeros are simple by uniqueness for the nonsingular radial ODE. The phase derivative of sqrt(t) J0(t) is at least one, paying the existence of arbitrarily many positive zeros without numerical root locations.

2. **Exact finite incident field.** Even M gives an exact antipodal cosine sum. The Cartesian derivative quadrature error is bounded uniformly on the complete ball for every multi-index of order at most two. The polar derivative conversion retains the extra first-derivative terms. The estimate is for the full field, not sampled output.

3. **Complete zero components.** Each collar has zero-free boundary circles and a radial derivative with a fixed nonzero sign. Root uniqueness patches the local analytic implicit functions into a single periodic graph. The zero-free collar boundary prevents its connected zero component from leaving the collar. The C2 estimates control curvature globally.

4. **All geometry.** Positive radial graphs are Jordan embeddings; the tangent angle makes one strictly monotone turn. Every tangent is a supporting line, giving strict convexity. The graph is the complete boundary; radial paths establish connected interior and exterior. Disjoint collars give strict compact containment and connected intervening annuli.

5. **Physical solution at resonance.** Re-read the primary supplied text `literature/papers/albicker-griesmaier-2020-monotonicity.txt`, section 2, Remark 2.2, and Theorem 3.2(a)–(c). Lemma 2.1 gives the unique radiating exterior boundary solution. Theorem 3.2(b) makes the boundary-data-to-far-field map compact and injective. Its nonresonance condition occurs only in 3.2(c), for inversion of the single-layer operator; the candidate does not invoke that inversion. Empty Neumann part and dimension two are explicitly within the paper. Multiplication by c_k changes none of the zero or injectivity statements.

6. **Distributional extension.** Pairing against the angular exponential is continuous from H^-s into every fixed physical C^q norm on a compact set, and preserves entire analyticity. The trace map therefore lands in H^1/2 of the smooth wall. Density of smooth angular inputs extends the actual superposition identity F_D=-G_D T_D. This justifies using all distributional null vectors in the exact-kernel argument, not only the constructed atoms.

7. **Radiation uniqueness.** Each fixed angular Fourier mode has only its outgoing Hankel component. The exact J_n/Y_n Wronskian makes its flux contribution 4|a_n|^2. Parseval is applied to two smooth circle traces, so the product sum is absolutely convergent. There is no unproved uniform large-order Hankel approximation. The entire outgoing case and connected-exterior continuation are treated in the same proof.

8. **Exact adjacent kernel.** Consecutive radial zeros and the error bound retain a strict sign throughout the annulus. Any matching total field vanishes on both complete walls. Since the comparison field has a nonzero normal derivative, factoring both fields by a smooth boundary coordinate makes their quotient smooth through each wall. The weighted integration identity therefore has zero boundary term, and forces the quotient to be constant. Exterior continuation, entire outgoing uniqueness, and angular moment injectivity recover the density as a multiple of mu_M. The argument accounts for every matching vector, not a selected finite family.

No defect was identified in this author audit. This is not a correctness certification; only fact_submit can supply that verdict.

## First unpaid operator interface

In R017 section 5 the exact time-reversal map on a common incident density a is

    T(a)=J conjugate(a) - i/(4 pi) J conjugate(F_a),

where J sends an angular argument to its antipode and F_a is the old-normalization common far field. The same source calculation gives T^2(a)=a. For a hypothetical common original atom delta_d, the second common incidence is delta_-d plus a smooth, nonzero correction. The correction and reverse atom are not separately known to match. In complete annular multiplicity two the historical injective map gives precisely the possible two-dimensional closure, with no nonzero smooth common density. The neighboring exact abstract operator model realizes this pattern without actual obstacles.

Consequently, after verification of the present candidate, the universal regularity branch would be closed, but a delta-specific physical exclusion would still need a new geometric/source input. The bare assertion that the difference kernel meets C delta_d only in zero is merely the strict-nesting target restated. Finite-dimensionality, smooth physical eigenfunctions, nonzero common scattering, unitary reciprocity, or a second time reversal do not pay this interface. The abstract model is not a physical counterexample, and the actual quadrature pair is not an original single-plane-wave counterexample.

Recommended next action: allocate one native verification turn to the already complete candidate. Do not produce more atomic examples or re-prove the historical two-vector argument. After the verdict, main should require any proposed successor O lemma to state its extra actual-boundary or source condition explicitly and explain how it excludes the historical two-vector closure.

No computation, helper, fact submission, or outward communication was used in this round.
