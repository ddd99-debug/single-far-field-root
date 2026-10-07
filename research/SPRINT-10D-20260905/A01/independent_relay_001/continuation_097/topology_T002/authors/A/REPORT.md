# C097 author A — substantive return

Terminal verdict: CHECKPOINT.

The concrete existence mechanism fails: two distinct finite confocal prolate spheroids aligned with the fixed incident direction cannot have equal full complex far fields for the original coefficient-one plane. A quantitative positive residual persists under a sufficiently small, explicitly defined family of 32 REAL normal controls on the two walls, including controls that break axial symmetry. This is a scoped candidate proof, not a resolution of CB/SC and not a worldwide novelty claim.

## What was actually derived

The family is D(f,a) strictly inside D(f,b), f>0,1<a<b. Its gap is exactly f(b-a); both materials are smooth convex embedded balls. The compact control box c=kf in [1,2],a in [2,3],b in [4,5] has gap at least 1/k and an explicit non-diagonal axial witness. There is no shared exposed wall or hidden common-fluid component.

For the regular angular operator A_c=-partial_eta((1-eta^2)partial_eta)+c^2 eta^2, lambda_n>=n(n+1). Projecting the ACTUAL plane gives the incoming coefficient -S_n(-1)/(ic), nonzero for every n. The outgoing radial solution H_n, normalized by exp(ic xi)/xi, has positive conserved flux and no real zero. Its exact Wronskian with the incident projection yields

    v_n'(a)=2S_n(-1)/[(a^2-1)H_n(a)].

The actual complex channel is this nonzero fixed multiplier times the REAL zero-at-a fundamental solution. If lambda_n>c^2b^2, positivity gives

    |v_n(b)| >= 2|S_n(-1)|/|H_n(a)| integral_a^b dt/(t^2-1)>0.

This excludes the full match for every finite confocal pair, independently of all low-mode shell resonances. It is the first nonautomatic physical calculation, not a restated Cauchy relation or a shell spectral count.

On the compact box, n=10 suffices: 110>100. The lead suggested this improvement after the first draft used n=11; the old draft is preserved. The uniform projected margin gamma satisfies the explicit analytic lower bound

    gamma >= exp(-114) log(6/5)/[sqrt(2)3^(164/3)]>0.

This lower bound is deliberately conservative, not a useful numerical near-root estimate. It follows from endpoint Gronwall and the radial Volterra series without a scattering computation.

## Advertised real controls were tested

Each wall has all real spherical harmonics of degrees 0–3 as normal controls, 16 per wall. A common smooth global collar diffeomorphism T maps the actual nested pair to these two normal graphs. Its derivative bound preserves a gap at least 1/(2k), both ball topologies and each connected exterior.

For the actual changed inner field, pullback gives the exact coefficients J=det DT and B=J DT^-1 DT^-T on a fixed truncated exterior. The whole outgoing DtN on the unchanged outer sphere and b_p=(partial_r-Lambda_out)p remain present. No angular mode is removed when axial symmetry breaks.

The compact family of full outgoing inverses has a finite bound M: this is proved from Fredholm index zero, the positive outgoing flux, full Rellich uniqueness, continuous operator pullback, and a finite cover of the compact parameter box. It is not an assumed spectral inverse. Explicit matrix bounds give

    ||A_t-A_0|| <= C_A |t|,
    ||F_t-F_0|| <= 2C_tr M C_A C_U |t|.

The positive delta in STATEMENT.md therefore prevents an exact root for every permitted finite real control |t|<=delta. Constants involving the inverse are defined exact norms with proved finiteness; no evaluated decimal value for delta is claimed. This finite-change proof is stronger than reporting a shape derivative, while its scope remains a bounded neighborhood.

## Failure and limitation

First false arrow for this mechanism: restored finite shell resonances imply the full original-plane match. The incoming high-order channels rule it out. ATTEMPTS_AND_FAILURES.md gives a genuinely realized exact one-mode resonance that still fails full matching, rather than a hypothetical near-root.

First open arrow toward the original task: construct an actual strictly nested original-plane matched pair outside the excluded family and bounded-control neighborhood. No general channel-decoupling argument applies after arbitrary deformation. CB=UNRESOLVED; SC=UNRESOLVED.

## Evidence status and runtime

- STATEMENT.md and PROOF.md contain the mature author candidate and all carrying estimates.
- GEOMETRY_AND_EQUATIONS.md was saved early, before the full proof.
- Native MCP findings, attempted arrows and refinements were appended under role A and branch C097-A-real-nested-controls to c018_topology/T002, whose memory the lead initialized.
- Required local T002/USER_TASK and staged C096 exact repaired T/P/G/F were inspected. Shared-wall T/P do not apply to this geometry; no C095 inverse or verdict is a premise.
- Public retrieval was generic. NIST pages were downloaded and their relevant text read under this author directory. No private candidate was uploaded to search.
- No numeric scattering search, numerical root, Lean, nested agent, verifier, Goal, Git, remote action, service change or outside-workspace read was performed.
- Verifier: NOT_SUBMITTED. Nonauthor reviews: not performed by this author. All tool requests owned by A have returned. No owned child contexts exist. Caller owns the lifecycle closure of this author context.

The result is ready for the lead to compare against the independent attacks. It does not tell the lead to stop the finite stage.
