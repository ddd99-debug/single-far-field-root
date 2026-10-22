# Continuation005 result

Terminal verdict: CHECKPOINT

problem_id=relay001/main. RH_MODE=RETHLAS_ONLY. The unchanged original objective is full fixed-k, fixed-d, coefficient-one plane-wave uniqueness for every admissible smooth obstacle, or an exact distinct admissible physical pair. Neither alternative has been established. The following new global structural results passed fresh complete native verification.

## Strongest justified new result

Fix one physical far-field datum and let F be its full original admissible obstacle family. No connectedness of the obstacle or boundary, symmetry, nesting, size or spectral restriction is imposed. There is a common containing ball B_R. For L>R set

    M = #{n in N_+^3 : pi^2 |n|^2/(4L^2) <= k^2},
    N = 2^M,    h = M+1.

For every reference D in F, at most N different unbounded common exteriors E(D,H) occur. At most N members contain D, and every inclusion chain in F has at most h members. Finitely many actual members generate a filled outer envelope containing ALL members of F. That envelope is regular open and carries the common zero-boundary exterior field, but it is not asserted smooth or admissible.

For every integer m>=0, the subfamily F_m with at most m connected boundary components is finite. An explicit bound is

    b_m=1,    b_j=h[1+(N-1)b_{j+1}]  for j=m-1,...,0,
    |F_m| <= b_0.

Thus any infinite original fiber must have unbounded boundary-component counts. This statement does not prove that any F_m is a singleton, or that the unrestricted F is finite.

The new mechanism is a global encoding by the real nodal domains of a FIXED physical field. Each excluded nodal domain lies in the common ball, and its compact truncations give an H_0^1 function with exact energy quotient k^2. Orthogonality and the cube sine basis give M; relative regular-openness recovers E from the finite nodal selection, including crossing pairs and hidden pockets. Combining that result with the fully supplied prior whole-component propagation proof gives the component-gain/containment-cell recurrence above. This is not a repetition of the original phase or eigenvalue-multiplicity deduction, and does not assume a finite span of physical fields.

## New pocket implication and exact failed-step construction

For every actual physical same-data pair, the closure of all bounded common-exterior pockets is uniformly positively separated from the unbounded common exterior. Every pocket has boundary patches of both obstacle colors, on which the difference field has traces -U_2 or U_1. Those traces are not known to vanish.

The exact cap-shell construction in the complete proof retains smooth obstacles with connected individual exteriors, the same fixed coefficient-one incident wave, homogeneous exterior Helmholtz equations, outgoing radiation, and exactly equal full far fields. Its two fields agree in the outer component but differ everywhere in the inner pocket. The exposed crossing is an orthogonal closed circle. Its own-boundary values have modulus at least 3/4, so it deliberately fails the required Dirichlet condition and is NOT a physical counterexample. This gives a global continuation-path obstruction even when both fields analytically extend through their own complete boundaries.

## Fresh verification and exact inputs

| Packet | Actual native disposition | Scope |
|---|---|---|
| finite_envelopes_v1 | correct; 0 critical errors; 0 gaps | Finite common exteriors, finite generating envelope, bounded inclusion height |
| global_structure_v2 | correct; 0 critical errors; 0 gaps | All preceding conclusions, finite component strata, physical pocket separation and exact auxiliary countertest |

Each packet preserves its full statement, complete blueprint, exact pre-call verification_request.json, full verification_raw.json, unchanged structured verification.json, and byte-identical scoped blueprint_verified.md. The second packet contains all four full local proof dependencies byte-for-byte; it does not rely on a previous PASS as a mathematical premise. Both reports are author-side native evidence, not the final nonauthor audit required for original completion.

Proof SHA-256 values:

- finite_envelopes_v1: 36aceebf04bad536fcfb4547a0f67b726a512ca1352f9dedb0ba02e7cf35b588
- global_structure_v2: 6ca6010d906f888695e80f610c4740c718fc3a69f969e9c442fe3a13512cce5e

global_structure_v1 and its complete prepared request are preserved with STATUS.json=NOT_RUN. Before submission, its Windows text-writing behavior was replaced by exact UTF-8 byte embedding in v2. This was a packaging revision, not a verifier rejection; no report is fabricated for v1. The native schema exposes only statement/proof, so a requested 3600-second timeout could not be passed as an argument. The existing verifier was used unchanged.

## Further actual repair tests retained separately

CAP_SHELL_PHYSICAL_REPAIR_TEST.md proves that changing a common complex amplitude cannot repair the auxiliary pair: reflection forces the scattered fields to be exactly zero on the exposed equatorial circle, where the incident wave is exactly 1. The required equation is 1+c*0=0. Any further repair must change geometry or density splitting.

FINITE_FIBER_TO_UNIQUENESS_TEST.md refutes a proposed abstract upgrade by the exact proper analytic map T(t)=(t^2-1,t(t^2-1)), whose derivative is never zero, whose fibers have at most two members, and for which T(-1)=T(1). Finite fibers and local injectivity cannot alone supply original uniqueness. Its physical infinitesimal calculation states the differentiated-scattering hypothesis explicitly.

These two supplementary route diagnostics were developed after the second request was frozen. They are preserved as exact attempts, are not premises of the verified theorem, and have no separate native verification report.

## One first open arrow

Eliminate, or exactly realize with the prescribed physical field, a distinct admissible same-data pair within the finite-envelope alternatives.

The finite lists, finite component strata and pocket collar do not eliminate that pair. The auxiliary construction fails full zero Dirichlet data. No original global blueprint_verified.md, original Goal completion, final nonauthor audit or formalization is claimed.

## Preservation and reproducibility

All 404 earlier relay inputs/results and mathematical downloads captured in FROZEN_BASELINE.json remain unchanged; see FROZEN_CHECK.json. The input/freeze boundary is exactly continuation005. All new filesystem outputs lie in this directory; native memory remains under relay001/main with append-only records. No earlier frozen source, proof, rejected version, certificate or script was modified. No installation, runtime replacement, model downgrade, paid API, reset redemption, new dispatcher, B action, Git/GitHub action, publication, merge, control edit or Goal manipulation occurred.

The complete source audit is SOURCES.md; actual attempts are RESEARCH_ATTEMPTS.md and the helper documents; operational resumption is RESUME.md; dependency relations are DEPENDENCY_GRAPH.mmd. VERIFICATION_INDEX.json and the exact raw reports identify the actual runs. audit_outputs.py verifies prior hashes, exact request text, exact embedded dependencies, raw/structured report identity and verified-copy identity. CHECKSUMS.sha256 covers every current-lane file except itself. The mathematical proofs are symbolic; no floating-point calculation or numerical residual is a premise.
