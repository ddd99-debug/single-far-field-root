# Scoped verification result

Run: 20260909T080955Z_2ee7ec0415d4

Terminal verdict: PROVED.

This verdict applies only to the supplied eight-item scoped statement. The native proof-verification verdict is "correct". No original uniqueness/nonuniqueness alternative is resolved or promoted.

RH_MODE=AUDIT_RH. Allowed history: the current complete user task packet, explicitly supplied accompanying material, local verification instructions, and public primary literature. Requested model/effort: gpt-6-astra / ultra for root and both helpers. Effective backend: UNVERIFIED. No Lean or formalization claim.

## Statement and hypotheses

The audited theorem fixes real k>0, d∈S² and the coefficient-one plane wave p(x)=exp(ik x·d). Physical D is bounded, smooth and open, possibly disconnected, with connected exterior. U=p+u^s is its outgoing sound-soft field.

The result verifies: (1) the parallel-axis and real invariant multiplicity obstruction for separated rotational zero chambers; (2) stable exclusion of equivariant perturbations of the first-l=1 ball; (3) auxiliary analytic annulus and solid-torus multiplicity constructions, the latter with connected exterior and a unique continuous rotation axis; (4) conditional fixed-k shape moments and both exact test matrices; (5) the real moving-trace law, Green identity and cokernel, including divisibility at zeros; (6) compact projected control, its real adjoint and exact Hilbert range; (7) the all-degree outgoing spherical-transfer estimate and smooth nonrange example; and (8) the conditional same-fixed-k,d coefficient-one full-far-field bridge.

All chamber, differentiability, smoothness, separation and connected-exterior assumptions are retained exactly where used. The compact right-inverse prohibition concerns closed targets with the inherited norm of a fixed L²/Sobolev space, as in the supplied derivation.

## Dependencies and proof evidence

AUDIT_STEPS.md contains the full root reconstruction in supplied order. The separate spectral and supporting audits are in spectral_audit/. The complete source-specific shape-derivative reconstruction is in potthast_audit/RESULT.md. Native statement_checks and reference_checks retain structured findings; a frozen copy is provided in MEMORY_SNAPSHOT.json after final synthesis.

The root independently reconstructed the harmonic-lift foundation, outgoing angular derivatives, local generator commutation, sector min-max and rank comparisons, parity crossings, regular polynomial torus geometry, logarithmic axis-capacity cutoff, sector continuity, real shape algebra, flux signs, Poisson-kernel convention, real singular-value range criterion, all-degree Hankel argument and exterior uniqueness bridge. Finite arithmetic and helper agreement were not mathematical premises.

The required native arXiv theorem searches were performed before web fallback. Potthast's complete relevant primary proof, including notation and final continuity lemma, was read and its fixed-p specialization checked. The source's unrestricted C¹-input operator-norm claim is broader than justified; the fixed analytic plane wave has the required uniform Taylor estimate directly, so the current theorem has no resulting gap. The disconnected extension follows from diagonal local estimates, smooth off-diagonal blocks and componentwise interior impedance uniqueness. Source failures and caveats remain in the records.

Primary sources:
- [Potthast 1994](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf): derivative source, applied with fixed analytic incidence and smooth separated geometry.
- [Stefanov–Uhlmann](https://www.math.purdue.edu/~stefanov/publications/obst.pdf): exact diagnostic local-uniqueness statement verified against its full three-page text; not a premise of items 1–8.
- [Borges–Lai, arXiv:2005.01541v1](https://arxiv.org/pdf/2005.01541v1): complete relevant theorem and proof checked for the stated method comparison; not imported to impose symmetry on D.

No prior M8/M11 verdict or historical read claim was used as evidence. Reused mathematical ingredients needed by this theorem are explicitly proved in the packet. Historical operational assertions are not newly attested by this audit.

## Computation and reproducibility

Only the authorized installed interpreter was used:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B exact_shape_tests.py
    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B exact_mode_test.py

Run from this result directory. The local scripts reproduce the supplied executable logic; comments/docstrings were minimally adjusted. Both commands exited successfully. Exact normalized shape moments are zero and diag(0,0,1). The annular rational lower bounds are 140/27, 216700/81 and 72554/27. The mode script passed 7007 exact assertions through degree 80, with matching supplied exact sample values. Raw stdout, execution records and exact JSON are retained. Floating logarithms are diagnostics only.

No computed crossing parameter, numerical eigenvalue certificate, physical full-zero wall, scattered-field construction or equal-data pair was produced. The all-degree and existence conclusions rely on analytic arguments.

## Scope limitations and first open arrow

No unsupported mathematical line remains within the eight-item theorem.

The single first open arrow for the original construction route is:

> Realize a useful admissible chamber Ω as the complete complex zero boundary of a coefficient-one physical U_D, with closure(Ω) compactly contained in G_D and G_(D∪Ω) connected.

The auxiliary torus eigenfunctions do not establish this premise. Necessary linear compatibility does not prove nonlinear realization or physical impossibility. Separated rotational tests do not cover every overlapping, nonrotational or rough discrepancy. These are explicit scope limits, not omitted parts of a claimed unrestricted theorem.

## State and artifact discipline

Only new artifacts in the isolated verification workspace and native run memory were written. Canonical controls, Git branches, Device B, other workspaces, Goal state and publication state were not changed. No runtime/package installation, downgrade, paid API, purchase or redemption occurred.

STATE_DELTA.json records the isolated scoped verification result, not a canonical promotion. DEPENDENCY_GRAPH.mmd separates the proved scoped implications from the open physical-realization premise.

CHECKSUMS.sha256 hashes static artifacts only. It excludes itself, runtime-owned live log.md and prompt.md, native live memory, and the postmanifest CHECKSUM_VALIDATION.json. INPUT_PACKET_SNAPSHOT.md and MEMORY_SNAPSHOT.json are frozen copies. The postmanifest validation may hash the manifest, creating only a one-way dependency. The nested Potthast manifest hashes only its static subfolder; it cannot point back to the root manifest. No checksum dependency cycle is introduced.

