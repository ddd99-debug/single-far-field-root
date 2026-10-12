# Review of the existing standard-source audit

Date: 2026-10-10 UTC. Execution backend: PHAROS; bounded helper sub4. Advice only.

The audited file is results/main/4438cebb4584682f_EXTERNAL_SOURCE_AUDIT.md, SHA-256 d899be0bd3529dd283228b6b83aaf713d53669a0666be64a04370c3eee7e1088. It was checked against both named local PDFs, Hunter's linked original chapters, and the source-use passages of results/max/CONDITIONAL_POSITIVITY_PROOF.md. The latter file has SHA-256 fb9346d5468d9c3d80309c7fa1823e2ef0cc29bc83412791c03aa1a3b979ca2c.

The saved CONDITIONAL_POSITIVITY_FACT_READBACK.json has fact_id 4438cebb4584682f and a proof matching this file after removal of a single terminal newline. Its SHA-256 is eef83eb015315778907d3c5a8d86a21deaa7274d54a470997dd8290de2a4cdf8. A fresh live fact_get attempt returned only “Error executing tool fact_get”; it supplied no new binding evidence. Only mathematical fields of the saved readback were used. No verifier log or independent full-review verdict was read. The original audit, accepted files and fact external_refs were left unchanged.

The theorem/page references in E1–E4 were confirmed. The clarifications below distinguish literal source statements, elementary consequences, and actual local archival status. They do not constitute a second full mathematical verdict.

## E1. Joint spectral representation

