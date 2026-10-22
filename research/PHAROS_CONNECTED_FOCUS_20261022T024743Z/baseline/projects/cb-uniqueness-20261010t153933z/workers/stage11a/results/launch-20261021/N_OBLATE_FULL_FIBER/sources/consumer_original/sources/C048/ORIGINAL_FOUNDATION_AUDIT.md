# Independent Appendix F audit

Run: `20260917T190308Z_c30c32f81f82`

RH_MODE: `AUDIT_RH`

Allowed history: supplied statement, supplied proof, repository contract, and verification skill. No historical correctness result was used. This note audits Appendix F only and does not promote a project claim or issue the root verification verdict.

## Hypotheses and scope

The applications have a fixed bounded one-sided smooth obstacle, connected full exterior, an enclosing sphere separated from the obstacle, real frequency k > 0, and the specified incident plane wave. The empty obstacle is included. Complex frequencies are considered only in a sufficiently small neighborhood of k for analytic dependence. Smoothness constants are for this fixed geometry.

## Checks in textual order

1. **Trace, extension, compactness.** A finite cover of smooth boundary charts and reflection produces an H1 extension to a larger cube. Fourier truncation gives compactness in L2. The same construction on the sphere gives its trace Sobolev spaces. No uniformity over changing obstacles is needed.

2. **Reference-form coercivity.** If the asserted lower bound failed, an H1-normalized sequence with vanishing gradients and outer traces would have a strongly L2-convergent subsequence. Its gradient-zero limit is constant on connected X; the convergence is then strong H1, so its outer trace is zero and its constant is zero, contradicting normalization. Connectedness of X follows from connectedness of the full exterior and the obstacle-free spherical collar. For a fully explicit path argument one may take a finite polygonal exterior path and replace its finitely many excursions beyond the sphere by collar arcs. The upper bound is the ordinary trace inequality. The argument also applies when D is empty.

3. **Hankel polynomial.** The supplied formula is the outgoing spherical Hankel function. Its leading coefficient is (-i)^(l+1). On putting j = l-m, the coefficient relative to the highest inverse power is

   `(-i)^m/m! * product_{h=0}^{m-1} 2(l-h)/(2l-h)`,

   which verifies the stated B_l factorization, including l = 0. Each product factor is `1-h/(2l-h)` and lies in [0,1]. For m <= l its distance from one is at most the sum of `h/l`, namely `m(m-1)/(2l)`. The missing tail m > l is bounded by `m^2/l`. Summability of `m^2 M^m/m!` proves the asserted uniform O(1/l) bound. Cauchy's formula on a larger disk proves every fixed derivative bound, and division by the nonvanishing limit exp(-iz) proves `B_l'/B_l = -i + O(1/l)`.

4. **Wronskian and denominators.** For l = 0, j_0 = sin(z)/z and y_0 = -cos(z)/z give W = 1/z^2. The recurrence `h_{l+1} = (l/z)h_l - h_l'`, directly verified from the finite polynomial, preserves this Wronskian: on vectors (f,f') the raising operation has matrix

   `[[l/z, -1], [1-l(l+2)/z^2, (l+2)/z]]`,

   whose determinant is one. Therefore j_l and y_l cannot vanish simultaneously at positive real z. Finitely many low denominators remain nonzero near k, and the B_l estimate treats all sufficiently high denominators uniformly. There is no zero-frequency issue because this neighborhood can avoid zero.

5. **DtN, analyticity, and compact perturbation.** Logarithmic differentiation gives exactly

   `T_lambda,l = -(l+1)/R + lambda*(i + B_l'/B_l)`.

   The remainder is O(1/l), uniformly on a complex neighborhood of k. In the H^(1/2) to H^(-1/2) norm, the diagonal tail is O((l+1)^(-2)). Thus the difference from the static reference operator is compact and is a locally uniform limit of finite-dimensional holomorphic operators. The full DtN has order one and is bounded in the stated spaces. The volume perturbation is compact by the already established L2 compactness; the boundary perturbation is compact by composition with the trace maps. The resulting operator is I plus a compact operator, of Fredholm index zero. The proof's compactness/Fredholm argument is sufficient for this standard Hilbert-space fact.

