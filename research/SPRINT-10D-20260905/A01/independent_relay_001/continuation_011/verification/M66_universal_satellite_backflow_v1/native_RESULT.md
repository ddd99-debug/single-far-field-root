# Verification result: universal satellite-induced physical backflow

Run_id: 20260909T040533Z_bc8e7db5e963

Terminal verdict: PROVED

This terminal verdict concerns only the supplied normalized three-part theorem, under its exact hypotheses. The required native proof-verification verdict is `correct`, recorded in `verification.json`. This independent analytic audit does not edit or promote canonical project claims.

RH_MODE: AUDIT_RH. Allowed history: the supplied statement and complete proof, the verification contract and skills, and independently retrieved mathematical primary sources. No prior author or verifier verdict was used. Local configuration selects gpt-6-astra / ultra, and the independent helper was explicitly requested with that pair. Service-level backend attestation is not separately exposed by this interface.

## Statement and hypotheses

For fixed real k>0 and unit d, the incident field is exactly exp(ik x·d) with coefficient one. D is nonempty, bounded, open, smooth and one-sided, with connected exterior. Neither D nor its boundary must be connected. There is no interior spectral restriction.

The verified conclusions are: open dense nonzero transverse physical current; a sufficiently small disjoint ball centered in every prescribed exterior open set that yields a fixed strictly negative longitudinal current at one fixed scaled point, together with a nonzero first-order full complex far-field change; and a sequence of such one-ball additions converging in obstacle-closure Hausdorff distance and every fixed far-field C^m norm. The incident wave, outgoingness and exact Dirichlet conditions are preserved.

The existing `prompt.md` is the captured native input. `STATEMENT.md` records the normalized statement. The complete sequential deductions and exact source comparisons are in `STATEMENT_CHECKS.json` and `REFERENCE_CHECKS.json`.

## Findings in written order

| Location | Independently checked implication | Final status |
| --- | --- | --- |
| Lemma 1 | Analyticity propagates vanishing transverse current. Divergence makes longitudinal current constant on forward rays. Physical asymptotics force J=kd, contradicting the zero boundary-current limit. | Pass |
| Lemma 2 | Compact combined operator, smooth-density bootstrap, outgoing uniqueness, correct jumps, and summed interior imaginary Green identity give bounded invertibility without interior nonresonance. | Pass |
| Lemma 2, Green construction | Fixed bounded inverse and separated kernels give joint smoothness. Rellich and continuation on the punctured connected exterior contradict the source singularity if the full Green far field vanishes. | Pass |
| Lemma 3 | Exact Newton multipliers give an isomorphism. A Lipschitz Taylor-remainder kernel gives L2-to-H1 control; commuting rotations gives every required integer Sobolev estimate. | Pass |
| Lemma 4 | The exact scaled boundary equation, bounded Neumann inverse, density expansion and off-sphere estimates yield a uniform C1 two-term field expansion. | Pass |
| Lemma 4, current | The epsilon^-1 physical gradient is retained. Its leading current and the complex beta cross terms are real; the remaining current has exactly the stated tangential and radial eigenvalues. | Pass |
| Lemma 5 | The exact far-field representation yields the first-order coefficient; nonzero U0 and nonzero Green far field give two-sided L2 bounds and strictly unequal data. | Pass |
| Final theorem | A fixed tilted direction and then a fixed radius r*>1 produce a strictly negative limiting longitudinal current. The error bound works for every sufficiently small epsilon. The diagonal radius choices give both claimed convergences. | Pass |

Critical errors: none. Gaps: none. First unproved or false line within the verified theorem: none.

## Decisive calculations

For the combined field, the jumps give
`v^-=-phi` and `partial_nu v^-=-i eta phi`.
Consequently the interior boundary integrand is
`conj(v^-) partial_nu v^-=i eta |phi|^2`.
Its integral equals a real volume integral. This forces the density to vanish without any interior eigenvalue restriction. Each component uses its actual outward normal.

For the unit sphere, the remainder kernel after subtracting S0+itM has bounded size and first weak tangential derivative O(t^2). If X is a rotation field, zonal invariance and integration by parts give X R_t=R_t X. Applying the L2-to-H1 estimate to rotation words through length s proves H^s-to-H^(s+1) control. No uncontrolled higher pointwise kernel derivatives are taken.

