**Actual real adjoint: primary-method audit — humanparallel12, sub69, 23 October 2026.**

**Finding:** this bounded search found no primary theorem that classifies every annihilator of the specified two-wall real derivative, or proves that its actual residual satisfies every compatibility condition. Three mechanisms were examined beyond the existing Runge–Price and real-shape-control advice. The first supplies an adjoint-construction template; the other two expose precise missing hypotheses. None supplies the requested closure lemma. This is literature advice, not a proof, accepted fact, or impossibility claim. Versions, downloads, SHA-256 hashes, search terms and actual reading scopes are in [the ledger](ACTUAL_REAL_ADJOINT_PRIMARY_LEDGER.md).

The target throughout is
\[
L(f_D,f_B)=\operatorname{Obs}\big[E_D^+(q_Df_D)-E_B^+(q_Bf_B)\big],
\qquad f_D,f_B\text{ real},
\]
with the original fixed unit plane, physical \(q_B=\partial_NU_B\), complete walls, and the prescribed Cartesian annular \(H^2\) plus full complex FF4 observation. Auxiliary solutions are legitimate analytical tools, but do not provide independently adjustable physical illuminations.

**Card 1 — sound-soft stationarity: useful construction, no completeness theorem.** Bui-Thanh–Ghattas, *Analysis of the Hessian for inverse scattering problems: I. Inverse shape scattering of acoustic waves*, published version, *Inverse Problems* **28** (2012), 055001: equations (9), (11), Proposition 1, Theorems 2–4. Their complex-field/real-cost Lagrangian produces an incoming, inhomogeneous adjoint and a real forward–adjoint boundary product. Theorems 2–3 justify adjoint regularity and differentiation. Theorem 4 concerns compactness of the Gauss–Newton component. The setup uses a simply connected star-shaped scatterer and finite-distance observations; the three-dimensional appendix retains the shape restriction. [Published author copy](https://users.oden.utexas.edu/~tanbui/PublishedPapers/CompactI.pdf).

**Transfer assessment:** use the source-adjoint representation to check signs, conjugation and observation forcing when rebuilding the actual operator. Its theorems do not assert that stationarity forces zero residual. Nor does checking the least-squares gradient for the single functional represented by \(R\) test every annihilator. The observation adjoint must be reconstructed for the exact mixed FF4/Cartesian-\(H^2\) norm, both complete walls and hidden fluid. Compactness supplies neither that classification nor a target-specific price estimate. This is a construction template with explicit geometry/observation mismatches, not a new answer to the phase-weight obstacle already recorded in the earlier advice.

**Card 2 — complex Cauchy products: the two-free-factor hypothesis is decisive.** Busch–Liimatainen–Uhlmann, *Density of Products of Solutions and the Linearized Calderón Problem in an Analytic Background*, arXiv:**2610.19288v1**, submitted 13 October 2026. Theorem 1.1 concerns \(P=-\Delta_g+Q\), with \(Q\) of order at most one, on a compact smooth manifold of dimension at least two. Its standing hypotheses include formal self-adjointness/strong ellipticity, a nonresonant Dirichlet problem, analytic interior coefficients/metric and an analytic accessible boundary patch \(\Sigma\) meeting each component. If \(q\in L^\infty\) is orthogonal to **all** products \(u_1\overline{u_2}\) of smooth \(P\)-solutions with traces supported in \(\Sigma\), then \(q=0\). Proposition 2.1, Corollary 2.5 and §3.3 use localized solution pairs and separately approximated solution families. [Pinned primary version](https://arxiv.org/abs/2610.19288v1).

**Transfer assessment:** this is a recent fixed-background product-density result, but its quantifier is unavailable here. The physical conormal is fixed by the original plane. Real annihilation of \(q_j f_j\) does not provide independently variable complex factors or a volume-coefficient identity. A real kernel is not automatically closed under multiplication by \(i\); polarization cannot be asserted to repair this. Before using the theorem, a worker would need an identity that converts actual annihilation into its all-pairs hypothesis, without replacing the fixed physical factor. Analyticity and nonresonance also require verification; choosing an auxiliary nonresonant domain would not license deleting actual resonant modes. No such conversion was found.

**Card 3 — nonlinear reciprocity: retain the mixed terms.** Wapenaar–Douma, *A unified optical theorem for scalar and vectorial wave fields*, published version, *JASA* **131** (2012), 3611–3626, DOI 10.1121/1.3701880. Correlation reciprocity (10), the scattered/reference decomposition (22)–(34), and the generalized optical identities (50), (59) retain cross terms between two source states. The optical specialization assumes lossless coefficients and a homogeneous exterior. Its acoustic derivation treats volume density/compressibility contrasts, not impenetrable sound-soft walls. [Published author copy](https://www.keeswapenaar.nl/4_Journals/J.Acoust.Soc.Am/Jasa_12.pdf).

**Transfer assessment:** the useful method is to apply the complete two-state Green identity before taking real or imaginary parts, retaining every mixed response. A sound-soft boundary version needs its own justification, not an assumed infinite-contrast limit. Distinct auxiliary illuminations lead to scattering columns whose *differences between the geometries* are not controlled by the given one-plane residual. Coincident illuminations recover the diagonal energy relation rather than a classification of variable boundary weights. Introducing auxiliary waves is permissible; silently treating their responses as additional small data is the mismatch. Positivity for each passive system also does not make the difference of their responses positive. No fixed-frequency implication from this identity to complete real compatibility was found.

**One worker-useful interface: a common-observer adjoint compatibility test.** Start with one arbitrary continuous **real** functional \(\lambda\in X^*\). Construct its two boundary adjoints \(a_D(\lambda),a_B(\lambda)\) from the same full observer, with conventions fixed by
\[
\lambda(\operatorname{Obs}E_j^+g)
=\operatorname{Re}\langle g,a_j(\lambda)\rangle,
\]
where the pairing is Hermitian trace duality and is represented by physical surface integration only when justified. For the ordinary complete-wall operator, the conditions to check are the undivided real products
\[
\operatorname{Re}(q_j\overline{a_j(\lambda)})=0,
\qquad j=D,B.
\]
The earlier advice already identifies the local form \(a_j=i b_jq_j\), with real \(b_j\), away from conormal zeros. The unpaid issue is the coupled PDE restriction on these weights and its pairing with the actual residual. Keep the undivided conditions at zeros; do not infer that the weights are constant. If effective phase/retuning columns are included, add their adjoint conditions only through the proved physical map.

The decision-bearing proposed target is an explicit estimate, on the declared actual seed family,
\[
\sup_{\substack{\lambda\in\ker L^*_{\mathbb R}\,,\ \|\lambda\|_{X^*}\le1}}
|\lambda(Z)|\ \le\ C_*e^2,
\qquad e=\|R\|_X,
\]
for \(Z=R\), or for a precisely defined, physically justified correction with \(\|Z-R\|_X\le C_0e^2\). State every dependency of \(C_*,C_0\) and a usable relative-error threshold; an unspecified constant for one fixed nonzero residual says nothing. This is a **requested lemma**, not an estimate supplied by the sources. A negative answer instead requires an actual-PDE functional with a quantified pairing on this target. Such a compatibility estimate would still leave affordable control norms, near-annihilator estimates and nonlinear realization unpaid.

Two bookkeeping points matter for that test. First, declare whether \(X\) is the physical outgoing-observation subspace or an ambient product; functionals vanishing on every physical observation should not be mistaken for physical obstructions. Second, the supplied optical functional uses \(Q=\partial_NU_D\) on the reference outer wall. Its second-order pairing does not by itself establish that it annihilates the actual operator using \(q_B\). Test that membership before naming an “optical cokernel,” then account for the complete remaining kernel. The cited native facts and AUTHOR diagnostics were used only to understand the assignment; this audit did not independently verify them.
