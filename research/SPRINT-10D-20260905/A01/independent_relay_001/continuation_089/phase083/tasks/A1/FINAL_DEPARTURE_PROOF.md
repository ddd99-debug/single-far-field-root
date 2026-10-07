# Selected width-4 departure: exact physical Jacobian binding

RH_MODE=RETHLAS_ONLY. Exposure HISTORY_AWARE_WITH_EXACT_DEPENDENCIES. Author calculation, separately subject to independent review. Original target UNRESOLVED. This additive object preserves the earlier first-step and eta1.2 certificates and their failed bounds.

## Statement and exact inputs

Use the original fixed k,d and coefficient-one incident plane, and the normalized coordinates, complete obstacles and f=4pi FF1 convention of SELECTED_FOUNDATION.md §1. The current and updated geometries and complete outgoing trial fields are the exact finite-decimal strings in MINIMAL_WIDTH4_INPUT.json: current_control/current_coeffs and new_control/new_coeffs on each side. The original full source records are separately hash-bound as provenance. The original k,d and unit incident coefficient are unchanged; the listed beta geometry does change. The real degree-8 radial velocity on each side is the exact rational difference of these endpoint coefficients, not an independently rounded optimizer direction. The actual normal velocity is h=eta(omega·nu)/k.

The executed MINIMAL_WIDTH4_GEOMETRY_BINDING.json checks that these differences equal the compact fixture eta exactly, that both endpoints and hence their entire coefficient segment lie in [-1/5,9/5]^18, and that the maximum coefficient speed equals 2. For the plus side, the rigorous radial bounds are |eta|≤2, |eta_mu|≤8, |eta_mumu|≤28, and second derivative along any unit-speed great circle≤36. The corresponding exact minus bounds are recorded in that JSON; its amplitude is less than .076. These are bounds for the specified radial coordinate control, not an asserted C² bound for a different normal parameterization.

At the selected endpoint, the positive axial difference width is exactly 4 and the negative axial difference width is exactly 20000000000000001/5000000000000000. Both exceed pi because pi<22/7. Widths in original coordinates divide by k. The established Bernstein-box theorem retains smooth embedded walls, complete connected exteriors, quantitative reach, fixed protected distinctness balls, and overlapping material along the segment. A positive width does not itself certify descent or attainability.

The selected actual residual, derivative and common variation are

    R=f_plus−f_minus,
    J=F_plus(−h_plus q_plus)−F_minus(−h_minus q_minus),
    C=[F_plus(−h_plus q_plus)+F_minus(−h_minus q_minus)]/2.

Here q_j is the current COMPLETE physical total-field normal derivative, and every F_j is its whole outgoing exterior response. The executed MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json and MINIMAL_WIDTH4_ANGULAR_BOUNDS.json give the following conservative rational outer bounds at normalized k=1:

| Actual quantity | Outer enclosure |
|---|---:|
| Current residual norm | (181.53871580,181.53873368) |
| Selected updated residual norm | (180.21723578,180.21745610) |
| Updated/current ratio | <0.992721885 |
| J norm | (19.16364653,19.17497249) |
| C norm | (10.86629599,10.87195897) |
| Linear residual norm | (181.10066210,181.11200594) |
| Re<R,J> | (−263.16161349,−261.10517178) |
| Full-step nonlinear remainder norm | (2.53149140,2.54305556) |
| Uniform-angle J error | <0.001597497 |
| Uniform-angle C error | <0.000798749 |
| J H² norm | (553.5448,557.6945) |
| C H² norm | (261.3989,263.4737) |
| Actual J tail beyond global degree128 | <0.000123712 |
| Actual C tail beyond global degree128 | <0.000061856 |

Thus both actual first-order descent and actual finite endpoint descent hold for the same two real controls. Norms, point values and tails divide by the original k; the slope pairing divides by k². The full-step remainder is not a uniform second-order remainder on a neighborhood.

## Dependencies and proof of the physical error transfer

SELECTED_FOUNDATION.md §§2–4 gives the complete Euler differentiation, full exterior multiplier, reciprocal point/L²/H² response bounds and tangential trace-error correction, extracted from the original PROOF.md derivation. These are mathematical premises reproduced there, rather than a reliance on an author or verifier status. C087 Appendix A is the reused direct-problem foundation. The geometry and terminating outgoing Hankel formulas are the old phase074 results; neither their reuse nor a change in interval precision is claimed as new mathematics.