Writing the scaled field as a+epsilon b+O_C1(epsilon^2), the physical current is
`epsilon^-1 Im(conj(a) grad_y a)+Im(conj(a) grad_y b+conj(b) grad_y a)+O(epsilon)`.
The first term vanishes. The beta contribution is
`-(beta+conj(beta))|U0|^2 A grad A`, also real.
The order-one real linear map on J0 is
`AC I + (3A/r^5-C/r^3)y tensor y`.
It gives
`T=1-1/r-1/r^3+1/r^4`
and
`N=1-2/r+2/r^3-1/r^4`,
which factor as in the proof. In particular N/T tends to zero at r down to 1.

For the far field, let a=4pi |U0| ||G_D^infinity(.,x0)||_L2>0. The exact difference norm is between a epsilon-C epsilon^2 and a epsilon+C epsilon^2. The same fixed density estimate supports arbitrary fixed angular order m because angular derivatives act on the smooth far-field kernel.

For the final sequence, x_n is fixed before epsilon_n is chosen. The local thresholds, distance constraint and C^n error bound can therefore all be imposed separately for each n. Satellite closure points have distance below 2/n from the old obstacle closure. No uniform constant over centers is invoked.

## Dependencies and exact source checks

All searches used the required arXiv theorem tool before web fallback. Search misses were not treated as evidence of falsity. Full returned theorem text is retained in `ARXIV_SEARCH_LOG.json`; the exact mathematical comparisons are in `REFERENCE_CHECKS.json`.

[Serranho, A Hybrid Method for Inverse Obstacle Scattering Problems](https://d-nb.info/988952734/34), printed pp.16--25, matches the outgoing kernel normalization, normal orientation, jumps, compactness and combined-field signs. Its connected-boundary setup is not applied globally without proof: the supplied argument handles finitely many components through local operators and a summed identity.

Printed p.23 literally has an intersection symbol in the index condition of Theorem 2.11. This source typo is preserved in the audit. The needed higher-index gain was corroborated independently in [Costabel and Le Louer, arXiv:1002.1541](https://arxiv.org/pdf/1002.1541), Theorem 2.7 and scalar Examples 4.7--4.8. The latter double-layer example uses the observation normal; transposition and the all-real-index estimate supply the source-normal convention. Only local scalar mapping is used, so no global electromagnetic topology assumption enters.

[Simon, Lectures on PDE](https://math.stanford.edu/~lms/lecs-on-pde.pdf), Lecture 9, Theorem 1 and Remark (2), supplies the local smooth Dirichlet regularity. For -Delta-k^2, the principal quadratic form is positive and the lower-order term is smooth; the estimate requires no interior spectral exclusion. Regularity is applied from each side, never as continuation through the obstacle.

Primary PDFs, extracted text and inspected page images are retained in `references/`.

## Independent review and scope limitations

A separate gpt-6-astra / ultra helper reconstructed Lemmas 3--5 and the final theorem, then stress-tested Lemmas 1--2. Its detailed conditional review is `independent_operator_review.md`. The root verifier independently checked the entire argument and all carrying source assumptions. Agreement was not used as a substitute for proof.

This result does not give an equal-data pair, a topology-preserving smooth boundary perturbation theorem, a bound uniform over backgrounds or centers, or a bounded nodal cell. Original alternatives A and B remain unresolved. The separate all-radii ball diagnostic and historical comparison claims receive no new verdict here.

## Reproducibility and integrity

Read the captured input in written order, compare each deduction against `STATEMENT_CHECKS.json`, then check the source assumptions and exact operator conventions in `REFERENCE_CHECKS.json` against the retained PDFs and page images. Reproduce the algebra displayed above and in the independent review. These are analytic checks; no numerical computation, formalization, or floating certificate is claimed.

Run the supplied integrity checker with the already installed permitted interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T040533Z_bc8e7db5e963/verify_artifacts.py'
```

The checker validates the strict verdict rule and every file in `CHECKSUMS.sha256`. The native runner's mutable `log.md` is excluded from the manifest. The preserved source input `prompt.md` is included. No control state, branch, other workspace, or Goal status was changed.

