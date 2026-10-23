# Real shape control: narrow literature advice

ADVICE_ONLY — sub66, 2026-10-23 UTC. Continuation after process exit.
No fact, acceptance, physical half-step, endpoint, or new probe is claimed.

**Finding.** This bounded search found no transferable result that pays for the ordinary component of the actual residual using the two real boundary shapes and the original incident plane wave. Two primary readings are useful: Harbrecht–Hohage makes the real adjoint explicit; Chesnel supplies a finite-channel shape-control analogue. Neither supplies the missing full-observation range classification, variable-weight cancellation, or affordable target-specific approximation. This is a statement about the sources and sections checked, not an exhaustive absence theorem.

The earlier moving-mouth advice remains **untried counterpressure**. Nothing here supplies its required actual target pairing or physical budget.

## Starting point and avoidance of repeated work

Before external searching I consulted the project PROBLEM.md, OPERATOR.md, expert guidance, and the complete literature/SURVEY.md, including its latest original-residual/Runge-price additions. Relevant previous readings included:

- literature/notes/Kirsch_1993_shape_interface_20261021.md;
- literature/notes/N_actual_shape_source_evolution_20261021.md;
- literature/notes/Serranho_2007_single_plane_conormal_20261021.md;
- literature/notes/1708.06307v1_C3_range_scope.md;
- literature/notes/Onofrei_2014_C_fixed_incoming_20261022.md;
- stages/20261011T061631Z/results/helpers/REAL_SHAPE_SOURCE_AUDIT.md;
- this activation's ORDINARY_CONTROL_QUOTIENT_ADVICE.md, MOUTH_QUOTIENT_PROBE_ADVICE.md, and relevant Gevrey/dual-price advice.

The existing real-shape source audit already separates complex boundary data from real shape data and identifies the Kirsch/IKS transfer problem. I therefore did not repackage complex Runge density or the two unknowns in a shape/density integral system as two physical shape controls. A global-memory read of f8021d4e541e1e67 confirmed that this distinction was already recorded. These are project advice records; their fact references were not independently reverified in this literature task.

## The two carrying readings

