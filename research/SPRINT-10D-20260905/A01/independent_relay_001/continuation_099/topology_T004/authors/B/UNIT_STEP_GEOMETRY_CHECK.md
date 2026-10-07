# Conditional full Newton step reverses nesting in the parallel calibration

AUTHOR_RESEARCH. Lead proposed this consequence after reading PARALLEL_WALL_SECOND_PHASE.md; B independently checks it here. It is not a new general obstruction, existence theorem for h2, or main terminal bridge.

## Precise conditional statement

Fix the actual uniformly strictly convex triaxial inner surface Σ, outward unit normal ν, and H=div_Σν>0. The outer reference wall is Γ_δ={x+δν(x):x∈Σ}. Suppose an exact linear Newton direction exists and has, after pullback to Σ, the regular expansions

    h_δ=δ²h2+O(δ³),
    t_δ=−δ+δ²(h2−H/2)+O(δ³),                           (1)

with uniform C¹ remainders and fixed smooth real h2. Existence of such a direction or h2 is NOT asserted. Formula (1) is the conditional expansion obtained in PARALLEL_WALL_SECOND_PHASE.md.

Take the simultaneous FINITE straight-normal update with unit step, using the normals of the two reference walls. The new inner and outer walls are respectively

    x+h_δ(x)ν(x),
    x+δν(x)+t_δ(x)ν(x)=x+(δ+t_δ(x))ν(x).               (2)

The last equality uses the exact parallel-wall normal identity ν_(Γδ)(x+δν(x))=ν(x), not an approximation. Thus both are normal graphs over the SAME Σ. Their signed difference is

    g_δ=δ+t_δ−h_δ=−(H/2)δ²+O(δ³).                    (3)

Since Σ is compact uniformly strictly convex, H_min>0. For sufficiently small δ, the uniform remainder in (3) has magnitude at most H_min δ²/4, so g_δ≤−H_minδ²/4<0 everywhere. Both individual updates remain small C¹ embedded normal graphs bounding ball-like materials, but the former outer graph is strictly below the inner graph throughout the tubular collar. The common interior core is unchanged by these graph constructions. Hence the material inclusion reverses: the material labeled D_+ after the unit update is strictly inside the material labeled D_-.

In particular the proposed strict-nested source evaluation F=Tr_(new outer) U_(new inner) is no longer legal: the new outer wall lies inside the new inner solid. The argument is a failure of this finite update's geometry, not a proof that the original PDE has no distinct pair.

## Damping and the remaining scope

For a fixed damping parameter 0<τ<1 applied simultaneously to h_δ,t_δ, the signed gap is instead

    δ+τ(t_δ−h_δ)=(1−τ)δ−τHδ²/2+O(δ³)>0

for sufficiently small δ. Thus damping evades this particular reversal test. It does not prove that a damped update decreases the actual full residual, that the linear direction exists, that its remainders are controlled, or that a sequence keeps a positive limiting separation.

No different normal convention is used: H is positive for an outward-oriented convex sphere, and the triaxial ellipsoid has the same outward convention. The curvature sign in (3) agrees with the actual collar expansion F_δ=δa−Hδ²a/2+O(δ³). The h2 terms cancel identically, so no unproved h2 computation is smuggled into the sign.

Reproducibility: substitute (1) into the two explicit graph maps (2), use the exact parallel normal, and bound the uniform remainder by H_min. No scattering computation, finite modal surrogate, hidden geometric limit or numerical tolerance is involved.
