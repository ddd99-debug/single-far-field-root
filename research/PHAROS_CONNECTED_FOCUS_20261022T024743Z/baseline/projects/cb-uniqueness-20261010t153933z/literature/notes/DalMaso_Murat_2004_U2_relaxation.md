# Dal Maso–Murat 2004: U2 primary-source extraction

Gianni Dal Maso and François Murat, *Asymptotic behaviour and correctors for linear Dirichlet problems with simultaneously varying operators and domains*, Ann. I. H. Poincaré AN 21 (2004), 445–486, DOI [10.1016/j.anihpc.2003.05.001](https://doi.org/10.1016/j.anihpc.2003.05.001).

Read 2026-10-21 UTC by existing sub55/U2. **ADVICE_ONLY.** Published PDF from [EMS](https://ems.press/content/serial-article-files/16586?nt=1); [arXiv math/0205225](https://arxiv.org/abs/math/0205225) has v1, 22 May 2002. The archived version read is the journal PDF, not an assumed arXiv/journal text identity. A targeted corrigendum search found no relevant correction; this is not a guarantee of absence.

Files: [PDF](../papers/DalMaso_Murat_2004_relaxed_Dirichlet.pdf), [text](../papers/DalMaso_Murat_2004_relaxed_Dirichlet.txt).

Exact locations read:

- §2.1–2.2, pp.447–449: bounded open ambient Ω, real functions, relative Sobolev capacity, quasi-continuous representatives; class M₀⁺ includes extended nonnegative Borel measures vanishing on polar sets and outer regular with respect to quasi-open sets. Formula (2.2) gives the infinite measure of a Dirichlet exclusion. Formula (2.3) gives the energy-space scalar product.
- §4.1, pp.453–454, (4.1), Remark 4.1: energy domain H₀¹(Ω)∩L²(μ), tests in that same domain; infinite measures reproduce ordinary zero-extended Dirichlet problems.
- Propositions 4.3, 4.5, 4.6, pp.454–456: positivity of the **reaction of a nonnegative solution with nonnegative forcing**; torsion-zero sets impose hard constraints; ν=ωμ is asserted on {ω>0}, not indiscriminately on {ω=0}. Read statements and the displayed reconstruction argument through (4.13); not the whole proof of Proposition 4.6.
- Theorems 5.1 and 5.2 and their complete proofs, pp.458–460: for uniformly elliptic real Aⱼ H-converging to A, a subsequence of arbitrary μⱼ∈M₀⁺ admits one μ for **all** strongly H⁻¹-convergent loads. For this task Aⱼ=A=I. Subsequence selection uses positive torsion, not either scattering phase.
- Theorem 7.4, Lemma 7.5, Corollary 7.6, Theorems 7.7–7.8, pp.467–468: statement-level local variants and correctors. These have additional hypotheses; they are not a ready-made outgoing Helmholtz theorem.
- Theorem 9.1 and proof, pp.474–475; Lemma 9.2 and proof, pp.475–476; proof of Lemma 7.5 and Lemma 9.3 statement/first proof lines, pp.476–477. In particular, the signed Radon reaction in Lemma 9.2 uses the hypotheses of Theorem 7.4, including its fixed bounded load setting. Do not transfer this by merely changing its f to k²uⱼ without checking the extension.
- §10.1, Theorem 10.1 and first proof steps, pp.480–481; Theorem 10.3 and first proof steps, p.483: strong data convergence along varying energy duals, and the local variant without an outer zero trace. Not full §10 proof credit.

Carrying mechanism: a positive torsion solution selects the measure independently of data; duality transfers every load to the same limit. Correctors recover energy lost to fine holes. For A=I this supports a common real scalar form for Re u and Im u, rather than two fitted measures.

Task application is an inference to be proved by stage11a: multiply the matched actual field by a fixed cutoff whose derivative lies in the known exterior collar. Its Poisson forcing converges strongly in H⁻¹ after a bounded or normalized subsequence. Theorem 5.1 then applies phase by phase with the **same** μ. This avoids pretending the real-frequency outgoing problem is coercive.

Unpaid: the exact transfer to the complete outgoing form, barrier reactions on nonadmissible tests, a quantitative original-load constraint, exclusion of trapped kernels, and exact realization within original CB matched pairs. No uniform inverse follows from Theorem 5.2 alone. A common positive form is not a pair of positive signed reaction distributions.

Do-not-cite check: GUIDANCE has no exclusion of this source. No new theorem, fact submission, computation, or actor was produced here.