For completeness, write the current exact outgoing trial total field as V=p+V_sc and its complete wall residual as b. The true difference e=U−V is outgoing with trace −b. With q0=||b||_L²(Gamma), G0=||grad_Gamma b||_L²(Gamma), the uniform complete-wall multiplier gives

    ||partial_nu e||₂≤8G0+7q0,
    ||partial_r e||₂≤9G0+7q0.

The second inequality keeps the exact term −omega_T·grad_Gamma b. It does not treat V as an exact zero-wall field.

Let W be the fixed outgoing derivative trial obtained by summing all nine current derivative columns with the exact real coefficient differences. Its complete-wall defect is d=W+eta partial_r V. The true derivative v has trace −eta partial_r U, so

    ||(v−W)|Gamma||₂≤sqrt(512pi)||d||_infty
        +||eta||_infty(9G0+7q0) = T.

Reciprocity with the actual complete solution for a testing plane gives a testing normal trace of norm≤16sqrt(512pi). It follows uniformly in every observation angle that

    |f_v−f_W|≤16sqrt(512pi)T,
    ||f_v−f_W||₂≤16sqrt(4pi·512pi)T.

For each primal endpoint the analogous far-field error is≤16sqrt(4pi·512pi)q0. The H²/tail bounds in PROOF.md §3 apply to the same trace discrepancy; they control the omitted physical angular content. The derivative pair errors add, and the C errors are half their sum. No L²-to-point inference and no independently chosen complex load occur.

The sharper integrated q0,G0 bounds use the exact radial metric. With s²=r²+(1−mu²)r_mu²,

    dS=2pi r s dmu,
    |grad_Gamma b|²=(1−mu²)|b_mu|²/s².

Since rs<128 and r/s≤1, cellwise rigorous Taylor bounds v_c,d_c on midpoint cells of radius delta=1/512 give

    q0²≤256pi sum_c 2delta v_c²,
    G0²≤2pi sum_c 2delta(1−mu_c²−delta²/3)d_c².

These are continuous integral bounds, including both poles. The weight is the exact integral of 1−mu² on the cell; no sampled quadrature is a proof premise. A2 uses the rational upper bound 22/7 for pi.

## Exact computation and arithmetic repair

The final source script minimal_width4_derivative_certificate.py uses all 97 exact outgoing coefficients of the unchanged refined current field, 512 real cells, degree-20 jets and a proved complex Cauchy radius 1/64. The source is W+eta partial_r V on the OLD wall. The endpoint trace file is used only to control the NEW actual field. This separation avoids applying the old q at the new wall or continuing a true field through material.

The local trial on a side centered at c=±2e3 uses the local incident factor exp(i r mu). Its global total field and derivative trial carry the common factor exp(±2i). That unit-modulus factor leaves every boundary/source norm unchanged. Its translated far field carries exp(±2i(1−mu)), which is retained in every cross integral and forward evaluation. Thus the two local calculations use exactly the one prescribed global plane exp(i y3).

The all-angle script minimal_width4_directional_norm_certificate.py integrates the degree-96 trial polynomials together with the complete translation cross factor. The explicit exponential remainder controls the infinite global angular tail. Exact forward values are computed directly. The outward interval denominator is 2^512. The physical binder combines these source, endpoint and norm certificates by triangle and Cauchy–Schwarz inequalities, and includes carrying input hashes. Every norm/point quantity scales by 1/k; pairings scale by 1/k². Root's squared-norm derivative is twice the Re<R,J> reported here.

The separate minimal_width4_angular_bounds.py makes the angular regularity and omitted-mode bounds numerical. For a zonal factor exp(s mu)P(mu), s=±2i, it computes (I−Delta_{S²}), with Delta_{S²} the sphere's Laplace–Beltrami operator, exactly as exp(s mu) times

    P−(1−mu²)(P''+2sP'+s²P)+2mu(P'+sP).

