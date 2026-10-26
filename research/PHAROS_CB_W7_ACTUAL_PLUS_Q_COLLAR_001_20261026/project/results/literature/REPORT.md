# W7 bounded literature investigation

2026-10-26 · helper sub2 · **Exploratory literature advice, not a proof or correctness review.**

The sources read do not supply a quantitative estimate for
\(\|F_a-F_0\|_Y\le S/48\) on the already frozen W7 collar path. They do identify useful ways to preserve physical correlations while attempting that estimate. The strongest additional lead is to keep the incident loading and observation factors attached to the resonant inverse, with the full complement retained. A second lead is to compare the two complete boundary/interface problems before estimating their fields separately.

This investigation establishes no new project fact, no second half-block, and no obstruction theorem. Failure to locate a ready-made estimate is not evidence that none exists or that the specified flow fails.

## 1. Scope and inherited material

Read the current task, PROBLEM, INPUT_INDEX and expert guidance; applied the prior-work skill only to this bounded helper assignment. Current guidance contains no excluded-source list. The W5 survey, literature reading/parameter-interface notes and selected normalized-transfer/housing architecture passages were inspected first. Those reports remain advice from a rejected W5 package; their citation inventories can be reused without promoting their mathematics.

The prior W5 literature already supplied:

- complete weak-operator perturbation with the base inverse in the price;
- boundary-integral dependence with the changing physical plane-wave load;
- joint kernel, Jacobian and normal differentiation;
- the ordinary real shape derivative;
- a proposed exponentially normalized, forced channel/receiver defect problem.

Consequently, merely repeating these identities or proving finite fixed-\(h\) derivatives would not add a useful W7 estimate. The new papers below principally sharpen the *organization and limitations* of a potential estimate.

The exact W7 quantity remains
\[
F_\lambda-F_0=C_{\rm corr}(\lambda)-Q_\lambda,\qquad
F_a=R_{\rm phys}(a),\qquad
R_{\rm phys}(\lambda)=F_\lambda-Q_{\rm tail}(\lambda).
\]
These are the task's prescribed interfaces, not facts independently reverified by this helper. In particular, a small \(F_\lambda\) at an intermediate parameter is not a stopping certificate. The sufficient tolerance is \(S/48\). One sufficient uniform derivative comparison is \(v_0/(48b)\), as specified in PROBLEM, because the integration length is \(a=bS/v_0\). This uniform bound is not necessary: a direct finite difference or cancellation in the integral can also suffice.

## 2. Exact sources and what they actually provide

