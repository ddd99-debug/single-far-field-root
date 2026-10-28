# One sketch: outgoing transverse derivatives and the wall phase current

AUTHOR_RESEARCH — stage A; no independent review or native acceptance.

The proposed increment is an exactly signed constraint on the complex normal derivative of the **actual whole wall**, obtained by annihilating the fixed plane with transverse spatial derivatives. It is not a chosen illumination or a freely prescribed wall loading.

## Original object and notation

Fix arbitrary given k>0 and d in S² before selecting D. D has all the original CB properties: nonempty bounded open path-connected material, compact connected one-sided embedded C∞ complete boundary Γ, and connected complete exterior G. Handles are allowed. U=p+s on all G, p=exp(ik d·x) with coefficient one, U=0 on all Γ, and only s is outgoing. FF4 is s(rθ)=exp(ikr)F(θ)/(4πr)+O(r^-2). Let n point from material into fluid, q=∂n U, e_T=e-(e·n)n, and H=div_Γ n.

## Short actual derivation

For a real constant e perpendicular to d, differentiation gives v_e=e·∇U=e·∇s: the plane term vanishes exactly. At the wall, the zero trace and Helmholtz equation give

    v_e=(e·n)q,
    ∂n v_e=e_T·∇Γq-H(e·n)q.

Thus Im(conj(v_e)∂n v_e)=(e·n)Im(conj(q)e_T·∇Γq). The FF4 far field of v_e is ik(e·θ)F. Conservation of the imaginary flux suggests the exact relation

    I_e := ∫Γ(e·n)Im(conj(q)e_T·∇Γq)
         = k³/(16π²) ∫S²(e·θ)²|F(θ)|².

For an orthonormal frame (e_1,e_2,d), pointwise Σ(e_a·n)(e_a)_T=0. Consequently the candidate is

    I_d = -k³/(16π²) ∫S²[1-(d·θ)²]|F(θ)|² < 0.       (P)

The strict sign, orientations, regularity and normalization are still to be audited in stage B. No far-field identity for the total field is being assumed.

## Sharply testable proposition and usefulness

P asserts that the displayed equality and strict inequality hold for **every** original legal D, at its actual fixed-plane response, without nonresonance or additional geometric assumptions. In particular an exact original response cannot have the displayed longitudinal wall integrand nonnegative everywhere. Locally where q=ρ exp(iφ)≠0, that integrand is (n·d)ρ² d_T·∇Γφ. No globally single-valued phase is presumed.

This would be a necessary test on exact zero-wall constructions: phases of the normal derivative cannot simply be prescribed to have that sign. A successful test supplies neither an obstacle realizing prescribed q nor an exact equal-data pair. For two equal-data obstacles it supplies the same negative scalar; it does not itself separate them.

## Difference from the inspected baseline

The inspected prior decision and review examine weighted traces, ordinary zero Green compatibility, and protected limits of an author-unverified approximation family. Here the possible additional information is **strictly positive radiated power of plane-annihilating derivatives**, followed by a pointwise tangential-frame cancellation. Product differentiation and flux conservation alone are standard tools; they are not being renamed as a discovery. The candidate increment is the explicit signed full-wall relation and its exact phase-pattern exclusion. No claim of literature novelty is made.

## Finite test and stop

Audit P directly, including whether F can vanish, whether the squared transverse weight might remove all radiation, the wall-normal orientation, the differentiated FF4 factor, and q=0. If the sign or a necessary premise fails, retain the failure. Do not replace the sketch or investigate another mechanism. No geometry-to-phase bridge or geometric injectivity claim will be pursued.

Sketch count: **one**. No second sketch is proposed.
