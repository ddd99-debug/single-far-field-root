# Author self-audit

No independent review or native verification is claimed.
No mathematical computation was run.

## Load-bearing checks completed

* Read the accepted ca96 normal-source formula on BOTH signed wall
  collars. Kept the minus sigma_j on wall 2, the first forced odd
  response, and the area factors 1-xt and 1-yt.
* Reconstructed the small source pole at -3 from the full operators.
  The regular degree-two pair, the factor 1/4, the second-state
  residue K=-2T2 R2, and the coefficient -3Vstar J/4 were checked.
  The whole high-degree A07 cancellation was not re-proved.
* Checked MAIN26 by two actual periodic integrations by parts.
  Coefficients 1/2 and 12 combine into the SAME J_nm. No division
  by Vstar occurs. The ninth-wall difference remains in C0.
* Checked the real-kernel mixed Hessian sign:
  grad_x grad_y(1/(4pi r))=Id/(4pi r^3)-3rr/(4pi r^5).
* Checked all-origin parity: lambda=-sigma_n sigma_m makes the
  source dipoles e1+sigma_n e2 and e1-sigma_n e2 orthogonal.
  Their cross derivative is 2sigma_n tau, not zero.
* Kept the monopole source moments. They contribute only O(1/|h|)
  to the line kernel, which cannot produce the logarithm after
  the antisymmetric test factor.
* The initially insufficient absolute error bound was not used
  for integration. Appendix B proves the extra odd-part gain
  using exact source moment parity and midpoint freezing.
* Checked the real zero-extension source equation and signs of
  the free-kernel convolution. Both cutoff commutators and the
  lambda=-1 sum-source term remain in the exact matching formula.
* Checked the physical current flux with fluid normal -nu:
  K_i=k S_di-j_vi has wall flux delta_i j_di. Its complete
  complement is -k^2Fgap minus the weighted collar.
* The next outgoing adjoint has forcing L0Y_i=C_z v_i, with the
  PLUS sign, and its conormal pairing is -int V_i C_z v_i.
* The definite next antisymmetric conormal test (10.5) cancels
  only its local multiplier terms. Its exact whole-exterior
  remainder is (10.6), or -2 times the imaginary Hermitian
  Dirichlet-to-Neumann pairing in (10.7). The positive radiation
  part cancels, and no logarithmic normalization is assigned to
  this different operator before its own asymptotic is computed.

## Local normalization calibration, not a physical construction

For the kernel sign only, freeze a straight tangent and let the normal
frame rotate at rate tau. Set n=2,m=4 and ignore curvature/quadratic
wall terms in this local tangent calculation. This is a local
calibration of the universal kernel coefficient, not an original
closed obstacle or a physical counterpair.

The relative real source coefficients on the two straight rays are
(2t,-2t), and the relative imaginary coefficients are (4u^3,4u^3).
The same-ray 11 and 22 kernels cancel. The remaining distances have

    r12^2=h^2+t^2+u^2+2tu sin(tau h),
    r21^2=h^2+t^2+u^2-2tu sin(tau h).

Their Newton-kernel difference, multiplied by 8tu^3, is

    -4tau/pi *t^2 u^4 h/|h|^3

at the first separated small-transverse order. Integration against the
two cutoffs supplies epsilon^8 M2 M4; integration against the
antisymmetric weight h(A B'-B A') supplies 2log(1/epsilon).
The resulting coefficient is
-8tau M2 M4/pi int(A B'-B A'), exactly (S1) for
n m=8,sigma_n=-1. The same computation with m=6 and the required
SUM of imaginary sources checks the second parity case.
This calibration is not a substitute for the all-origin proof.

## Logical sign check and its limits

A=c sin(2pi s/L),B=c cos(2pi s/L) gives the nonzero coefficient
int h_nh_m tau(A B'-B A')=-2pi sign(tau). Interchanging the
mathematical tests changes the sign. Thus a universal positivity
claim for this auxiliary form is false at its own test-function
level. This says nothing about freely varying the actual primitive
weights or the physical wall jets. No counterexample to source
incompatibility or to CB uniqueness has been produced.

## Open checks and status

The new logarithmic theorem and its source-cost identity need a fresh
nonauthor mathematical review and, if main authorizes it, native
verification before downstream use as a fact. The most sensitive
point to inspect is Appendix B's uniform antisymmetric remainder
estimate. A07's whole transfer separately remains author-unverified.

Version preservation: WHOLE_NEARFIELD_PAIRING_v1.md is the exact
first whole body cited by GM 5bf764ac125ecc5a. Version v2 adds the
explicit primitive weight derivatives. The current body also fixes
the next test's signs and full conormal response and clarifies that
setting its forced correction to zero is an unsupported deletion,
not a contradiction already derived from the separate free-kernel
identity. NEXT_ADJOINT_TEST_v1.md preserves the earlier next-test note.

No actual source sign, no general P-zero exclusion, and no N/X/CB/SC
closure is claimed. The value of this round is the explicit matched
source scalar and the identified full cost, not a new uniqueness
theorem. Source conormal responses in NEXT_ADJOINT_TEST.md remain the
specific independent next calculation.
