# Primary sources and exact applicability

## Martin 2022

P. A. Martin, *Acoustic scattering and the exact Green function*, JASA 152 (2022), 2038-2041. paper_id=doi:10.1121/10.0014346; theorem_id=Section II equations (4)-(9), no numbered theorem; arXiv id=none identified. Author-hosted primary PDF: https://people.mines.edu/pamartin/wp-content/uploads/sites/254/2024/06/R162_JASA.pdf . Download and extracted text are retained in downloads/. All four pages were read.

The source fixes a bounded smooth sound-soft obstacle and its unbounded exterior; its exact Green function is the free kernel plus a regular outgoing correction chosen to enforce the full zero wall. Its kernel is -exp(ikr)/(2pi r), which equals -2 times the present Phi. It discusses reciprocity and the full boundary response, with no globally convergent near-obstacle multipole assumption. This corroborates the use of the full Green response but proves no present single-incidence uniqueness claim. Our required identities and constants are derived directly in PROOF_v2; no theorem is imported as a black box.

## Athanasiadis, Martin, Spyropoulos and Stratis 2002

C. Athanasiadis, P. A. Martin, A. Spyropoulos and I. G. Stratis, *Scattering relations for point sources: Acoustic and electromagnetic waves*, J. Math. Phys. 43 (2002), 5683-5697. paper_id=doi:10.1063/1.1509089; theorem_id=Theorem 7 / equation (49); arXiv id=none identified. Author-hosted primary PDF: https://inside.mines.edu/~pamartin/ref-paps/R077_JMPw.pdf . Download and extracted text are retained in downloads/. Acoustic definitions and complete arguments in Sections II-VI, including Theorem 2's point-source Green calculation and Theorem 7's proof, were read.

Complete source theorem in its notation: let u_a^i(r)=a exp(-ika) exp(ik|r-a_vector|)/|r-a_vector| be an incident spherical wave from a_vector, where a=|a_vector|, and let u^i(r;-bhat)=exp(-ik bhat dot r) be an incident plane wave. For the same scatterer, let u^s(.;-bhat) be the latter scattered field and g_a its spherical-source scattered far-field pattern under u_a^s(r)=g_a(rhat) exp(ikr)/(ikr)+O(r^-2). Then

    g_a(bhat)=ik a exp(-ika) u^s(a_vector;-bhat).

Its proof sends the second source to infinity in the point-source reciprocity identity, with the above far-field and incident normalization. Dividing by 4pi a exp(-ika) and converting exp(ikr)/(ikr) to exp(ikr)/r gives H_D^infinity(bhat,a_vector)=u_D^s(a_vector,-bhat)/(4pi). Adding the free-source far field gives exactly b_D(theta,z)=U_D(z,-theta)/(4pi). This conversion disambiguates source and total far fields. The source allows broader boundary types, but only its smooth real-k Dirichlet setting is relevant here.

This is a normalization/proof comparison after our direct derivation, not a new input capable of solving the original problem. It requires access to point-source or auxiliary-direction responses as mathematical kernels; it does not make them measured data in the original task. PROOF_v2 already includes a self-contained proof of the needed reciprocity identity, so this later contextual read does not alter its frozen bytes.

## Native search outputs

Actual search_arxiv_theorems queries were executed on signed-source coercivity, small-ball perturbation and diagonal Green flux. SEARCH_RAW.json preserves returned tool objects for representative corrected queries and web-primary retrieval. Most returned theorems concern unrelated Maxwell, transmission or differently normalized settings and are not used. A returned source with apparently swapped dimension-dependent far-field constants was not adopted. No absence of a matching search result is treated as falsity.
