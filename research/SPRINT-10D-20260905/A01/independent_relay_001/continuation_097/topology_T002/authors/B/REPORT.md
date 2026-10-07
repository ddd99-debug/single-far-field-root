# Role B substantive bounded report

Terminal verdict: CHECKPOINT.

CB=UNRESOLVED. SC=UNRESOLVED. Complete scoped author candidate B-CN is available; nonauthor review and verification are NOT_SUBMITTED. The author made no verifier call, spawned no agent, and performed no Goal/Git/service/install/account action.

## What was obtained

A complete exclusion proof for strictly nested no-shared-wall materials with common finite C_N rotational symmetry and fixed plane incidence oblique to the axis. If R_L bounds the outer distance to the axis and floor(N/2)>kR_L, their full original-plane far fields cannot agree. The proof retains the entire Dirichlet shell realization and both actual Cauchy datasets (-q1,q2). It does not assume simple eigenvalues or prescribe a freely chosen two-phase shell field.

The nonautomatic calculation is the full cyclic-character bound

    integral |grad v|² >= mu_r²/R_L² integral |v|²,
    mu_r=min_{ell in Z}|r+ell N|.

It is valid even when the shell is not continuously axisymmetric: zero extension using zero traces on BOTH real walls makes the angular Parseval argument legal on full circles. Every angular index m=r+ell N remains present. The original coefficient-one oblique plane has a nonzero projection into every character, proven by a finite sum of distinct directions and a ray with distinct projected frequencies. Cesaro mean square on that safe unbounded ray tends to 1/N, while a decaying outgoing field's mean tends to zero. Thus at least one required physical sector has no possible shell eigenfunction, regardless of all other resonances.

EXPLICIT_PAIR.md gives, for each fixed k,d, two nonaxisymmetric smooth radial-graph SC materials with N=256, outer radial range [95,105]/k, inner radial range [47.5,52.5]/k and gap at least42.5/k. Neither material has continuous symmetry about any axis. Their exact full far fields differ by B-CN. This is a finite exclusion example, not a same-data pair or numerical near-root.

## Comparison and contribution level

The continuous-axisymmetric oblique-incidence theorem is already Borges–Lai, arXiv:2005.01541, Theorem3.1. Its complete relevant proof and definitions were downloaded and read. Classical Schiffer many-incidence uniqueness rests on the impossibility of infinitely many independent fixed-eigenvalue comparison fields. Common symmetry generates the direction orbit from a single measurement. B-CN replaces reliance on infinitely many orbit directions by an explicit forbidden finite character, with the bound above. It is a finite-cyclic refinement of this standard method; novelty is UNKNOWN, and no worldwide claim is made. SOURCES_AND_NOVELTY.md gives the exact comparison, primary identifiers, read scope and partial-result limits.

The theorem covers an infinite-dimensional class of smooth finite-symmetry materials, including electrically large nonaxisymmetric SC examples. Exact common symmetry and nonaxial incidence are substantive extra hypotheses. It is a limited carrying candidate, not whole-target progress by relabeling an ordinary multiplicity diagnostic.

## General-route boundary and first open arrow

For ANY strictly nested same-data pair, zero-extending u=U1|Omega gives

    (Delta+k²)w=q1 delta_Gamma1-q2 delta_Gamma2.

Projecting this equation under a rotation group that does not preserve both walls creates rotated wall sources. The exact source work is

    W_r=Re[int_Gamma2 q2 conj(P_r w)-int_Gamma1 q1 conj(P_r w)].

It equals the energy integral of P_r w and dominates (mu_r²/R_L²-k²)||P_r w||². Under common symmetry the projected trace vanishes on BOTH walls and W_r=0, which supplies the contradiction. Outside symmetry neither vanishing nor a nonpositive sign is proved.

The ONE first open arrow for this mechanism is: obtain a valid obstruction from this actual two-wall rotation-source work for nonsymmetric strictly nested plane-loaded fields. Simply treating P_r U1 as a homogeneous Dirichlet shell field is the first false line. Axial incidence is separately a declared limit of the proved theorem: all nontrivial incident characters then vanish, so this proof cannot cover it.

## Saved artifacts and reproducibility

- GEOMETRY_AND_EQUATIONS.md: early unchanged derivation checkpoint.
- STATEMENT.md and PROOF.md: complete scoped claim, hypotheses, six supporting lemmas, both actual Cauchy traces, source defect and final proof.
- EXPLICIT_PAIR.md: exact polynomial geometry and all SC/topology/gap/symmetry checks.
- SOURCES_AND_NOVELTY.md: exact source scope and standard-method comparison.
- ATTEMPTS_AND_FAILURES.md: rejected extrapolations and their first failed lines.
- DEPENDENCY_GRAPH.mmd, STATE_DELTA.json, INPUT_CHECK.json, FREEZE_BINDING.json, CHECKSUMS.sha256: dependency/byte records.
- downloads/: primary PDFs and extracted text; RETRIEVAL_LOG.json retains a raw retrieval batch.

The proof is analytic and the example uses exact rational bounds. No floating scattering experiment or numerical certification was performed. Reproduce by checking the explicit definitions and following the numbered proof. Input hash checks are operational provenance, not mathematical evidence of correctness.

All owned tool requests have returned. No reviewer/verifier request is pending or was dispatched by B. This directory is ready for lead comparison and, if selected as a carrying object, the lead's independent nonauthor review process. This author does not pause the Goal or emit lead FINAL_READY.json.
