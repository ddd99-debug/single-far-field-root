# Verification result

Terminal verdict: PROVED

This verdict is restricted to the submitted theorem “Two odd-charge continua of actual coefficient-free whole-wall pairs.” The required native JSON verdict is `correct`. It does not promote the original fixed-plane conjecture or any global endpoint claim.

## Run and authority boundary

- Run: `20260913T071646Z_240d8e5f91fc`.
- RH_MODE = AUDIT_RH.
- Visibility: user-supplied statement/proof and the current isolated verification workspace. Prior verdicts and other workspaces were not used as premises.
- Model: gpt-6-astra with ultra reasoning, confirmed by the local configuration and inherited by both mathematical helpers.
- Skills applied in order: verify-sequential-statements, check-referenced-statements, synthesize-verification-report.
- No runtime/package installation, Git branch modification, publication, canonical-control edit or Goal action was performed.

## Theorem and hypotheses

The target retains the original k>0, unit direction d and plane exp(ik d dot x). The normalized compatibility entry is precisely row 1 for the full forcing f, column 0, on u in [0.08,0.09]. The proof must establish the actual physical coefficient map, its uniform desingularized expansion, the uniform matrix bound, and two compact connected exact-zero subsets over every sufficiently small closed nonnegative t interval.

All these are local assertions near the explicit auxiliary base. The statement does not require a simple root, isolated roots, a selected zero graph, injective geometry parametrization, or a physical t=1 endpoint.

## Ordered dependency reconstruction

