# Verification result

Terminal verdict: AUDIT_FAILED

Run_id: 20260913T025932Z_2abca86edc18
RH_MODE: AUDIT_RH
Allowed history visibility: supplied statement and proof, verifier instructions, and supplemental primary-source formula checks only.
Mathematical model policy: gpt-6-astra / ultra for the verifier and both bounded independent helpers.

The strict full-markdown verification result is `wrong`: zero critical errors and one gap. The gap is confined to the additional coefficient-route application in G.6. The conditional compactness theorem in G.1-G.5, with the supplied radial foundations, has no detected error or gap.

## Statement and hypotheses audited

The exact input is preserved in [prompt.md](prompt.md). Its SHA256 is
`69e7d9ab0c076f236ea7ff36fd27014efe67165e136ca9548a92b999e7a62b3f`.

The theorem fixes the same positive Helmholtz wavenumber, unit direction, and coefficient-one plane wave. It assumes actual nested smooth whole-zero-wall pairs with connected exteriors, common outgoing scattered fields, globally entire incidences converging locally smoothly to that plane, the exact revolution/shell parametrization G3, and the uniform extension, derivative, distance and orientation bounds G1-G2.

The task is to verify that conditional implication. Existence of the approaching sequence and of a global coefficient route is not part of the implication's proof.

## Sequential verification and dependencies

Detailed deduction records are in `../../memory/20260913T025932Z_2abca86edc18/statement_checks.jsonl`. Root records follow the document's mathematical order; six additional records independently check the radial foundations.

1. **B.1 radial formulas.** Both Frobenius series, their normalizations, the Wronskian, and the logarithmic derivative asymptotic hold. The complete y-series ratio bound uses m|2l-2m+1| >= l, including indices beyond l. The finite Hankel formula yields the full outgoing infinite harmonic expansion: for r >= R1, freeze absolute polynomial bounds at kR1, leaving the factor C(l+1)/r times (R/R1)^l. This supplies a summable bound uniform in the observation radius.
2. **B.1 functional facts.** The degree-dependent collar trace argument gives the H^(1/2) weight; its exponential extension gives the bounded right inverse. Angular tail control and compactness of finitely many radial modes prove annular H^1-to-L2 compactness.
3. **B.2 actual variational DtN.** The pulled-back coefficients use bilinear inverse transposes correctly. Positive imaginary spherical DtN eigenvalues give injectivity, and the compact perturbation argument gives invertibility at every fixed positive k. The inner-normal minus sign in the conormal density is correct. For real embeddings the operator is the actual outgoing exterior DtN, with the reference surface Jacobian; it is not a freely selected operator.
4. **G.1 actual nonzero shell field.** Local convergence to p makes q_n nonzero eventually. An entire outgoing Helmholtz field is zero, and connected-exterior unique continuation prevents a nonzero exterior total field from vanishing throughout the shell.
5. **G.2 physical geometry.** Conjugation and upper-half positivity supply the radial bounds. Combining meridian distances with the azimuthal squared-distance term proves the full three-dimensional m,M bi-Lipschitz bounds. Holomorphic symmetric divided differences extend through both poles and give analytic regularity without axis singularities.
6. **G.3 upper-modulus exclusion.** Pullback gradient energy is bounded below by m^3/M^2 times reference energy, while mass is bounded above by M^3 times reference mass. The radial Dirichlet inequality yields exactly k^2 >= m^3 Q^2 pi^2/[M^5(1-Q)^2]. Its divergence excludes Q approaching 1.
7. **G.4 lower-modulus exclusion.** The affine remainder is O(Q^2) on a relative annulus; rescaling and Cauchy estimates make the real surface an O(Q) perturbation of the unit sphere through the poles. The combined-layer sphere spectrum is (l-i)/(2l+1), including l=0. The quadratic normal-area cancellation and Schur estimate give the full L2 operator perturbation bound and inverse. Single-layer and double-layer kernels scale by epsilon and epsilon^2 respectively, giving the actual O(Q) scattered-field estimate away from the bounded moving centers. The separated outer-axis zero trace contradicts |p|=1.
8. **G.5 geometry and field limit.** Compact modulus range supplies a fixed extension neighborhood and all-derivative holomorphic convergence. The lower distance bound survives and keeps distinct analytic nested limit walls separated. A tubular collar smaller than that separation permits domain pullbacks equal to identity near the outer wall. The fixed-domain outgoing Dirichlet operator is invertible; norm convergence of the pulled-back operators and data gives H^1 convergence of the actual fields. Local elliptic estimates give the whole outer zero trace in the limit. Exact spherical DtN preserves outgoingness and the identical full complex far field. The limiting scattered field is nonzero because its inner datum is -p.
9. **G.6 application.** Dividing actual fields by t and the algebraic formula p + lambda^(-1)q0 are correct. The subsequent uniform parameter-bound assertion is not supplied by the hypotheses or a definition of q0.
10. **Main theorem.** Its physical conclusion depends on B and G.1-G.5, which pass. The user's separate full-markdown acceptance rule nevertheless requires reporting the additional G.6 gap.

