# Complex physical base: all-mode equation and failed finite-section inversion

AUTHOR_EXPLORATION_ONLY. The original arbitrary smooth-obstacle problem is UNRESOLVED. None of the numerical results below is a nonexistence or existence certificate.

The exact auxiliary physical ball pair is given in ../physical_degenerate_base/. Here its harmless auxiliary normalization is changed to U=phi_0+i*epsilon*phi_3*P_3 and k=1. The desired incident derivative is still the coefficient-one plane minus this auxiliary incidence. The latter cancels from f_inc, because it already gives identical scattering on both spheres. The axis is the prescribed d. Axisymmetric real velocities are explored; no assertion about arbitrary nonaxisymmetric velocities or original obstacle uniqueness follows from these sections.

The Legendre multiplication matrix for P_3 is obtained with exact Fraction arithmetic. The outgoing propagator is retained as its full complex multiplier h_l(b)/h_l(a). The products M Im(E) M retain intermediate degrees above the projection cutoff. The right hand side uses the actual full plane coefficients (2l+1)i^l, including the additional degrees needed for each projected row. The equation is the one in the exact construction proof, with Q=1:

    [alpha Im E + epsilon(alpha Re E M - beta M Re E)
       +epsilon^2 beta M Im E M] h
      = [alpha Im f_inc - epsilon beta M Re f_inc]/gamma.

The script scales each row by Re E_l to expose the high-degree defects; this is only a finite numerical operation. It is not a bounded inverse on a function space.

## Rejected first inversion

PROBE.py, OUTPUT.json and ACTUAL_STDOUT.log preserve the actually run first attempt (exit 0). Inspection of its smallest pivots, of order 10^-200 at 200-digit precision, exposed a missed EXACT dependence. The physical l=0 row vanishes identically:

    Im E_0 = Im E_3 = 0,
    Re E_0 = a/b,
    alpha Re E_0 = beta Re E_3 = -1/b^2.

Indeed M_0,c is zero unless c=3. The M Im(E) M term also has intermediate degree 3 in row 0. Its right hand side is zero since f_inc has zero degree 0 and degree 3. The original finite solve inverted roundoff in this row and imposed a spurious condition on h_3. Its purported inverse is REJECTED. Its large norms cannot be used as a proof of divergence or even of a uniquely selected finite solution. This error is retained, not silently overwritten.

## Corrected exploratory sections

PROBE_V2.py exactly removes the redundant row, treats h_3 as a free real coordinate, solves for a particular solution and its homogeneous direction, and minimizes the Legendre L2 norm over that affine line. It does not assume h_3=0. Actual execution also exited 0; complete diagnostics are in OUTPUT_V2.json and ACTUAL_STDOUT_V2.log. At epsilon=0.1 the reported minimum norms at N=12,28,60 are approximately 4.16e9, 4.09e22, 7.24e45. The first excluded rows remain important and are explicitly reported. Projected residuals alone are not an acceptance criterion.

This is not a proof that the full equation lacks a smooth solution: finite sections impose an artificial zero tail, and a nonzero infinite tail can affect compatibility. The corrected experiment supplies no controlled inverse, compactness estimate, regular limiting velocity or nonlinear path. Hence no use of the inverse function theorem is justified. A further rigorous range certificate would require control of every angular degree and the real boundary traces, not another successful finite inverse.

The experiment tests a possible route out of the real-phase obstruction. It neither closes a general physical gap nor rules out other complex physical bases. The exact missing original step remains global physical realization or exclusion of two full zero walls with the prescribed SINGLE incoming plane.
