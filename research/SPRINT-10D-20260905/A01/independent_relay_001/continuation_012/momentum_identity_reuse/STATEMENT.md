# Original-plane total momentum identity

RH_MODE: RETHLAS_ONLY. Required preset: gpt-6-astra / ultra; effective
backend: UNVERIFIED. This is a bounded author-side proof packet. The parent
owns verification; no verifier or formalization was invoked here.

## Theorem statement and hypotheses

Fix the original k>0 and d in S². Let D be any bounded open subset of R³
with C∞ boundary and connected exterior G_D=R³\closure(D). D and its
boundary need not be connected. Let

    p(x)=exp(ik x·d),       U=p+s,

be its physical sound-soft field: (Δ+k²)U=0 in G_D, U=0 on ∂D, and s is
outgoing. Normalize the far field by

    s(rθ)=exp(ikr) f(θ)/r + O(r⁻²).

Let ν point outward from D into G_D and define

    T[U]=Re(∇U⊗overline(∇U))
          −(1/2)(|∇U|²−k²|U|²)I,
    F_D=−(1/2)∫∂D |∂νU|² ν dS.

Then exactly

    F_D = k²∫S² (d−θ)|f(θ)|² dθ,
    4π Im f(d) = k∫S² |f(θ)|² dθ.

If D is nonempty, then

    F_D·d = k²∫S² (1−d·θ)|f(θ)|² dθ > 0.

The coefficient of the incident plane wave is precisely one throughout.
No geometric, spectral, size, or connected-component restriction is added.

## Local source-free consequence

If Ω is any bounded smooth domain with closure(Ω) contained in G_D, then

    ∫∂Ω T[U]n dS=0.

If also U=0 on its whole boundary, then

    (1/2)∫∂Ω |∂nU|² n dS=0.

It is essential that the enclosed whole region is source-free. Merely
assuming ∂Ω is contained in G_D does not imply this conclusion.

## Component restriction and first limitation

For disjoint components, the total F_D is the sum of their force integrals
computed with the joint physical field U_D. The theorem gives the strict
forward sign for this sum. It does not give that sign for each component
in the scattering background of the others. Its effective incident field
is not the standalone p, and flux cannot be moved through another obstacle.
Section 8 of `PROOF.md` states the exact background identity. This helper
does not separately construct a negative-force component.

Force zero on a hypothetical added boundary is a necessary condition for
that boundary to be a whole zero surface of the unchanged physical field.
The first still-unsupported arrow toward an original equal-data construction
is the converse: zero integrated force does not establish U=0 on the whole
boundary. Neither original alternative is resolved by this identity.

## Dependencies and reproduction

`PROOF.md` supplies the stress, Green-pairing, optical, and momentum
calculations. Standard smooth exterior regularity, the outgoing far-field
expansion, Green's identity, spherical harmonic completeness and analytic
unique continuation are stated where used. No numerical calculation is
a premise. `SOURCES.md` records the primary-literature normalization check.
The exact artifact/source bytes are recorded in `CHECKSUMS.sha256`.
