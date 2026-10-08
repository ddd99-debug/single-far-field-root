# S2 result — CHECKPOINT

Report class: SCOPED_THEOREM_ONLY. Role: bounded AUTHOR S2, not reviewer. Stop reason: RESEARCH_BOUNDARY. Original CB/SC objectives remain unchanged and unresolved.

The transverse layout changes the source-suppression calculation. A complete author derivation now gives, for actual finite positive-radius sphere additions to the two fixed backgrounds,

    F_1,R,h(R)-F_2,R,h(R) -> alpha (F_1-F_2) in L2(S2),
    alpha=(1+i gamma exp(i phi))/(1+i gamma),
    gamma=2 pi sigma/k, phi=k A^2/2,

with centers x=-Rd+z, |z|<A sqrt(R), z perpendicular d, cell spacing h and real radii b=sigma h^2. For sigma=k/(2 pi), A^2=pi/k, alpha=0. For a fixed nonzero original residual, a fixed fractional full-angle reduction therefore occurs at some finite positive parameter values in this DISCONNECTED class. No exact root or CB pair is asserted.

## What was actually paid

The proof in 002_SOLVED_SOURCE_AND_POSITIVE_RADIUS_REALIZATION.md retains the actual unit-plane source, complete Green kernels, all old/new walls, all sphere harmonics, angular-source derivative norms and old-return feedback. It first derives the complex planar operator, then proves its inverse from its nonnegative real quadratic form. A finite-disk boundary integral proves the area-normalized solved-source limit; the disk-center exception is retained. Flux applied to the SOLVED difference source controls full angular output without assuming a size-independent unrestricted radiation norm. A separate full trace-space coercivity and Galerkin/residual argument realizes the diagnostic by finite positive-radius balls. All 4 pi, h^2 and polar area factors are displayed.

The initial unpaid arrow saved in 001_EXACT_KERNEL_AND_FRESNEL_SOURCE.md is closed at author level by sections 2–8 of 002. No old axial radius-mode theorem was reproved or used as an inverse for the new geometry.

## Precise limitation and stopping boundary

This is growing-support shielding. The old backgrounds remain fixed, the array lies at axial distance R, the disk aperture grows like sqrt(R), and sum b_i is asymptotic to sigma pi A^2 R. The diameter of any realization containing both the old material and these array balls is at least R-C_old-b. In the selected positive-radius approximation h(R)<=R^-1, boundary reach is at most b=sigma h(R)^2->0. Every member is disconnected; the common new walls are exposed. No connected-material or new-connection response cost is paid.

Consequently the same asymptotic family cannot have a common bounded support. This explicit obstruction, together with the unpaid connecting-wall response, is the substantive boundary requested for this variant. No further layouts, radii families, screens or connectors are pursued.

## Single first open arrow

Realize a nonvanishing full all-angle correction in the ORIGINAL connected-material class, with the complete new-wall response and cumulative support/reach costs controlled.

The unsupported implication would be: “the disconnected growing-support limit in (8.1) supplies that connected bounded-geometry correction.” It is not asserted. The bounded-support part is impossible for the displayed R->infinity family by its diameter lower bound. This does not exclude another CB mechanism or finite connected designs.

## Correctness, novelty, state and terminal delta

* Author correctness: a complete scoped author argument is provided; it has not undergone independent review. The two error limits are kept separate and neither has an asserted numerical rate/certificate.
* Limited novelty: this differs from the axial source-suppression calculation and obtains a nonvanishing actual-source return. No literature priority or new general scattering theorem claim is made; its physical use here remains growing-support shielding.
* Actual state: normal author return; no descendants, tool retries, numerical scattering, services, memory, searches, account actions, Git or Goal changes. Current Q verdicts were not read. Requested Astra/ultra is evidenced by the existing dispatch args; actual backend is UNKNOWN.
* Terminal delta: no CB/SC proof, counterexample, connected-material near-root, canonical promotion or accepted carrying theorem. Independent review NOT_RUN; verifier NOT_SUBMITTED; Lean NOT_FORMALIZED.

## Reproducibility and consistency checks

Read 001 for the exact full equations and first saved arrow, then 002 sections 1–9 for the complete derivation and geometric costs. SOURCE_READS.json records actual read scope and hashes. CHECKSUMS.sha256 binds this author's files; no remote readback or archive is claimed.

The coefficient checks are exact: gamma->0 gives alpha->1; phi=0 mod 2 pi gives alpha=1; gamma->infinity gives alpha->exp(i phi), of unit modulus; gamma=1, phi=pi/2 gives alpha=0. In particular stronger/opaque loading alone does not provide contraction. The useful cancellation uses the actual complex solved transmission and the finite-disk Fresnel phase, with positive real capacity. No arbitrary complex source is selected.

Final lane verdict: CHECKPOINT.
