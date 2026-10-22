# Author audit and exposed-source status

This is the author's check, not an independent review or native verdict.
All new results remain unverified until genuine acceptance.

- The original cost is tr(H M_-), with actual covariance H. D6 is only
  its convex support minorant. Section 1's explicit matrix check rules
  out a false convexity assertion for the original cost.
- D12 is the exact distributional adjoint. It keeps Delta z/2, cap and
  side-wall loads, both scalar traces, and full vector traction.
- The primal scalar solves (-Delta+4k^2)a=2(W+k^2 tr M). Full-space
  strain compatibility, compactness and prescribed jets are required;
  local compatibility on a domain with handles is not sufficient.
- T nu=|q|^2nu fixes the material-normal sign. The physical certificate
  gives N=Fwd+C-P_s+positive slack, consistent with native f8b. That
  inherited lower bound is not claimed as new.
- D23's backward-force sign comes from F_v(-d)=-2ik(d.e)F(-d) and the
  full own-wall Green representation. MAIN08 later supplied the same
  result. Exposure and overlap are recorded without duplicate credit.
- D24 keeps both quadratures and their mixed entry; eigenvalues are
  (A_s +/- |beta_s|)/2. Its constant phase projector is explicit.
- D21 keeps every residual of a variable projector. D29 is smooth at
  zeros and shows saturated mass requires the entire covariance.
- The C1 comparison keeps its entire printed 3x3 functional, scalar
  Laplacian, axial mixed entries, both wall rays and source background.
  The sign of D33 comes from integrating over the whole half-plane
  before deleting the positive collar. D35 pays all scaling errors
  at O(s^(2m+1)); it makes no varying-profile estimate.
- The later completed C1 A15 agrees with D33. Its angular-window
  coefficient was compared at the full-functional level. Numerical
  prototype ranges are not premises and were not certified here.
- MAIN08 hemisphere-pressure positivity is reconstructed in Section 9
  via smooth zero extension and analytic layer representation. The
  strict 2eta_* slack belongs to the unprescribed translation only.
- MAIN04/05 remain conditional phase-implementation inputs. No vortex
  is inferred and their fees are not imposed on all multipliers.

First unpaid arrow remains the favorable actual-source upper bound.
The concrete unused derivative-field input and its exact domination
and residual obligations are in PROOF Section 8 and FRONTIER.