6. **Real-frequency injectivity.** The Wronskian yields

   `Im(T_k,l) = k*Im(h_l'/h_l) = 1/(k R^2 |h_l(kR)|^2) > 0`.

   The imaginary part of the homogeneous variational equation therefore forces every outer trace coefficient to vanish. The outgoing extension matches the variational normal derivative and is a weak Helmholtz solution across the artificial sphere. It is zero outside the sphere; interior elliptic regularity and unique continuation then give zero throughout the connected exterior. There is no hidden interior Dirichlet-eigenvalue exclusion.

7. **Outgoing extension and trace matching.** The supplied B_l bound also justifies the harmonic extension used in the preceding step. On each fixed collar outside R, the high-mode ratio is bounded by `C (R/r)^(l+1)`, while its radial derivative is bounded by an additional factor O(l+1). Radial integration gives an H1 bound controlled by `sum (l+1)|f_lm|^2`, which is the H^(1/2) trace norm. This gives the asserted trace and normal derivative without imposing extra smoothness on the original trace.

8. **Existence and analytic dependence.** Index zero and injectivity give invertibility at real k. The ordinary local Neumann-series argument gives an analytic inverse nearby. The incident-wave boundary forcing has the stated sign: `partial_r U - T U = partial_r p - T p`. The variational solution has zero whole inner trace and its difference from p satisfies the exact outgoing relation. The fixed smooth Dirichlet boundary estimates described in the proof give all local Sobolev regularity and, with the H1 Cauchy integral or parameter-difference equations, analytic dependence in those norms.

9. **Far field and Rellich.** The inverse Hankel factors decay factorially in l. For clarity, the uniform large-r asymptotic does not require exchanging an uncontrolled mode limit with infinity: the sum of absolute coefficients of the finite radial polynomial at r_0 > R is bounded by `(2l-1)!!/(k r_0)^l * exp(k r_0)`. After multiplying by the inverse boundary factor, the bound is a constant times `(R/r_0)^l` times the trace coefficient. This is summable with every fixed angular derivative. Every inverse-power remainder admits the same bound after pulling out its required power of 1/r. Hence the outgoing field is uniformly O(1/r), has the claimed smooth far field, and its far-field map is analytic in each C^m norm. Zero complete far field forces every harmonic coefficient to vanish, followed by unique continuation in the connected domain.

10. **Unique continuation formula.** If `(Delta_x + k^2)w = 0`, then `exp(k s)w(x)` is harmonic in four real variables. Harmonic analyticity applies to real and imaginary parts, and overlapping interior balls propagate zero on a connected domain. The sign in this lift is correct.

## Findings

No mathematical critical error or substantive gap was found in Appendix F under the hypotheses used by the selected theorem, including its unused local parameter-analyticity clauses.

The reference to an alternative positive-amplitude identity in “section 5” is a stale internal cross-reference in the assembled text: the displayed section 5 concerns the cavity. This does not leave the denominator claim unsupported, because the same paragraph supplies the independent Wronskian route and section 7 explicitly disclaims reliance on that alternative. It is an editorial observation, not a mathematical rejection finding.

First unsupported implication in the audited foundation: none identified. This conclusion has no scope beyond Appendix F and does not assert a global original uniqueness theorem.

## Reproduction

Recompute the finite-polynomial factorization and recurrence, apply the one-line Wronskian determinant calculation, use the weighted diagonal Sobolev norms for DtN compactness, and reconstruct the variational imaginary-part argument and outgoing series estimates above. This audit uses exact analytic calculations, no numerical certificate, installed package, or external theorem retrieval.
