# Corrected actual-field scope countertest

This additive v2 supersedes SCOPE_COUNTERTEST.md (also preserved byte-for-byte as SCOPE_COUNTERTEST_V1.md). The frozen affine STATEMENT.md and PROOF.md are unchanged. The corrections concern polynomial wording and the exact provenance of the actual rank-two example, not a native mathematical rejection.

Let U=a+i b be any actual coefficient-one-plane sound-soft total on its connected physical exterior G_D. Define the real vector field B=grad a cross grad b and the differential operator X=B dot grad on G_D. Interior Helmholtz analyticity makes B real analytic. Scalar triple-product identities and the divergence-of-cross-product identity give, exactly,

    XU = (grad a cross grad b) dot (grad a+i grad b)=0,
    div B = grad b dot curl(grad a)-grad a dot curl(grad b)=0.

Thus P(z)=z is a LINEAR polynomial with CONSTANT COEFFICIENTS annihilating U under X. It is not a constant polynomial. These identities hold for every actual U, with no imported vortex premise. At a point where the real map (a,b) has rank two, B is nonzero.

The correct historical actual-field object is phase_013/SV.md with its complete carrying proof phase_013/PV.md, including the full infinite-system construction in Sections 1-5, complex-neighborhood control in Section 6 and rank-two certificate in Section 7. Those statement and proof sections were actually read in this correction, together with phase_013/respv.json. The earlier S2.md/P2.md were unsubmitted drafts and are NOT the carrying source for this use. The actual submission pair is phase_013/reqv.json and respv.json; this correction reads the returned report, does not rerun it, and does not assign that historical verdict to the present affine theorem.

The supplied exact obstacle is the union of radius-5/k balls centered at +/-8d/k. PV reconstructs the true coefficient-one-plane total using the complete two infinite multipole systems. At the specified exterior meridian zero it proves det D_(rho,z)(Re U,Im U)>0; its normalized derivative differs from the identity by less than .17 throughout the certificate square. The two independent meridian derivatives are actual directional derivatives in physical three-space, so the full real map has rank two there and B is nonzero. The proof of that certificate, not a finite fitted field or collocation locator, is the dependency. Its preserved actual verifier response reports no gaps, with the expressly limited single-obstacle scope.

For the plane p=exp(ik x dot d), grad Re p=-k d sin(k x dot d) and grad Im p=k d cos(k x dot d) are parallel. Outgoing first Cartesian derivatives of s are uniformly O(1/r). Expanding the cross product therefore gives B=O(1/r) uniformly at infinity. A real affine vector field Ax+b with this decay has A theta=0 on every direction theta, hence A=0, then b=0. The nonzero field B in the exact physical example consequently is not affine.

This is an actual-field countertest to extending affine rigidity to all real-analytic nonzero vector fields. The exact variable-field commutator is

    [Delta+k^2,X]v=(Delta B) dot grad v
                    +2 sum_(i,j)(partial_i B_j)partial_i partial_j v.

Here its action on this U vanishes because XU=0 and (Delta+k^2)U=0; this does not make the commutator the zero differential operator or show that X preserves a cavity eigenspace. No completeness of X's flow, exterior-invariance of its orbits, bounded global nonzero component, second whole zero wall, or isoscattering pair follows.

Reproduction: check the displayed identities by differentiation, the O(1/r) bound from the fixed-sphere outgoing representation in B4/CARRYING_FOUNDATIONS.md, and the precisely identified physical rank-two dependency in phase_013/PV.md Sections 1-7. No new numerical claim is made here.
