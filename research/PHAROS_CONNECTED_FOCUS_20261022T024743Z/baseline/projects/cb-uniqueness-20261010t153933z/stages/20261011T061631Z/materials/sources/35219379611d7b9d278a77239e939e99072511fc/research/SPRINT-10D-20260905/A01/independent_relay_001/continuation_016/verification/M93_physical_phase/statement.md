# Complete exact physical phase and local second-wall exclusion

# Physical two-ball phase: exact scoped statement

Status: CANDIDATE, independent fresh verification pending. The original fixed-incidence inverse obstacle problem remains UNRESOLVED.

Fix k=1,d=e_z, with incident field exactly exp(i z), coefficient one. For

 g0=2710564338967/10^12,
 mu0=7894904058377/10^13,
 epsilon=1/100000,
 D_g=B_3(0) union B_3((6+g)e_z),

let U_g be the genuine physical outgoing sound-soft total field and let q_g(mu)=partial_r U_g(3,mu) on the first ball, with exterior normal orientation. For EVERY real g in [g0−epsilon,g0+epsilon] and mu in [mu0−epsilon,mu0+epsilon], the claim is

 q_g'(mu) != 0,
 Im(q_g''(mu)*conjugate(q_g'(mu))) > 0,
 hence Im(q_g''(mu)/q_g'(mu)) > 0.

In particular, at every actual q_g(mu)=0 in this rectangle, the complete smooth spherical second-wall phase theorem applies: for that fixed g there exist positive delta,eta such that U_g(r,nu) != 0 for 3<r<3+eta and |nu−mu|<delta. By axial symmetry this applies around the entire critical latitude. The statement excludes all sufficiently nearby exterior zeros, not merely graphs. It is local and does not assert a quantitative universal neighborhood size.

The preceding root certificate supplies existence of at least one such critical circle. The present phase certificate does not need to assume a floating root is exact; its inequalities are uniform on the full parameter rectangle. Scaling by 1/k and rotating e_z to any already fixed d preserves coefficient-one plane incidence and the sign of the ratio, so the same scoped physical conclusion transfers to the original fixed k>0,d.

This is not a pair of distinct equal-far-field obstacles, not a global uniqueness theorem, and not a claim excluding other configurations or roots outside this rectangle.

# Full original endpoint context (OPEN, not claimed)

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.
