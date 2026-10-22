# C001 actual-source and physical-output evidence

All scattering numbers below are AUTHOR DISCOVERY, not interval certificates. Each wall has its own freshly solved original coefficient-one p=e^{ix1} response. Raw q arrays, physical normals/arclength speeds, both far fields, Cauchy residuals, derivative fields, source code and execution logs are retained. No annular eigenmode truncation is used. No physical field is defined by choosing representation coefficients.

## 1. Same exact finite geometry at all resolutions

Use PERSONAL_DERIVATION.md (7.1), with fixed inner (r,beta,gamma)=(3,1,.04), initial outer (5,1,.04), and changed outer

    (r,beta,gamma)=(5,0.9880158597041008,0.03236748958371309).

The shape step was selected ONCE at N512. N1024 and N2048 recompute the same endpoint; they do not retune it. Decimal coefficients may be regarded as exact rationals for geometry legality. Floating evaluation of those coefficients is not an exact forward-error certificate.

| Boundary nodes | Original ||F_D-F_Omega|| before | Original ||F_D-F_Omega|| after | Finite change |
|---:|---:|---:|---:|
| 512 | 32.3082917122 | 32.0422810504 | -0.2660106618 |
| 1024 | 32.3091912094 | 32.0422508542 | -0.2669403552 |
| 2048 | 32.3091890925 | 32.0422515604 | -0.2669375321 |

This is a finite physical-response diagnostic at fixed positive distinctness and separation. The discrepancy remains about 32. No near-root is claimed. Lower source distance was not used as a substitute objective.

## 2. Source residual and physical residual are DIFFERENT quantities

The genuine full-source projection residual dist(q_Omega,N_A), with N_A the conormal image of the COMPLETE annular kernel, is **UNKNOWN**. Its full kernel dimension and common-normal zero set are **UNKNOWN**. No pair of computed modes is substituted for N_A.

The actual Cauchy mismatch on the outer wall is instead

    T=U_D|Sigma, J=partial_nuOmega U_D-q_Omega.

It is evaluated from the SAME actual forward equations as the two far fields. The N2048 discovery values are:

| Actual Cauchy residual | Before | After |
|---|---:|---:|
| ||T||_L2(ds) | 8.1545933968 | 8.1115386095 |
| ||J||_L2(ds) | 5.7582543491 | 5.7260679913 |
| sampled max |T| | 1.5409690209 | 1.5416711794 |

Even in these diagnostics the maximum trace increases while its L2 norm decreases. Neither is identified with the far-field norm. For the exact fields, J=Lambda_out T holds, including every outgoing mode. The numerical continuous errors in both T and J remain unbounded in this report.

The matrix residual of the solved combined equation is about 1e-14 at N2048. A separate, more informative check evaluates BOTH original source identities on the nodes:

| N | ||Vq-p|| before | ||Vq-p|| after |
|---:|---:|---:|
| 512 | 2.66549e-3 | 9.92380e-4 |
| 1024 | 4.69395e-6 | 9.28590e-7 |
| 2048 | 1.84901e-11 | 4.16396e-13 |

