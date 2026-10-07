# Exact abstract operator countermodel — NONPHYSICAL

RH_MODE: RETHLAS_ONLY. History visibility: AGENTS.md, the original
`data/relay001/continuation_012.md`, public source searches, and fresh own work
only. Required preset: gpt-6-astra / ultra; effective backend: UNVERIFIED.
This is an author-side bounded countertest; no native verifier was invoked.

## Hypotheses and conventions

Fix any original direction d in S² and any k > 0. Put A = 4π,
κ = k/(2π), and H = L²(S²,dσ). Distributions act complex-linearly on smooth
test functions; a function g is identified with φ ↦ ∫gφ dσ. Thus δ_d has
coefficient exactly one. A smoothing kernel acts on a distribution in its
second variable. The inner product is linear in its first variable.

## Abstract countermodel theorem

There exist distinct unitary operators S₁,S₂ on H, with

    Sⱼ = I + iκFⱼ,

having all of the following properties:

1. Each Fⱼ has an infinite-rank, jointly real-analytic integral kernel
   fⱼ(θ,ω); in particular it is compact and smoothing.
2. Reciprocity holds exactly:
   fⱼ(θ,ω) = fⱼ(−ω,−θ).
3. Each Fⱼ is normal and satisfies the exact optical operator identity
   Im Fⱼ = (κ/2) Fⱼ*Fⱼ.
4. The real part (Fⱼ+Fⱼ*)/2 has exactly one positive eigenvalue, counting
   multiplicity, and infinitely many negative eigenvalues.
5. The L² nullspaces of F₁, F₂, and F₁−F₂ are all zero.
6. Nevertheless, the same nonzero coefficient-one incident column occurs:

       F₁δ_d = F₂δ_d = (2i/(κA)) 1.

7. The extended distributional nullspace is exactly

       ker_D′(F₁−F₂)
       = span_C { δ_d, δ_−d − (2/A)1 }.

   Thus it is two-dimensional, contains the nonsmooth distribution δ_d,
   and has zero intersection with L². The individual distributional
   nullspaces ker_D′ Fⱼ are also finite-dimensional, of dimension at most 3.

In particular, F₁−F₂ itself is an injective, infinite-rank analytic
smoothing operator on L² with a nonzero point mass in its finite-dimensional
extended distributional kernel.

## Dependencies

The proof is in `PROOF.md`. It uses polynomial/spherical-harmonic smooth
approximation on S², Gram–Schmidt, absolute convergence of holomorphic
polynomial series, and the spectral theorem for compact self-adjoint
operators. Their relevant statements and instantiations appear in the
proof. No external obstacle theorem or retrieved paper is a dependency.

## Scope and first limitation

This is a NONPHYSICAL model. No bounded sound-soft obstacles are constructed,
and no physical realization of these kernels is asserted. It is not
alternative B of the original problem. The stated operator properties,
including the additional finite-positive-spectrum condition, do not by
themselves prove alternative A.

The first unsupported physical arrow is: an additional theorem specific to
sound-soft obstacle scattering must exclude the singular difference-kernel
behavior exhibited here for a hypothetical equal-data pair of distinct
admissible obstacles. Such a theorem is not supplied by finite-dimensional
L² nullspaces, reciprocity, analyticity, unitarity, or the stated sign alone.

## Reproduction

Follow the explicit polynomial enumeration, finite linear operations, and
weights in `PROOF.md`. All identities are exact; no numerical truncation or
floating-point observation is used as evidence. Files are hashed in
`CHECKSUMS.sha256`. Source-access provenance is in the matching log directory.
