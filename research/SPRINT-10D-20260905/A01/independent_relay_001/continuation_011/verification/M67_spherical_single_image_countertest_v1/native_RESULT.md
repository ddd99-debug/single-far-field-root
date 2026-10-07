# Bounded proof verification result

Terminal verdict: PROVED

This verdict applies only to the submitted three-part countertest. The required verification schema records it as `correct`.

Run: 20260909T040544Z_23dff32adc85
RH_MODE: AUDIT_RH
Model policy: gpt-6-astra / ultra, inherited by both independent mathematical helpers.
Allowed history: user-supplied theorem and full markdown proof, specified exact PDF, primary formula references, and independent current-run derivations.

## Theorem and hypotheses

For every k,R>0 and exterior source y in R^3 with Y=|y|>R, the constructed outgoing exterior Dirichlet Green field cannot have an analytic continuation across the sphere satisfying (Delta+k^2)u=C delta_y* as a distribution on all B_R for any complex C, where y*=R^2y/Y^2.

On an annulus avoiding the origin, the negative Kelvin extension of Delta v=-delta_y has interior coefficient (|y*|/R)^(N-2) for every N>=2.

For the explicit actual harmonic exterior ball Green field in dimension 3, a continuous kernel smooth near (Y,Y) with K(Y,Y)=-k^2(Y^2-R^2)/(4Y) gives, at some fixed r>Y near Y, the nonzero angular term K(r,Y)/(2pi) log(1/tau)+O(1).

## Dependencies and proof evidence

The root completed 52 explicit sequential deduction checks across all seven proof sections. Two independent helpers reconstructed Sections 2-3 and Sections 4-6. Their conclusions were checked against the root's derivations rather than used as proof by consensus.

The exact series has a geometric factor (R^2/(Yr))^l and every fixed derivative adds only polynomial factors in l. The addition formula cancels the boundary data. A fixed-sphere layer representation proves radiation after taking the trace limit. Matching Cauchy traces permits distributional patching; elliptic regularity and the spherical-harmonic radiation calculation force the global homogeneous remainder to vanish. Boundary cancellation would then require C=lambda exp(ik(1-lambda)d), which varies on a nondegenerate interval.

The Kelvin correction follows from the full inverse determinant (|y*|/R)^(2N). The Volterra coefficient follows from an exact completed square and an asinh endpoint calculation, with the smooth kernel replacement giving a bounded remainder.

Standard mathematical dependencies are spherical Bessel definitions/identities, spherical harmonic completeness, Green's identity, elliptic regularity, smooth distribution pullback, and elementary estimates. Cited DLMF formula normalizations, variables, convergence domains and limiting regimes were checked against primary sources. No reflection theorem under criticism was used as an accepted premise. See SEQUENTIAL_AUDIT.md and reference_checks.json.

## Exact original-source audit

Source: [WIAS preprint 1952 (2014)](https://www.wias-berlin.de/preprint/1952/wias_preprints_1952.pdf).

SHA256: c17c05cc119633dbba454921cb580264d9fded861fe2b28b80861bdbac86584c.

Printed pp.4-6 (PDF pages 6-8) were read completely, rendered and visually checked; printed pp.7-8 were read for the subsequent application. Equation 2.2 is expressly on B_R. No finite-y origin or ray exception is present. All of Remark 2.1 was examined.

The first false equality in the source's displayed Kelvin proof is the second equality in Equation 2.6, which omits the Dirac pullback determinant. Separately, the inverse Volterra singularity-preservation step does not justify restoring the removed ray. Finally, annular exhaustion omits the origin and supplies no removability proof. These are findings about the criticized source, not errors in the submitted proof.

## Scope limitations

No claim is made about a later or published version, author intent, other uniqueness conclusions, the original fixed-plane problem, an original plane-wave counterpair, or the minimal singularity set of the actual continued Helmholtz Green field. No numerical or formalization premise is used. The original project claim is not promoted; canonical control state and Git branches are unchanged.

## First unproved or false line

Submitted bounded proof: none identified.
Criticized source: the Dirac replacement in Equation 2.6 is false; its other unsupported transitions are specified above.

## Reproducibility and completion

Read SEQUENTIAL_AUDIT.md in order and inspect statement_checks.json and reference_checks.json. Rerun source_audit/reproduce_source.ps1 using the already installed tools to verify the source hash, extract text and render the original pages. This is evidence preparation, not a numerical theorem test. Raw theorem-search outputs are preserved in source_audit/arxiv_source_queries.json; the helper's retrieval query and result inventory are recorded in reference_checks.json.

The required JSON output is verification.json. Format validation is performed by validate_verification_output and the file is written by write_verification_output. CHECKSUMS.sha256 binds the result artifacts. All declared bounded verification conditions are met when those writes and checks succeed.