**Original text inspected.** M. Kaltenbäck and N. Skrepek, *Joint Functional Calculus for Definitizable Self-adjoint Operators on Krein Spaces*, IEOT 92 (2020), article 29, [publisher PDF](https://link.springer.com/content/pdf/10.1007/s00020-020-02588-3.pdf), [local PDF](../../literature/papers/Kaltenbaeck_Skrepek_2020.pdf). Theorem 2.2 and Remark 2.3 are on PDF/printed article page 4 of 36; Theorem 2.4 and its proof span pages 4–5. The original audit's locations are correct.

Theorem 2.2 concerns a finite tuple of bounded, pairwise commuting normal operators on a Hilbert space and their common projection-valued Borel measure on C^n. Remark 2.3 gives compact support and support in R^n for the selfadjoint case. This is precisely the ordinary Hilbert-space input needed here; none of the article's Krein-space definitizability assumptions enter.

**Clarification of the claimed consequence.** Multiplicativity of the polynomial calculus and “h(T)=0 implies h=0 on support E” are consequences of the projection-valued calculus, not verbatim additional clauses of Theorem 2.2. They can be recorded explicitly: E(A)E(B)=E(A∩B) gives multiplicativity first for simple functions and then by uniform approximation on compact support. For each vector ξ,

$$
0=\|h(T)\xi\|^2=\int |h|^2\,d\langle\xi,E(\cdot)\xi\rangle.
$$

If continuous h were nonzero at a support point, a neighborhood on which |h| is bounded below would have nonzero projection, a contradiction. This justifies applying h(ω)=Σω_j²−1.

The proof's quotient/completion is a complex Hilbert space. Coordinate multiplication extends to bounded contractions, is symmetric on a dense subspace and hence selfadjoint, and the extensions commute. The sphere relation persists on the completion. These checks satisfy the source's hypotheses without an unbounded-domain theorem or uniform-norm continuity assumption on L. The zero Hilbert-space case is harmless as already noted in E1.

**Extraction correction.** The local .txt extraction drops the slash in ≠ in Remark 2.3 and Theorem 2.4, displaying E(U)=0 in places where the PDF has E(U)≠0. The PDF page was rendered and visually checked; [the rendered page](../../literature/papers/Kaltenbaeck_Skrepek_2020_page4.png) is retained. This is a text-extraction error, not an error in the published support definition. Do not quote the extracted equality.

Schmüdgen's Theorems 5.21, 5.23 and Proposition 5.24(ii) remain uninspected bibliography pointers. The review confirms the published statements inspected above, not a direct reading of those book proofs.

## E2. Radon–Nikodym densities

**Original text inspected.** Hunter, *Measure Theory*, [Chapter 6](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes_ch6.pdf), Theorem 6.27: statement on printed p. 75, proof pp. 75–77, chapter PDF pp. 13–15. Theorem 6.30 spans printed pp. 77–78, chapter PDF pp. 15–16. Both are Lebesgue-decomposition/Radon–Nikodym statements; the signed version permits σ-finite measures, and the complex version yields an integrable density. The finite absolutely continuous specialization in E2 is correct. For a finite signed measure, integrability follows from finite total variation.

The scalar spectral measures τ_ij are finite in total variation: for a disjoint finite partition {B_l},

$$
\sum_l|\langle\xi_i,E(B_l)\xi_j\rangle|
\leq
\left(\sum_l\|E(B_l)\xi_i\|^2\right)^{1/2}
\left(\sum_l\|E(B_l)\xi_j\|^2\right)^{1/2}
\leq\|\xi_i\|\,\|\xi_j\|.
$$

Thus η=Στ_jj is finite. If η(B)=0, each E(B)ξ_j=0, and the same is true on every measurable subset of B. This verifies absolute continuity, including the signed/complex interpretation. Real symmetry is established using polynomial density before the signed Radon–Nikodym form is invoked. The common-null-set argument for positivity uses a countable dense set of vectors, so no uncountable intersection of full-measure sets is needed. The original E2 already handles this correctly.

The quoted page ranges and hypotheses require no correction. These passages were read through the original chapter's web PDF text. A new direct curl attempt again failed with exit 35 / SSL_ERROR_SYSCALL and transferred no PDF. There is still no locally archived Hunter Chapter 6 PDF.

## E3. Polynomial density and determination of finite measures

**Original text inspected.** Robert Oeckl, *The Schrödinger representation and its relation to the holomorphic representation in linear and affine field theory*, [arXiv:1109.5215v2](https://arxiv.org/abs/1109.5215v2), [local PDF](../../literature/papers/1109.5215.pdf), Appendix A, Theorem A.1, printed/PDF p. 37. The local title page explicitly identifies v2, 10 September 2012. The theorem was checked directly in the PDF page's extraction, not from a search snippet.

The actual theorem uses a locally compact Hausdorff S, a strictly positive w∈C_0(S,R), and a conjugation-closed subalgebra of C_b(S,C) which separates points and vanishes nowhere; wA is uniformly dense in C_0(S,C). For S=S² and w=1 this is exactly the needed compact specialization: constants imply nowhere vanishing; real coordinate polynomials separate points; coefficient conjugation preserves the algebra; compactness makes C_b=C_0=C. The original E3 correctly specializes the stronger weighted statement.

A.1 is stated in the paper with a reference to textbook versions and an indication that its proof is similar; the subsequent displayed proof is of Proposition 3.2, not a full proof of A.1. The report should not be read as claiming inspection of a separate original Stone–Weierstrass proof.

The finite-measure determination step is a consequence, not part of Oeckl's A.1. To make the source boundary explicit, let ρ be the difference of two finite complex Borel measures on S². Uniform density and the total-variation bound show that ρ annihilates every continuous function. For closed K, the continuous functions max(0,1−n dist(·,K)) tend boundedly to 1_K. Dominated convergence for the finite measure |ρ| gives ρ(K)=0. Closed sets form a generating π-system containing S²; countable additivity then gives ρ=0 on the Borel σ-algebra. This uses no representation theorem or prior continuity assumption for the original L.

## E4. Monotone and dominated convergence

**Original text inspected.** Hunter, *Measure Theory*, [Chapter 4](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes_ch4.pdf), Theorem 4.6, printed p. 41 / chapter PDF p. 3, with its proof. The original E4's monotone-convergence location is correct.

The needed statement allows any increasing sequence of nonnegative measurable functions and a possibly infinite limiting integral. For t=(1+d·ω)/2 on S²∖{d}, t<1 and 1−t^N increases to 1. The bound 1−t^N≤N|ω−d|²/4 makes each term integrable. No finite-total-mass assumption on ν is necessary to apply this theorem.

**Additional exact source for E3's bounded-limit argument.** Hunter's Theorem 4.24, printed p. 49 / chapter PDF p. 11, states dominated convergence. It applies to the distance cutoffs with dominating function 1 in L¹(|ρ|); real and imaginary parts handle complex integration. This fills in a precise location for the bounded-convergence consequence mentioned in the original audit.

This chapter too was read online, including the actual theorem statements. A new curl download failed with exit 35 / SSL_ERROR_SYSCALL; no full local Chapter 4 PDF is available.

## Cross-reference and remaining source limits

The new [b94bf5a4f5a56f58 audit](b94bf5a4f5a56f58_EXTERNAL_SOURCE_AUDIT.md) supplies exact locations and applicability checks for Rellich/exterior uniqueness, continuation, single layers, compact embedding/regularity, and finite-group representation theory. Its main citation caution is the connectedness needed in CWGLS Theorem 2.4; it also identifies Schur's lemma as an implicit standard dependency. These observations concern the source use in the symmetry proof and do not modify the 4438... result.

The four full PDFs available locally are CWGLS, EGHLSVY, Kaltenbäck–Skrepek and Oeckl. Hunter Measure Theory Chapters 4 and 6 and PDE Chapters 2–4 are inspected original texts available online but not full locally archived PDFs. The [archive note](../../literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md) records hashes, page locations and failed transfers. No full-PDF archival success is inferred from successful web reading.

No wrong theorem/page citation or failed applicability condition was identified in E1–E4. The substantive additions are the explicit polynomial-calculus/support bridge, the DCT location, the PDF-versus-OCR correction, and the exact archival limitations. The complete accepted proofs, their novelty and their physical Helmholtz/CB realizability were outside this audit. These notes remain advice and supply no new accepted predecessor.
