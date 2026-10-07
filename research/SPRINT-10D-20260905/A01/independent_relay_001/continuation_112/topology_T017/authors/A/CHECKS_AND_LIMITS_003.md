# Author self-checks and limitations

This is an AUTHOR self-check, not a nonauthor review or verifier result.
No computation, numerical mode solve, or seed certificate was rerun.

## Algebra checks made in the proof

1. The exact real projection is J_b f=[(1+m zeta#)f-(1+m zeta)f#]/(2iv).
   At the principal-transfer level its reflected difference becomes
   aI-m aR, while the outer m remains transported at width H. The inner
   and outer multiplier orders in (2.6) are therefore essential.
2. For xi=(w+w^-1)/2, A=exp(tau)/w, B=exp(-tau)/w, expansion of
   (w/2)(I-B S*)(I-A S) uses S*S=I and gives xi-J0 exactly. Its inverse
   has plus-then-minus order. Reversing that order would incorrectly
   erase the boundary-rank correction (2.11).
3. For i>=j, the two geometric products differ by
   -A^(i-j)(AB)^(j+1)/(1-AB)=-A^(i+1)B^(j+1)/(1-AB).
   The same calculation for j>=i gives the identical formula. Thus the
   contour argument retains the entire boundary feedback.
4. The exact conversion of physical P_(n+3) row to an output indexed by
   normalized Y_n0 supplies sqrt((2n+7)/(2n+1)), in addition to the
   exp(-3sigma)((n+1)/(n+4))^p weight ratio. Both appear in (2.14).
5. At the exact seed, purely as an algebra calibration, (2.1) reduces to
   qbar^3 exp(-3sigma) v/d_inf z^-3
   [alpha P3(mu_sigma)-beta P3(mu_(sigma+log(1/qbar)))].
   Its constant Laurent coefficient is
   (5v/16)(alpha qbar^3-beta)/d_inf=1 exactly. No root, normal, or actual
   S0 geometry has been replaced by this seed in the estimate.

## A correction to the early shorthand in 001

Equation(A1) of 001 is the normal-graph formula in physical coordinates.
If f includes the recovered dz term, its hA,hB must denote the centered
physical velocities X_A,X_B. The later Laurent reconstruction in that
file starts instead with pre-centering velocities H_A,H_B and f0 with
NO dz term. These conventions must not be combined literally.

The precise two equivalent calculations are

    -E(a H_A)+b H_B+M f0+sum dc_j F_j=0,
    s=Vol(A0)^-1 integral_boundaryA0 x3 H_A dS,
    X_i=H_i-s nu_i,3,
    f_true=f0+s(partial3-i)I0,
    -E(a X_A)+b X_B+M f_true+sum dc_j F_j=0.

The actual translation identity proves the last equality. No independent
center control is added. The inverse estimate in002 concerns the first,
pre-centering realization and then applies this bounded reconstruction.
The earlier file is preserved; this clarification is append-only.

## Exact limits of the proved estimate

* The estimate is one-sided output smoothing. It proves ||Q_N K||<=C/N,
  not automatically ||K Q_N||<=C/N or a two-sided O(N^-2) Schur return.
  The actual head-to-tail and tail-to-head terms stay distinct in (2.17).
* The finite matrix A_N in002 is not C111's 2x2 D_lambda(c/t). The latter
  has already eliminated the full old high solve. Substituting it for
  A_N would not test a new inverse.
* Symbol nonvanishing and zero winding at S0 are inherited from the old
  high inverse, not proved independently from the actual normal phase.
  The positive flux scalar is a different row; it is not a lower bound
  for the symbol or the finite feedback matrix.
* No complex-normal root at the prescribed positive t0 is located or
  asserted. The old bR reciprocal chart is sufficient for002. Individual
  a^-1 or b^-1 would need separately proved complex-domain zero margins.
* The short collar and all multiplier margins are at the fixed old state.
  This lane has not proved their uniform persistence outside OLD SECTION.
* The full off-zero conformal derivative contains transported residual
  terms, and full source/control derivatives retain c_j DQ_j. The
  zero-state estimate does not establish a nonlinear iteration's residual
  class closure or derivative-loss budget.
* Original c/t uses original t, not t-t0. No new section has been built,
  so no new c_j/t chart, predictor radius, or protected endpoint is claimed.

No service requests were made. NOT_EXECUTED / NO_MATHEMATICAL_VERDICT.
