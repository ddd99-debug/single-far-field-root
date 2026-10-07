# C088 R6: full far-field shape analyticity at all positive real frequencies

RH_MODE=RETHLAS_ONLY. History-aware author source audit, scoped to the connected radial-graph families in the proposed finite-dimensional corollary. Terminal verdict CHECKPOINT. No independent verifier was invoked and original uniqueness remains unresolved.

## Exact source

Matteo Dalla Riva, Paolo Luzzini, Paolo Musolino, *Multi-parameter analysis of the obstacle scattering problem*, Inverse Problems 38 (2022), 055004, DOI 10.1088/1361-6420/ac5eea. Author primary preprint arXiv:2110.05393v2, 15 March 2022, downloaded from https://arxiv.org/pdf/2110.05393v2. Local PDF and complete extracted text are `sources/DallaRiva_Luzzini_Musolino_2110.05393v2.pdf` and `.txt`.

Read the geometrical and PDE definitions in §1, the full proof of Theorem 2.3, Lemmas 2.4–2.5 and the proof of 2.5, Propositions 3.1–3.4 and their proofs, Theorem 4.1 and its proof, and all of Theorem 4.5 and its proof. The earlier institutional PDF download was blocked by HTTP challenge; the arXiv primary copy was successfully downloaded and extracted. No claim depends on the failed download.

## Definitions and complete carrying statement

Fix 0<β<1 and a bounded open **connected** Ω⊂R³ of class C^{1,β}, with R³\overline Ω connected. The paper uses β=α; we rename it only to avoid confusion with an incident-field amplitude. Let A^{1,β}_{∂Ω} be the open subset of C^{1,β}(∂Ω;R³) consisting of injective maps with injective differential at each point. For φ in this set, I[φ] is the bounded component enclosed by φ(∂Ω), and E[φ]=R³\overline{I[φ]}. Let C_+={k∈C:Im k≥0}. For g∈C^{1,β}(∂Ω;C), u[φ,k,g] is the unique outgoing solution of (Δ+k²)u=0 in E[φ], with boundary trace g∘φ^{-1}, together with decay at infinity (the latter distinguishes the k=0 case). Its far field u_∞ is normalized by u(x)=e^{ik|x|}|x|^{-1}(u_∞(x/|x|)+O(|x|^{-1})).

**Theorem 4.5 (complete statement in the above notation).** There is a real analytic map

U_∞: A^{1,β}_{∂Ω} × C_+ × C^{1,β}(∂Ω;C) → C²(S²;C)

such that U_∞[φ,k,g]=u_∞[φ,k,g] for every triple in that domain. Analytic on the nonopen set C_+ means there is a real analytic continuation to an open neighborhood of every point of the displayed parameter domain (explicitly clarified immediately before Proposition 3.4).

This includes **every real k>0**, with no exclusion of interior Dirichlet or Neumann eigenfrequencies. The theorem is about the full far-field function, not its finite projection.

## Proof mechanism checked

Theorem 2.3 treats any bounded connected C^{1,β} obstacle with connected complement and every Im k≥0. With the paper's layer-potential signs, the combined boundary operator

T = -1/2 I + W_k + (1-i Re k)V_k

is a homeomorphism of C^{1,β}(∂Ω). Its proof first obtains Fredholm index zero from compactness. If Tψ=0, the associated combined potential is zero outside by exterior uniqueness. Jump relations give the interior combined potential v with v|∂Ω=ψ and ∂νv=(-1+i Re k)ψ. The Green identity is

(-1+i Re k)∫∂Ω|ψ|² = ∫Ω(|∇v|²-k²|v|²).

If Re k≠0, imaginary parts and Im k≥0 imply ψ=0. If Re k=0, real parts imply ψ=0. This establishes invertibility without any interior nonresonance condition. The operator signs above belong to this source's conventions; they should not be pasted into a different fundamental-solution convention without adjustment.

The pulled-back operator Λ(φ,k) is real analytic in operator norm by Proposition 3.2, using Lemma 2.5's real-analytic layer-potential dependence. Proposition 3.3 pulls back the preceding invertibility theorem. Proposition 3.4 uses real-analytic inversion on the open set of invertible bounded operators and continuous bilinear evaluation to obtain θ(φ,k,g)=Λ(φ,k)^{-1}g analytically. Theorem 4.1 then represents the field in any fixed compact exterior region by analytic kernels. Finally Theorem 4.5 takes Dirichlet and normal traces on a fixed enclosing sphere and applies its exact far-field surface integral; local maps are joined as the enclosing sphere increases.

The foundational layer-potential analyticity in Lemma 2.5 is explicitly imported from the source's reference [8], Theorem 5.6, after checking the Helmholtz fundamental solution and operator family satisfy [8,(1.1)]. This audit imports Theorem 4.5 and has read its proof and the indicated immediate carrying proofs; it does not claim an independent reconstruction of every foundational theorem cited by the authors.

## Application to the finite-dimensional full-response residual

Let x range over an open neighborhood P⊂R^N. Suppose φ_j(x) (j=1,2) is real analytic into C^{1,β}(S²;R³), maps into the above admissible class, and describes the two actual radial-graph obstacles. Let p_x(y) be the common prescribed entire incident field, depending real analytically on x in a topology sufficient for g_j(x)=-p_x∘φ_j(x) to be analytic into C^{1,β}. This condition holds for a fixed plane p(y)=exp(ik d·y), and for any finite real-analytic combination of fixed entire Helmholtz fields in the auxiliary source family. It does not authorize a new measured incidence.

Apply Theorem 4.5 separately to the two actual obstacle boundary value problems and their actual traces g_j. Then their far-field difference Δ(x) is real analytic into C²(S²), hence into L²(S²) by continuous linear inclusion. Multiplication by the constant 4π to match a different far-field convention preserves this statement. Taking the norm square in the underlying real Hilbert space gives real analytic J(x)=||Δ(x)||². J=0 means the full far fields coincide pointwise, because they are continuous. No density is promoted to free control and no angular mode is discarded.

For the complex source activation ε, regard Re ε and Im ε as real-analytic scalar functions of x. The semianalytic return set is {J=0, (Re ε)²+(Im ε)²>0}. Analytic curve selection then supplies a nonflat finite-order activation on an arc if this set accumulates at the seed. See `CURVE_SELECTION_DEPENDENCY.md` for the exact theorem and proof-read account.

## Scope limits and first remaining arrow

The source requires a connected obstacle and connected exterior. Each radial graph near a sphere satisfies these conditions, so the proposed finite-dimensional auxiliary corollary fits. This source audit does **not** silently extend its theorem to the original class with arbitrarily many disconnected material components. A separate combined-field argument could address that broader class if needed, but is not imported here.

Analyticity of the full response needs only C^{1,β} shape analyticity. Applying an all-N wall-jet obstruction may require shape analyticity in C^m for every m, or another explicit topology that guarantees the required jets. The source theorem alone does not supply high wall regularity from C^{1,β} input.

First remaining arrow: match the selected finite-dimensional analytic arc to every hypothesis of the frozen all-N obstruction. This lookup establishes the two classical dependencies only; it neither proves that obstruction nor reaches original global fixed-plane uniqueness.

## Reproduction

Use the installed pdftotext executable with `-layout` on the local arXiv PDF. Inspect §1 (printed pp.2–4), Theorem2.3 (pp.7–8), Lemma2.5 and Propositions3.1–3.4 (pp.8–10), Theorems4.1 and4.5 (pp.11–12). Native theorem-search attempts were performed; their results were unrelated to this exact source, which was obtained by a targeted web search and direct primary-source retrieval.
