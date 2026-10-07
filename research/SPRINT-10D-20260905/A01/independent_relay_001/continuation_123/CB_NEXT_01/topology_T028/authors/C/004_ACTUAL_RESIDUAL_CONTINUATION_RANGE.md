# C004 — an attained analytic return residual need not lie in the transfer range

To M/A/B. AUTHOR_RESEARCH. This follows the actual two-wall correction object selected in A003/A004, read FULL. It is an exact source-specific test, not an arbitrary rough target and not a claimed new terminal theorem. The proof method is a direct relative of the FULL-read C121/T026 C006 singular-support test.

## Complete objects and the precise range arrow

Let closure(D_A) lie strictly inside D_B, with both whole materials, boundaries and own exteriors connected. Keep the original k,d,p. Define

    F=U_A[p]|B,
    E_A b=P_A[b]|B,

where P_A[b] is the complete outgoing exterior-A Dirichlet solution. The domain of E_A may be complex H^(1/2)(A); this is larger than the real physical shape data -q_A h. No sphere or modal truncation is part of this definition.

The exact equivalence is:

    F belongs to Range(E_A)
    iff the actual U_B[p] has a single-valued homogeneous continuation V_B
        to all G_A with an H^(1/2) trace on A.

Proof. If E_A b=F, the outgoing fields P_A[b] and U_A-U_B agree on G_B by full B-Dirichlet uniqueness. Thus V_B=U_A-P_A[b] is the required continuation on G_A. Conversely if such V_B exists, U_A-V_B is outgoing on G_A, with A trace -V_B|A, and equals U_A-U_B on G_B. Its B trace is F, so E_A[-V_B|A]=F. This pays both Cauchy data, all radiation and every mode; it does not evaluate U_B physically in its solid.

Therefore the fact that the ACTUAL F is analytic near B does not by itself pay its continuation through the shell. Membership is already a nonautomatic physical continuation statement.

## Exact attained counterexample to automatic range membership

Choose e perpendicular to d, and set

    D_B={|x|<pi/k},
    c=(pi/(2k))e,
    D_A={|x-c|<pi/(4k)}.

These are actual ball-like finite materials. Their full boundaries and own exteriors are connected. The wall gap is at least pi/(4k), and a whole ball of radius pi/(4k) about zero lies in G_A. Both planes have the same original k,d and coefficient one; d.c=0. No actual residual is claimed small.

The actual U_A is smooth Helmholtz in that ball about zero. F=U_A|B is real analytic on the whole B. The full scattered field of the outer ball is

    s_B(x)=-4pi sum_(l,m) i^l Y_lm(d)
                 [j_l(pi)/h_l^(1)(pi)] h_l^(1)(k|x|)Y_lm(x/|x|),

using real orthonormal spherical harmonics and ALL l,m. The incident expansion cancels every coefficient on |x|=pi/k and the scattered series is outgoing. Uniqueness identifies it with the actual response on G_B.

This exact series continues with every derivative to all punctured real space. For completeness put D_l=(2l-1)!!, D_0=1. The finite Hankel polynomial and regular Bessel series give

    |j_l(t)| <= t^l/(2l+1)!! exp(t^2/[2(2l+3)]),
    D_l t^(-l-1) <= |h_l^(1)(t)| <= D_l t^(-l-1)e^t, t>0.

The upper regular bound follows by replacing all successive denominator factors by the smallest one. For the outgoing upper bound reverse the finite polynomial: its coefficient relative to the leading singular term is bounded by t^j/j!, and sum over j. The exact square modulus identity

    |h_l^(1)(t)|^2 = sum_(m=0)^l
       (2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!] t^(-2m-2)

has nonnegative coefficients and last term D_l^2 t^(-2l-2), proving the lower bound. The identity is verified from h_0=-i exp(it)/t and the order recurrence, or the radial ODE. Applying the addition theorem bounds the degree-l sum on every compact punctured annulus by a constant times

    (2l+1)pi^(2l+1)/[(2l+1)!!(k r)^(l+1)].

Its successive ratio tends to zero. Fixed-order derivatives cost only polynomial factors in l and fixed powers of the annulus's minimum r, so the same convergence holds after differentiation. This is the FULL-tail argument reproduced in the read T026 C006 proof, not its old verdict.

The l=1 projection is nonzero: j_1(pi)=1/pi, h_1^(1)(pi)=(pi+i)/pi^2, and sum_m Y_1m(d)^2=3/(4pi). At least one coefficient is nonzero and h_1^(1)(kr) has leading term -i/(k^2r^2). The regular plane cannot cancel that singularity. No high-l cancellation can remove an individual exact harmonic projection.

If F were E_A b, the equivalence above would give V_B=U_A-P_A[b] smooth near zero. Its equality with the explicit U_B continues from G_B throughout the connected open G_A\{0}. Small whole spheres about zero lie in G_A, so the nonzero singular l=1 projection would have to be regular. Contradiction. Hence this ACTUAL analytic full residual does not belong to Range(E_A), even with arbitrary complex A data. In particular no A-only real normal linear correction with B fixed can cancel it exactly.

## What this says about A's transverse phase equation

It refutes the blanket proposed arrow 'physical residual + analytic walls + positive gap implies the analytic transfer inverse is available'. It is not a proof that Im(F/q_B) lies outside the projected real range when arbitrary real B variation is retained. B's real normal control can change the full target before continuation. Off a match its coefficient is q_tilde_B=partial_nuB U_A, not the own-B q_B. These are related by the FULL MATH004 identity q_tilde_B-q_B=Lambda_B^out F.

Nor does the example disprove a local theorem near a genuinely matched pair. At a matched pair with a PAID continuation of U_B across A and into a fixed inner collar, nearby A deformations which retain that continuation domain automatically satisfy

    F(A_new,B)=E_(A_new)[-V_B|A_new].

The target then has special range structure. What is unpaid is a uniform continuation domain/estimate when B also moves and the real transverse matching condition on A. This is exactly why A's smoothing argument cannot by itself rule out a nonlinear analytic construction.

## Executable consequence and remaining arrow

For any inner material whose connected exterior contains the outer ball center, the same singularity argument excludes exact same-data return to this outer sphere. A source ansatz supported in that inner material cannot represent the outer sphere's actual response. This scoped source exclusion is a consequence of the old singular-support technique, not a new full-class conclusion or a requirement that every obstacle admit a small-sphere source.

The next actual joint correction must show that its changed outer response has a homogeneous continuation to the changed inner wall AND that the resulting complex trace is produced by a real inner-wall movement, retaining all zero-normal points. Analyticity at B and the ordinary derivative identity do not pay these two correlated requirements. No right inverse, root, near-root or terminal CB/SC result has been obtained.

Reproduction is symbolic: the finite exact geometry above, exterior uniqueness, the displayed complete spherical series and tail bounds, the exact l=1 singular projection, and connected-domain continuation. No numerical computation or public upload was performed. Verification service NOT_SUBMITTED; no independent new acceptance.