Its exact complete L² norm is the spectral H² norm. Here E_J denotes specifically the sum of the two source-derived bounds 16sqrt(4pi·512pi)T_j above. Applying SELECTED_FOUNDATION.md(3.5) to those SAME two boundary discrepancies gives H² error at most (5862/16)E_J; for C use half. This is not an implication from an arbitrary L² error to H². For every nonnegative integer M, truncate exp(±2i mu) at degree M. Its uniform remainder is at most 8·2^(M+1)/(M+1)!, using exp(2)<8. Thus the trial tail beyond global degree 96+M is bounded by that factor times the sum of the two local polynomial L² norms, with the full 4pi normalization. A polynomial of degree 96+M has no larger spherical harmonic degree. Add the actual error's H² bound divided by 1+(97+M)(98+M). This proves the complete physical tail bound without dropping translation modes or assuming the true far field is band limited.

The earlier L72 eta1.2 attempt gave an interval crossing zero for Re<R,J>; that is missing precision evidence, not a false-direction proof. Its source, outputs and ESCAPE_L72_INSUFFICIENCY.md are preserved. The degree-96 P256 repair also produced conservative but useless bounds: the reciprocal Hankel lower-scale quantity near 1e−104 lies below the 2^-256 arithmetic quantum, so upward rounding inflated the Cauchy majorant. Raising only the exact integer precision to P512 repairs that enclosure. All P256 sources and actual outputs remain intact. The eta1.2 P512 result is separately preserved and is not silently replaced by this width-4 endpoint.

The eta1.2 and width-4 calculations are separate departures from the same current pair, not consecutive steps along one path. In particular, the proof does not infer monotone descent between those two new endpoints.

The compact fixture MINIMAL_WIDTH4_INPUT.json has SHA256 ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382. It retains only exact current/new controls, exact eta, both current/new primal coefficient arrays, and both selected derivative coefficient arrays. Every selected coefficient is the exact rational sum of eta times the nine original derivative columns. LEXICAL_INPUT_BINDING.json independently reparses the original JSON numbers directly as Fractions and checks all1218 scalar equalities. The proof itself needs only the resulting W as an outgoing trial, so no inverse matrix or unused column is a mathematical premise. The compact source and norm scripts were actually rerun; their completed outputs reproduce the stated physical bounds. The older full-input scripts/outputs and their inherited scope label remain preserved outside this selected compact numerical scope.

## Hostile tests, limitations and first open arrow

At zero real control the selected derivative trial and actual J vanish. For a diagonal pair with equal controls the two actual derivative responses cancel. A common translation by a has derivative i(d−theta)·a R and preserves the L² residual norm, so that gauge is not counted as descent. No division by q is used, so its zeros cause no error-estimate singularity. The common C is generated by these same two controls and is not prescribed independently. The executed MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json checks the already supplied optical derivative identity with a separately bounded forward-point error; it encloses L_M(C) in (−0.837873,−0.822107) at normalized k=1. The identity is reused consistency only.

SUP_NORM_REMAINDER_OBSTRUCTION.md proves that an amplitude-only uniform quadratic remainder is impossible on all smooth real graph controls, even within a fixed C^m neighborhood; it also treats H^s for s<1/2. It does not exclude a useful stronger-norm remainder or a finite-dimensional one. The finite departure proved here supplies neither a controlled iteration nor an exact root, and no original uniqueness/counterpair conclusion follows.

The full equation under examination remains J approximately equal to −R, with both real wall controls. A negative Re<R,J> is weaker than solving that equation. The selected linear residual norm remains about 181.106/k against the current residual about 181.539/k; this direction is a certified descent, not a claim of approximate cancellation or a bounded inverse.

The first open arrow is uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder throughout a nondegenerate neighborhood.

## Reproduction

With the installed interpreter, run minimal_width4_geometry.py, minimal_width4_derivative_certificate.py, minimal_width4_directional_norm_certificate.py, then minimal_width4_physical_enclosures.py after the two A2 wall certificates exist, and finally minimal_width4_optical_consistency.py and minimal_width4_angular_bounds.py. Exact selected inputs, source hashes, raw logs and intermediate failures remain in A1/A2. Do not infer final carrying inequalities from a file's existence; inspect the actual interval endpoints and the exact sign checks.
