# Root targeted sign check of B2's initial plane-annihilator proposal

2026-09-27T10:29Z. AUTHOR_RESEARCH / corrective calculation, not a new accepted theorem and not a claimed original-pair contradiction. No independent verifier used. This is a targeted check of tasks/B2/INITIAL_JUDGMENT.md, not a restriction on the author's method selection.

For F=grad U-ik d U, constant real unit d, the correct curl sign is

    curl F = +ik d cross F,
    div F = -ik d dot F.

Indeed curl(Ud)=grad U cross d, so curl F=-ik grad U cross d=+ik d cross grad U=+ik d cross F. The initial B2 note has the opposite curl sign. The plane test U=exp(ik e dot x) confirms the plus sign exactly. This does not invalidate the broader mechanism, but every subsequent Maxwell-like/DtN calculation must use the corrected sign.

Let nu point from obstacle into fluid, q=partial_nu U and H=div nu. At an actual smooth sound-soft wall, F=nu q and (using an extension of nu constant along its normals)

    partial_nu F = grad_Gamma q-H nu q-ik d q.

All components of F are outgoing Helmholtz solutions for the actual original unit plane, since the operator annihilates p. With the far-field convention s=exp(ikr) f(hat x)/r+O(r^-2), their complete far vector is ik(hat x-d) f(hat x). Applying exterior Green to each component and summing gives

    Im integral_Gamma conjugate(F) dot partial_nu F
      = k integral_S2 |ik(hat x-d) f(hat x)|²,

hence

    - integral_Gamma (nu dot d)|q|²
      = k² integral_S2 |hat x-d|² |f(hat x)|².

The left sign uses the material-to-fluid normal, while the inner boundary orientation of truncated fluid is -nu. Every physical component is included. No derivative field has zero Dirichlet trace, and no finite-dimensional cavity invariance is asserted.

This supplies an exact check of constants/signs for the outgoing annihilator and stress approaches. A matched pair has equal right sides, but that only yields equality of these complete boundary integrals; by itself it does not force equal walls. The identity's novelty/classical radiation-pressure antecedents have not been researched here, so do not register it as a new-world result or terminal linkage. Higher derivative flux identities, if pursued, must retain all wall jets and cannot be converted into new physical incidences.
