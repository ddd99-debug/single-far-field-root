# Attempt to carry the actual curvature response beyond the old chart

## Concrete subgoal

The second-order centred-source expansion exposes V_+=(-x3+i(x1^2+x2^2)/2)p and its FULL actual response M_Phi V_+. The subgoal was to obtain a REAL geometric correction for this response on actual nonlocal affine states by rotation covariance, rather than assume the old local real inverse persists.

Assume only for the identity that an actual smooth strictly nested zero-wall state exists for g=epsilon qtilde_z+t p, t>0. Here qtilde_z includes every optional real Q control actually present. No matched base is manufactured. M and its shape derivatives are always those of the actual complete outgoing inner Dirichlet solution and actual outer trace. The second identity is taken in a twice differentiable smooth boundary pullback setting; it does not assume a uniform analytic second-derivative estimate outside the old chart.

## Exact nonlocal covariance identity

Let Omega1=x2 partial_3-x3 partial_2 and Omega2=x3 partial_1-x1 partial_3. Direct differentiation gives

    (Omega1^2+Omega2^2)p=(-2i x3-x1^2-x2^2)p,
    V_+=-(i/2)(Omega1^2+Omega2^2)p.                      (N1)

For each j rotate BOTH materials by the real rigid rotation R_j(theta), and simultaneously replace g by g_theta(x)=g(R_j(theta)^-1 x). The rotated actual solution U(R_j(theta)^-1x) has both exact zero walls and its scattered part remains outgoing. This is an identity for changed illumination, not an allowed fixed-plane continuation.

Write Z(Phi,g)=M_Phi g after the actual pulled-back boundary chart. Let H_j and K_j be the first and second velocities of this genuine rotated embedding in that chart. The first normal components are (e_j cross x) dot nu on both walls; K_j and the second derivatives below retain all tangential reparameterization and normal-acceleration contributions. Differentiating the identically zero residual twice gives

    L K_j + D_Phi^2 Z[H_j,H_j]
      +2 D_Phi M[H_j,-Omega_j g]+M Omega_j^2 g=0.       (N2)

Here L K_j denotes the first derivative acting on the normal component of the actual second chart velocity. Shape and incidence are independent arguments in D_Phi^2 Z, and D_Phi M is the complete mixed derivative; the source is linear, so there is no D_g^2 term. Tangential terms cannot be discarded by replacing K_j with a guessed radial acceleration.

Summing and using (N1) yields the exact identity

    M V_+ = i/(2t) { sum_j [L K_j+D_Phi^2 Z[H_j,H_j]
                    +2 D_Phi M[H_j,-Omega_j g]]
                    +epsilon M (Omega1^2+Omega2^2)qtilde_z }.  (N3)

Every source contribution, including Q controls, is retained inside qtilde_z and g. All identities concern the actual fluid exteriors; no extension through material or finite harmonic approximation is used. At an axisymmetric state, transverse first variations have nonaxisymmetric order-one azimuthal sectors; the second-order sum returns to the zonal sector. They cannot be replaced by an arbitrary independent zonal first velocity.

## First unsupported implication

(N3) does NOT put M V_+ into ran_R L^0 with a controlled real normal solution. Its right side has the factor i; the real shape-derivative range is not automatically closed under multiplication by i. It also includes complete second and mixed derivatives, whose real inverse images, norms, width losses and centering corrections have not been established outside the old chart. Treating these terms as a free complex geometric load would violate the task.

The source phase parameter supplies only its particular response i epsilon Mqtilde_z; it does not multiply arbitrary physical shape corrections by i. Multiplying the whole solution by a phase would change the fixed plane coefficient, so it cannot repair this step. Nor can a complex rotation be substituted for a real physical geometry.

## Actual physical countertest to the complex-range shortcut

This tests ONLY the inference i ran_R L subset ran_R L, not the source-specific affine state claim. Consider a separate explicit constant-phase auxiliary radial state U=phi0 between the concentric balls of radii r1,r2=r1+pi. Its incident/outgoing decomposition is the ordinary regular j0 plus outgoing H0 decomposition; both walls are zero and its two normal factors a0,b0 are nonzero real constants. This is NOT a positive-t affine state and is not substituted for one.

For each spherical degree the real wall map is

    (Lh)_l=-a0 E_l h_A,l+b0 h_B,l,
    E_l=H_l(r2)/H_l(r1),       h_A,l,h_B,l real.

Choose a real analytic full boundary function f with normalized coefficients f_l=exp(-T' l), T'>0. Then f lies in the real range, by h_A=0, h_B=f/b0. If i f were in that range with smooth real velocities, its imaginary equations would force

    h_A,l=-f_l/(a0 Im E_l).

For sufficiently large l the radial energy argument makes Im E_l nonzero. The elementary large-order spherical Bessel estimates give

    |Im E_l| <= C r1^(l+1) r2^l/[(2l-1)!!(2l+1)!!].

They follow by writing the imaginary part as (y_l(r2)j_l(r1)-j_l(r2)y_l(r1))/|H_l(r1)|^2 and using the regular power series and irregular leading recurrence at these two fixed positive radii. The complete fixed-compact radial series proof was read in analytic_foundations.tex, lines1-72; its tail estimate is not a finite-certificate assertion. Therefore the forced h_A,l grows faster than every exponential, and cannot even be smooth. Nonaxisymmetric velocities cannot repair this: averaging a proposed solution over axial rotations preserves both its real smooth velocities and the same zonal target. Thus i f is not in the smooth real range. This is a complete physical range countertest with all high orders; it is not an abstract matrix or an alleged positive-t obstruction.

## Outcome and precise remaining work

The nonlocal covariance route was screened and failed at real geometric attainability of the actual curvature response and its full mixed terms. The failure is an UNSUPPORTED implication, not evidence that those particular responses are impossible on a genuine positive-t state. No actual such counterexample or new real inverse was obtained.

The first open arrow remains: produce a source-specific complete REAL centered correction with a usable analytic and cumulative geometric cost on an actual positive-t family outside the old chart. This role has not done so. The source-side cancellation and local departure diagnostics are retained as tests of a proposed mechanism, not offered as a substitute main result.
