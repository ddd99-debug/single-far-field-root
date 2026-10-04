# Actual second-order load and the nonlinear gap

AUTHOR_RESEARCH, not a carrying theorem or new continuation. This calculation tests what is required after a successful forward estimate and a first compatible source direction. It uses the same full C105 S0 and fixed original plane. It does not replace the requested state extension with a derivative formula.

## 1. Complete physical second derivative

Work at the actual smooth centered double-zero state, in physical normal graphs over its two complete walls. Write a_i=partial_nu_i U, H_i=div(nu_i) (the sum of principal curvatures with material-outward normal), and

    X_i(tau)=X_i+tau h_i nu_i+(tau^2/2)j_i nu_i+o(tau^2).

Here h_i are real normal velocities and j_i are normal-graph accelerations. They are not automatically the normal component of a second derivative in an arbitrary moving conformal parametrization. Such a conversion must retain its tangential terms. All equations below can be defined using pulled fluid domains before taking one-sided boundary derivatives.

Let f1=I'(0) and f2=I''(0). The first total Eulerian field is

    W=f1+P_A[-f1|A-a_A h_A],
    W|A=-a_A h_A, W|B=-a_B h_B.                             (N1)

The second total Eulerian field Z has inner trace

    Z|A=-a_A j_A-R_A,
    R_i=2h_i partial_nu_i W-H_i a_i h_i^2.                  (N2)

To prove (N2), differentiate the complete Dirichlet trace twice. It gives Z+2h partial_nu W+h^2 partial_nunu U+a j. Since U is zero on the whole base wall, its tangential Laplacian is zero. The Helmholtz equation therefore gives partial_nunu U=-H a. No field is evaluated inside a moving solid. The ordinary forward pullback/resolvent supplies the derivatives; regularity then identifies their one-sided fluid traces.

As only Z-f2 is outgoing,

    Z=f2+P_A[-f2|A-a_A j_A-R_A].

The complete second matching equation is consequently

    -E(a_A j_A)+a_B j_B+M f2+R_B-E R_A=0.                  (N3)

The true inner quadratic source E R_A is essential. Omitting it would turn this into a different physical equation. Every angular mode of W, R_A, R_B and the outgoing transfer remains.

## 2. Exact source acceleration, c_sec=dot c_sec=ddot c_sec=0

Put D=partial3-i, q=q_z, q_u=partial_u q_z and epsilon=1-t. The legal first derivative is

    f1=t_dot(p-q)+epsilon(q_u u_dot+i q chi_dot+Dq z_dot).

All dots here denote differentiation with respect to an arbitrary real path parameter; t need not be monotone. Since q is affine in u and the phase and translation commute, q_uu=0, q_uchi=i q_u, q_uz=Dq_u, q_chichi=-q, q_chiz=i Dq and q_zz=D^2q. Therefore

    f2=t_ddot(p-q)+epsilon(q_u u_ddot+i q chi_ddot+Dq z_ddot)+f_quad,

    f_quad=-2t_dot(q_u u_dot+i q chi_dot+Dq z_dot)
      +epsilon[2i q_u u_dot chi_dot+2Dq_u u_dot z_dot
              -q chi_dot^2+2i Dq chi_dot z_dot+D^2q z_dot^2]. (N4)

This exact load has no free quadrature, no Q1/Q2 control and no second center copy. The reference plane is fixed: Dp=0. On a true zero-control path all orders of c_sec vanish; if one instead differentiated an augmented path, its control and source-derivative terms would have to be restored.

## 3. Barycenter and weighted constant at second order

For a centered inner wall in the normal-graph chart, the exact first and second derivatives of the volume first moment give

    integral_Awall x3 h_A dS=0,
    integral_Awall [x3 j_A+(nu_A,3+H_A x3)h_A^2]dS=0.        (N5)

Proof: the first shape derivative of integral_A x3 dx is integral_wall x3 h dS. Differentiating at the base graph gives the derivative of x3, namely h nu_3, the area derivative Hh, and the speed derivative j. Because the moment and its first derivative are zero, no volume-denominator term remains in the barycenter equation. Thus z_ddot is fixed by the accelerated centering reconstruction; it is not an independent core control. In conformal coordinates the same relation is obtained after retaining the Q-dot mean terms and both tangential velocities in the chart conversion.

There is also an exact flux check on the quadratic load. Normalize the BASE phase once and write U=U_R+zeta U_I, W=W_R+zeta W_I. On either base wall W=-a h. Define the skew bilinear form [x,y]=x_R y_I-x_I y_R. Then

    [a,R_i]=2h_i[a,partial_nu W],
    [W,partial_nu W]=-h_i[a,partial_nu W].

The curvature term drops because [a,a]=0. Green's identity for the two real components of the SAME W in the actual shell therefore gives

    integral_B [a_B,R_B]dS - integral_A [a_A,R_A]dS=0.        (N6)