All substantive theorem assumptions have an identified role. The initial angular weighted spaces and the choice p=1/4 are unused background, with no missing endpoint-theorem dependency.

## First unproved line and only open arrow

Location: G.6, [prompt.md line 197](prompt.md#L197).

> Since u,chi range over a compact cylinder, q0 and all its derivatives are bounded on each fixed compact set.

First open arrow:

`Compact parameter cylinder -> uniform C-infinity_loc bounds for q0`.

The proof does not define q0, a fixed finite expansion for it, or continuous/bounded dependence on the parameters. A compact parameter domain by itself is insufficient.

For an exact diagnostic example, on [0,1] x S1 let q0(u,chi)(x) = a(u) j0(k|x|), where a(u)=1/u for u>0 and a(0)=0. Each member is a single globally entire regular Helmholtz mode; j0(k|x|) is understood by its entire power series at the origin. With u_n=1/n and lambda_n=n, lambda_n^(-1)q0(u_n,chi)=j0(k|x|), which does not approach zero. This diagnoses the unsupported compactness inference. It is not an actual two-obstacle counterpair and does not refute the conditional compactness theorem.

## Repair

Define q0 as a fixed finite sum of globally entire regular Helmholtz basis functions with uniformly bounded parameter coefficients, or establish continuity of its parameter map into C-infinity_loc on the compact cylinder. Either supplies every local derivative bound and proves lambda_n^(-1)q0 -> 0. Alternatively omit G.6 and its application claim from this standalone theorem proof.

The separate missing existence of an unbounded-lambda actual sequence and its uniform geometry remains correctly disclaimed by the submitted proof; it has not been promoted here.

## Reference audit

No identified external-paper theorem, lemma or definition is cited. Therefore the mandatory arXiv-first paper-citation workflow has no applicable citation to query. Internal references resolve to the supplied radial and G sections; the undefined G.6 family is an internal missing premise, not a falsely attributed paper.

As supplemental corroboration, the spherical Hankel convention agrees with [NIST DLMF 10.47.10](https://dlmf.nist.gov/10.47#E10), and the finite polynomial agrees with [NIST DLMF 10.49.6](https://dlmf.nist.gov/10.49#E6). The actual bounds and applications were checked directly.

## Reproducibility and scope

- Preserve prompt.md and verify its hash above.
- Read the proof sequentially and compare the statement_checks and reference_checks channels.
- Reconstruct the explicit single-mode diagnostic example for the only failed inference.
- Read the failed_checks channel; its finding is included verbatim in verification.json.
- The native validate_verification_output tool accepted the schema, and write_verification_output successfully wrote the required JSON.
- CHECKSUMS.sha256 records the immutable audit artifacts and final memory files. The pre-existing harness log.md is excluded because it may be populated after this verifier returns.

No numerical experiment, external paid API, package installation, formal proof, opaque axiom or model consensus is used as mathematical evidence. No source proof, branch, device-B workspace, canonical state, publication state or Goal status was changed. The original submitted version is preserved in prompt.md. This scoped audit cannot close the original full mathematical problem.

