# Source and dependency checks for the nodal moving-cutoff test

RH_MODE=RETHLAS_ONLY. This records actual reads, exact execution and the boundary of the new claim. No verifier was called by R4. Terminal verdict CHECKPOINT.

## Exact local objects read

The original input and accepted A–E definitions remain the target boundary. For this task R4 read phase082/ACCEPT_REQ1.md and SUBMITTED_STATEMENT_REQ1.md. That acceptance covers A–E only. It does NOT include the subsequent rank7/exhaustion or nodal moving-cutoff extension, and is not represented as verifying them.

R3/RESONANT_SCHUR_ADDENDUM.md, SHA256 `409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a`, was read completely. Its carrying facts used here are exactly: complete reference E comprises degrees0,3; the complete two-wall normal-product form for the specified h^N is independent of N>=6; its radial row and column are zero; its degree3 block is invertible with the displayed exact interval signs. Its claim about the actual projected far-field derivative is not used as a replacement for an eigenvalue-perturbation theorem. R4 derives the eigenvalue Hadamard matrix independently and checks it is the negative Gram-normalized form.

The entire R3 source `resonant_schur_exact.py` was read and copied to R4/replay_nodal_rank_exact.py. Both source hashes equal `eb3ed2cba31b7852bcc763258c94ab0061a4c32d6a1002f03436a77cd54b2daf`. It was executed with the prescribed installed Python inside R4; exit0 and actual output are retained in replay_nodal_rank_exact_stdout.log and RESONANT_SCHUR_EXACT.json. The JSON hash is `e1f5ef22e6ea4bcbd0280ed9134080e0f00a0444d9fa7e11618b32c0a8362b48`. The computation certifies finite rational intervals; it does not numerically validate the infinite-dimensional spectral proof.

R6/NODAL_FULL_TAIL_RETURN_PROOF.md, immutable SHA256 `f58cc4ddfec017dcf1f9802e360da4ec9307513ba4d4020f6100831278e71ecf`, was read completely. It uses a general positive radial normalization B; setting B=sqrt(4pi) gives EXACTLY this task's fields and controls. The initial message using B=1 was clarified before proof transfer; no inconsistent l=0 coefficient is imported. The finite real-phase construction is historical, and its nodal extension is routine. The new R4 claim is the uniform full-spectrum return exclusion for a specified moving-cutoff regime, not invention of that auxiliary seed or finite sum. R6's optimized cutoff exponent1/2 and its full residual upper bound are expressly outside R4's nonmatching conclusion.

## Native theorem search and primary reading

An actual directed `search_arxiv_theorems` query for full multiple Dirichlet eigenvalue shape perturbation, Riesz projection and uniform remainder was run. Its complete output is SEARCH_NODAL_CLUSTER_NATIVE.json. It returned, among other objects, arXiv1505.02453 Theorems1 and3. Their simple-root assumptions do not directly yield the full uniform moving-cutoff8-dimensional cluster statement, so they were not imported.

A directed web search located Takashi Suzuki and Takuya Tsuchiya, *Hadamard variation of eigenvalues with respect to general domain perturbations*, arXiv2309.00273v2 (5June2024). The primary PDF was downloaded directly from https://arxiv.org/pdf/2309.00273 and extracted with the existing pdftotext executable. Files: downloads/Suzuki_Tsuchiya_2309.00273.pdf and .txt; SHA256 respectively `c6c0f480a1e9aa62f16b719326b7b4c17de5003962bb67ae78e82e14ed39945f` and `a73fb04d44abb1e07e83cfa378c0974d008b0d959886bb2eaadb6171af2e036f`.

Read the domain/mixed-boundary and pullback-form definitions, Definition1 of differentiable bi-Lipschitz deformations, Theorem1, the abstract assumptions(41)–(42),(54)–(55), the complete continuity proof of Theorem8 and eigenspace Lemma9, and the complete first-derivative proof through Lemma11 and Theorem12. The comparison theorem's full statement and IDs are in Section6 of the proof. The all-Dirichlet shell here satisfies the paper's geometry, V=H0^1 compactly embeds in X=L2, and the displayed pullback forms are exactly of its type. The derivative matrix A'-lambda B' agrees with R4's independently derived matrix.

This source supplies useful grounding, not the needed uniform-in-N remainder by a slogan. R4's proof constructs one analytic compact selfadjoint family in the actual graph norm, its full Riesz projection, an isometric8-dimensional reduction and a uniform second derivative bound. It then inserts the quantitative actual nodal displacement. No one-parameter O(epsilon²) with uncontrolled N-dependent constants is used.

## Precision and limits checked

The intrinsic cluster Taylor error is O(delta_actual²). The separate nodal-graph correction is bounded by C epsilon² K^(2N)D_N². The combined bound must not be called O(delta_actual²) without an additional comparison. The sufficient condition is eta K^(2N)D_N²→0. For any fixed aExp<1/2 it follows from D_N=eta^(-aExp+o(1)); at aExp=1/2 it does not follow. No conclusion at the critical cutoff or about arbitrary same-sized graphs is claimed.

The exact nodal field anchors one eigenvalue at k²; the full rank8 projection and rank7 first matrix exclude all other k² modes in the actual shell under the stated condition. The final phase contradiction uses the SAME complete I_epsilon and actual outgoing scattering on these obstacles. The truncated incidence is used only to construct their actual nodal walls, never substituted in the return conclusion.
