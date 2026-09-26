# Actual field-adapted analytic flows defeat an overbroad extension

This is a scope countertest, not an additional premise of the affine theorem. It was prompted by the lead after the independent affine proof was complete. No arbitrary cavity eigenfield or artificial load is substituted.

Let U=a+i b be ANY actual original sound-soft total field, and on its ACTUAL connected exterior define

    X_U = grad a cross grad b.

Interior Helmholtz analyticity makes X_U a real-analytic vector field there. The pointwise scalar triple-product identities give

    X_U dot grad a=0,    X_U dot grad b=0,
    X_U dot grad U=0.                                            (1)

Furthermore

    div X_U = div(grad a cross grad b)
            = grad b dot curl(grad a)-grad a dot curl(grad b)=0.   (2)

These are exact actual-field equations. Thus the constant polynomial P(z)=z annihilates the actual total under this field-adapted analytic flow globally in G_D. At any rank-two zero of (a,b), their gradients are independent, so X_U is nonzero. The already-read exact physical example in phase013/S2.md and the carrying phase013/P2.md Sections 5-7 supplies such a regular vortex for the coefficient-one-plane field of two radius-5/k balls centered at +/-8d/k. Its full-system certificate is historical evidence, not rerun or claimed newly discovered here. The functional construction itself is valid for every actual U independently of that example.

The scattered first derivatives are O(1/r). For the plane parts, grad Re p=-k d sin(k x dot d) and grad Im p=k d cos(k x dot d) are parallel. Their cross product is zero, so

    X_U=O(1/r)

uniformly at infinity. Any affine real vector field tending to zero in every direction at infinity is identically zero: its linear coefficients vanish by examining opposite rays, and then its constant term vanishes. Consequently the nonzero X_U at a regular physical vortex cannot be affine. This is fully consistent with the affine theorem and explicitly refutes extending it to all real-analytic vector fields.

For a general smooth X=B(x) dot grad the exact commutator is

    [Delta+k^2,X]v=(Delta B) dot grad v
                     +2 sum_{i,j}(partial_i B_j)partial_i partial_j v.

In the field-adapted case this operator need not vanish, but its action on THIS U does vanish, because X_U U=0 and (Delta+k^2)U=0. One must not infer an operator symmetry or preservation of the complete Dirichlet eigenspace from this single-field cancellation.

No completeness of X_U's flow, no passage along it through a wall, no source removal, and no bounded nonzero component is asserted. The example clarifies the missing physical arrow: a useful annihilator must come from a rigid externally specified flow whose global compatibility is controlled, not merely from inventing an analytic vector field tangent to the level sets of the already-known actual U.
