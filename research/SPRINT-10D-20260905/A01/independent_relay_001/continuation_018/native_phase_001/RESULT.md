# C018 research result

Terminal verdict: **CHECKPOINT**

Original alternatives A and B remain **UNRESOLVED**. There is no original-problem blueprint_verified.md and no claim that a scoped acceptance solves the fixed-incidence inverse obstacle problem.

RH_MODE=RETHLAS_ONLY. Contract A_INDEPENDENT_RELAY_V1_20260908. Required model gpt-6-astra / ultra; effective backend identity UNVERIFIED. One support agent was used and reused for two bounded audits; it spawned no agent. No Device B, Git/GitHub, Goal, service configuration, installation or external-workspace operation was performed.

## Strongest completed work and evidence

1. **Independently accepted scoped obstruction.** A Helmholtz field with real traces on two concentric spheres cannot have the imaginary part of the prescribed traveling plane wave plus an O(1/r) correction. This excludes explicitly differentiable insertion of the plane wave into a real auxiliary two-sphere zero-wall pair, allowing arbitrary smooth velocities, critical normal-derivative zeros and any shell multiplicity. The actual native service returned correct, critical_errors=[], gaps=[]. The exact statement, proof, request and raw response are in scoped_continuation/. The service's own report explicitly limits the acceptance to this scope.

2. **Exact failure of the finite-mode continuation attempt.** Every finite plane-wave truncation can solve both complete linearized radial zero-wall equations with real smooth velocities. The full plane instead forces outgoing odd-degree coefficients of magnitude 2l+1, so its Hankel series diverges at every fixed radius. The shell-energy proof establishes the obstruction without relying on asymptotic estimates uniform in degree. The finite calculations and large actual growth are reproducible; they are not original-problem certificates.

3. **Two nonlinear repairs were actually worked through.** An explicit min-max bound excludes even nondifferentiable plane-insertion paths in a specified neighborhood of adjacent radial zero spheres. A separate second-order calculation excludes quadratic delayed insertion at a dipole pair with a THREE-dimensional shell eigenspace and complete critical equators: the critical traces force a divisibility condition and radial first velocities. These extensions have full author derivations in NONLINEAR_REPAIRS.md; they have not been independently verified.

4. **A full outgoing phase repair succeeds, but fails the zero-wall test exactly.** Allowing a real trace on r=1/(2k) and an imaginary trace on r=1/k produces an actual infinite outgoing correction to the coefficient-one plane wave. The bounded support audit proves all-mode convergence, Sommerfeld radiation and nonzero spherical means on BOTH surfaces. These spheres therefore are not sound-soft zero boundaries. This is an exact countertest to extending the common-phase obstruction, not a physical counterpair.

5. **The full physical system and its first two variations are preserved.** For each complete sheet, S_j q_j=p throughout D_j, with q_j the physical normal derivative; equal far fields are equivalent to equal layer potentials on one entire plane above both. The audit retains bounded hidden common-exterior pockets, resonance density ambiguity, grazing trace singularities and evanescent modes. A sequence of genuine compact-source radiating fields gives propagating/evanescent flux ratio (2kh)^(2m+1)/(2m+1)!→0, ruling out the attempted class-wide flux bound. First- and second-order coupled sheet equations are derived in COUPLED_PHYSICAL_SYSTEM.md.

## One first open arrow

For arbitrary admissible obstacles, establish or refute the implication
\[
S_jq_j=p\ \text{throughout }D_j\ (j=1,2),\qquad
S_1q_1=S_2q_2\ \text{on a full plane above both}
\quad\Longrightarrow\quad D_1=D_2.
\]
All q_j here are smooth densities on the entire corresponding boundary; the full interior equations identify them as physical normal derivatives. An exact distinct pair satisfying the premise would resolve alternative B. Neither that pair nor a proof of the implication has been obtained.

The specific new obstruction to the current approach is the variable complex phase of the physical normal derivatives: real wall velocities impose phase alignment, but the exact phase-repair example shows that phase constraints plus outgoingness can be compatible without yielding zero walls. The missing condition is their joint realization with both full interior reproductions. This is a researched impasse, not evidence that the implication is false.

## Concrete next executable test

COUPLED_PHYSICAL_SYSTEM.md derives a new exact range equation at a complex dipole two-sphere base:
\[
(T_2^{a,b}-\overline{T_0^{a,b}})\bar f
=\bar p_b-\overline{T_0^{a,b}}\bar p_a,\qquad
f=(1-\mu^2)g,\quad g\in C^\infty[-1,1].
\]
The propagation operators retain their complete Hankel coefficients. Determine its range with a convergent outgoing solution, then test the preserved second-order interior equations. This is future work, not a completed construction or a replacement completion condition.

## Reproducibility and limitations

- Run exact_tests.py with the installed interpreter to reproduce the exact rational Helmholtz checks and the separately labeled floating-point diagnostics.
- Run nonlinear_checks.py for the exact rational neighborhood margin.
- Run support_fixed_plane/exact_checks.py for the compact-source flux ratios. The follow-up audit also preserves its exact 861-case coefficient-check program and output.
- Read scoped_continuation/verifier_request.json and verifier_response.raw.json for the actual independent verification. The native MCP code's timeout default was inspected and is 3600 seconds.
- CHECKSUMS.sha256 covers the local input, reference/comparison files, produced artifacts, public sources and native memory, excluding checksum manifests themselves.
- The automatically growing runtime transcript is preserved as raw_logs/native_transcript_snapshot.md; that immutable snapshot is checksummed instead of the live log.
- The original complete statement is copied verbatim into the final statement section of blueprint.md. That file is an explicitly incomplete research blueprint and was NOT submitted as a complete proof.
- No floating-point diagnostic, auxiliary incidence, local result, derivative, phase-only surface, support agreement or scoped verifier verdict is promoted to the original alternatives.

See EXPOSURE_AND_RUNTIME.md for the exact read order and the correction to the coarse exposure sentence in INITIAL_JUDGMENT.md. All initial and failed-route artifacts are preserved.
