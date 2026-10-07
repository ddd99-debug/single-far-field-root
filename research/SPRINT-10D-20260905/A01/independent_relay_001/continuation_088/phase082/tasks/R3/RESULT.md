# C088 R3 — normal-derivative testing cannot erase its own physical source

Verdict: CHECKPOINT.

Original target: UNRESOLVED. RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH, NOT_INDEPENDENTLY_VERIFIED, NOT_FORMALIZED. New history-aware replacement context; not blind and not reused C087 context.

The actual nested normal-density mechanism was tested with full E, every original inner wall and the unchanged actual exterior derivative q2. Equal far fields make the shell restriction φ a Dirichlet eigenfield. Replacing an admissible value test by V·∇ψ changes its Helmholtz equation by [Δ,V·∇]ψ and generally also changes its inner-wall data. The exact formula is

    ∫Γ2(Pψ)bar(q2) −∫Γ1(V·ν1)q1^ψ bar(q1)
      =−∫Ω bar(φ)[Δ+k²,P]ψ.

For a genuine normal lift V=ν2 on Γ2, V=0 on Γ1, and ψ=φ, the positive normal self-pairing ||q2||² is exactly the negative forcing pairing. Attempting to cancel the forcing by a correction with both wall values zero has Fredholm obstruction ||q2||²>0. It is impossible. Moreover every actual physical test trace obeys

    ||U1^h|Γ2−q2||_L² ≥ ||q2||_L²,

even with arbitrarily large test-density norm. This gives a precise failure of the normal-test repair; it does not exclude q2∈N(E).

On the **complete** E the obstruction matrix is exactly the negative normal Gram form −Gρ, where Gρ(η,ζ)=∫Γ2ρ(Nη)bar(Nζ). For ρ>0 it is positive definite because N is injective on the complete E. The obstruction is independent of the interior vector-field lift and any added scalar multiplication term. Thus those repairs cannot cancel it by mixing other resonant modes.

A complete local first-order check shows that an operator P=V·∇+a preserving every local Helmholtz solution at fixed k>0 has V a rigid-motion field and a constant. If it also preserves all inner zero values, the remaining rigid field cannot be strictly outward on the full outer wall. This classification is classical; its application and exact retained-source calculation are the packet's contribution.

The hostile return uses the actual C087 concentric-ball auxiliary resonance b−a=π/k. Its original value pairing is zero while the normal self-pairing is exactly 16π² and its retained commutator pairing exactly −16π². The corrected homogeneous normal test does not exist. The same pair has a normal-trace approximation gap 4π. Its incidence is √(4π)j0(kr), explicitly not the original coefficient-one plane. The old radial resonance itself is reused, not claimed as new.

Complete statements, proofs, source context and scope: `NORMAL_TEST_PROOF.md`. Exact endpoint replay and diagnostic quadrature: `normal_test_check.py`, `NORMAL_TEST_CHECK.json`, `normal_test_check.log`. The mathematical claims do not rely on the floating-point diagnostics.

The first open arrow is to control the extra source terms of a genuinely new test strongly enough to exclude the actual original q2∈N(E). Merely replacing value tests by normal tests or adding a zero-wall correction cannot do it. No general original uniqueness or exact original counterpair follows.

Discarded paths: initial N(E)/ball-tail interface and phase-current pivot were identified by root as old and removed from the main contribution. See `FAILED_ATTEMPTS.md`. No verifier, descendant, external model session, install, service/configuration, Git, Goal or Device B action occurred.
