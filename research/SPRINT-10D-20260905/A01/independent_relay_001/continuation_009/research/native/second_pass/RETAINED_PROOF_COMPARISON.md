# Actual comparison with the retained phase proof

RH_MODE=RETHLAS_ONLY. Same mathematical lead, post-first-pass and post-reveal context. Original target remains the exact fixed k,d and coefficient-one plane wave. This file records comparison, not a new proof or a replacement goal.

The full supplied A_RETAINED_PHASE_WINDING_FULL.md was read, including its auxiliary proof and dependency audit. It contains the same substantive necessary-winding theorem as the first-pass SCOPED_THEOREM_PACKET.md. Both construct a bounded region using G_i minus the closure of the unbounded common exterior, prove physical phase rigidity by the oscillatory incident ray, use an amplitude cutoff and bounded phase truncation, and conclude a nonzero phase period in every nonzero component.

The differences do not create a new mathematical result:

- The retained cutoff test is chi_epsilon T_M(phi); first pass used eta_epsilon squared times T_M(theta). Their weighted energy estimates perform the same operation.
- The retained phase lemma assumes finite energy and div J=0 directly, so its abstract statement is actually more general than the first-pass Helmholtz-only statement.
- The retained H01 argument cuts off complex amplitude and uses analyticity to make the zero set negligible. First pass used signed real-component truncations and the Sobolev zero-level gradient property. Both settle the same boundary issue.
- The retained vortex has R=1/k, making its zero set exactly one ring. The first-pass arbitrary-R version contains this case and gives the same countertest. Its broader parameter notation is not a distinct original-target advance.

Accordingly the first-pass winding result is an independent rediscovery of retained work, not a new contribution beyond that source. No old file or old memory is amended to rewrite the chronological initial judgment; this new comparison supplies the now-known exposure fact.

The retained proof's unresolved implication is also unchanged: the full physical obstacle conditions must exclude the bounded winding-bearing region, or an exact physical pair must be constructed. Repeating the phase-energy proof or a spherical no-vortex grid will not advance it.

## New supplied candidates and use boundary

The M50 and M51 direct statement packets were read. Their verification requests were described as running at handoff; no verdict is used as a premise. M50 concerns a second-jet obstruction around an auxiliary complex-dipole two-sphere base, with a distribution-Herglotz curvature restriction. M51 distinguishes that restriction from merely pointwise Herglotz membership plus local-field smoothness. Their full optional files are large dependency bundles; only relevant complete arguments will be read and checked before importing any conclusion. No assumption that an arbitrary original ambiguous pair belongs to either local auxiliary family is justified.

## Selected further research

Explore at most three mechanisms:

1. Direct physical shape variation with the incident plane wave fixed: derive what exact equal-data deformation permits, and attack the inference from infinitesimal rigidity to global injectivity.
2. Parameter topology of incident fields: inspect the complete M51 construction and test whether stronger analyticity or uniform growth closes its escape. This is diagnostic for a continuation route, not a change of the original incidence.
3. Global nodal-boundary realization: analyze whether a fixed exterior germ permits distinct isolated smooth zero boundaries, and whether analyticity/compactness can connect or eliminate them. This is the global question that any local route must actually address.

The lead will pursue the third mechanism alongside bounded independent work on the first two. No preverified-idea gate is imposed.
