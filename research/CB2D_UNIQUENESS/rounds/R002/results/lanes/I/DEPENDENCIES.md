# Lane I dependencies and exact boundary

| Claim | Dependencies actually used | Source/proof | Limitation |
|---|---|---|---|
| Interior smooth zero wall analytic | Helmholtz interior analyticity, harmonic leading polynomial, analytic implicit-function theorem | INTERFACE_CHECK.md I, proof supplied | Does not analytize original inner wall |
| Actual source/full annular kernel equivalence | H1_0 trace, smooth elliptic regularity, zero-extension Cauchy uniqueness | INTERFACE_CHECK.md II, mechanism and proof supplied | Keeps complete resonance kernel; does not exclude q |
| Every-index b formula | Jacobi-Anger series, integer-order identities, exact Wronskian | INTERFACE_CHECK.md III; DLMF 10.4, 10.5, 10.12 | Recurrence alone leaves complex scalar |
| Actual Riemann period | Local analytic outer wall, closed Riemann one-form, original q/F source | ZERO_WALL_RIEMANN_PERIODS_001.md | No forced nonzero-deck zero return |
| Global product continuation | Original smooth Jordan source, zero-winding logarithms, integer H0 kernel expansion | GLOBAL_PRODUCT_SOURCE_GROWTH_002.md G.1-G.3 | Domain is G_- x G_-*, not all C² |
| Source growth and two phases | Explicit compact-source integrals, elementary entire-series majorants, unit p p#=1 | Same file G.4-G.5 | Requires controlled sheet and source-separated fixed-coordinate compact |
| Atomic smoothing failure | J0 simple zeros, analytic implicit-function theorem, exact plane-wave representation | ATOMIC_SOURCE_EXTENSION_001.md | Real dependent phases and extra incoming atoms; not physical target |
| Endpoint route failure | Full logarithmic potential and open-path source correction; smooth inner wall only | ENDPOINT_ATTEMPT_003.md | A new source-dependent continuation theorem is needed |

Savina arXiv:1009.1262 was read for nonlocal reflection structure, including its proof endpoint mechanism, but no global theorem from it is imported. Exact extracted reading ranges are in ZERO_WALL_RIEMANN_PERIODS_001.md. The primary local PDF is downloads/I/savina_1009.1262.pdf and is not part of the lane publication payload.

The allowed root stress test M_ANGULAR_OPERATOR_STRESS_002.md was read completely after the root message. It reinforces that abstract angular properties are insufficient; no claim in this lane depends on realizing that operator as obstacles.

Selected-history full reads and hashes are in READING_MANIFEST.json. The R001 FAILED_SOURCE_BRIDGES_002.md remained author research rather than accepted authority.

