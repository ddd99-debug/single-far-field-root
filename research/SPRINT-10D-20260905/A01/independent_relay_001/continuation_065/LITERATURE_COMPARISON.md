# Phase035 / phase059 / Borges–Lai: checked scope comparison

This archival comparison was written after req1 returned. It is an editorial source comparison, not part of the fresh-verified S/P and not a new mathematical submission. No literature-priority or literature-exhaustiveness claim is made.

## Internal reuse and addition

Phase035/A §6 already proves the rotation-polynomial continuation tool: local finite angular support gives P(L)U=0 on the actual connected exterior without rotating that exterior, angular derivatives of the scattered field remain O(1/r), the plane-wave leading term forces alignment, and the zero-mode polynomial projection exposes a constant-phase contradiction. The exact old section is in dependencies/phase035_A_section6.md with source hash and byte offsets. This is reused work, not a phase059 invention.

Phase059 supplies a different input to that tool: a COMPLETE bounded smooth rotational zero chamber in the actual unit-plane response places U in the complete Dirichlet eigenspace; the circle action and energy bound |m|<=k R_perp give exact finite angular support. No numerical mode cutoff is assumed. The invariant projection's real and imaginary parts must be independent, so dim_R E_0>=2. Application to a strictly nested connected smooth rotational shell retains arbitrary separated common C, even when C destroys symmetry of the complete obstacles. This is new relative to the cited internal phase035 interface; no claim of worldwide novelty follows.

## Primary paper checked

Verified citation: Carlos Borges and Jun Lai, *Inverse scattering reconstruction of a three dimensional sound-soft axis-symmetric impenetrable object*, arXiv:2005.01541v1 [math.NA], 4 May 2020. [Record](https://arxiv.org/abs/2005.01541), [fixed v1 PDF](https://arxiv.org/pdf/2005.01541v1). Theorem 3.1 and its complete proof are on printed pp.6–7. The theorem and proof, not only a search excerpt, were read. The full downloaded paper remains a private retrieval artifact; only citation metadata and the present comparison are archived.

| Issue | Borges–Lai Theorem 3.1 | Exact phase059 scope |
|---|---|---|
| Symmetry | Both complete scatterers have the same symmetry axis. | Only the whole zero chamber is required to be rotationally invariant. |
| Common obstacle | Does not state a theorem allowing arbitrary nonsymmetric common C. | S(B) retains C with closure(C) disjoint from closure(B), subject to original admissibility. |
| Geometry | No strict nesting assumption in the theorem. | S(B) requires closure(A) strictly inside B and a connected smooth shell B minus closure(A). Thus it is not an unqualified extension of their entire theorem. |
| Incident direction | Nonaxial single plane wave. | Nonaxial incidence excludes a rotational zero chamber; axial incidence forces real zero-mode multiplicity at least two. |
| Zero mode | Theorem 3.1 excludes axial incidence and does not give this axial multiplicity necessity. | dim_R E_0>=2 is only necessary; no realization or axial uniqueness is proved. |
| Mechanism | Zero comparison domain and infinitely many independent angular eigenmodes contradict finite eigenvalue multiplicity. | Exact chamber finite support is propagated by the already available local differential tool in an exterior that need not be symmetric. |
| Data | Scattered field on an enclosing surface, with its far-field equivalence used in the proof. | Complete complex far field; this measurement formulation is not a novelty claim. |

In globally symmetric overlapping cases the oblique uniqueness conclusion overlaps that 2020 result. Phase059 neither newly establishes all axisymmetric uniqueness nor settles arbitrary smooth competitors. The new internal interface and the stated scope differences are the defensible description. Citation status: VERIFIED against the fixed primary arXiv source; bibliographic novelty: NOT_CLAIMED.
