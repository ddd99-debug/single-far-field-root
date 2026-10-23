**Moving deep continuation: exact primary method sources — ADVICE_ONLY**

Reader: sub65, 2026-10-23. This is a narrow supplement to the existing literature, not a replacement survey or an accepted fact. The complete application synthesis and read/native/source ledger are at ../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/MOVING_DEEP_PRIMARY_METHOD_ADVICE.md.

1. Emmanuel Grenier and Toan T. Nguyen, Generator functions and their applications, arXiv:1912.00896v1, 2 December 2019. [Exact primary PDF](https://arxiv.org/pdf/1912.00896v1). Saved as papers/Grenier_Nguyen_1912.00896v1.pdf/.txt.

Read extracted lines 1–285, including the complete generator construction and proof in §§1–2. The source defines Gen[h](z)=Σ exp(z|α|)|h_α| and X_ρ by finiteness at ρ. Lemma 1.1 gives the sum/product inequalities, derivative-to-radius identity, and time upper-derivative estimate. Theorem 2.1 concerns a vector first-order periodic evolution with the standing estimate
\[
\operatorname{Gen}[A(u,\nabla u)]
 \le C_0 F(\operatorname{Gen}[u])
          (1+\partial_z\operatorname{Gen}[u]).
\]
The data lie in X_ρ for ρ>0; the analyticity radius decreases linearly on the controlled existence interval. Its proof uses finite Fourier projections and a scalar characteristic majorant. The theorem's reference to equation (2.4) is retained as a source numbering issue, not silently replaced by a stronger statement. The local estimate is not a whole-depth elliptic continuation theorem.

Application inference: scale the separated mode system by μ=1+|m|. Its zero-order coefficient matrix then has analytic norm O(μ), although the scalar second-order potential has norm O(μ²). The exact differential inequality and the required meridional radius reserve appear in (A) of the advice. The source states an autonomous evolution; the present time-dependent linear coefficients require the worker to justify the bounded-coefficient version and actual-germ matching. The coefficient calculation does not establish the nonlinear Cauchy-data bound (B).

Version: arXiv currently lists only v1. Journal metadata identifies Proc. AMS Series B 8 (2021), 245–251, DOI 10.1090/bproc/91. Published text was inaccessible in this invocation, so only the explicit v1 statements above are read evidence. No relevant correction found in a narrow exact-title search; no exhaustive absence claim.

2. David P. Nicholls and Fernando Reitich, Analytic continuation of Dirichlet-Neumann operators, Numer. Math. 94 (2003), 107–146, DOI 10.1007/s002110200399. [Published-layout institutional copy](https://homepages.math.uic.edu/~nicholls/papers/Final/dnopade.nm.pdf). Saved as papers/Nicholls_Reitich_2003_DNO_Continuation.pdf/.txt.

Theorem 3, pp.125–126, treats the flattened periodic Laplace strip, f_0=0, prescribed top Dirichlet trace ξ and bottom Neumann condition. Its hypothesis (42) is, for every tangential multiindex κ,
\[
\left\|\frac{\partial_x^\kappa \xi}{|\kappa|!}\right\|_{C^2}
 \le C_\xi\prod_j\frac{A^{\kappa_j}}{(\kappa_j+1)^2},\qquad
\left\|\frac{\partial_x^\kappa f}{|\kappa|!}\right\|_{C^2}
 \le C_f\prod_j\frac{A^{\kappa_j}}{(\kappa_j+1)^2}.
\]
For u=Σ u_n ε^n, conclusion (43) is
\[
\left\|\frac{\partial_x^\kappa\partial_y^\ell u_n}
 {(|\kappa|+\ell)!}\right\|_{H^2}
 \le K_2 C_\xi B^n\frac{D^\ell}{(\ell+1)^2}
                    \prod_j\frac{A^{\kappa_j}}{(\kappa_j+1)^2},
\]
for B>K_3 C_f and D>C(1+A), with C,K_2,K_3 depending on dimension. Remark 1 explains joint analyticity.

Read domains, transforms, theorem statements and the main induction: text 1–110, 170–262, 505–775, 925–1022, 1214–1264, 1470–1557. Technical supporting lemmas were not fully audited. Mechanism: transform first, then preserve coupled spatial/parameter majorants through elliptic estimates. This is an exact model for a valid joint majorant, not authority to replace a toroidal outgoing inverse, extend the physical domain, or borrow an unspecified analytic radius.

3. Nicholls–Reitich, Shape deformations in rough-surface scattering: cancellations, conditioning, and convergence, JOSA A 21 (2004), 590–605, DOI 10.1364/JOSAA.21.000590. [Institutional copy](https://homepages.math.uic.edu/~nicholls/papers/Final/shapedefccc.josa.pdf). Saved as papers/Nicholls_Reitich_2004_Shape_Cancellations.pdf/.txt.

Read §4 opening, text 875–949; other displays were partly truncated. It explicitly considers finite Fourier shape support while explaining why naive termwise bounds can destroy the cancellations needed for geometric coefficient growth. That is relevant methodological counterpressure to repeated multiplication of per-mode continuation bounds. No full theorem/proof audit or transfer to the present geometry is asserted.

4. Carleton 1972, NASA-CR-135667, Lemma 2.2 and p.60 remark. Reuse the existing primary files NASA_19730023750_Reflection.pdf/.txt and the prior sub65 source audits. The fresh ranges and page-image reads are in the advice ledger. Nonzero Dirichlet data are allowed only with the stated doubled-product holomorphy. No uniform spectral-parameter or nonlinear shape-series bound is supplied by this citation.

No new primary reference was accepted into the fact graph. N56's shallow collar remains AUTHOR method context. A failed coarse estimate, a regular coordinate potential, or a singular gauge is not evidence of a singularity of the physical continuation.