1. **C, physical base and all-mode inverse.** The common l=0,3 radial zeros and Wronskian normal factors agree with the explicit formulas. The phase factors never vanish on the real walls. Expanding Im(B# E(Zh)) gives the stated scalar operator with all intermediate M e_i M modes. Row 0 is exactly redundant. The radial recurrence bounds, forward and backward tail bounds, finite core certificate and full forcing majorant establish the infinite inverse. The finite N=200 vectors are only residual-tested approximants. Entire velocities and a genuine outgoing reconstruction follow from the superfactorial coefficient bounds and the coprime B/B# cancellation.

2. **Actual-source bridge and finite correction.** The weakly singular complex-surface estimates, sphere combined-field eigenvalues and real-rotation covariance concern the actual inverse density. Their exact harmonic rotation norm gives the asserted source coefficient decay and three-dimensional extension, including both axes. The inversion-symmetric annular graph conversion, variable-Q margins, prescribed first-field identity and finite degree-1/2 controls are consistent. The projected finite correction does not itself assert an outer zero trace.

3. **N, exact-width outgoing propagation.** The variational conormal sign and outgoing DtN are correct. The exact rotation norm retains the quarter-power conversion. The regular conformal gauge preserves the spherical angular operator and removes the pole singularities. The Green Wronskian, derivative jump and outer-load sign agree. The increasing angular weight cancels the forward radial decay exactly; the resulting Neumann solution glues to the actual outgoing exterior. The normalized propagation and inverse retain their stated factor order.

4. **R, deformed real projection.** The real coefficient decomposition avoids division by an individual complex normal. The conversion from Legendre coefficients to the weighted Hilbert norm is correct, and the tail Schur argument plus bounded-solution uniqueness completes the full inverse there. Variable Q is normalized before comparing operators. The projected derivative leaves exactly one real scalar; the signed physical flux controls it after a genuine nonlinear update.

5. **J, uniform iteration.** Differentiated covariance supplies the higher polynomial-weight estimates. The actual normals have sufficient rotated Sobolev regularity for the needed multiplier bounds. The fixed pole disks and explicitly corrected H-3delta derivative domain avoid an unaccounted margin loss. The Laurent formulas realize both real normal velocities and the modulus increment. The outer tangential residual term is retained. The complex-Q construction supplies a bounded holomorphic actual-residual map on fixed smaller spaces; Cauchy estimates give the quadratic loss used in the recurrence. The doubly exponential residual bound keeps every step in the uniform geometry neighborhood and gives a positive limiting annulus and two whole zero walls.

6. **K, full-cylinder physical coefficient map.** Compactness and the uniform base factors permit one construction for every u and chi. Starting with residual O(t), rather than O(t^2), still meets the proved iteration hypotheses. The first control increment has the positive compatibility sign c=t C(u)(cos chi,sin chi)^T+O(t^2); all subsequent increments are O(t^2). Thus H is the actual continuous desingularized map on a common cylinder.

7. **A, compact-continuum lemma and physical transport.** Generic finite triangulations give zero arcs with signed cap counts. A nonzero cap degree forces a cap-joining arc; Hausdorff compactness yields a connected exact-zero limit. This proof also applies to rectangles. The physical-record map is continuous and retains t, so connectedness, compactness and interval projection pass to its image. Scalar source normalization is exact and extends continuously at z=0.

8. **O, uniform C00 and odd sectors.** The complete degree-14 residual of the degree-12 parameter polynomial covers all supported rows and the rigorous remaining tail. Its final error-corrected enclosure implies 202<C00<242. The phase cuts are therefore nonzero. The two rectangle degrees coincide at t=0 by the phase shift and orientation-preserving target negation; their sum is -2, so both are -1. Boundary homotopy preserves these degrees for the actual H. Applying A separately yields two disjoint parameter sectors, each with full t projection.

9. **Final source/physical assertions.** On either exact zero set both real controls vanish. For t>0, Im z=-t sin(chi)/(1-t) has the asserted strict half-plane sign. It is zero precisely at t=0, where z=0; both compact source images contain zero if the interval starts there. This does not assert disjoint normalized images at zero or geometry injectivity across records. Exact rotation/scaling restores the original k,d.

## Computational evidence

Both complete supplied certificate programs were replayed unchanged with the authorized installed interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`

Both exited 0. `base_audit/replay_comparison.json` records JSON-identical agreement with the submitted outputs. Sources and raw logs are retained in `base_audit/`.

The new certificate gives, uniformly on the entire u interval:

- normalized full residual upper bound: 0.0590542018493003525...;
- full bounded-solution error upper bound: 0.4724336147944028200...;
- exact C00 enclosure: [202.1976051417733826110..., 241.8231513607728384694...].

The inverse factor 8 and infinite forcing tail were checked analytically as well as in the certificate arithmetic. A replay alone was not used to infer the infinite equation. The five finite nonresonance calculations were also replayed from the supplied radial definitions; higher degrees are excluded by the stated energy argument.

## Reference checking

All eight reference groups were queried through the required theorem search first. The exact cited sources were then checked in primary texts. Their contextual definitions and limited roles agree with the proof. In particular the source holomorphy, ordinary Sobolev shape calculus, analytic Newton and global continuation references were not treated as substitutes for the manuscript's specific analytic or compact-topological arguments.

The exact source links, theorem numbers, contexts and retrieval limitations are in `reference_checks.json`. Raw first-stage search results are in `arxiv_search_raw.json`. The Mawhin primary paper was available as an author-uploaded full text after publisher/CiteSeer retrieval failures; those failures were not treated as evidence of falsity.

## Findings, scope and first open arrow

There are 34 persisted statement-check records, 8 reference-check records, zero critical errors, zero gaps, and zero failed checks. The detailed records are consolidated in `audit_packet.json`, with independent analytic detail in `analytic_audit/findings.json` and the root topological checks in `root_checks.json`.

No unsupported implication was found within the submitted scoped theorem.

Exactly one first original open arrow remains: construct actual coefficient-free distinct whole-wall pairs approaching t=1 while retaining the endpoint criterion's uniform meridian width, derivative bounds and positive physical difference-quotient lower bound. No such sequence is established here.

## Reproducibility

Read the supplied `prompt.md` in its written order alongside the ordered reconstruction above. Replay `base_audit/cert_base.py` and `base_audit/cert_odd.py` with the authorized interpreter in an isolated writable directory. Compare their outputs with the retained JSON and inspect the analytic infinite-tail proof separately. The topological and nonlinear convergence claims are analytic proof checks; no finite numerical residual or formal-assistant build was substituted for them.

The final machine output is `verification.json`; `STATE_DELTA.json` records only this scoped audit, and `DEPENDENCY_GRAPH.mmd` displays its dependency boundary.