The corresponding ||(1/2+K')q-partial_nu p|| node norms are separately retained and essentially equal to these values, as expected from the combined equation. These are sampled/discretized norms, not uniform continuum residual bounds. Tiny matrix residuals at N512 coexist with visible original-source errors.

From N1024 to N2048, the whole approximate outer far fields change by 1.78678e-5 before and 3.75388e-6 after in the angular L2 norm. The corresponding common-node source max changes are 2.83121e-4 and 3.97203e-5. These differences are convergence diagnostics, not upper bounds for the unknown remaining error.

Sampled source winding is -2 at both endpoints. The sampled source minimum before changes from 5.65e-4 at N1024 to 9.50e-5 at N2048. No continuous nonvanishing, source-zero event, winding certificate or compatibility with a complete kernel-normal winding is claimed. No point-zero replay or certification was pursued.

## 3. Real shape derivative and its resolution warning

The two full outgoing derivative equations are derived in PERSONAL_DERIVATION.md (9.3)–(9.4). They use the ORIGINAL source q_Omega, not a freely assigned load. Their numerical derivatives of ||R|| are:

| N | beta derivative | gamma derivative |
|---:|---:|---:|
| 512 | 1.3845965 | 22.0456939 |
| 1024 | 1.7131892 | 23.5906271 |
| 2048 | 1.7574884 | 23.8114937 |

The initial derivative solve was visibly underresolved. This limitation is not hidden by the later finite decrease. A separate recomputation of FOUR actual forward problems at N1024 gives central differences 1.7573676 (beta increment .002) and 23.8147347 (gamma increment .0002). It supports the derivative formula numerically but supplies no derivative-error enclosure.

The N2048 derivative predicts -0.2028035 for the chosen finite step, versus the actual numerical finite change -0.2669375. Their difference is a retained nonlinear effect; it is not a proved remainder bound. No Newton inverse, contraction radius or continuation theorem is inferred.

## 4. Full operator quadrature and the tails that remain unpaid

For x=gamma(t), y=gamma(s), v(s)=|gamma'(s)|, r=|x-y|, a_x=(x-y).nu(t)/r, split each kernel against ell(t-s)=log(4 sin²((t-s)/2)):

    V1=-J0(r)v(s)/(4pi),
    K1'=J1(r)a_x v(s)/(4pi).

The regular diagonals are

    V2(t,t)=[i/4-(EulerGamma+log(v(t)/2))/(2pi)]v(t),
    K2'(t,t)=-kappa(t)v(t)/(4pi).

These follow directly from the convergent Bessel series. The logarithm has Fourier series -2 sum_(m>=1) cos(mt)/m. Integrating its product with the trigonometric interpolant gives weights

    R_j=-(4pi/N) sum_(m=1)^(N/2-1) cos(2pi m j/N)/m
        -(4pi/N²)cos(pi j).

The full discretization is R_ij K1_ij+(2pi/N)K2_ij. It is a finite quadrature of full layer kernels, not a declaration that their Fourier tails vanish. Source interpolation error, residual between nodes, the continuous inverse norm, kernel interpolation error and floating arithmetic are NOT interval-enclosed.

The Bessel evaluator uses compensated two-component arithmetic for its convergent J0,J1,Y0,Y1 series and degree-24 Chebyshev panels for positive distances >=1. A 250-point table-versus-series check gives maximum differences below 7e-16 on the tested interval. That is a sampled check, not a uniform analytic error bound. The disk calibration at radius 2 separately compares the solved source and far field against all-mode disk formulas: maximum errors 5.36e-15 and 1.12e-14 at N128. No such calibration certifies all sheared-wall errors.

## 5. The angular output tail IS retained, for the approximate output only

The finite source quadrature defines an entire angular function

    F_app(theta)=sum_j c_j exp(-i theta.y_j),

not just 512 observation values. This is a quadrature representation of a far field, not a physical point-source construction or a new singular field in fluid. The actual candidate fields remain the full smooth layer problems. All geometry has support radius <40, and the stored finite coefficients have total variation much smaller than 10^7, including differences of the two outputs. The stored samples also satisfy |Re q_j|+|Im q_j|<1000 and speed<80, providing a very loose independent finite-coefficient bound below 10^7.

From the complete J_n series, for n>=0 and |y|<=40,

    |J_n(|y|)| <=20^n/n! exp(400/(n+1)).

For n>=201 the exponential is <e²<8. Therefore the pointwise angular tail beyond |n|<=200 is at most

    delta=16 C (202/182)20^201/201!, C<=10^7.

The 512-point trapezoid rule integrates the squared modulus of the degree-200 Fourier polynomial EXACTLY. Triangle inequalities for the integral norm and the sampled norm then bound their difference for F_app by 2sqrt(2pi)delta<6delta. `exact_checks.js` proves by BigInt comparison that this is <10^-100. Its support/variation assumptions were checked against every stored endpoint representation in NUMERICAL_SUMMARY.json. This removes an arbitrary finite-output substitution in the reported approximate norm. Floating summation/evaluation error is still separate.

It does **not** bound the error between F_app and the actual physical F. Let q_N be a smooth density interpolant on each actual wall, epsilon_j=||q_j-q_N,j||_L2(ds), and let eta_j bound its full surface-to-far-field quadrature error. Then

    ||R_actual-R_app||_L2(S1)
      <=sqrt(2pi)(sqrt(length Gamma)epsilon_D
                 +sqrt(length Sigma)epsilon_Omega)+eta_D+eta_Omega.

For A=1/2+K'-iV one could bound epsilon_j by ||A^-1|| times the COMPLETE residual ||A q_N-b||. Neither required bound is paid here. The displayed formula retains all unresolved source/geometry/output tails instead of equating them to a matrix residual.

## 6. First failed candidate and first open arrow

The finite conformal disk transplant fails by its nonzero exact body residual; common-amplitude correction is excluded analytically. Its two ACTUAL disk responses were nevertheless recomputed, giving discovery discrepancy 32.04607185 for the rounded reference-root values in `raw_conformal_256_default.json`. Those decimal reference radii are not certified exact Bessel roots. The analytic obstruction does not depend on their rounded values.

The quadratic shear is separately excluded as an N2[2] route by the four-real-phase reflection argument. Its raw rows are retained. The asymmetric shear escapes that particular symmetry test and has paid finite geometry, but this is not a positive terminal signal.

The SINGLE first open arrow for the reported numerical advance is:

> Discrete original-response decrease at these fixed legal asymmetric endpoints -> validated continuous original-response decrease at those SAME endpoints.

Even paying that arrow would not produce a near-root or an equal-data pair. Further full nonlinear continuation and a positively separated smooth limiting endpoint remain unproved. Because the present discrepancy is large, no further certification of this seed is recommended without a new terminal mechanism from coordinator confluence.

## 7. Reproduction

Run from this workspace with Node (no services or external packages):

    node results/cb2d/CB2D-R001-20261016/C001/physical_probe.js 128 disk
    node results/cb2d/CB2D-R001-20261016/C001/physical_probe.js 256 conformal
    node results/cb2d/CB2D-R001-20261016/C001/physical_step.js 512
    node results/cb2d/CB2D-R001-20261016/C001/physical_step.js 1024 raw_physical_step_512.json
    node results/cb2d/CB2D-R001-20261016/C001/physical_step.js 2048 raw_physical_step_512.json
    node results/cb2d/CB2D-R001-20261016/C001/derivative_check.js
    node results/cb2d/CB2D-R001-20261016/C001/exact_checks.js
    node results/cb2d/CB2D-R001-20261016/C001/summarize.js

These commands overwrite their named reproduction outputs, so copy the frozen directory within an authorized workspace before replay if preserving the first raw bytes is required. The current author did not run or retry any old refused evaluator. Executed-source history is explicitly recorded in SOURCE_VERSION_HISTORY.md.
