# Preserved R2 routes not used as the main advance

## Total-flux coercivity attempt

Let A be a specified smooth admissible geometry and let F=p+s be a homogeneous field on its exterior with s outgoing. Let r=F|boundary(A), q=partial_nu F, with nu from material into fluid. Green's first identity on the COMPLETE exterior truncated by a large sphere gives

    Im integral_boundary(A) bar(r)q
      =Im integral_outer_sphere bar(F)partial_r F.

If F equals some physical sound-soft field in the outer region, the right side is zero. The proposed next line was to deduce r=0 by radiation positivity. That line fails: radiation positivity applies to an outgoing field, whereas F includes the coefficient-one incident plane. Its outer flux is affine in the outgoing field and contains incident/scattered cross terms.

To repair the argument correctly, let U_A be the actual physical solution of A and v=F-U_A. Then v is outgoing, has boundary value r, and has normal derivative q-q_A. Consequently

    k ||v_infinity||^2=Im integral_boundary(A) bar(r)(q-q_A).

When the total flux of F is zero, this becomes

    k ||v_infinity||^2=-Im integral_boundary(A) bar(r)q_A.

The unknown full physical normal trace remains. The exact positive radiation form is useful as a check but does not turn the preceding zero total-flux equation into a wall realization. Introducing the actual exterior DtN merely rewrites the same residual problem. This route was rejected as primary work before the compact-cut construction.

## Exact actual-sphere translation check

Let D be a sound-soft ball and U=p+s its actual field for the fixed original plane. For a translation t, define D_t=D+t. The translated physical solution is

    U_t(x)=exp(ik d dot t) U(x-t).

It still has the exact incident field p(x), because the two plane phases cancel. Its full wall normal density obeys q_t(x+t)=exp(ik d dot t)q(x). Thus the total wall power and the pressure-force integral integral |q|^2 nu are unchanged. For the ball, axial symmetry forces that vector to be parallel to d, and the torque about the ball center is zero because position and normal are parallel. If t is parallel to d, the translated torque about the original origin also remains zero.

Nevertheless

    s_t_infinity(hat x)=exp(ik(d-hat x) dot t)s_infinity(hat x).

For nonzero t this differs from s_infinity. The ball's far field is not identically zero: otherwise outgoing uniqueness would force s=0, contradicting the nonzero incident trace on the wall. It is continuous and nonzero on some open angular set. The displayed translation phase cannot be one on such an open set when t is nonzero. This exact actual-response example rejects scalar power/force/torque closure. It is classical and was not promoted as a new original-pair result. No numerical sphere solver was run or claimed.

## Rejected jump terminology in retrieval

One theorem-search query asked for a branch difference that was an entire spherical-Bessel field. The subsequent direct algebra corrected this before it was used:

    f(s)+f(-s)=2i sin(ks)/s is entire in s^2,
    f(s)-f(-s)=2 cos(ks)/s is branch-singular.

The actual query and unhelpful returned results remain in native memory. The full argument uses the corrected identities throughout.

## Limits of the concrete negative result

The one-source ring model has compact singular support and two legitimate full smooth exterior domains, which fixes the former infinite-ray problem. It still fails the physical wall condition. Its exact full Dirichlet repair erases the adjustable source coefficient. The no-open-wall test is a model-family exclusion, and the irrational-contact follow-through is a concrete use of an old carrying theorem. None of these is a proof of the original full smooth-obstacle uniqueness statement.