| Source and version checked | Result personally inspected | Applicability boundary |
|---|---|---|
| [Spence–Wunsch 2203.10270v2](https://arxiv.org/abs/2203.10270v2) · [note](../../literature/notes/2203.10270.md) | Theorem 1.1(i), Assumption 2.1, proof by relative weak-operator Neumann series; stronger-space part requires additional regularity | Compatible with complete exterior Helmholtz problems; the actual base inverse and perturbation smallness remain inputs. No frozen collar amplitude is paid. |
| [Dölz–Henríquez 2305.19853v2](https://arxiv.org/abs/2305.19853v2) · [note](../../literature/notes/2305.19853.md) | Assumptions 2.8/4.4; Corollaries 3.3, 4.8–4.9; Lemma 4.10, including actual-load proof | Bi-Lipschitz affine shape family, summable deformation norms, piecewise \(C^{1,1}\); solution-density \(L^2\) and fixed-direction far-field dependence. No quantified W7 holomorphy radius or full \(Y\) price. |
| [Costabel–Le Louër 1105.2474v2](https://arxiv.org/abs/1105.2474v2) · [note](../../literature/notes/1105.2474.md) | Lemmas 4.2–4.3, Theorem 4.5/Corollary 4.6, Theorem 4.8 and proofs | Smooth surface calculus retains velocity differences, physical area and normal changes. Near-boundary potential derivatives lose regularity; separated observations do not give cheap conormal control. |
| [Kirsch 1993](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf) · [note](../../literature/notes/Kirsch-1993-domain-derivative.md) | Theorem 2.1, theorem-page image, selected weak-pullback proof | Fixed incident wave, \(C^2\) boundary/real deformation; outgoing derivative data \(-(v\cdot\nu)\partial_\nu U\). Existence is not a useful integrated comparison. |
| [Griesemer–Hasler 0704.3244v1](https://arxiv.org/abs/0704.3244v1) · [note](../../literature/notes/0704.3244.md) | Entire paper; Theorem 1 and Lemmas 2–3 | Exact full inverse reconstruction, including transformed load and complementary term, under stated Feshbach-pair hypotheses. No small geometry-dependent constant is supplied. |
| [Dusson–Sigal–Stamm 2105.02058v1](https://arxiv.org/abs/2105.02058v1) · [note](../../literature/notes/2105.02058.md) | §1 and Lemma 2.1 with proof | Explicit complementary gap and off-diagonal coupling prices for a self-adjoint isolated-eigenvalue problem. Those constants cannot simply be copied to an outgoing dissipative problem. |
| [Christiansen–Zworski 0903.3611v3](https://arxiv.org/abs/0903.3611v3) · [note](../../literature/notes/0903.3611.md) | Exact loaded scattering formula, unitarity proof and main approximation proof; selected cutoff estimates | Cylindrical ends/product collar; propagating \(L^2\) channels, with evanescent effects retained in the full operator. This is a structural analogy for W7, not a theorem on its Euclidean exterior or \(H^2\) observations. |
| [Behrndt–Malamud–Neidhardt 1511.02376v2](https://arxiv.org/abs/1511.02376v2) · [note](../../literature/notes/1511.02376.md) | Theorem 3.1 proof, regularity setup and selected PDE applications | Scattering expressed through the full Weyl/DtN map. Dirichlet applications Theorems 4.3 and 5.1 are explicitly two-dimensional; some Neumann/Robin applications cover three. Statements are a.e. in energy. |
| [Duyckaerts–Grigis–Martinez 1504.05425v1](https://arxiv.org/abs/1504.05425v1) · [note](../../literature/notes/1504.05425.md) | Entire paper; Theorem 2.2 and weighted-neck proof | A ground resonance, straight thin neck and asymptotic width. No three-mode forced field, collar difference, explicit frozen threshold or new-path Gram estimate. |

The five new PDFs and their one-time extractions are in [literature/papers](../../literature/papers/SOURCES.md). Four inherited paper pairs are reused through local symlinks into this project's supplied materials. Exact reading ranges and limitations are in [READING_LEDGER.md](READING_LEDGER.md). A full paper read does not include independent verification of its cited external inputs.

## 3. Transferable mechanisms and bounded probes

These are proposed probes for main/worker judgment, not established estimates, route allocations, or instructions to launch more actors.

### P1. Compare the complete forced defect before taking separate field norms

Kirsch, Spence–Wunsch and the boundary-integral papers justify organizing each physical family on fixed spaces, with all coefficient, load and observation changes. The \(B_\lambda\) and \(E_\lambda\) families need not have identical topology. A separate pullback of each family does **not** supply a diffeomorphism between \(B_0\) and \(E_1\), nor a free extension of the outer field into its obstacle.

A concrete probe is to construct a justified comparison on a common receiver/interface, or a complete transfer operator \(T_\lambda\). In compatible fixed spaces, the proposed defect organization is
\[
e_\lambda=u^E_\lambda-T_\lambda u^B_\lambda,\qquad
A^E_\lambda e_\lambda=g_\lambda,
\]
where \(g_\lambda\) includes the physical load, transfer/interface terms, and any moment-coordinate terms. Its finite difference would involve
\[
\Delta g-(\Delta A^E)e_0.
\]
The task is to estimate the *observed action of this combined forcing*, with the appropriate observation commutators retained. Writing this algebra alone is not a result. Constructing \(T_\lambda\), proving its domain and observation compatibility, and controlling the actual defect at the frozen parameters are the substantive obligations.

**Useful output:** an integrated estimate for the paired physical response, or a quantified bound on one of its actual forcing components over the required motion. An estimate on two unrelated full fields is unlikely to preserve the desired cancellation. Observation smallness at \(\lambda=0\) cannot be substituted for a near-wall bound on \(e_0\).

### P2. Keep radiation, physical loading and observed lift attached to the inverse

The Mahaux–Weidenmüller and Weyl-function formulas show a recurring structure: the coupling that creates the incident load is tied to the dissipative part and to the observed output. Their proofs retain those factors while resolving apparent inverse singularities.

For W7, a possible **conditional normalization to test**, once the actual identities and positivity have been rebuilt, is
\[
\widehat Z=M-ikG,\quad G=\mathcal F^*\mathcal F>0,\quad
\mathcal F=F_h/t_h,\quad M=M^*,
\]
\[
A=G^{-1/2}MG^{-1/2},\qquad
\widehat H\,\widehat Z^{-1}\widehat b
 =(\widehat H G^{-1/2})(A-ikI)^{-1}(G^{-1/2}\widehat b).
\]
This moves the small Gram scale into the physical endpoint factors; it does not eliminate its price. The spectral bound for the middle factor alone does not control changes of \(A\), \(G\), \(\widehat b\), \(\widehat H\), or the background. W6 already has a normalized inverse bound on its original source family, so this rearrangement is not automatically an improvement.

**Focused probe:** estimate the *correlated increment of the complete displayed product and background*, paired with the actual old outer increment. The field-increment sign is \(\Delta U_E=-C_{\rm corr}\), so the corresponding field comparison is with \(-Q\). Charge the actual plane-wave evaluation \(F_h(-d)\): a plane wave cannot silently be replaced by a unit \(L^2\) Herglotz density. Supply \(H^2\) angular and annulus observation bounds, not just radiated \(L^2\) flux.

**What would count:** a sharper actual loaded bound at frozen \(h,\delta,a\), or an explicit term whose size identifies a justified compensation task. Gram positivity, bounded scattering, and a formal normalization do not by themselves imply gain in the target direction or pay \(S/48\).

### P3. Pay the complement separately, with its actual load

Griesemer–Hasler reconstructs the full inverse from the reduced inverse, transformed forcing and complementary inverse. Dusson–Sigal–Stamm's Lemma 2.1 illustrates quantitative control in which a complementary gap and two off-diagonal factors are charged separately.

**Focused probe:** on the actual moment-zero space, identify a compatible pulled complement, prove its new-path inverse bound, and estimate the off-diagonal couplings acting on the actual forced state. Retain derivative/difference terms of the moments and all three physical components. Do not replace the complementary inverse by its formal existence, and do not discard the nonresonant background after solving the three-dimensional equation.

The self-adjoint explicit constants from 2105.02058 are a model for the estimate, not applicable constants for W7's outgoing weak form. A local complementary Neumann radius must cover the required motion or be accompanied by a complete finite-cover price.

### P4. Retain the complete interface map, including closed modes

The DtN/Weyl viewpoint offers a way to compare distinct internal geometries at a common enclosing interface without identifying their material domains. The interior map would include the actual cavities, channels, mouths and complement; the exterior map would keep exact radiation.

**Focused probe:** formulate the full current-geometry gluing equation and its loaded difference, checking the trace spaces, physical normals and measures. If a chosen interior Dirichlet problem has a pole at the fixed \(k\), retain a well-posed full block or prove the suitability of another interface formulation; do not remove modes or assume an inverse. Then ask whether the paired defect is smaller in this representation.

The two-dimensional Dirichlet theorems of 1511.02376 cannot be cited as a three-dimensional certificate. Its a.e.-energy representation cannot be silently evaluated at the frozen frequency. Nor is an auxiliary artificial-interface inverse the new endpoint's incoming56 qualification.

### P5. Adapt a forced weighted neck estimate only after the actual defect is known

The new thin-neck paper gives a useful account of how exponential scale is preserved: retain the weight inside a differential inequality, control its mouth-boundary sign, and only then estimate the field. W5's normalized-transfer report already identifies a more geometry-specific relative-defect construction, including curved propagation and degenerating mouth cells.

**Focused probe:** test the new *inhomogeneous* collar defect in the existing weighted channel/receiver framework. Track the pulled metric, the mouth boundary term and all cut/interface forcing, and bound the normalized observed output at the original \(h\). A Carleman boundary sign valid for a straight neck is not automatically valid after the actual collar transport. The ground-state positivity/Hopf step in the width proof is unavailable for a general complex forced field.

A logarithmic asymptotic or an unspecified sufficiently-small-\(h\) threshold would not be a W7 output. The explicit obstacle to transferring this source is its lack of frozen forced-comparison constants, not a proof that the physical collar response is impossible.

## 4. What these probes must still pay

All useful transfers must remain on the prescribed collar-only path first; a concrete exposed detuning/loading term may motivate the authorized same-root compensation. No citation makes the six cavity controls spare response degrees of freedom.

Every proposed estimate still needs:

1. the actual new-path operator and complete physical forcing;
2. coverage of the consumed amplitude at the fixed \(h,\delta,a,n,k,d\), rather than a newly selected small-parameter regime;
3. conversion to the original \(Y\), with physical normal, area and coordinate factors;
4. the inner/outer correlation needed for \(C_{\rm corr}(a)-Q\), or a sharper direct actual-residual estimate;
5. separate path geometry/cost and actual stopping-endpoint consumer qualification.

The literature does not authorize dropping the physical third component or angular modes, reusing the old fixed-housing box on a new housing, differentiating a \(C^0\) source error, replacing the input residual, or treating radiation positivity as a signed \(X\)-gain.

## 5. Search coverage and leads left unpromoted

Four theorem-service queries covered paired shape differences, thin-neck forced effective operators, physical-coupling scattering formulas, and complete pulled-operator/load differences. The service answered; the first searches were weak/adjacent, not outages. An explicit-project shared-memory query errored; a retry on the configured project succeeded with no matches. No other project's store was searched.

Web searches varied terminology across domain/shape derivatives, common deformation, rough-surface perturbation remainders, thin-neck resonant amplitudes, Feshbach/Schur reconstruction, effective scattering Hamiltonians and DtN/Weyl formulas. Primary arXiv, institutional and publisher sources were used for the substantive findings. Current-version checks caught the v3 correction in 0903.3611.

The supplied seeds 1709.01845 (elastic obstacle scattering), 2001.10279 (two-dimensional two-layer phaseless inverse scattering), and 1710.01518 (magnetic quantum waveguides, current v2) were checked at primary abstract/history level only. They were not read as proofs, downloaded, or used as W7 inputs. The rough-surface quadratic-remainder paper, 2408.01194 on penetrable shape holomorphy, 1709.00894 on excited resonances, and finite-deficiency Weyl formulas remain leads. They supply no claimed estimate in this report. The inherited Martinez–Nédélec 2012 paper was inspected only through its opening setup/result and was superseded for this investigation by the broader straight-neck paper above.

No numerical or symbolic computation, worker/private-memory read, new helper, fact submission, review invocation, route-board change, or outward publication was performed. The next mathematical decision belongs to the project's main agent, using these probes and their explicit missing inputs.