Both normals in (N6) are material-outward, explaining the shell minus sign at A. Green against the base U similarly converts the E R_A outer term into this inner pairing. Since f2 solves Helmholtz throughout the shell, its mismatch contributes zero to the same weighted flux. It follows that after all second-order high rows vanish, their remaining constant is still the actual weighted combination of the two low rows, with the BASE b_R and real area in (C3) of file002. This conclusion requires the FULL first-order compatibility (N1). It is not valid for a high-only tangent leaving a low residual.

## 4. The actual extra solvability condition

Define the true normalized second load

    e2=c0 J_b exp(-i chi)[M f2+R_B-E R_A].                  (N7)

Use exactly the same high-kernel/cokernel decomposition as in file002. For a proposed first tangent, (N4)'s first line is linear in real accelerations and (N4)'s f_quad plus (N2) supplies the fixed quadratic load. That load must satisfy the high-cokernel and low/core equations together with (N5). When the full legal first derivative operator has cokernel Pi_full, a necessary condition is

    Pi_full [c0 J_b exp(-i chi)
                   (M f_quad+R_B-E R_A)] = 0,               (N8)

with the understood barycenter quadratic component included in the extended row. This is a condition on the ACTUAL source and first field, not on an arbitrary matrix. The complementary acceleration solve must also have a usable bound. If t is not fixed as a coordinate, its acceleration is included among the legal variables in Pi_full's definition.

No derivatives of Q-normalization, J_b or the phase projection may be discarded generally. For this specific calculation their extra first derivatives multiply the complete first residual, which is zero by (N1); hence projection of the genuine physical second derivative is (N7). This explains the permitted cancellation, not an assumption that geometry factors are constant.

At the actual C105 S0 the old analytic zero arc supplies all these accelerations and hence (N8) for its own tangent. That is an exact consistency test, not a new protected region. Its bounds come from the old common parameter domain and old complete inverse. The new lens forward estimate bounds linear exterior propagation; it does not show that every new quadratic load lies in the legal source range, or bound its response at a new degeneracy. Even a known compatible first direction is insufficient for this assertion.

## 5. Tested shortcut and outcome

The attempted implication was: new exact-width forward control plus a source-compatible first tangent gives a nonlinear zero-control continuation through any new kernel. The first missing input is the actual source-relative range/cost for the quadratic and subsequent residual loads, beginning with (N7)–(N8); no such input was derived here. This does not refute the physical continuation.

A minimal algebraic stress test, not a physical counterexample, is the real analytic equation x^2+t^2=0 at (0,0): every vector solves its zero linearization, but the second derivative for t_dot=1 is positive and cannot vanish with real x_dot. It shows why tangent membership is not a proof. It is standard and is not counted as this lane's contribution.

The source-specific computation (N2)–(N7) locates the real missing quantity and retains all shell, source, center and flux terms. No sign or lower bound for (N8) at a newly attained off-section state is asserted. This file alone is not an A/B/C/D carrying result and will not be submitted for fresh verification.

## Reproduction and dependency scope

Use C105 Part V's actual pulled exterior inverse, Parts VII and IX's source/center equations, and C095's complete shell Green identity and true normal/area factors. Differentiate the two complete traces twice in fixed-base normal graphs; expand the actual entire source; apply Green to W_R,W_I. All calculations are symbolic identities. No new executable mathematics, finite-mode solve, float, or scan was performed. C095's original small neighborhood is used only when asserting derivatives at S0; this file does not silently assert a non-small complex analytic inverse.

## Additive predecessor correction — C037 fully read

The exact C037 author proof at inputs/c107/corpus_text/1c2a7b3f76f9db7ebae46a7612f3db2cd6011840.txt, all 170 lines, has now been read, with binding in SOURCE_VALIDATION_C037.json. Section5 already proves the actual whole-source residual F=q_b-E q_a, its complex inverse-trace correction, the SAME quadratic terms K_i=2h_i partial_nu W-H_i h_i^2 gamma_i, BOTH terms R2=K_b-E K_a, their analytic-domain membership with spare widths, and the true flux identity. Its correction changes the inner trace and is expressly not a real normal correction. Section6 already leaves the reflected real inverse and nonlinear correction unresolved.

Therefore (N1)–(N3), the two-source load and flux, and generic source-domain membership are RECONSTRUCTIONS, not new C109 results. Formula (N4) merely specializes to the actual C105 legal source, and (N5) keeps its center bookkeeping. The potential C109 difference is the farther-real-fluid geometric proof replacing C037's complex-rotated exterior inverse width certificate (5), together with a full one-order normalized transfer bound and an explicit Volterra inverse constant. Those remain forward tools. Neither this file nor that change supplies new actual source-relative real solvability or a protected zero-control region. No historical acceptance is imported from C037.
