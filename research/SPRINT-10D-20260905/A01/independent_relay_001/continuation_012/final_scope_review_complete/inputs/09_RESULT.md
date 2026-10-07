# Independent portability audit: sections 4–6

RH_MODE = AUDIT_RH
Allowed visibility: bounded root packet, its subsequent exact-text clarifications, and freshly retrieved primary sources. No previous verification report or control state was used.
Model policy: inherited gpt-6-astra / ultra.
Terminal verdict: CHECKPOINT

## Audit conclusion

All 13 assigned sequential checks pass: no critical error and no mathematical gap was found in the packet's curvature identities, spherical example, tangent-quadrant asymptotic, geometry expansions, or its carefully scoped reflection/analyticity discussion. This is an independent audit of sections 4–6 only; it does not adjudicate the other sections or prove the original uniqueness conjecture.

The full deductions are in statement_checks.json, and the exact source contexts are in reference_checks.json. The original problem's first open arrow in this lane is: curvature-correct local information → a completed coefficient whose nonvanishing is justified for the physical scattering field.

## Frozen hypotheses and scope

The local identities assume an analytic Helmholtz field U near 0 in R^3, a real C^3 graph h with h(0)=0 and grad h(0)=0, U(y,h(y))=0, q=U_3(0), and B=Hess h(0). No nonzero q assumption is imposed.

The moment assumes a fixed sufficiently small quadrant cutoff and Re(zeta_1), Re(zeta_2)<0. Compact decaying phase sets give uniform constants. Normal differentiation gives an O(tau^-3) curvature contribution; its coefficient can vanish. The graph-phase, Jacobian, and normal expansions are expansions on bounded rescaled coordinates. They do not by themselves assert a global uniform expansion over an expanding quadrant.

The exterior argument assumes the stated coefficient-one incident plane wave with real direction, positive real wavenumber, bounded obstacle, and the usual uniform outgoing far-field decay. Its nonzero incident modulus is essential. The smooth-root argument concerns an additional C-infinity embedded surface strictly inside the analytic exterior, not an arbitrary C^3 graph and not analyticity across an original smooth boundary.

## Direct computation checks

Differentiation of the graph constraint gives U_i(0)=0 and U_ij(0)=-q B_ij for i,j=1,2. The Helmholtz equation gives U_33(0)=q tr(B). Hence the quadratic polynomial is

    q x3 + sum_i U_i3(0) y_i x3 - (q/2)y^T B y + (q/2)tr(B)x3^2.

The flattening substitution produces exactly the stated mixed second derivatives and the term -(Delta h) partial_s. At 0, the constant-coefficient flattened Helmholtz residual is q tr(B). The sphere has q=-1/R, B=-I/R and U_33=2/R^2, and its tangent trace has coefficient -|y|^2/(2R^2).

The elementary half-line moment formula gives the three denominator terms in (M) with the stated off-diagonal factor. The cubic Taylor remainder integrates to O(tau^-5); the truncated-quadrant polynomial tail is exponentially small. The upward normal has tangential correction -Bz/tau, and the relative phase correction has the positive coefficient zeta_3 z^T Bz/(2tau). These checks are exact deductions; no floating-point experiment or numerical certificate is being offered.

## Source audit

[Liu–Zou (2006)](https://www.math.cuhk.edu.hk/~zou/publication/inverseliu06.pdf), Definition 2 and Lemma 4, p.522, define the Dirichlet hyperplane as a connected component outside the obstacle. The complete proof of Theorem 2 and its reflection dependencies were read. The construction uses planar reflection and boundaries composed from finitely many flat cells.

[Alessandrini–Rondi](https://arxiv.org/abs/math/0307004), Lemma 3.7, supplies the earlier hidden-path reflection construction. The full paper and its [corrigendum](https://arxiv.org/abs/math/0601406) were read; the repaired nodal-domain ordering is acknowledged.

[arXiv:2604.12835v1](https://arxiv.org/html/2604.12835v1#S2.SS2), Definition 2.1, requires an entire affine plane inside the exterior. Its relevant definitions, Proposition 7.2, Section 7.2.3, and Lemma 7.2 were read. The submitted distinction is accurate. Nothing in the assigned claims promotes a bounded curved zero patch to such an entire plane.

[Malgrange, Chapter VI](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf), Proposition 3.11 and Example 3.11.2, gives the smooth-root result; the complete proposition proof is on PDF pages 106–107, original marginal pages 96–97. A nonzero real-analytic germ vanishing on a C-infinity graph forces that graph to be analytic. [Thilliez, Theorem 1](https://arxiv.org/abs/0809.2057), states the same result. For complex U, a nonzero real or imaginary germ supplies the scalar hypothesis. No nonvanishing gradient is required.

“M32” is not a traceable bibliography label in the packet. Since the actual theorem is identified and matched, this is a citation-clarity note, not a mathematical error or a missing theorem.

## Reproducibility

All downloaded primary PDFs, extracted text, and inspected page images are in sources/. arxiv_search_raw.json preserves the theorem-search-first calls, including irrelevant returned hits. web_search_raw.json preserves the subsequent source-discovery response. The source manifest records URLs and read scope.

Use the installed pdftotext command with -layout to reproduce the text files. No runtime, package, environment, Git branch, canonical control, Goal status, or external workspace was changed. No mathematical software execution was required. Download and extraction issues are recorded in raw_events.json; no failed retrieval was treated as evidence of mathematical falsehood.

This lane's CHECKPOINT records the unresolved original arrow; the bounded audit itself is complete.