**1. Harbrecht–Hohage, “Fast methods for three-dimensional inverse obstacle scattering problems,” JIEA 19(3) (2007), 237–260.** Primary [author manuscript](https://num.math.uni-goettingen.de/hohage/obstacle3D.pdf); [published DOI](https://doi.org/10.1216/jiea/1190905486). The usable input is the real-Hilbert-space adjoint factorization in §5, especially Theorem 3 and Corollary 4. The [reading card](../../literature/notes/Harbrecht_Hohage_2007_real_shape_control_20261023.md) records the hypotheses and mechanism.

Exact reading boundary: author manuscript §§1–3, printed pp.1–7; the closing geometry-constant warning in §4, p.11; and all of §5, pp.11–14, including both proofs. In the web extraction these are source lines 0–535, 1207–1211, and 1212–1710. Discretization proofs and numerical experiments were not audited. The author manuscript has 20 pages; it is not the publisher's 24-page typesetting.

Access limitation: the primary PDF was readable through the web tool's cached text, but direct byte retrieval failed. The saved [primary-source excerpts](../../literature/papers/Harbrecht_Hohage_2007_author_web_excerpts.txt) are explicitly marked as text extraction, not a downloaded PDF. Overbars are unreliable in that extraction. I do not transcribe its detailed conjugation/radiation conventions as verified formulas. Publication metadata was cross-checked on the authors' institutional records; manuscript revision date and equivalence to the published typesetting were not checked.

**2. Lucas Chesnel, “A few techniques to achieve invisibility in waveguides,” arXiv:2511.09172v2, 16 September 2026.** Primary [version record](https://arxiv.org/abs/2511.09172v2), [PDF](https://arxiv.org/pdf/2511.09172v2), and [HTML](https://arxiv.org/html/2511.09172v2). This author treatment credits earlier joint work. The [reading card](../../literature/notes/2511.09172v2_real_shape_control_20261023.md) isolates the relevant Dirichlet argument.

Exact reading boundary: setup on printed p.4; §I.3.7, pp.24–27, Propositions I.19–I.21 and proofs; §§II.1–II.2, pp.32–35, including Proposition II.1 and its proof; §II.4, pp.37–38, Proposition II.2, Remark II.3, and the correction argument; §II.8, pp.45–46. Local text lines 118–150, 1525–1735, 1980–2208, 2265–2375, and approximately 2745–2795 locate those reads. I glanced at §II.3 but did not audit numerics. Other Neumann/resonator constructions, Chapters III–IV, and the cited book's error-estimate proof were not read. A complete [PDF](../../literature/papers/2511.09172v2.pdf) and [text extraction](../../literature/papers/2511.09172v2.txt) are saved; carrying equations were cross-checked against the primary HTML.

## Transfer assessment at the actual obstruction

The following is my comparison with the existing project interface, not a theorem asserted by either source.

Write the actual ordinary map, using the project's conventions, as

\[
 O(f_D,f_B)=\operatorname{Obs}\left[
 E_D^+(q_D f_D)-E_B^+(q_B f_B)\right],
 \qquad f_D,f_B\ \text{real}.
\]

Here both conormals belong to the same original coefficient-one incident plane wave, both shapes are complete actual physical boundaries, and the observation is the full master space
\[
 X=H^2(A)\oplus H^2(S^2)
\]
with its specified FF4 normalization. The boundary data are linked to the original fields, not independently chosen complex sources.

**Real adjoints are useful bookkeeping, but do not classify the ordinary annihilator.** For the project's adjoint boundary functions a_D,a_B, the relevant conditions remain
\[
 \Re(q_D\overline{a_D})=0,\qquad
 \Re(q_B\overline{a_B})=0.
\]
On nonzero patches these mean a_j=i b_j q_j with real functions b_j. At conormal zeros the undivided equations must remain. The two adjoints arise from the same observation functional; they are not arbitrary densities. The Harbrecht–Hohage factorization helps preserve this real structure. No step in the checked section makes the weights constant, excludes their variable part, or treats the current two-boundary residual.

A Herglotz field in an adjoint calculation is a lawful test field, not an extra physical illumination. The transfer error would be to infer control of a real shape map from a theorem for arbitrary complex Dirichlet data, or to grant freedom to the original q_j. A two-by-two pointwise conormal phase calculation on different walls does not invert O: the two exterior solution operators and the global observation must also be retained.

**Finite-channel surjectivity does not supply full far-field control.** The second reading is valuable because its shape profiles really are real. Its two real correcting coefficients control one complex reflection coefficient. They are not two complete physical boundaries controlling a complex function on S². Its energy identity closes one remaining scalar condition; it does not provide a uniform inverse as the number of observation constraints grows. There is therefore no justified passage from this finite-dimensional construction to the project's full X norm.

**The variable-weight gap survives.** In the existing ordinary-control advice, the optical identity controls the constant-weight integral of Im(R overline(q_B)) at quadratic scale. A globally admissible ordinary annihilator can instead pair through
\[
 \lambda(R)=\int_\Sigma b_B\,\Im(R\overline{q_B}),
\]
subject to all the coupled adjoint conditions. Neither source gives a bound on these variable-weight pairings or proves that only the constant weight survives. This does not construct an order-e annihilator, and arbitrary choices of b_B are not being declared admissible.

**The structured residual has not been put into a local shape-control chart.** A kernel-direction perturbation from an exact reference zero naturally creates a quadratic correction problem. The project's frozen signed source
\[
 R_*=P_C^+g-H^+c
\]
with linked load, Schur feedback, finite physical errors, and all relevant columns has not been shown to be such a perturbation along a small legal normal path from an exact matching pair. Small observation norm does not itself provide a close physical geometry. Neither a Newton regularization algorithm nor the waveguide continuation picture proves that missing implication.

**An unpriced range statement would still be insufficient.** For an actual proposed ordinary-control budget M and error epsilon, a necessary test is
\[
 |\lambda(Z)|\le M\|O^*\lambda\|_{\mathcal U^*}
 {}+\epsilon\|\lambda\|_{X^*}
 \quad\text{for every real }\lambda,
\]
where the control norm on the complete physical walls is specified in advance. This elementary inequality is a diagnostic, not a sufficient physical construction here. Near-annihilators can violate a proposed affordable budget even if the exact annihilator is trivial. Neither checked source supplies the needed M, error scale, actual target pairing, or geometry/reentry costs.

## Concrete input versus unresolved gap

The first paper can serve as a source for rebuilding real shape/adjoint bookkeeping in an already justified worker proof, with the project's radiation conventions and stronger observation norm checked afresh. It does not justify assigning a standalone range or density claim. The second gives a precise finite-channel comparison: a successful correction argument needs an actual reference zero, an explicit real right inverse on the retained outputs, and controlled nonlinear errors.

The missing input remains a positive, affordable fit of the SAME full target by real (f_D,f_B), or a target-specific dual estimate that retains all variable weights and near-annihilators. A useful future statement would name one finite physical instance, its target, complete-wall control norm and budget M, full-X error, and all induced physical costs before invoking either source. No such budget or target pairing was obtained here. Accordingly **no native probe is recommended on this literature evidence alone**. Any mathematical use must be reconstructed by a worker and pass the verifier; this report adds no fact.

## Screened sources that did not become carrying readings

- Kress–Päivärinta, “On the Far Field in Obstacle Scattering” (1999): [primary publisher abstract](https://epubs.siam.org/doi/abs/10.1137/S0036139997332257). Full-text access returned 403; no new proof reading or range claim is attributed to it. This repeats a known access limitation, not a negative theorem.
- Bera–Bonnet-Ben Dhia–Chesnel, “A continuation method for building invisible obstacles in waveguides,” [arXiv:2005.06939v1](https://arxiv.org/abs/2005.06939v1): abstract-level screening only. Its real material-coefficient/finite scattering-matrix setting does not provide the requested actual-boundary theorem. It was not promoted to a third deep reading.
- Leithäuser–Pinnau–Feßler, “Approximate controllability of linearized shape-dependent operators for flow problems,” [primary journal record](https://archive.numdam.org/articles/10.1051/cocv/2016012/): abstract/search screening only. Potential/Stokes flow outputs are not the fixed-wave complex Helmholtz observation; no claimed transfer.

## Search record

Actual web queries, in search order (2026-10-23 UTC):

1. Helmholtz scattering shape derivative "real" "dense range"
2. "far field" "domain derivative" "range" real Kress Päivärinta
3. "scattering" "shape" "controllability" obstacle far field
4. "On the Far Field in Obstacle Scattering" pdf
5. "shape derivative" "real-valued" "range" scattering
6. "far field" "real-linear" shape derivative
7. Helmholtz "shape" "controllability" "far-field" -site:researchgate.net -site:doczz.net
8. scattering "real" "shape derivative" "dense" -site:researchgate.net
9. "inverse obstacle" "derivative" "real Hilbert"
10. "Harbrecht" "Hohage" "Fast Methods" pdf
11. "Kress" "Päivärinta" "1999" "pdf" far field
12. "Landweber iteration for an inverse scattering problem" pdf
13. "obstacle scattering" "range invariance"
14. "obstacle scattering" "tangential cone condition"
15. "shape" "scattering" "real-valued perturbations"
16. "Fast methods for three-dimensional inverse obstacle" euclid
17. "On the Far Field in Obstacle Scattering" Kress Päivärinta site:epubs.siam.org
18. "boundary perturbation" "scattering" "surjective" "real"
19. "shape" "scattering matrix" "surjectivity"
20. "A continuation method for building invisible obstacles in waveguides" arxiv
21. Chesnel "shape" "invisibility" far field perturbation boundary
22. "far-field" "shape derivative" "range" "two" sound soft
23. "Harbrecht" "Hohage" "obstacle" "2007" site:edoc.unibas.ch
24. "Fast methods for three-dimensional inverse" filetype:pdf -site:researchgate.net -site:num.math.uni-goettingen.de
25. "On the far field in obstacle scattering" "kress" -site:researchgate.net -site:scribd.com -site:doczz.net -site:scispace.com -site:scirp.org
26. "real shape" "far field" "two" obstacle
27. "boundary deformations" "dense range" Helmholtz
28. "Fast methods for three-dimensional inverse" erratum correction
29. "A few techniques to achieve invisibility in waveguides" correction erratum
30. "q" "real" "dense range" "obstacle" "derivative" -site:researchgate.net -site:scribd.com -site:doczz.net
31. "shape derivative" "approximate controllability" Helmholtz
32. "shape" "real" "far-field" "annihilator"
33. "two obstacles" "shape derivatives" control range

Two semantic arXiv-theorem queries were also issued, requesting five results each:

- “For scattering of a fixed incident plane wave by a sound-soft obstacle, the derivative of the far-field pattern with respect to real normal boundary deformations has dense range as a real linear operator.”
- “The real shape derivative of the sound-soft obstacle far field operator is given by a real part of a product of normal derivatives; real boundary perturbations control scattering of one incident wave.”

These were search hypotheses, not assertions. The service answered, but its returned candidates did not match the requested transfer. The absence of an exact match is not evidence of a theorem's nonexistence. Narrow correction/erratum queries produced no relevant hit; no comprehensive correction search is claimed.

Global-memory search strings were “real shape derivative far field annihilator actual target boundary controls cheap ordinary component” (explicit project argument failed), then “real shape control annihilator actual residual” and “Harbrecht Hohage 2007 Chesnel waveguide shape real adjoint” with the pinned project. The successful searches led to existing advice; no new memory entry was written.

## Files and operational boundary

Created this report, two literature reading cards, the Chesnel PDF/text, and the marked Harbrecht–Hohage primary web excerpts. Direct-download access files from failed attempts were removed. No survey/route/guidance, actor, gate, Goal, protected state, fact graph, global-memory store, or other project was changed. No mathematical computation, extra illumination, external message, or publication was performed.
