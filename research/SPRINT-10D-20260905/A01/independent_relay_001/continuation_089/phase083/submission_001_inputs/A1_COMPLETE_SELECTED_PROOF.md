# Complete selected width4 proof, exact inputs, executable arithmetic and actual returns

The full geometry/direct-problem foundations and current/new primal wall certificates are reproduced in Module A. The local numerical case names0/1 here are retained endpoints4/5. Every exact number below is data, not a fitted physical premise.


# Complete packet component A1/SELECTED_FOUNDATION.md

# Selected physical foundation for the width-4 departure

RH_MODE=RETHLAS_ONLY. Author mathematical foundation, extracted from the reviewed full A1 derivation without its first-step calibration claims. Selected physical inputs are MINIMAL_WIDTH4_INPUT.json; full numerical statement and proof binding are FINAL_DEPARTURE_PROOF.md. Original target remains unresolved.

Source PROOF.md SHA256: 94af414eee8007a149551f63beabbff9165499db7e377e74197d7418ddbda113. The only textual specialization in the extracted sections is the selected input-file sentence.

## 1. Exact geometry, normalization, and hypotheses

Choose an orientation-preserving orthogonal O with O e3=d and y=k O^T x. In y coordinates use k=1 and p(y)=exp(i y3), coefficient exactly one. The two complete obstacles have centers c±=±2e3 and boundaries c±+r±(mu) omega, mu=omega3, with r=6+sum beta_j B_j^8((mu+1)/2). The selected current and new beta are the exact finite-decimal strings in MINIMAL_WIDTH4_INPUT.json, sides.plus/minus.current_control and new_control. Current/new primal and selected derivative coefficients are in the same compact fixture. All controls in this proof are exact rational differences newbeta−oldbeta, not the separately rounded optimizer eta.

Every coefficient is in [-1/5,9/5]. Thus 29/5≤r≤39/5 and |grad_S r|≤8. About its own center, (y−c)·nu=r²/sqrt(r²+|grad r|²)>29/10 and |y−c|<8. Area A<512 pi: the density r sqrt(r²+|grad r|²)<128. The original uniform geometry proof also gives reach>3/20, support inside B10, connected exterior, and fixed exclusive balls with own clearance≥1/20 and opposite clearance≥29/20. These are scope restrictions for this candidate family only. The coefficient segment stays in this box. The obstacles have substantial overlapping material, including B_(19/5). There is no separately prescribed disconnected fixed common component C_bg; neither obstacle is a component of the other. Each complete direct solve retains all its own material and wall.

Use s(r theta)=exp(ir)f(theta)/(4 pi r)+O(r^-2), so f=4pi FF1. Physical far fields at fixed original k,d are k^-1 f(O^T theta). Norms and point errors below divide by k; physical normal velocities divide by k. Actual geometry and the coefficient-one plane transform exactly under this change of variables. No change of the target k is made.

Let q_j=partial_nu U_j denote each COMPLETE physical total-field Neumann trace. For a given current obstacle, F maps outgoing Dirichlet boundary data to its f-normalized complete far field. It is used on arbitrary data solely for forward error estimates; physical shape controls below are real and retain the prescribed source −h q.

## 2. Exterior foundations and exact derivative

The complete C087 SUBMITTED_PROOF_REQ3.md Appendix A was read, including the outgoing representation, Rellich argument, connected-exterior uniqueness, combined-layer existence at every real k, and smooth parameter dependence. The complete phase074 SUBMITTED_PROOF_REQ2.md Appendix F0 §§1–3 was read for its explicit multiplier; its proof is summarized with all constants in §3 below. No verifier label is a mathematical premise.

For a smooth real vector field V supported near a complete wall, use T_t=Id+tV, identity near a fixed enclosing sphere. Pulling the total-field variational problem back to the fixed exterior gives coefficient matrices det(DT_t) DT_t^-1 DT_t^-T and det(DT_t), unchanged outer outgoing DtN, and unchanged incident forcing on that sphere. The fixed exterior inverse exists by the complete combined-layer/uniqueness construction. A norm-small perturbation Neumann series proves local differentiability, indeed analyticity in t, of the pulled field. Local boundary regularity then identifies the Euler derivatives on the whole wall. This existence argument is not used to claim a quantitative uniform inverse or remainder constant.

Differentiating U_t(x+tV(x))=0, using grad U=q nu on the complete wall, yields

    v|Gamma = −h q,  h=V·nu,  (Delta+1)v=0, v outgoing.

For the current radial coordinates, V=eta omega and

    h=eta a,  a=omega·nu>0,  partial_r U=a q,
    v|Gamma=−eta partial_r U=−h q.

Hence the two-sided real Jacobian is exactly

    J(eta+,eta−)=F+(−h+q+)−F−(−h−q−).

Both traces and both full direct problems are retained. No opposite-wall value is read inside material and no independent complex loading is optimized.

For later use, differentiating again along this straight material path gives

    z|Gamma=−2 V·grad v−V^T(D²U)V.

Put tau=V−h nu, H=div_Gamma nu, and II(a,b)=a·(D_b nu). On the wall,

    U_nunu=−Hq,  D²U(tau,nu)=tau·grad_Gamma q,
    D²U(tau,tau)=q II(tau,tau),  grad_Gamma v=−grad_Gamma(hq).

Substitution cancels the two tangential derivatives of q and proves

    z|Gamma=−2h Lambda_ext(−hq)
      +[Hh²+2tau·grad_Gamma h−II(tau,tau)]q.                 (2.1)

This is the actual Euler second derivative at the nonspherical current wall. The tau terms cannot be omitted when radial coordinates are used. For a pure fixed normal graph tau=0, (2.1) reduces to the familiar normal formula. Each Lambda_ext is the complete exterior map, including all feedback. A pointwise Hessian formula alone is not a uniform Taylor remainder estimate.

## 3. An explicit reciprocal response bound, including the forward point

For an outgoing solution w with complete boundary value b, the full multiplier from the cited Appendix F0 gives

    ||partial_nu w||_2 ≤ C1 ||grad_Gamma b||_2+C0||b||_2,
    C1=2R/a0+sqrt(R/a0),  C0=2(1+R)/a0.

Here R bounds |y−c| and a0 bounds (y−c)·nu below. The real vector multiplier

    Q=2Re[((y−c)·grad(conj w)+conj w+i|y−c|conj w)grad w]
      −(y−c)(|grad w|²−|w|²)

has divergence |w_r−iw|²+|grad_tan^r w|²≥0. Its integral on a large sphere tends to zero by the outgoing expansion. Decomposing grad w into its normal and tangential parts on the entire wall gives H0²≤R G²+2 B H0, where H0²=integral ((y−c)·nu)|partial_nu w|² and B≤[R G+(1+R)||b||]/sqrt(a0). The positive quadratic root yields the constants above. In the complete box C1<8 and C0<7.

For every observation theta, let P_theta(y)=exp(−iy·theta) and let U^theta=P_theta+s^theta be its full physical sound-soft solution on the SAME obstacle. This is a reciprocal testing field, not a replacement incidence or extra matched measurement. Its normal trace Q_theta obeys

    ||Q_theta||_2 ≤ ||partial_nu P_theta||_2
       +8||grad_Gamma P_theta||_2+7||P_theta||_2 ≤16 sqrt(A). (3.1)

The exact outgoing representation gives

    f_w(theta)=integral_Gamma [b partial_nu P_theta−P_theta partial_nu w].

The outgoing Green identity between w and s^theta has zero infinity term and gives integral b partial_nu s^theta+P_theta partial_nu w=0. Thus

    f_w(theta)=integral_Gamma b Q_theta.                    (3.2)

Equations (3.1)–(3.2) prove, for every smooth b,

    |f_w(theta)|≤16 sqrt(A)||b||_2,
    ||f_w||_L2(S²)≤16 sqrt(4pi A)||b||_2.                  (3.3)

These constants are uniform throughout the frozen coefficient box, including every observation theta=d. A complete wall value bound sup|b|≤b0 therefore gives

    sup_theta|f_w|≤8192pi b0,
    ||f_w||_2≤8192pi sqrt(4pi)b0.                          (3.4)

Unlike a finite angular fit, (3.3) bounds all omitted physical modes simultaneously.

An optional explicit H² estimate is also available. Let L_i be the three rotation vector fields in theta. Because |y|<10, incident derivatives satisfy |L_iP|≤10, |grad_y L_iP|≤11, |L_iL_jP|≤110, and |grad_yL_iL_jP|≤131. Applying the same complete DtN estimate to these differentiated incident fields gives bounds 169sqrt(A) and 1949sqrt(A) for the corresponding derivatives of Q_theta. With the spectral norm ||f||_H²²=sum_(lm)(1+l(l+1))²|f_lm|², the rotation identities give

    ||f_w||_H²≤5862 sqrt(4pi A)||b||_2.                   (3.5)

Indeed 16²+6·169²+9·1949²=34359031<5862². Consequently the physical error beyond global angular degree L is at most the right side of (3.5) divided by 1+(L+1)(L+2). No L²-to-point implication is used.

## 4. Certification of the actual Jacobian from finite outgoing trial fields

The exact decimal-rational trial total field V_j has the complete original plane plus a finite outgoing expansion with its only singularity at c_j inside its own obstacle. Thus V is a valid trial on the entire actual exterior. Write b=V|Gamma, e=U−V. Then e is outgoing with trace −b. If q0=||b||_2 and G=||grad_Gamma b||_2, §3 gives

    ||partial_nu e||_2≤8G+7q0.

Crucially V does NOT have exactly zero trace. Retaining the tangential residual yields

    partial_r e=(omega·nu)partial_nu e−omega_T·grad_Gamma b,
    ||partial_r e||_2≤9G+7q0.                             (4.1)

Let W be any outgoing trial for the selected derivative and let

    d0=sup_Gamma |W+eta partial_r V|.

The actual derivative v has trace −eta partial_r U. Thus its difference from W has full boundary trace

    −(W+eta partial_r V)−eta partial_r e.

The norm of this trace is at most sqrt(A)d0+||eta||_infty(9G+7q0). For axisymmetric complete wall residual bounds sup|b|≤b0, sup|d_mu b|≤b1, the exact metric gives G≤sqrt(A)(5/29)b1 and q0≤sqrt(A)b0. Therefore define

    B=d0+||eta||_infty[(45/29)b1+7b0].                   (4.2)

The complete ACTUAL derivative discrepancy is bounded by

    sup_theta|f_v−f_W|≤8192pi B,
    ||f_v−f_W||_2≤8192pi sqrt(4pi) B.                    (4.3)

The pair's J-error is the sum of the two single-side errors. Its C=(a++a−)/2 error is at most half that sum. These estimates control the actual sources −h_j q_j, not just a collocation derivative, and require no numerical inverse bound.




# Complete packet component A1/FINAL_DEPARTURE_PROOF.md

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



# Complete packet component A1/MINIMAL_WIDTH4_INPUT.json

```json
{
  "scope": "Exact complete current and updated outgoing trial fields and selected real width-4 derivative trial; no grids, solver inverse or unused derivative columns.",
  "normalization": "y=k O^T x, Oe3=d, p=exp(iy3), centers plusminus2e3, f=4pi FF1; all decimals are exact rationals.",
  "raw_input_sha256": {
    "REFINED_ESCAPE_BEFORE.json": "e175cc80bd310a3543acb2f8527d400806ed25a1b16e603f6e52ae0c5d6d6022",
    "REFINED_LARGER_RESPONSE.json": "cce9713c88a6826518d7b7c2cc14ef8034a9c46b0464b680d6d7e614994be032"
  },
  "sides": {
    "plus": {
      "current_control": [
        "-0.11140348294606822",
        "1.8",
        "0.618574009400569",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2"
      ],
      "new_control": [
        "-0.2",
        "1.8",
        "1.221281696707613",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "1.8"
      ],
      "eta": [
        "-0.08859651705393178",
        "0",
        "0.602707687307044",
        "0",
        "0",
        "0",
        "0",
        "0",
        "2"
      ],
      "current_coeffs": [
        [
          "-0.0905807389197569",
          "-0.012838996061055902"
        ],
        [
          "0.357646772480324",
          "0.4763884667035748"
        ],
        [
          "-0.5766428067733946",
          "0.20681432551707482"
        ],
        [
          "0.10536944695680871",
          "0.5390533617332681"
        ],
        [
          "-1.3624846173318603",
          "0.367441809288761"
        ],
        [
          "-0.737707184323893",
          "-1.6788884120957723"
        ],
        [
          "1.8067802964582516",
          "-0.5400180860369241"
        ],
        [
          "-0.12574283987288493",
          "1.4090445609225442"
        ],
        [
          "-0.7249415216273314",
          "-0.530577880732009"
        ],
        [
          "0.5979870603647961",
          "-0.16764219521902815"
        ],
        [
          "-0.2242066355537287",
          "0.43918374515368874"
        ],
        [
          "-0.13017926548497277",
          "-0.3721297471292508"
        ],
        [
          "0.27948557496849974",
          "0.1180458275993911"
        ],
        [
          "-0.2119365015133368",
          "0.10334958621494077"
        ],
        [
          "0.053816706039556635",
          "-0.18039962303954415"
        ],
        [
          "0.07226266342187844",
          "0.130275551785412"
        ],
        [
          "-0.1115646950476549",
          "-0.03006602593294376"
        ],
        [
          "0.07674736144719566",
          "-0.04749488228163233"
        ],
        [
          "-0.014921536698904723",
          "0.07021290533563636"
        ],
        [
          "-0.030963313858778967",
          "-0.04759289661232406"
        ],
        [
          "0.043239677934412864",
          "0.009106531273636071"
        ],
        [
          "-0.028623930913827547",
          "0.019209649131682976"
        ],
        [
          "0.005034221241637208",
          "-0.026807332217999174"
        ],
        [
          "0.012036194469348171",
          "0.017877118223665712"
        ],
        [
          "-0.016469678960903268",
          "-0.0033710727746339023"
        ],
        [
          "0.010931783881471238",
          "-0.007231560101740362"
        ],
        [
          "-0.0020642929377392145",
          "0.010128027330974164"
        ],
        [
          "-0.004415494041174923",
          "-0.006863460970480998"
        ],
        [
          "0.0062103056324319065",
          "0.0014528677513115475"
        ],
        [
          "-0.0042451532650605054",
          "0.00258931236733456"
        ],
        [
          "0.0009459031528603048",
          "-0.0037965454615621562"
        ],
        [
          "0.0015472282068580423",
          "0.0026726269879403628"
        ],
        [
          "-0.0023224412342954023",
          "-0.0006721067510946931"
        ],
        [
          "0.001664509129294539",
          "-0.0008860961633078337"
        ],
        [
          "-0.00044852396978729896",
          "0.0014119325972920267"
        ],
        [
          "-0.0005176406297756153",
          "-0.0010482448971398724"
        ],
        [
          "0.0008608510350609158",
          "0.00031555495271415334"
        ],
        [
          "-0.0006550420036647528",
          "0.0002881151628143557"
        ],
        [
          "0.00021161758424239583",
          "-0.0005201981515119807"
        ],
        [
          "0.00016353103151961137",
          "0.00041182723372634316"
        ],
        [
          "-0.0003157277504211726",
          "-0.0001465500165353166"
        ],
        [
          "0.00025752977628694666",
          "-0.00008735876332464168"
        ],
        [
          "-0.00009791582925301895",
          "0.00018944261584037458"
        ],
        [
          "-0.00004743643741603622",
          "-0.00016139298265697259"
        ],
        [
          "0.00011429390528575508",
          "0.0000667247177579149"
        ],
        [
          "-0.00010079758830280773",
          "0.000023587605357705488"
        ],
        [
          "0.000044272467057341735",
          "-0.00006799381542791136"
        ],
        [
          "0.000011745008138658135",
          "0.00006289479869669034"
        ],
        [
          "-0.00004070499314399425",
          "-0.00002972768553413452"
        ],
        [
          "0.00003917307336528728",
          "-0.000004916586972402972"
        ],
        [
          "-0.00001956884507289261",
          "0.000023959991267630332"
        ],
        [
          "-0.0000018498476760834418",
          "-0.00002431369852364734"
        ],
        [
          "0.000014200166617704235",
          "0.000012968659741534045"
        ],
        [
          "-0.000015083885301699577",
          "0.0000002030954464711153"
        ],
        [
          "0.000008468740435292224",
          "-0.000008246166800181896"
        ],
        [
          "-0.00000036177790609598474",
          "0.00000930482295767837"
        ],
        [
          "-0.000004822391447467822",
          "-0.00000554721579265397"
        ],
        [
          "0.000005743860487481631",
          "0.0000005947756019622126"
        ],
        [
          "-0.0000035942415333968362",
          "0.0000027503908741719436"
        ],
        [
          "0.0000005632859704747084",
          "-0.0000035184674549957535"
        ],
        [
          "0.0000015790490007012958",
          "0.000002329560739071527"
        ],
        [
          "-0.0000021589128440758855",
          "-0.0000004922934056108443"
        ],
        [
          "0.000001497995732049317",
          "-0.0000008779008073461626"
        ],
        [
          "-0.0000003812532023113704",
          "0.0000013118549946809263"
        ],
        [
          "-0.0000004905216855889789",
          "-0.0000009613764358412917"
        ],
        [
          "0.0000007992288784189536",
          "0.0000002905985950688797"
        ],
        [
          "-0.0000006135296125892291",
          "0.0000002620943454526756"
        ],
        [
          "0.00000020907560322977627",
          "-0.0000004809709447092712"
        ],
        [
          "0.0000001402254759405638",
          "0.0000003898302632008326"
        ],
        [
          "-0.0000002906039834375059",
          "-0.0000001495955294162772"
        ],
        [
          "0.00000024670195421066186",
          "-0.00000006970387753315268"
        ],
        [
          "-0.00000010304911222862538",
          "0.0000001725650856812447"
        ],
        [
          "-0.000000034575803621763084",
          "-0.00000015477073500888434"
        ],
        [
          "0.00000010332636759260796",
          "0.00000007074710935085472"
        ],
        [
          "-0.00000009679244438115939",
          "0.000000014419350511818913"
        ],
        [
          "0.000000046777154130485034",
          "-0.00000005989393387697016"
        ],
        [
          "0.000000006204011901641348",
          "0.000000059341680845893423"
        ],
        [
          "-0.0000000355777575588328",
          "-0.00000003087378367893444"
        ],
        [
          "0.00000003629042877222579",
          "-0.0000000009556904272875986"
        ],
        [
          "-0.00000001919162772653561",
          "0.00000001950741440129049"
        ],
        [
          "-0.00000000028450822020016046",
          "-0.000000021150615759693572"
        ],
        [
          "0.000000011543443569954681",
          "0.00000001200873666252981"
        ],
        [
          "-0.000000012335748751225922",
          "-0.0000000010635045220869843"
        ],
        [
          "0.000000006673027503707171",
          "-0.000000005532499500802407"
        ],
        [
          "-0.00000000024882871023816794",
          "0.000000006449368673590961"
        ],
        [
          "-0.0000000032785810866368447",
          "-0.0000000038394987718247905"
        ],
        [
          "0.00000000341930519571708",
          "0.0000000006894736236509876"
        ],
        [
          "-0.0000000017465787888283826",
          "0.0000000011509895488780662"
        ],
        [
          "0.00000000007681610974854113",
          "-0.0000000014363196612317716"
        ],
        [
          "0.0000000006889010387930076",
          "0.0000000008724623134808489"
        ],
        [
          "-0.0000000006390310634883072",
          "-0.0000000002348832826891073"
        ],
        [
          "0.00000000028380421830710547",
          "-0.00000000010587305189544278"
        ],
        [
          "-0.000000000013810527303118682",
          "0.000000000165160230854996"
        ],
        [
          "-0.0000000000730166875459549",
          "-0.0000000001034693545036179"
        ],
        [
          "0.00000000005451062188889725",
          "0.00000000004000889002076157"
        ],
        [
          "-0.000000000020104067690451023",
          "-0.000000000009394511174238359"
        ],
        [
          "0.0000000000034337489741422",
          "0.000000000001033373051922915"
        ]
      ],
      "new_coeffs": [
        [
          "-0.10780860472067272",
          "-0.021289757070303346"
        ],
        [
          "0.3920431909271646",
          "0.49769149317683636"
        ],
        [
          "-0.6151966419566991",
          "0.19639481336655415"
        ],
        [
          "0.07729988654102227",
          "0.5020573261118781"
        ],
        [
          "-1.2341978568226757",
          "0.3606919357396518"
        ],
        [
          "-0.869427177638795",
          "-1.6189344472332008"
        ],
        [
          "1.9423743801283448",
          "-0.7063146518281814"
        ],
        [
          "0.04109202411843065",
          "1.6493106931575165"
        ],
        [
          "-0.9720773547488248",
          "-0.4011008136262212"
        ],
        [
          "0.6684023811591127",
          "-0.2890763912816516"
        ],
        [
          "-0.25252764643113307",
          "0.7290181251214644"
        ],
        [
          "-0.45096915889989647",
          "-0.41909156511720913"
        ],
        [
          "0.3420954629252934",
          "0.004069232065922731"
        ],
        [
          "-0.343669790184756",
          "0.27228868878467893"
        ],
        [
          "-0.15456788989095843",
          "-0.3432361481808091"
        ],
        [
          "0.13264014583111497",
          "0.07946081025392354"
        ],
        [
          "-0.2706423253457483",
          "0.017802984648994706"
        ],
        [
          "-0.007994070598111535",
          "-0.22053006143487477"
        ],
        [
          "0.012558695284611242",
          "0.06158332572349221"
        ],
        [
          "-0.15797423712043487",
          "-0.08519745015782672"
        ],
        [
          "0.03586144561194326",
          "-0.11719978302199063"
        ],
        [
          "-0.0354694590135726",
          "0.018083159982241494"
        ],
        [
          "-0.06812241446574227",
          "-0.09983650817052019"
        ],
        [
          "0.03168393041949093",
          "-0.05503476865961062"
        ],
        [
          "-0.03958734907716479",
          "-0.016016480410573915"
        ],
        [
          "-0.016490093000375072",
          "-0.07813703289569246"
        ],
        [
          "0.016053417676151458",
          "-0.026873013426427717"
        ],
        [
          "-0.026044060348976765",
          "-0.03137044827774484"
        ],
        [
          "0.004967830755016878",
          "-0.05076714840025143"
        ],
        [
          "0.00465963771386663",
          "-0.017516090471174667"
        ],
        [
          "-0.011117974750993713",
          "-0.03213302712800723"
        ],
        [
          "0.009688379337693339",
          "-0.030037179369965677"
        ],
        [
          "0.00006032914947891246",
          "-0.015114885585326594"
        ],
        [
          "-0.0012072750787665359",
          "-0.02581059148990829"
        ],
        [
          "0.00795697415303005",
          "-0.01760610846223945"
        ],
        [
          "-0.0002345407842861681",
          "-0.013703889774593211"
        ],
        [
          "0.003314105683350528",
          "-0.018106511090321346"
        ],
        [
          "0.005187538244664179",
          "-0.011088518852918752"
        ],
        [
          "0.0009293667210984272",
          "-0.01156611715702817"
        ],
        [
          "0.004326261036191466",
          "-0.011795035925966904"
        ],
        [
          "0.00324228978502734",
          "-0.007749799753780528"
        ],
        [
          "0.0019306514541878523",
          "-0.008920627097947952"
        ],
        [
          "0.0037553791955769397",
          "-0.007511347946803349"
        ],
        [
          "0.0022362032426126942",
          "-0.005794888513301349"
        ],
        [
          "0.002295189716859822",
          "-0.006386352781009837"
        ],
        [
          "0.00280707305773003",
          "-0.004883409532870245"
        ],
        [
          "0.0017737287385744718",
          "-0.004380871655255513"
        ],
        [
          "0.0021460908335371224",
          "-0.004352753781238355"
        ],
        [
          "0.0019975084652975217",
          "-0.003316305224607324"
        ],
        [
          "0.0015092006097127163",
          "-0.0032342280354740733"
        ],
        [
          "0.0017559197235860952",
          "-0.002903760372263839"
        ],
        [
          "0.0014344605443021912",
          "-0.0023416099993326042"
        ],
        [
          "0.0012753990970767767",
          "-0.0023094866992858605"
        ],
        [
          "0.0013328346602104939",
          "-0.0019430925042232055"
        ],
        [
          "0.0010649329438167379",
          "-0.0016835294447826328"
        ],
        [
          "0.0010346251975781116",
          "-0.0016041243602939051"
        ],
        [
          "0.0009767539570731392",
          "-0.0013238854738306565"
        ],
        [
          "0.0008121563307455067",
          "-0.001208004915865514"
        ],
        [
          "0.0008026509215245128",
          "-0.0010971039699795532"
        ],
        [
          "0.0007097273867476764",
          "-0.0009202189358549824"
        ],
        [
          "0.0006234507524183838",
          "-0.0008556957293543349"
        ],
        [
          "0.0006005196569093455",
          "-0.0007479879551520674"
        ],
        [
          "0.0005174724900968871",
          "-0.0006472258456768372"
        ],
        [
          "0.0004725398881406626",
          "-0.0005967455716992076"
        ],
        [
          "0.0004373072628423969",
          "-0.0005119108548480903"
        ],
        [
          "0.00037728973753309476",
          "-0.000454842500213727"
        ],
        [
          "0.00034849669350868424",
          "-0.00040983910560098244"
        ],
        [
          "0.00031064593464640976",
          "-0.00035081888919990953"
        ],
        [
          "0.00027054835696998164",
          "-0.0003149471752959276"
        ],
        [
          "0.000246501886914418",
          "-0.00027632992939134564"
        ],
        [
          "0.00021305908918067235",
          "-0.00023748702999164717"
        ],
        [
          "0.00018582442322126176",
          "-0.0002113103631722501"
        ],
        [
          "0.00016387379157289825",
          "-0.00018062192427220473"
        ],
        [
          "0.0001376520802293851",
          "-0.00015494951980677798"
        ],
        [
          "0.00011814532728220473",
          "-0.00013423391580337393"
        ],
        [
          "0.00009938316970354086",
          "-0.00011159823248658258"
        ],
        [
          "0.00008071540313725256",
          "-0.00009416091554196886"
        ],
        [
          "0.00006673191726184086",
          "-0.00007816470414520486"
        ],
        [
          "0.00005281017112906148",
          "-0.000062769202746316"
        ],
        [
          "0.000040986013693745645",
          "-0.00005107271007877228"
        ],
        [
          "0.00003188778520708684",
          "-0.00003998705086528312"
        ],
        [
          "0.000023360720466768913",
          "-0.00003063419593091022"
        ],
        [
          "0.000017033386340021153",
          "-0.000023495179859035337"
        ],
        [
          "0.000012135953658442285",
          "-0.000017037126326538012"
        ],
        [
          "0.000008056625627016512",
          "-0.00001223714648385363"
        ],
        [
          "0.00000539520847096634",
          "-0.000008607070470440926"
        ],
        [
          "0.000003389328491077843",
          "-0.000005644580716512107"
        ],
        [
          "0.000001977582619581138",
          "-0.0000037134557228344297"
        ],
        [
          "0.0000011769546774260717",
          "-0.0000023038376496653575"
        ],
        [
          "0.000000609683518675667",
          "-0.0000013192834297894895"
        ],
        [
          "0.0000002982899152242486",
          "-0.0000007684153623581229"
        ],
        [
          "0.00000014876770630422117",
          "-0.00000039170014133962557"
        ],
        [
          "0.000000053723732133181186",
          "-0.00000018443484746036577"
        ],
        [
          "0.000000020615140707957017",
          "-0.000000089591642301174"
        ],
        [
          "0.000000007305667010765372",
          "-0.00000003089401336435421"
        ],
        [
          "0.0000000006098083867077709",
          "-0.000000010515556836611933"
        ],
        [
          "0.00000000032193174538595463",
          "-0.0000000036541594699161657"
        ]
      ],
      "selected_derivative_coeffs": [
        [
          "-0.0145494833478194043214741241283242",
          "-0.011037134379251135665178745938597"
        ],
        [
          "0.0349641484111272037037418925891746",
          "0.0248835359781008270547093015045152"
        ],
        [
          "-0.0363471732708876842317926671475916",
          "-0.013996599696814268064833490805438"
        ],
        [
          "-0.01486799001419353898917168939022",
          "-0.033380139888187057444157118595908"
        ],
        [
          "0.12058023594534715178946805834888194",
          "0.0069118169869489494120882705477826"
        ],
        [
          "-0.1321230584406235329526586643898968",
          "0.0514302272471447958511926868994"
        ],
        [
          "0.1372781257539412645625296252341382",
          "-0.1718430479475254982801598272095672"
        ],
        [
          "0.1575591226757654387311963210632397",
          "0.212494979661479825912567215078578"
        ],
        [
          "-0.21069080397918773978351672301034",
          "0.06892141528353071083193603212535"
        ],
        [
          "0.1198033884226616861921838852741572",
          "-0.1511186253582362655660455510606156"
        ],
        [
          "0.0285832854769549464736508467132556",
          "0.2273495729488332974226079077136293"
        ],
        [
          "-0.1912253789094906602565464463419156",
          "-0.0826757059738832290008238416867592"
        ],
        [
          "0.153202747120235598173744703088084",
          "-0.084665990213354340631498429541816"
        ],
        [
          "-0.0412616511588602466651735780647834",
          "0.1516122789028882571558280971313354"
        ],
        [
          "-0.0722978137907155939163999021885234",
          "-0.11808528329176799107840175233763468"
        ],
        [
          "0.1162840951027954912435487769922128",
          "0.0203561013685733597170087350990428"
        ],
        [
          "-0.0796275090030321979438090312346188",
          "0.0635015978204606671401371651138238"
        ],
        [
          "0.00728999732003586187933623547637",
          "-0.0877214017695272127861301458774095"
        ],
        [
          "0.0487834558935600048695879362653978",
          "0.05585747423943613127001828121331034"
        ],
        [
          "-0.0615920641221233784520675785818063",
          "-0.002373591221948602913916809631883"
        ],
        [
          "0.03684514399485526985497543255166048",
          "-0.0364521345915860010894572450555016"
        ],
        [
          "0.000386098343827159865648656936834",
          "0.0437421814809997122131330683402759"
        ],
        [
          "-0.025952054927830723143196940483491",
          "-0.0253630777887857887121209167234038"
        ],
        [
          "0.0297541626181478419884314031320743",
          "-0.00068805218478284262786356566087966"
        ],
        [
          "-0.016694957862326247306934603994793714",
          "0.0180870437598465630826971837322264"
        ],
        [
          "-0.0008980621712028811454416138762338",
          "-0.02044716342953319674123994314033712"
        ],
        [
          "0.01232981962071857181537747150330586",
          "0.011440741766908676480677690719726874"
        ],
        [
          "-0.01367342173202873431301833302237726",
          "0.00050700662294058871455463025505494"
        ],
        [
          "0.0075700240155259325832905796656612022",
          "-0.00824759611961457312344987029632738"
        ],
        [
          "0.000365184102292054151115782081982",
          "0.0092102383070272193559857765847995"
        ],
        [
          "-0.00546443224553308565987472437488212",
          "-0.005180129589804318786996762821698964"
        ],
        [
          "0.00609170579840785737854211767973662",
          "-0.0001079671535032652672664658649781"
        ],
        [
          "-0.003444797972602382126772794698644524",
          "0.00355173856544428661408163132238558"
        ],
        [
          "-0.000028392423141980966655215664981532",
          "-0.00404537062110378770720401004193544"
        ],
        [
          "0.00230281578132085187550110200403472",
          "0.002351443183299454117498132613326386"
        ],
        [
          "-0.002653054462409149872864122251652194",
          "-0.00006874511840035246385234390099188"
        ],
        [
          "0.0015675129494687815906188738920216626",
          "-0.001462370841796102293051289911328534"
        ],
        [
          "-0.0000814918773602358645416197973589",
          "0.001741614965279455309077657787630656"
        ],
        [
          "-0.00093046883272747094889944238822098",
          "-0.001065237606536286471546138336723464"
        ],
        [
          "0.001133595985617003188787402157301268",
          "0.000099820721350170568236231943187012"
        ],
        [
          "-0.000709833352474510575026088599199823",
          "0.00057831632447902620829381685316568"
        ],
        [
          "0.000086409214254978918075370907516605",
          "-0.000736484411841181283030556870041758"
        ],
        [
          "0.000361212581317464615501646460128014",
          "0.00047941476196476160015713254564685"
        ],
        [
          "-0.000475832773297808163246696981932062",
          "-0.000078693538122891017064186681754014"
        ],
        [
          "0.0003186181143323007248372034240323154",
          "-0.0002195218370470791325066729446133588"
        ],
        [
          "-0.0000619213431954893083681764890726484",
          "0.000306076625803114059637819965765854"
        ],
        [
          "-0.0001343323117809573421025466339048052",
          "-0.0002136182071978906419549037677860792"
        ],
        [
          "0.0001962434073597995816120189948935972",
          "0.0000503463923247658174585831709177918"
        ],
        [
          "-0.0001413656009030618678835411655888384",
          "0.000079516776441426464897400075936354"
        ],
        [
          "0.0000376563337439230838230448940857556",
          "-0.000124968859834495820477216259344824"
        ],
        [
          "0.0000474378629696416191540904989270616",
          "0.000094020118335018008437713170194525"
        ],
        [
          "-0.0000794711692561495047876094381246348",
          "-0.00002877185472908817991104856538879202"
        ],
        [
          "0.000061886476909841705966606885042377",
          "-0.00002711725708544479162222699595410552"
        ],
        [
          "-0.00002082249918092890880290235348664574",
          "0.000050077254628100059511254635212495"
        ],
        [
          "-0.0000156063452968387889975421926498948",
          "-0.0000408141734786557428855006280693866"
        ],
        [
          "0.0000315603807395128342914995134103684",
          "0.000015282227251862973171236477364260888"
        ],
        [
          "-0.00002670113644651895794996393146296006",
          "0.00000845468319256377614620540979919526"
        ],
        [
          "0.000010799725214906349321562757958159838",
          "-0.0000196615095216029854688069011400512"
        ],
        [
          "0.0000045789931104402548183112753852461",
          "0.00001745737431418502965787612709296492"
        ],
        [
          "-0.000012266123955934758085644458468304",
          "-0.000007701094510932337307912076716548736"
        ],
        [
          "0.00001134479495501719920142882902321732",
          "-0.00000223658310008799719071976419812023"
        ],
        [
          "-0.000005342698667497300344629586919447102",
          "0.0000075445098683794898275367134997752"
        ],
        [
          "-0.00000105268668956845809013976192113494",
          "-0.00000735164840483269490575472610262634"
        ],
        [
          "0.00000465091677767000497344438997898902",
          "0.00000372581215407264056053842017331192"
        ],
        [
          "-0.00000474296083167287953328150442505333",
          "0.000000371299698861433713625214543361754"
        ],
        [
          "0.00000254597828533607235872519355599211",
          "-0.00000281886808592491366831531737912076"
        ],
        [
          "0.000000070796936082990687045256985971416",
          "0.000003045182252302513672746160852863824"
        ],
        [
          "-0.000001711624302533221742886757463384152",
          "-0.000001742045959625993637747960035428564"
        ],
        [
          "0.000001948213337979156580698090541816276",
          "0.000000080238542888761153209776693785848"
        ],
        [
          "-0.000001174716104340626520915773052103864",
          "0.00000102030140070007881672360708975357"
        ],
        [
          "0.000000123461753516338348356679526646159",
          "-0.000001238062181204982164969798102367368"
        ],
        [
          "0.000000605607031891709544816795122764432",
          "0.000000787787318059790047865267064882758"
        ],
        [
          "-0.000000782764869354611310239354128895518",
          "-0.000000125491594720656887606816646425206"
        ],
        [
          "0.000000524250175254127011576138556380144",
          "-0.000000355660312457731057444204974850876"
        ],
        [
          "-0.0000001118021267222285261493530534472918",
          "0.000000490823541075535652074066075761396"
        ],
        [
          "-0.000000201829959597264066928085475974446",
          "-0.000000340896005797938764400539147341118"
        ],
        [
          "0.000000303454231560135062902967320651215",
          "0.00000008253862747338968270477732106052832"
        ],
        [
          "-0.000000223138836861901270764903750626868",
          "0.000000118843224065731943541085068938484"
        ],
        [
          "0.00000006744615106299677949935401128945764",
          "-0.0000001859862033273690568349637561583454"
        ],
        [
          "0.0000000603436757667484622813928748732146",
          "0.0000001363830240616393996752774082609586"
        ],
        [
          "-0.000000109468625881753312575881973776631",
          "-0.0000000393989116351455464925321921591903"
        ],
        [
          "0.0000000870399154731845631435147039423832",
          "-0.0000000377863937110153041455583385906834"
        ],
        [
          "-0.000000032577431242084347678547736267126472",
          "0.000000063993652261189208863749831583321"
        ],
        [
          "-0.0000000142936271713024425705923129663604",
          "-0.0000000468450788429180067936822254258582"
        ],
        [
          "0.000000033937140930578574680350947735367",
          "0.000000013735103237730840706253021463604606"
        ],
        [
          "-0.0000000286596355278987325332986449581165",
          "0.0000000109156327281805590935672583354796"
        ],
        [
          "0.00000001236650139371390851585713627440226",
          "-0.0000000179568762959804023972028145533462"
        ],
        [
          "0.00000000171369029434172282964568514433378",
          "0.00000001212831580079593219117615710401612"
        ],
        [
          "-0.00000000772087303344008464442050305152302",
          "-0.000000003119482094241469656882866551145646"
        ],
        [
          "0.00000000685611026208888703968369826377625",
          "-0.00000000242414805036717480384455545819773"
        ],
        [
          "-0.00000000328453885124994727920897977141434",
          "0.00000000336341548759989672942555258640676"
        ],
        [
          "0.000000000338569082661326509923210377822992",
          "-0.000000001899014066293179142341302382875384"
        ],
        [
          "0.000000000881435707650111041203448392981634",
          "0.000000000378990579520450955147350543066233"
        ],
        [
          "-0.000000000862230833736371730574598809123268",
          "0.000000000270914735888381567912782229034186"
        ],
        [
          "0.000000000453387067974945489380787246026356",
          "-0.000000000274990987410313345103158236103836"
        ],
        [
          "-0.0000000001465331390380639888898901986269778",
          "0.000000000113762225329854372271147940120946"
        ],
        [
          "0.00000000002434460688294602578177345954387026",
          "-0.0000000000211177316606564203180655283409072"
        ]
      ]
    },
    "minus": {
      "current_control": [
        "-0.2",
        "0.6320833699112625",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "1.8",
        "1.8"
      ],
      "new_control": [
        "-0.1999999999999998",
        "0.5565915618571977",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "1.8",
        "1.8"
      ],
      "eta": [
        "0.0000000000000002",
        "-0.0754918080540648",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0"
      ],
      "current_coeffs": [
        [
          "0.03523589232729328",
          "-0.02580729831465122"
        ],
        [
          "0.05368472082309479",
          "0.5538828732915198"
        ],
        [
          "-0.22452021048177548",
          "0.011969078574721365"
        ],
        [
          "-0.08466367368156712",
          "0.9438296779726213"
        ],
        [
          "-1.7084923059186379",
          "-0.07345095401111479"
        ],
        [
          "-0.028815538385852622",
          "-1.7811271964897748"
        ],
        [
          "1.4272032970390516",
          "-0.018761957496111755"
        ],
        [
          "0.0001460573017751484",
          "0.8752001534238601"
        ],
        [
          "-0.3226735133540002",
          "0.10653043582202579"
        ],
        [
          "-0.17589678304150758",
          "0.13347743444247795"
        ],
        [
          "-0.3760308333163782",
          "-0.026942562866666322"
        ],
        [
          "-0.21390973051589607",
          "-0.272143050595013"
        ],
        [
          "-0.046157654610902085",
          "-0.26501998371689206"
        ],
        [
          "0.07376457940454441",
          "-0.2521174830125867"
        ],
        [
          "0.1921889357798936",
          "-0.15063750088520017"
        ],
        [
          "0.20735935474982384",
          "-0.020367579116486338"
        ],
        [
          "0.17354312406698238",
          "0.07280765651136958"
        ],
        [
          "0.10544498837838909",
          "0.13734652982502116"
        ],
        [
          "0.022478170426058142",
          "0.1495072114831621"
        ],
        [
          "-0.04183983213590809",
          "0.12317028235432739"
        ],
        [
          "-0.08187297485665818",
          "0.07634884280684251"
        ],
        [
          "-0.09246696714184106",
          "0.022669780205410467"
        ],
        [
          "-0.07868433432563327",
          "-0.021284119671754587"
        ],
        [
          "-0.05133104340069103",
          "-0.048890151341455856"
        ],
        [
          "-0.019617109359041197",
          "-0.058301948388743086"
        ],
        [
          "0.007648496592863115",
          "-0.05217112812696335"
        ],
        [
          "0.025667853495301058",
          "-0.036529511560680475"
        ],
        [
          "0.033133881300354134",
          "-0.017355404842325308"
        ],
        [
          "0.031305218392351855",
          "0.00009648849732600086"
        ],
        [
          "0.02331568173388262",
          "0.01251943461857715"
        ],
        [
          "0.012645296891124497",
          "0.018728509767612138"
        ],
        [
          "0.0023653183230352235",
          "0.0191778509716581"
        ],
        [
          "-0.005430835866736339",
          "0.015471286137405572"
        ],
        [
          "-0.009824219332552956",
          "0.009613620758253028"
        ],
        [
          "-0.010880619365600051",
          "0.003471283744494402"
        ],
        [
          "-0.009363580887639755",
          "-0.0015793545740663277"
        ],
        [
          "-0.006352633763319081",
          "-0.0048099865163798465"
        ],
        [
          "-0.002917611066268063",
          "-0.0060896660812167994"
        ],
        [
          "0.00010086383110006344",
          "-0.005735774279966266"
        ],
        [
          "0.0022026322351847006",
          "-0.004310844118244847"
        ],
        [
          "0.0032278727030330347",
          "-0.002429389202077223"
        ],
        [
          "0.003287861956487779",
          "-0.0006153452550199935"
        ],
        [
          "0.0026598623797847725",
          "0.0007799434055564588"
        ],
        [
          "0.0016788711191924705",
          "0.0015975420555492175"
        ],
        [
          "0.0006512478900455586",
          "0.0018450575485624524"
        ],
        [
          "-0.00019978435114278788",
          "0.0016444286269551326"
        ],
        [
          "-0.000754628850366276",
          "0.0011719272598637242"
        ],
        [
          "-0.0009902107462224916",
          "0.0006056077239483728"
        ],
        [
          "-0.0009553362623161148",
          "0.00008843051657204047"
        ],
        [
          "-0.0007388249519808223",
          "-0.0002901087480157619"
        ],
        [
          "-0.0004392829242231302",
          "-0.0004957933047294368"
        ],
        [
          "-0.00014213135313914858",
          "-0.000539729401241882"
        ],
        [
          "0.00009365540489640263",
          "-0.0004622351912304163"
        ],
        [
          "0.00023938264376205235",
          "-0.00031577005867055127"
        ],
        [
          "0.0002931795554803664",
          "-0.00015065250905363446"
        ],
        [
          "0.0002721863808379279",
          "-0.00000559289606437337"
        ],
        [
          "0.0002033070759502452",
          "0.00009652705010396889"
        ],
        [
          "0.00011483278400957352",
          "0.00014839874492839027"
        ],
        [
          "0.000030352386794132232",
          "0.00015498375951059523"
        ],
        [
          "-0.00003452811627309525",
          "0.0001287658632187604"
        ],
        [
          "-0.00007286373700422053",
          "0.00008495551803022701"
        ],
        [
          "-0.00008510982197449278",
          "0.00003762108139932218"
        ],
        [
          "-0.00007677037946337007",
          "-0.000002764604943438349"
        ],
        [
          "-0.00005576045451943436",
          "-0.00003030809190584009"
        ],
        [
          "-0.00003009640782673902",
          "-0.000043465572913416474"
        ],
        [
          "-0.000006273740688388843",
          "-0.00004401856606319092"
        ],
        [
          "0.000011555728317341919",
          "-0.000035703309926158766"
        ],
        [
          "0.000021689078335284675",
          "-0.000022872814710600775"
        ],
        [
          "0.000024459247603861406",
          "-0.000009447289182145982"
        ],
        [
          "0.000021544929978657656",
          "0.0000017274543367392716"
        ],
        [
          "0.000015225609414169177",
          "0.00000911191912374131"
        ],
        [
          "0.000007746706769911222",
          "0.000012375359911567493"
        ],
        [
          "0.0000008873740591229765",
          "0.000012089690768641095"
        ],
        [
          "-0.000004245206663513506",
          "0.00000933998953197624"
        ],
        [
          "-0.000007223664890883255",
          "0.000005354724070720397"
        ],
        [
          "-0.00000816995716416364",
          "0.0000012230371051378688"
        ],
        [
          "-0.000007555766253925429",
          "-0.0000022718255810152385"
        ],
        [
          "-0.000005995873570497322",
          "-0.000004706192817037241"
        ],
        [
          "-0.000004079046707964235",
          "-0.00000598174474573523"
        ],
        [
          "-0.0000022595594443483743",
          "-0.000006238363691771401"
        ],
        [
          "-0.0000008126145794680348",
          "-0.000005748781860298666"
        ],
        [
          "0.00000015769589724572154",
          "-0.000004822401279989979"
        ],
        [
          "0.000000677079094318239",
          "-0.0000037348855224744446"
        ],
        [
          "0.0000008467991108303854",
          "-0.0000026892288680641582"
        ],
        [
          "0.0000007931589758740988",
          "-0.000001805373604487874"
        ],
        [
          "0.000000630885396952504",
          "-0.0000011302711408702757"
        ],
        [
          "0.00000044374479253308034",
          "-0.0000006586496007733964"
        ],
        [
          "0.00000028030562766442177",
          "-0.0000003559063805230346"
        ],
        [
          "0.00000015973921189141233",
          "-0.00000017730115570412273"
        ],
        [
          "0.00000008195945965931407",
          "-0.00000008076789327958278"
        ],
        [
          "0.000000037586458475294205",
          "-0.000000033268445662784"
        ],
        [
          "0.00000001520912078219288",
          "-0.000000012198412426803822"
        ],
        [
          "0.000000005320597501987715",
          "-0.000000003893391090440635"
        ],
        [
          "0.0000000015580572934157704",
          "-0.0000000010457359291704404"
        ],
        [
          "0.00000000036172022379794934",
          "-0.00000000022357847548774438"
        ],
        [
          "0.00000000005995414022594846",
          "-0.00000000003422888034571447"
        ],
        [
          "0.000000000005400727335253408",
          "-0.0000000000028579846732814113"
        ]
      ],
      "new_coeffs": [
        [
          "0.04032674959867924",
          "-0.023412815601861085"
        ],
        [
          "0.039582255477574574",
          "0.5500401349929281"
        ],
        [
          "-0.20645022962196397",
          "0.00938813086663786"
        ],
        [
          "-0.09571076688353951",
          "0.9580245749156809"
        ],
        [
          "-1.7158025902518412",
          "-0.09267714751317978"
        ],
        [
          "-0.004686396480311794",
          "-1.7724491356291363"
        ],
        [
          "1.4020355194523582",
          "-0.00889041264823405"
        ],
        [
          "0.011172824247604489",
          "0.8538568271026391"
        ],
        [
          "-0.3160201854258843",
          "0.12421545307943328"
        ],
        [
          "-0.18870314454085582",
          "0.13008395946086576"
        ],
        [
          "-0.3688976860334353",
          "-0.031552960459654764"
        ],
        [
          "-0.21618402997653896",
          "-0.2660879649378695"
        ],
        [
          "-0.04867257112072779",
          "-0.2694659737176861"
        ],
        [
          "0.07651929133086122",
          "-0.2518147735784489"
        ],
        [
          "0.19075452073153856",
          "-0.15023532182375499"
        ],
        [
          "0.20821275748716486",
          "-0.021729414629938087"
        ],
        [
          "0.1741976757354553",
          "0.07361504485210708"
        ],
        [
          "0.10527021162814551",
          "0.1372469033215885"
        ],
        [
          "0.022967419925015727",
          "0.14969861106348697"
        ],
        [
          "-0.041968409443356045",
          "0.12358955718544412"
        ],
        [
          "-0.08196424736128895",
          "0.07638739941258782"
        ],
        [
          "-0.09254443122644325",
          "0.022841942245216688"
        ],
        [
          "-0.07888950998900632",
          "-0.021277301913651247"
        ],
        [
          "-0.051415021757428195",
          "-0.04895548972620886"
        ],
        [
          "-0.019697314240691165",
          "-0.05835957460722615"
        ],
        [
          "0.007619151456592614",
          "-0.05227443164514897"
        ],
        [
          "0.025691294290409398",
          "-0.03659868511116106"
        ],
        [
          "0.03316633642254637",
          "-0.017403742721164555"
        ],
        [
          "0.031355589126083994",
          "0.00007266278885514533"
        ],
        [
          "0.023359047870149408",
          "0.012525392076393013"
        ],
        [
          "0.012676001897905208",
          "0.018746741523911113"
        ],
        [
          "0.0023830382272617356",
          "0.01920510562410778"
        ],
        [
          "-0.0054286570458868515",
          "0.015498006587334584"
        ],
        [
          "-0.009831472809726502",
          "0.009633966198231248"
        ],
        [
          "-0.01089365767560271",
          "0.0034839925276330223"
        ],
        [
          "-0.009378002181931201",
          "-0.0015753358163694605"
        ],
        [
          "-0.006364737395163026",
          "-0.004812464716729898"
        ],
        [
          "-0.002925935925308526",
          "-0.0060962183522936045"
        ],
        [
          "0.00009703454407206378",
          "-0.005743920082180116"
        ],
        [
          "0.0022026528333305337",
          "-0.004318336316197556"
        ],
        [
          "0.003230541936760092",
          "-0.002434991517538135"
        ],
        [
          "0.003291868630865928",
          "-0.0006184770258917088"
        ],
        [
          "0.0026639565822055575",
          "0.0007791554251299545"
        ],
        [
          "0.0016822166951106288",
          "0.0015985255858986653"
        ],
        [
          "0.0006533988272363815",
          "0.0018470846169196342"
        ],
        [
          "-0.00019889662085299312",
          "0.0016467666207004876"
        ],
        [
          "-0.0007547900772996753",
          "0.0011740163103903713"
        ],
        [
          "-0.0009910697296084238",
          "0.000607108432825021"
        ],
        [
          "-0.0009565058055880314",
          "0.00008922345756450016"
        ],
        [
          "-0.0007399764159676889",
          "-0.00028996237869606393"
        ],
        [
          "-0.00044019290945915485",
          "-0.0004961243516485146"
        ],
        [
          "-0.00014269253082178047",
          "-0.0005403251454771434"
        ],
        [
          "0.00009344703781110058",
          "-0.00046289603489188373"
        ],
        [
          "0.00023946004400026487",
          "-0.0003163454317980107"
        ],
        [
          "0.000293439407431874",
          "-0.00015105515171205612"
        ],
        [
          "0.0002725208297349024",
          "-0.000005797223308955888"
        ],
        [
          "0.00020362667457587776",
          "0.00009649898029758155"
        ],
        [
          "0.00011507832581628808",
          "0.0001484960302436671"
        ],
        [
          "0.000030497367959926295",
          "0.00015514538185219307"
        ],
        [
          "-0.00003448242284479982",
          "0.0001289358263130957"
        ],
        [
          "-0.00007289713467407834",
          "0.00008509240702174955"
        ],
        [
          "-0.00008519300145588447",
          "0.00003770217560567869"
        ],
        [
          "-0.00007687350436751281",
          "-0.000002743788420086626"
        ],
        [
          "-0.000055859126776183574",
          "-0.000030337250874391822"
        ],
        [
          "-0.000030174678487663272",
          "-0.00004352447462764724"
        ],
        [
          "-0.000006324462151360165",
          "-0.00004408204993869734"
        ],
        [
          "0.000011532463585045091",
          "-0.000035745578368632376"
        ],
        [
          "0.000021688504717009028",
          "-0.00002287063294640373"
        ],
        [
          "0.000024474674240784762",
          "-0.000009382049640830481"
        ],
        [
          "0.00002157003269524719",
          "0.0000018686351835087185"
        ],
        [
          "0.00001525589811194732",
          "0.000009335811439928655"
        ],
        [
          "0.0000077800583723176",
          "0.000012682690850843005"
        ],
        [
          "0.0000009237385181673083",
          "0.000012475485727724477"
        ],
        [
          "-0.000004204663135013223",
          "0.00000979408337238598"
        ],
        [
          "-0.00000717763769826374",
          "0.000005862429468660817"
        ],
        [
          "-0.000008117961267503643",
          "0.0000017660232568956664"
        ],
        [
          "-0.000007498709995948663",
          "-0.0000017143656650339623"
        ],
        [
          "-0.000005936118485461904",
          "-0.000004156042282990981"
        ],
        [
          "-0.000004019981980566275",
          "-0.000005459878099927232"
        ],
        [
          "-0.0000022048600173339414",
          "-0.000005763050669910494"
        ],
        [
          "-0.0000007654322084954304",
          "-0.000005333864983620114"
        ],
        [
          "0.00000019536205533404313",
          "-0.0000044760762088426965"
        ],
        [
          "0.0000007046670798420925",
          "-0.0000034592546977357192"
        ],
        [
          "0.0000008650856177168097",
          "-0.0000024807411622993616"
        ],
        [
          "0.0000008038632358849709",
          "-0.0000016560526058277827"
        ],
        [
          "0.0000006361386919114619",
          "-0.0000010294440542074432"
        ],
        [
          "0.00000044559828467906535",
          "-0.0000005947854057991774"
        ],
        [
          "0.000000280398649661584",
          "-0.0000003181886477288652"
        ],
        [
          "0.00000015916985884107312",
          "-0.00000015668301357973918"
        ],
        [
          "0.00000008132527505131871",
          "-0.00000007043138212370912"
        ],
        [
          "0.000000037121535031324086",
          "-0.000000028572020064417285"
        ],
        [
          "0.000000014940897096993443",
          "-0.000000010294951479087225"
        ],
        [
          "0.000000005194286189650081",
          "-0.0000000032203091712486786"
        ],
        [
          "0.0000000015098450760074826",
          "-0.0000000008448397442639228"
        ],
        [
          "0.00000000034738616696489543",
          "-0.00000000017562992927467057"
        ],
        [
          "0.00000000005693149236458086",
          "-0.000000000025968741081300066"
        ],
        [
          "0.000000000005054731920027119",
          "-0.000000000002071264323476794"
        ]
      ],
      "selected_derivative_coeffs": [
        [
          "0.005164043263914336545214068217024",
          "0.002258927082660409999908987187324"
        ],
        [
          "-0.014232569481759787143815854139192",
          "-0.00350869190841717823935228084857"
        ],
        [
          "0.01808418738609873004059670956904",
          "-0.00292585636145101321470595680854"
        ],
        [
          "-0.01086635507593068082062541652056",
          "0.01434474954270140008387170943506"
        ],
        [
          "-0.007600041602446780982811797007334",
          "-0.0190816237016810991038266907317"
        ],
        [
          "0.0243633727988245690216029037938952",
          "0.00830296375388394886707461180114"
        ],
        [
          "-0.025235290922642455132499890655364",
          "0.010314756195434367283098758612204"
        ],
        [
          "0.010908994900103252422833562217278",
          "-0.0217068239556733841251723460038088"
        ],
        [
          "0.00691482994710339956527914319366",
          "0.017869587877813387952660664441406"
        ],
        [
          "-0.01310442165419193117985212552431",
          "-0.003352893243174317382591429085194"
        ],
        [
          "0.007340305091812047188119795635724",
          "-0.0048262444646941991364093555757108"
        ],
        [
          "-0.0023116939727649390075462449620204",
          "0.006334115978650989473500111516609628"
        ],
        [
          "-0.0026389736901274430402358208343634",
          "-0.00464456274725124724752250443038"
        ],
        [
          "0.00292662655583239399586697189923834",
          "0.0003511253699025808755098847010576"
        ],
        [
          "-0.0015598590939961093432462700567452",
          "0.000466023595631685530320038492328"
        ],
        [
          "0.0008917987586652380108477360282164",
          "-0.0014681417110080526886442171283164"
        ],
        [
          "0.00068547701948368951208659367414492",
          "0.000884608303055383319686757320338"
        ],
        [
          "-0.00022564155625030372742315383679366",
          "-0.00012889647159198764805538821988872"
        ],
        [
          "0.00053185751308520757121399764353608",
          "0.00018277056134638901549798006802352"
        ],
        [
          "-0.0001454815494706271635123925369405",
          "0.000444684431400813949100454994633052"
        ],
        [
          "-0.00009280325794987518774047995027942",
          "0.00001803502178384091633147119037186"
        ],
        [
          "-0.0000672860442679061590969006051553",
          "0.00018383172067672894975856445993478"
        ],
        [
          "-0.00021592669711234242111220590699606",
          "0.00000612395605371357857902242990506"
        ],
        [
          "-0.000078756755889284728169400466796312",
          "-0.00006908540123043697525810041646135"
        ],
        [
          "-0.00008204672024218031751988260065092",
          "-0.0000531150024180145629764959105436"
        ],
        [
          "-0.000030999189539706972063146621403608",
          "-0.00010663563171874668067279775322078"
        ],
        [
          "0.0000252668938998367930703562794717",
          "-0.000068467854024991293933628163411594"
        ],
        [
          "0.000031013058754167143941952749205526",
          "-0.000048361981258425208356118512818036"
        ],
        [
          "0.0000511378292452700739086978057709",
          "-0.000024817357167465001379759614222904"
        ],
        [
          "0.000043555993044822140707904253768494",
          "0.000006520175239289789373506293155802"
        ],
        [
          "0.000030608230757709432509411781181996",
          "0.00001787138943749023044171433491799"
        ],
        [
          "0.0000181553819231087226068841511014386",
          "0.000027386577827962610161428442276006"
        ],
        [
          "0.0000020868738685624203550203706977892",
          "0.000026908286557905941561593347889014"
        ],
        [
          "-0.000007172283927404294848854668078406",
          "0.000020334882031692180804398070862892"
        ],
        [
          "-0.000013038100511794559679643104236268",
          "0.0000128813679856860439296746501015046"
        ],
        [
          "-0.000014514903861211255414938357724314",
          "0.000004040636788129502656200933862976"
        ],
        [
          "-0.000012124344992426752352524108255974",
          "-0.0000024545911338327578091420523252064"
        ],
        [
          "-0.000008396963608612959588439336324832",
          "-0.0000065417078597680490994885988986332"
        ],
        [
          "-0.0000038642976392642136992256982326158",
          "-0.000008184913225557876127750847497385"
        ],
        [
          "0.00000000457689904801396393797077405616",
          "-0.0000075144026242539356829697343614"
        ],
        [
          "0.000002659045923246808132474177570986",
          "-0.0000056364646202831149610952693361586"
        ],
        [
          "0.0000040194639296327218248760465475454",
          "-0.00000315696749463176192224427958421392"
        ],
        [
          "0.0000041075706273381518982632478776372",
          "-0.000000800425414128876756443977555707"
        ],
        [
          "0.0000033625494504065348538259185899154",
          "0.0000009765611596723845712849702837094"
        ],
        [
          "0.0000021663378963341226915961297182466",
          "0.0000020306702008351188026339369337944"
        ],
        [
          "0.00000089706892408154531199225328463074",
          "0.0000023450895649217490598307754740578"
        ],
        [
          "-0.00000015581546441795654594425586148872",
          "0.0000020978678823728463619147781472532"
        ],
        [
          "-0.0000008588323664816957034854336171828",
          "0.0000015092434342018054660365110483986"
        ],
        [
          "-0.0000011725283741567239025518445882232",
          "0.000000798599621306846380509330549381404"
        ],
        [
          "-0.0000011559974868843436359329584522845",
          "0.00000014934074232879202087321878693522"
        ],
        [
          "-0.00000091495646440525841882742488472126",
          "-0.0000003310264122274686728650243568978"
        ],
        [
          "-0.00000056518076799150052949190375880934",
          "-0.0000005978666496856528797788052262337"
        ],
        [
          "-0.00000021100730063671184763532430096054",
          "-0.0000006640070380062075850207453445908"
        ],
        [
          "0.00000007636937333722781685033673266824",
          "-0.00000057861993278973185435461528690954"
        ],
        [
          "0.00000026031444728497783596736670296136",
          "-0.00000040485220689909881566506673666464"
        ],
        [
          "0.0000003360665121436316283080555526844",
          "-0.000000204607443823571615732504112111012"
        ],
        [
          "0.00000032209538320685505416440220887856",
          "-0.00000002554136456303378383200713919506"
        ],
        [
          "0.0000002486646583171233813996196595678",
          "0.0000001035130888588822618615640939184"
        ],
        [
          "0.00000014864747332118155694055536581176",
          "0.00000017242966657981155234139905346838"
        ],
        [
          "0.0000000499748473144594922504631187467",
          "0.00000018618114181418790319204438151908"
        ],
        [
          "-0.0000000283103091477315761736763264273",
          "0.00000015900716815860158990174719385954"
        ],
        [
          "-0.00000007701655913664400681876562188682",
          "0.00000010885196942996337718738255003564"
        ],
        [
          "-0.00000009563498423423289838794946641602",
          "0.000000052648640623569559531716563308076"
        ],
        [
          "-0.00000008970645506722772639484998169264",
          "0.000000003295091231883193973970921377904"
        ],
        [
          "-0.000000067886281036498104639377690524176",
          "-0.000000031609290254177427082152890892774"
        ],
        [
          "-0.0000000392905378572494595386514170377488",
          "-0.000000049634072491221301786891013603014"
        ],
        [
          "-0.000000011581290023791973071135027828526",
          "-0.00000005238229537385691432048128492482"
        ],
        [
          "0.000000010042944481400950853572259179168",
          "-0.000000043928074180999143520762646513086"
        ],
        [
          "0.000000023063068094334169058986819764654",
          "-0.00000002925268651531551821400366161498"
        ],
        [
          "0.00000002725435577867931764392374424966",
          "-0.0000000129850420211587237386714923264482"
        ],
        [
          "0.000000023982438236894439845721713916748",
          "0.000000001391037994324859378579708493852"
        ],
        [
          "0.0000000154298888920788140976148899020028",
          "0.00000001185852162558516964816455632288"
        ],
        [
          "0.0000000039358500533753382875660886386452",
          "0.00000001779604826897127142693772072998"
        ],
        [
          "-0.000000008448014307860495335478300911472",
          "0.00000001965092529249354893868720300485"
        ],
        [
          "-0.00000002017021017272129658665221293492",
          "0.000000018501487322289226009332396130864"
        ],
        [
          "-0.000000030203584045294286724498616766644",
          "0.00000001563038648747021934356099174366"
        ],
        [
          "-0.00000003795684046587740868126956692712",
          "0.00000001219337147838258361056209554784"
        ],
        [
          "-0.00000004315181486793344540810588163092",
          "0.000000009022387821884745129235514141734"
        ],
        [
          "-0.00000004572335562729955786239790955914",
          "0.000000006563079660367213995431299938298"
        ],
        [
          "-0.00000004576682495365786007922129622236",
          "0.000000004918556175503457129008896549124"
        ],
        [
          "-0.0000000435264995674790322550433040432",
          "0.00000000395631088655124802832119751988"
        ],
        [
          "-0.0000000393983074976758835108629722725",
          "0.00000000343371403596876596785922956069"
        ],
        [
          "-0.00000003391697869882033257495571384646",
          "0.000000003106008252176771149860905672292"
        ],
        [
          "-0.00000002770929139607188505917032912706",
          "0.000000002795453124539369472222865660902"
        ],
        [
          "-0.0000000214147565792429305487378510533",
          "0.0000000024163406602530693579566110130668"
        ],
        [
          "-0.000000015592958089992550381213566143452",
          "0.000000001963919687636284102382755339364"
        ],
        [
          "-0.0000000106452076491046643326839685515",
          "0.0000000014828478906403776373462890745596"
        ],
        [
          "-0.000000006773887913586966811708795912782",
          "0.0000000010318665836866330025427271313708"
        ],
        [
          "-0.0000000039889426786207962704939642308812",
          "0.0000000006571901228743418205386431106028"
        ],
        [
          "-0.000000002154283802477004988145729225321",
          "0.0000000003800969844392134945124393566672"
        ],
        [
          "-0.000000001054684862355337782127375999356",
          "0.00000000019760898187411855700224239806232"
        ],
        [
          "-0.0000000004608381947510999884310733156638",
          "0.0000000000910527222335467304344183171052"
        ],
        [
          "-0.00000000017582453372115609809148038229536",
          "0.0000000000364309306558795967856499378798"
        ],
        [
          "-0.00000000005668362919900650076639965581152",
          "0.000000000012266246754749188425382584268432"
        ],
        [
          "-0.00000000001463224414064960479023218196683",
          "0.000000000003298819138750296736150532869308"
        ],
        [
          "-0.000000000002728929456733150553107966632098",
          "0.000000000000641243368982118723206294060646"
        ],
        [
          "-0.0000000000002798397156704237876211012320282",
          "0.00000000000006902955208501858265584517577102"
        ]
      ]
    }
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json

```json
{
  "scope": "Exact outward whole-wall W+eta*d_r V bound for selected width-4 C089 departure; actual J error requires base V residual and physical reciprocal estimate",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "records": [
    {
      "side": "plus",
      "M": 96,
      "control": "exact decimal newbeta minus exact decimal beta",
      "eta_linf_upper": {
        "lo_num": "0",
        "hi_num": "26815615859885194199148049996411692254958731641184786755447122887443528060147093953603748596333806855380063716372972101707507765623893139892867298012168193",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 2.0
      },
      "cauchy_majorant": {
        "lo_num": "2747322842961576461101542350333009917200348034913155066222515132059473326098080280234583447992308856510177338275367944853023385251935781965020354618355492749020962",
        "hi_num": "2747322842961576461101542350333009917200348034913155078669484745856904269053369920892611108044270646846079967880944232638088605457297732553052695033184306850833816",
        "denominator_power_two": 512,
        "display_lo": 204904698.61417076,
        "display_hi": 204904698.61417076
      },
      "cauchy_tail": {
        "lo_num": "340417530840913546694648233411416729570977080327064305410484597817018203514504511842350023751128154116091405879773926131539678870816337595379709",
        "hi_num": "340417530840913546694648233411416729570977080327064306952773911661616458808998021998918575040435977889864888042650876669528591247282978691394376",
        "denominator_power_two": 512,
        "display_lo": 2.5389499358853882e-11,
        "display_hi": 2.5389499358853882e-11
      },
      "source_defect_sup_upper": {
        "lo_num": "0",
        "hi_num": "3580193963290486287702986562471656781597315625971954510725948884285078909314492818377734106929904983110697336027549260825834474443872752441417309",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 2.670230646200653e-10
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 96,
      "control": "exact decimal newbeta minus exact decimal beta",
      "eta_linf_upper": {
        "lo_num": "0",
        "hi_num": "1012179662672994445433159700620805827056215238202869824348742207073595020322146862184827851148748599073251768989473467552210555242692003488106068230346638",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 0.0754918080540648
      },
      "cauchy_majorant": {
        "lo_num": "12940089173367178447059632664939766020984190826499176168012939209948906863955296691876248536348899792416135408707747684079072713779152494354912593492447926321892376",
        "hi_num": "12940089173367178447059632664939766020984190826499176168780169765025685949665102951727868863866085893899094047920722198732577163688319069992196854313805923749839719",
        "denominator_power_two": 512,
        "display_lo": 965115941.4708724,
        "display_hi": 965115941.4708724
      },
      "cauchy_tail": {
        "lo_num": "1603391176448097153821170343178848310785584256115843479276597749107799596520117905088095327121958184732744285212616202092797104716831111426913701",
        "hi_num": "1603391176448097153821170343178848310785584256115843479371664381634828550564291800142863580214989699328604142279147568851853324139455798885130219",
        "denominator_power_two": 512,
        "display_lo": 1.195863771934986e-10,
        "display_hi": 1.195863771934986e-10
      },
      "source_defect_sup_upper": {
        "lo_num": "0",
        "hi_num": "1603446942402268318042294450200775147165824634687246533376369793486515894149454357063759752111307119604382494986732695369913264820591112143003853",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.195905364083727e-10
      },
      "largest_cell": 0
    }
  ],
  "input_sha256": {
    "results\\c018_original\\C018_NATIVE_LEAD_001\\phase_083\\tasks\\A1\\minimal_width4_interval_jets.py": "90d2b725037f23226ad78467f673924256b47f3ab0608ae52284cfa3d08654e7",
    "results\\c018_original\\C018_NATIVE_LEAD_001\\phase_083\\tasks\\A1\\MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  },
  "elapsed_seconds": 1029.9465820789337
}
```


# Complete packet component A1/MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json

```json
{
  "scope": "EXACT trial values including all angles and forward point; actual physical enclosures require certified field/source errors",
  "Rnorm": {
    "lo_num": "2434036353140325524585042854122597094414596170248856281652577370750100687174517552832609318404882420133565715066339252396622719258986061246380536399107526509",
    "hi_num": "2434036353140325524585042854122597094414596170248856281652577370750100688012566119787458791516550235716502957615011852522627551661724498573925220661652113691",
    "denominator_power_two": 512,
    "display_lo": 181.538724738485,
    "display_hi": 181.538724738485
  },
  "Jnorm": {
    "lo_num": "257018420065592234914702317930192168688606553413963957123409244389911007981133556096834773759601192097899318555082730602962016314353793091801119342301779120",
    "hi_num": "257018420065592234914702317930192168688606553413963957123409244389911008200563447479124323943721856276964530963394392604822839866086564103878668114144649954",
    "denominator_power_two": 512,
    "display_lo": 19.169309510439312,
    "display_hi": 19.169309510439312
  },
  "Cnorm": {
    "lo_num": "145731173631440284301316611142609042836012240673051817331828097841671253232726644750091521714171029593843944309636032446712528143789459655593061598649589022",
    "hi_num": "145731173631440284301316611142609042836012240673051817331828097841671253329475889597443245261147313605887651969755128697143803889753474057571415637439533263",
    "denominator_power_two": 512,
    "display_lo": 10.869127481009807,
    "display_hi": 10.869127481009807
  },
  "linear_residual_norm": {
    "lo_num": "2428238941411832107328925393668041297385074077364759816051289361427351560457924630049902598310372023593327293427985936674115218690104553060017626535650551117",
    "hi_num": "2428238941411832107328925393668041297385074077364759816051289361427351561517653845744653592453892297325519784578968619526215928239374737928636258372116412985",
    "denominator_power_two": 512,
    "display_lo": 181.1063340181834,
    "display_hi": 181.1063340181834
  },
  "nonlinear_remainder_norm": {
    "lo_num": "34019275493309393940216498022750838230733160957643650237135678683929248963319316681097806233823624134539639388285119486522923890265368083335444776983795910",
    "hi_num": "34019275493309393940216498022750838230733160957643650237135678683929260277821382507242923341887701658387072692767914395046427793483998440859887840917280776",
    "denominator_power_two": 512,
    "display_lo": 2.5372734805767045,
    "display_hi": 2.5372734805767045
  },
  "slope_Re_RJ": {
    "lo_num": "-3514634180518768412036689788579518980622126071184074236288324236289369214236043545477172312558199448350219836879865726672331774035337773631464380428622998391",
    "hi_num": "-3514634180518768412036689788579518980622126071184074236288324236289369159586323244348121340658410519813210417065558599620293457640024662341573187297149804384",
    "denominator_power_two": 512,
    "display_lo": -262.1333926383159,
    "display_hi": -262.1333926383159
  },
  "C_R_pairing": {
    "lo_num": "-1829177581085428966347170485236581824742395825604394672195232802299107717194004208044035644357960573151522069946337332415059553711299940018044288259197424646",
    "hi_num": "-1829177581085428966347170485236581824742395825604394672195232802299107689869144057479510158408066108883017360039183768889040395513643384373098691693454462846",
    "denominator_power_two": 512,
    "display_lo": -136.42629657607725,
    "display_hi": -136.42629657607725
  },
  "J_forward_real": {
    "lo_num": "-114894101962972248611758795585302442453186018790912094946918927946613209352371003601283636274619685712507264625246149075036109929114932780591581723549673227",
    "hi_num": "-114894101962972248611758795585302442453186018790912094946918927946613209349501351886633541903066155511854870401947402905732567027751493161557757701576167381",
    "denominator_power_two": 512,
    "display_lo": -8.569193604451055,
    "display_hi": -8.569193604451055
  },
  "J_forward_imag": {
    "lo_num": "130730363704784452364822446239873627093916704721300055014768066827973712742684044964225675945085010730268200693064107803878973013122094170459889655702694461",
    "hi_num": "130730363704784452364822446239873627093916704721300055014768066827973712745984446125454700286830263413886412849382694919823556997853805633374145850911572107",
    "denominator_power_two": 512,
    "display_lo": 9.75031596424011,
    "display_hi": 9.75031596424011
  },
  "C_forward_real": {
    "lo_num": "-52126127496724017804214622774119263492315239915706797961867631781755918379370513136163752318617268074248835902129854721355117335692786716884973319414253304",
    "hi_num": "-52126127496724017804214622774119263492315239915706797961867631781755918377935687278838705132840502973922638790480481636703345885011066907368061308427499470",
    "denominator_power_two": 512,
    "display_lo": -3.8877441986855183,
    "display_hi": -3.8877441986855183
  },
  "C_forward_imag": {
    "lo_num": "58704752061940637114612778969563848011164756804977912427600738069843905627620333770526536756506893197138754869037512242163674257494497303259644114375623748",
    "hi_num": "58704752061940637114612778969563848011164756804977912427600738069843905629270534351141048927379519538947860947196805800135966249860353034716772211980063096",
    "denominator_power_two": 512,
    "display_lo": 4.378400434185812,
    "display_hi": 4.378400434185812
  },
  "eta_convention": "exact decimal endpoint minus exact decimal start",
  "input_hashes": {
    "minimal_width4_angular_arithmetic.py": "c03aadec25bdc3f32d6ecd55c58671deee80098903c129df53c8915858c897f7",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_ENDPOINT_NORMS.json

```json
{
  "scope": "Exact all-angle endpoint trial norms from the minimal selected width-4 fixture, physical error separate.",
  "records": [
    {
      "case": 0,
      "trial_f_norm": {
        "lo_num": "2434036353140325524585042854122597094414596170248856281652577370750100687174517552832609318404882420133565715066339252396622719258986061246380536399107526509",
        "hi_num": "2434036353140325524585042854122597094414596170248856281652577370750100688012566119787458791516550235716502957615011852522627551661724498573925220661652113691",
        "denominator_power_two": 512,
        "display_lo": 181.538724738485,
        "display_hi": 181.538724738485
      }
    },
    {
      "case": 1,
      "trial_f_norm": {
        "lo_num": "2416319560015745334534174353366937920427418901757917679888466889239874867906796131385286312474083266937386595927212005476763599260702889686289740442520262605",
        "hi_num": "2416319560015745334534174353366937920427418901757917679888466889239874868923772887606865292657566511932583489342365568032056985220236128906836301035937661782",
        "denominator_power_two": 512,
        "display_lo": 180.21734594061195,
        "display_hi": 180.21734594061195
      }
    }
  ],
  "input_hashes": {
    "minimal_width4_angular_arithmetic.py": "c03aadec25bdc3f32d6ecd55c58671deee80098903c129df53c8915858c897f7",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json

```json
{
  "scope": "AUTHOR exact complete-PDE selected width-4 departure enclosures from PROOF.md \u00a7\u00a73\u20134; independent review required",
  "normalization": "f=4pi FF1 at normalized k1; norms and point errors divide by original k",
  "side_errors": [
    {
      "side": "plus",
      "B_source_over_sqrtA_upper": {
        "lo_num": "2690329006965495832797978295293280656251481731989771176828982628097739186269535857433594373887972687657347250596476314609902979729253452102377644847",
        "hi_num": "2690329006965495832797978295293280656251481731989771176828982628097739186269535857433594373887972687657347250596476314609902979729253452102377644850",
        "denominator_power_two": 512,
        "display_lo": 2.0065390412980162e-07,
        "display_hi": 2.0065390412980162e-07
      },
      "current_far_error_upper": {
        "lo_num": "1949005231646067391004140191559603322860932414747867163481832811847304099099612077822495033367965407821431646200137823117917798175688416903254931827",
        "hi_num": "1949005231646067391004140191559603322860932414747867163481832811847304099099612077822495033367965407821431646200137823117917798175688416903254931828",
        "denominator_power_two": 512,
        "display_lo": 1.4536345104508158e-07,
        "display_hi": 1.4536345104508158e-07
      },
      "new_far_error_upper": {
        "lo_num": "1364397441433312947077957459033242398730415568598009205084530511802490455574787758079478633891552645871527346242672150831440201454831638601068383182546",
        "hi_num": "1364397441433312947077957459033242398730415568598009205084530511802490455574787758079478633891552645871527346242672150831440201454831638601068383182547",
        "denominator_power_two": 512,
        "display_lo": 0.00010176141010987426,
        "display_hi": 0.00010176141010987426
      },
      "jacobian_far_error_upper": {
        "lo_num": "13158309717083599839324674227680516185379623316190674000454659898296282383869455835864550070805302700656000607313668747716530144841796781842820018023082",
        "hi_num": "13158309717083599839324674227680516185379623316190674000454659898296282383869455835864550070805302700656000607313668747716530144841796781842820018027633",
        "denominator_power_two": 512,
        "display_lo": 0.0009813915731667208,
        "display_hi": 0.0009813915731667208
      },
      "jacobian_point_error_upper": {
        "lo_num": "3711890639736895521315000706832000904562386104436145917409446163496516796609381479215519880082959039510064975048823508391762887940148120139927935683890",
        "hi_num": "3711890639736895521315000706832000904562386104436145917409446163496516796609381479215519880082959039510064975048823508391762887940148120139927935685175",
        "denominator_power_two": 512,
        "display_lo": 0.0002768454514811048,
        "display_hi": 0.0002768454514811048
      }
    },
    {
      "side": "minus",
      "B_source_over_sqrtA_upper": {
        "lo_num": "1640519604697271087319141463013456419219556810357217267049850025481865616657264585201763066416605532862014931321306917396049218809220278607036668234",
        "hi_num": "1640519604697271087319141463013456419219556810357217267049850025481865616657264585201763066416605532862014931321306917396049218809220278607036668235",
        "denominator_power_two": 512,
        "display_lo": 1.223555418804612e-07,
        "display_hi": 1.223555418804612e-07
      },
      "current_far_error_upper": {
        "lo_num": "117868180734811353426554380979356469657118640588810629945397033592114700192566834837336667351013220728010922497711418560597030238663202241681329096122",
        "hi_num": "117868180734811353426554380979356469657118640588810629945397033592114700192566834837336667351013220728010922497711418560597030238663202241681329096123",
        "denominator_power_two": 512,
        "display_lo": 8.79101053286911e-06,
        "display_hi": 8.79101053286911e-06
      },
      "new_far_error_upper": {
        "lo_num": "112597402082269902892747927952062921663397948627637388069268086857937106220217697491668962373560462296748718739568628632067494093444876168750123259819",
        "hi_num": "112597402082269902892747927952062921663397948627637388069268086857937106220217697491668962373560462296748718739568628632067494093444876168750123259820",
        "denominator_power_two": 512,
        "display_lo": 8.397897901775206e-06,
        "display_hi": 8.397897901775206e-06
      },
      "jacobian_far_error_upper": {
        "lo_num": "62769788693961465691305445597265076905298851151090946226033794509131209244772066771044588783183575977990524219487935326889640185324299489374068870606369",
        "hi_num": "62769788693961465691305445597265076905298851151090946226033794509131209244772066771044588783183575977990524219487935326889640185324299489374068870610924",
        "denominator_power_two": 512,
        "display_lo": 0.00468158471705003,
        "display_hi": 0.00468158471705003
      },
      "jacobian_point_error_upper": {
        "lo_num": "17707030471313390166983147995446316589081043297859001841049985808532136509245048051930891414234074809986641275466024054057954516522026816338317572612076",
        "hi_num": "17707030471313390166983147995446316589081043297859001841049985808532136509245048051930891414234074809986641275466024054057954516522026816338317572613361",
        "denominator_power_two": 512,
        "display_lo": 0.0013206506659279985,
        "display_hi": 0.0013206506659279985
      }
    }
  ],
  "R_current": {
    "lo_num": "2434036233323139558127622036564075923498523190269283278094080261871234283212513261166162403245720035752379579233985108485066335544038024407489877814523498558",
    "hi_num": "2434036472957511491042463671681118265330669150228429285211074479628967091974570411453905706675712620097689093447365996434183935376672535412815879246236141642",
    "denominator_power_two": 512,
    "display_lo": 181.53871580211103,
    "display_hi": 181.53873367485897
  },
  "R_updated": {
    "lo_num": "2416318083020901818951324382661550935122098507944400454241873735441276207479234336379830741326487001824278427651147023235984135753007341409774970624013820238",
    "hi_num": "2416321037010588850117024324072324905732739295571434905535060043038473529351334682612320863805162777045691657618430550272836448727931677183351070854444104149",
    "denominator_power_two": 512,
    "display_lo": 180.21723578130394,
    "display_hi": 180.21745609991996
  },
  "strict_actual_decrease": true,
  "actual_ratio_upper": {
    "lo_num": "13310206775753960913381983909408414102144850787669324984018880637072304391916932770695604031390472061174133809306088099589597460838838880142195260935337502",
    "hi_num": "13310224358117282317802860090569513869701131221366652166145631412513246793239827815684142525908101421983037886672507006511830989190911296678004286531193187",
    "denominator_power_two": 512,
    "display_lo": 0.9927205733630274,
    "display_hi": 0.9927218847155925
  },
  "Jnorm": {
    "lo_num": "256942491967181189849171687810367223095515874939496675503182755935503580489504914574227864620747203219220672030255928998887410144023626995529902453413140563",
    "hi_num": "257094348164003279980232948050017114281697231888431238743635732844318435692192089001731233082575845155643177488221194208897446036416730200149885003033288511",
    "denominator_power_two": 512,
    "display_lo": 19.163646534149095,
    "display_hi": 19.174972486729526
  },
  "Cnorm": {
    "lo_num": "145693209582234761768551296082696570039466901435818176521714853614467539486912323988788067144744035154504621047222631644675225058624376607457453154205269743",
    "hi_num": "145769137680645806834081926202521515632557579910285458141941342068874967075290210358746699830574308045226975232168529499181106974918557105707024081883852542",
    "denominator_power_two": 512,
    "display_lo": 10.866295992864698,
    "display_hi": 10.871958969154914
  },
  "linear_residual_norm": {
    "lo_num": "2428162893496235095805973945989695180875910418910719530872565764094077729004291696860848774012355650333462511070804991158484228804826350124855751062177884609",
    "hi_num": "2428314989327429118851876841346387413894237735818800101230012958760625392971286778933707416751908670585384566936149565041846918124652940863798133845589079493",
    "denominator_power_two": 512,
    "display_lo": 181.1006621055192,
    "display_hi": 181.1120059308476
  },
  "finite_nonlinear_remainder_norm": {
    "lo_num": "33941750582868866834415079639017736416249108690086139411818927552056757082124588486588410788210985761566688755039191730112470497291616871658799485004687035",
    "hi_num": "34096800403749921046017916406483940045217213225201161062452429815801752159016110701752318787500340031360023326013842151456881186457749652536533132896389651",
    "denominator_power_two": 512,
    "display_lo": 2.5314914086044924,
    "display_hi": 2.5430555525489167
  },
  "slope_Re_RJ": {
    "lo_num": "-3528420368167372066754460910371723624970467232095775492833700517656133696141254367955781042867505403913145649730142739043879371070992614810526459915124522763",
    "hi_num": "-3500847992870164757318918666787314336273784910272372979742947954922604677681112421869512610349104564250284604215281587248745860604369821162511107810648280012",
    "denominator_power_two": 512,
    "display_lo": -263.1616134869914,
    "display_hi": -261.1051717896404
  },
  "strict_first_order_descent": true,
  "C_R_pairing": {
    "lo_num": "-1836070828811638248547022338434922578905313253531450596976341489311283461262672272331028790736807557214636657975299982690604492301287913327139322833372576800",
    "hi_num": "-1822284333359219684147318632038241070579478397677338747414124115286931945800475993192517012029219124819902772010221118613495456923655411064003657119279310692",
    "denominator_power_two": 512,
    "display_lo": -136.94041847894363,
    "display_hi": -135.91217467321084
  },
  "total_J_point_error": {
    "lo_num": "21418921111050285688298148702278317493643429402295147758459431972028653305854429531146411294317033849496706250514847562449717404462174936478245508298536",
    "hi_num": "21418921111050285688298148702278317493643429402295147758459431972028653305854429531146411294317033849496706250514847562449717404462174936478245508298536",
    "denominator_power_two": 512,
    "display_lo": 0.0015974961174091034,
    "display_hi": 0.0015974961174091034
  },
  "total_C_point_error": {
    "lo_num": "10709460555525142844149074351139158746821714701147573879229715986014326652927214765573205647158516924748353125257423781224858702231087468239122754149268",
    "hi_num": "10709460555525142844149074351139158746821714701147573879229715986014326652927214765573205647158516924748353125257423781224858702231087468239122754149268",
    "denominator_power_two": 512,
    "display_lo": 0.0007987480587045517,
    "display_hi": 0.0007987480587045517
  },
  "J_forward_real": {
    "lo_num": "-114915520884083298897447093734004720770679662220314390094677387378585238005676858030814782685914002746356761331496663922598559646519394955528059969057971763",
    "hi_num": "-114872683041861198326070497436600164135692375361509799799160468514641180696195497457102395491771838478005373695696888058170117310347030986621279456067868845",
    "denominator_power_two": 512,
    "display_lo": -8.570791100568465,
    "display_hi": -8.567596108333646
  },
  "J_forward_imag": {
    "lo_num": "130708944783673402079134148091171348776423061291897759867009607396001684089378190534694529533790693696418703986813592956316523295717631995523411410194395925",
    "hi_num": "130751782625895502650510744388575905411410348150702350162526526259945741399290300554985846698124580447735909555633209767386006715258267808310624096419870643",
    "denominator_power_two": 512,
    "display_lo": 9.748718468122702,
    "display_hi": 9.75191346035752
  },
  "C_forward_real": {
    "lo_num": "-52136836957279542947058771848470402651062061630407945535746861497741932706023440350929325524264426591173584255255112145136342194395017804353212442168402572",
    "hi_num": "-52115418036168492661370473699768124333568418201005650387988402065769904051282760064073131927193344456997890437355224212922121026308835819899822185673350202",
    "denominator_power_two": 512,
    "display_lo": -3.8885429467442227,
    "display_hi": -3.8869454506268135
  },
  "C_forward_imag": {
    "lo_num": "58694042601385111971768629895212708852417935090276764853721508353857891300967406555760963550859734680214006515912254818382449398792266215791404991621474480",
    "hi_num": "58715461522496162257456928043914987169911578519679060001479967785829919955923461565906622133026678055872609300322063223917191108562584122185011334734212364",
    "denominator_power_two": 512,
    "display_lo": 4.377601686127107,
    "display_hi": 4.379199182244516
  },
  "uniform_remainder_K": "NOT_ESTABLISHED; finite selected full-step remainder only",
  "input_hashes": {
    "A2\\TRACE_REFINED_P512_00.json": "35b14c175d7ea03463e01a2d6d52766c1d2fa1acf184e4ba362f03604cf011b7",
    "A2\\TRACE_LARGER_P512_01.json": "2463f9406f81a574048c830dfcf7399e243c76f0757367c81b59b425451a78b7",
    "A1\\MINIMAL_WIDTH4_ENDPOINT_NORMS.json": "c393c0c9ea5bab10dc2c933f8f5b5a5c31728fe29e1b8f94d9e1041294bb0304",
    "A1\\MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json": "e72755ba66740e94afab6eb37bc34ea4feee47d36859e568a44981b17eac69a0",
    "A1\\MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json": "b3633e9495da5972650c140f6c348f722fc4c2b9c0e0632fa4f8f08c4034dbaa"
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json

```json
{
  "scope": "Reused optical derivative identity consistency; no separate attainability theorem",
  "actual_L_M_C_enclosure": {
    "lo_num": "-11234027510689399810051471472047385321170009898880123656249587548172707777946082399341782067367910141096529649700692720566928360577125894501108443410291425",
    "hi_num": "-11022653441808628774562706047293575202490553519881882287175522669544752233879119540933213351902615682375247934196985817745508781211628891682688490170777282",
    "denominator_power_two": 512,
    "display_lo": -0.8378720495839842,
    "display_hi": -0.8221070513094544
  },
  "actual_ck_over2_slope_enclosure": {
    "lo_num": "-11171991502826604869079356789163947277994416542892946097816682771224430761328488830116074453127541610304632012237279081146186465860556943720261220698825875",
    "hi_num": "-11084689449672111141264399939772649856454529836194315542699796915885471251408338585727482775183847111127474684732853256560822836626445546608332569325303399",
    "denominator_power_two": 512,
    "display_lo": -0.8332451927415427,
    "display_hi": -0.8267339081519471
  },
  "trial_A4_defect": {
    "lo_num": "343712864789604797818305394191480162627848545684734696220826594014115192923931622922398322969202751103845450685684326222127067124847497938710",
    "hi_num": "343712864789604797818305394191480162627848545684734696221174317611360375637877417940499637359910321349953943886476372025577077672008945121849",
    "denominator_power_two": 512,
    "display_lo": 2.5635276592978188e-14,
    "display_hi": 2.5635276592978188e-14
  },
  "both_intervals_strictly_negative": true,
  "actual_C_is_from_same_real_geometry": true,
  "point_error_used_not_L2_embedding": true
}
```


# Complete packet component A1/MINIMAL_WIDTH4_ANGULAR_BOUNDS.json

```json
{
  "scope": "Actual complete J/C H2 and omitted global angular tails, including all physical feedback; f=4pi FF1, k-normalized1. All norms divide by original k.",
  "spectral_H2_convention": "sum_lm(1+l(l+1))^2|f_lm|^2",
  "proof": "H2 response constant5862 versus L2 constant16 applied to the same explicit trace-discrepancy bound, not an arbitrary L2-to-H2 implication; translation Taylor truncation of exp(plusminus2imu) has sup error<=8*2^(M+1)/(M+1)!, so degree96+M trial projection error is at most that factor times summed local polynomial L2 norms. Physical error tail uses its H2 norm divided by1+(L+1)(L+2).",
  "records": [
    {
      "quantity": "J",
      "trial_H2_norm": {
        "lo_num": "7449641685013375325799202078814196615846493266180703424790431527189319132706432158645232045984243001219824622233077352169920127582295056942956290939343235774",
        "hi_num": "7449641685013375325799202078814196615846493266180703424790431527189319205951930511890517845841735294893173563988799573071878004832782472383640540012760947238",
        "denominator_power_two": 512,
        "display_lo": 555.619660121822,
        "display_hi": 555.619660121822
      },
      "H2_error_upper": {
        "lo_num": "27818157055346635883784610150864441668597326082950303610479707483521247245443537845106335747630175425889120533419437692833835654714603521367087666574951320",
        "hi_num": "27818157055346635883784610150864441668597326082950303610479707483521247245443537845106335747630175425889120533419437692833835654714603521367087666574951321",
        "denominator_power_two": 512,
        "display_lo": 2.074772938328162,
        "display_hi": 2.074772938328162
      },
      "actual_H2_norm": {
        "lo_num": "7421823527958028689915417468663332174177895940097753121179951819705797885460988620800125710236612825793935501699657914477086291927580453421589203272768284453",
        "hi_num": "7477459842068721961682986688965061057515090592263653728400911234672840453197374049735624181589365470319062684522219010764711840487497075905007627679335898559",
        "denominator_power_two": 512,
        "display_lo": 553.5448871834939,
        "display_hi": 557.6944330601501
      },
      "tails": [
        {
          "global_angular_cutoff": 112,
          "trial_translation_tail_upper": {
            "lo_num": "970392771674012039169185748362512006410406575004001920446169192549335215238535938000717832118034419379926724881385376116537548814414440598231580595",
            "hi_num": "970392771674012039169185748362512006410406575004001920446169192549335215716927371686692157884181721943215587487350559397499269381610480712300929140",
            "denominator_power_two": 512,
            "display_lo": 7.237519934238547e-08,
            "display_hi": 7.237519934238547e-08
          },
          "actual_tail_upper": {
            "lo_num": "2160262254554382688883429851033190709522309349596839258497307729661481047195642001365799813355689828713342554483900068356310254440423785034954178687243",
            "hi_num": "2160262254554382688883429851033190709522309349596839258497307729661481047196120392799485787681455976015905843346506033539591216160990981075068248035789",
            "denominator_power_two": 512,
            "display_lo": 0.00016111971963217342,
            "display_hi": 0.00016111971963217342
          }
        },
        {
          "global_angular_cutoff": 128,
          "trial_translation_tail_upper": {
            "lo_num": "2605015499825189089730761875628480790399303876762834837935394237500380618950966515924306462867025178089835554990415746852590364719",
            "hi_num": "2605015499825189089730761875628480790399303876762834837935394237500380620235206399106581392230786937299703580625757628281146020507",
            "denominator_power_two": 512,
            "display_lo": 1.9429093207754072e-25,
            "display_hi": 1.9429093207754072e-25
          },
          "actual_tail_upper": {
            "lo_num": "1658705924235086511467908822718502767564319401965682956401854046201087397800402620109919183769041922683661503613868020517296540862640736023943262750083",
            "hi_num": "1658705924235086511467908822718502767564319401965682956401854046201087397800402620109919183770326162566843778543231782276506408888276077905371818405872",
            "denominator_power_two": 512,
            "display_lo": 0.0001237119395580563,
            "display_hi": 0.0001237119395580563
          }
        },
        {
          "global_angular_cutoff": 160,
          "trial_translation_tail_upper": {
            "lo_num": "11779466079925238575174254494195399857542052681134628745347878125083891959391036716329",
            "hi_num": "11779466079925238575174254494195399857542052681134628745347878125083891965198165366241",
            "denominator_power_two": 512,
            "display_lo": 8.785527165569764e-70,
            "display_hi": 8.785527165569764e-70
          },
          "actual_tail_upper": {
            "lo_num": "1066524443328859252531710698572420414392413682588287528676904784105681518966615337302557444603852089114495644423627351700293078244495137650725916391786",
            "hi_num": "1066524443328859252531710698572420414392413682588287528676904784105681518966615337302557444603852089114495644423627351700293078244495137656533045041699",
            "denominator_power_two": 512,
            "display_lo": 7.954502696500258e-05,
            "display_hi": 7.954502696500258e-05
          }
        }
      ]
    },
    {
      "quantity": "C",
      "trial_H2_norm": {
        "lo_num": "3518695597751601122799479046837627749001441886094045357627075748638074950246781360618190188894875350224778446786841705165069943772853233128631314365792766184",
        "hi_num": "3518695597751601122799479046837627749001441886094045357627075748638074989014891773506656743251945099165379136215092390800964460160385827602698322844424993511",
        "denominator_power_two": 512,
        "display_lo": 262.43630697405627,
        "display_hi": 262.43630697405627
      },
      "H2_error_upper": {
        "lo_num": "13909078527673317941892305075432220834298663041475151805239853741760623622721768922553167873815087712944560266709718846416917827357301760683543833287475477",
        "hi_num": "13909078527673317941892305075432220834298663041475151805239853741760623622721768922553167873815087712944560266709718846416917827357301760683543833287475844",
        "denominator_power_two": 512,
        "display_lo": 1.037386469164081,
        "display_hi": 1.037386469164081
      },
      "actual_H2_norm": {
        "lo_num": "3504786519223927804857586741762195528167143223052570205821835894896314326624059591695637021021060262511833886520131986318653025945495931367947770532505290340",
        "hi_num": "3532604676279274440741371351913059969835740549135520509432315602379835612637613542429209911125760186878323696481802109647381377987743129363381866677712469355",
        "denominator_power_two": 512,
        "display_lo": 261.39892050489215,
        "display_hi": 263.4736934432203
      },
      "tails": [
        {
          "global_angular_cutoff": 112,
          "trial_translation_tail_upper": {
            "lo_num": "485196385837006019584592874181256003205203287502000960223084596274667607619267969000358916059017209689963362440692688058268774407207220299115790297",
            "hi_num": "485196385837006019584592874181256003205203287502000960223084596274667607858463685843346078942090860971607793743675279698749634690805240356150464570",
            "denominator_power_two": 512,
            "display_lo": 3.618759967119273e-08,
            "display_hi": 3.618759967119273e-08
          },
          "actual_tail_upper": {
            "lo_num": "1080131127277191344441714925516595354761154674798419629248653864830740523597821000682899906677844914356671277241950034178155127220211892517477089343621",
            "hi_num": "1080131127277191344441714925516595354761154674798419629248653864830740523598060196399742893840727988007952921673253016769795608080495490537534124017895",
            "denominator_power_two": 512,
            "display_lo": 8.055985981608671e-05,
            "display_hi": 8.055985981608671e-05
          }
        },
        {
          "global_angular_cutoff": 128,
          "trial_translation_tail_upper": {
            "lo_num": "1302507749912594544865380937814240395199651938381417418967697118750190309475483257962153231433512589044917777495207873426295182359",
            "hi_num": "1302507749912594544865380937814240395199651938381417418967697118750190310117603199553290696115393468649851790312878814140573010254",
            "denominator_power_two": 512,
            "display_lo": 9.714546603877036e-26,
            "display_hi": 9.714546603877036e-26
          },
          "actual_tail_upper": {
            "lo_num": "829352962117543255733954411359251383782159700982841478200927023100543698900201310054959591884520961341830751806934010258648270431320368011971631375041",
            "hi_num": "829352962117543255733954411359251383782159700982841478200927023100543698900201310054959591885163081283421889271615891138253204444138038952685909202937",
            "denominator_power_two": 512,
            "display_lo": 6.185596977902816e-05,
            "display_hi": 6.185596977902816e-05
          }
        },
        {
          "global_angular_cutoff": 160,
          "trial_translation_tail_upper": {
            "lo_num": "5889733039962619287587127247097699928771026340567314372673939062541945979695518358164",
            "hi_num": "5889733039962619287587127247097699928771026340567314372673939062541945982599082683121",
            "denominator_power_two": 512,
            "display_lo": 4.392763582784882e-70,
            "display_hi": 4.392763582784882e-70
          },
          "actual_tail_upper": {
            "lo_num": "533262221664429626265855349286210207196206841294143764338452392052840759483307668651278722301926044557247822211813675850146539122247568825362958195892",
            "hi_num": "533262221664429626265855349286210207196206841294143764338452392052840759483307668651278722301926044557247822211813675850146539122247568828266522520850",
            "denominator_power_two": 512,
            "display_lo": 3.977251348250129e-05,
            "display_hi": 3.977251348250129e-05
          }
        }
      ]
    }
  ],
  "input_hashes": {
    "minimal_width4_directional_norm_certificate.py": "afcfcd2a99b651954bb00f569966eca78516fefe57ea6a84c7490df8774862a1",
    "minimal_width4_angular_arithmetic.py": "c03aadec25bdc3f32d6ecd55c58671deee80098903c129df53c8915858c897f7",
    "MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json": "ca6c26b48f51021408964cc91091dc239f601f10bc0e3482d77edbc7c8b125b3",
    "MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json": "e72755ba66740e94afab6eb37bc34ea4feee47d36859e568a44981b17eac69a0"
  }
}
```


# Complete packet component A1/minimal_width4_interval_jets.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=512;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
source=None
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K

```


# Complete packet component A1/minimal_width4_angular_arithmetic.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=512;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw

from fractions import Fraction
N=96
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def dec(v):
 q=Fraction(str(v));return I.rat(q.numerator,q.denominator)
ha=hconstants(N)
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
etail=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def osc(poly):return sum((v*mom[n] for n,v in enumerate(poly)),C())
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def normpair(fp,fm):
 a=integ(pmul(fp,[v.conj() for v in fp])).r+integ(pmul(fm,[v.conj() for v in fm])).r
 cross=(e4*osc(pmul(fp,[v.conj() for v in fm]))).r
 return (2*pi*(a-2*cross)).sqrt()
def trialpoly(data):
 co=[C(dec(z[0]),dec(z[1]))*cip(-(n+1))/ha[n] for n,z in enumerate(data['coeffs'])]
 return pcomb(Ps,co)


```


# Complete packet component A1/minimal_width4_derivative_certificate.py

```python
"""Whole-wall exact certificate of the selected actual radial Jacobian source.
No sampled residual or inverse matrix is used as a proof bound.
Reuse the unchanged interval/jet arithmetic of phase074, loaded as source.
All file reads stay in the generation workspace; all writes stay in A1.
"""
from pathlib import Path
import json, math, hashlib, time
OUT=Path(__file__).resolve().parent
base_source=OUT/'minimal_width4_interval_jets.py'
exec(compile(base_source.read_text(encoding='utf-8'),str(base_source),'exec'),globals())
out=OUT
fixture=json.loads((OUT/'MINIMAL_WIDTH4_INPUT.json').read_text())
cur={s:{'control':d['current_control'],'coeffs':d['current_coeffs']} for s,d in fixture['sides'].items()}
upd={'new_response':{s:{'control':d['new_control'],'coeffs':d['new_coeffs']} for s,d in fixture['sides'].items()}}
started=time.time()
records=[]
def powc(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def derivative_cauchy(co,wc,eta):
 ku=2*(1+RHO); kw=I()
 for n,(cn,wn) in enumerate(zip(co,wc)):
  pol=I();dpol=I()
  for m in range(n+1):
   term=I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
   pol=pol+term;dpol=dpol+term*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  fac=2*I(invb,invb,True)*I.rat(5**n,4**n)
  kw=kw+crabs(wn)*fac*pol;ku=ku+crabs(cn)*fac*dpol
 eb=max(e.abs().h for e in eta)
 return kw+I(eb,eb,True)*powc(1+RHO,8)*ku
for si,side in enumerate(['plus','minus']):
 beta=[dec(v) for v in cur[side]['control']]
 newbeta=[dec(v) for v in upd['new_response'][side]['control']]
 eta=[n-b for n,b in zip(newbeta,beta)]
 co=[C(dec(z[0]),dec(z[1])) for z in cur[side]['coeffs']]
 wc=[C(dec(z[0]),dec(z[1])) for z in fixture['sides'][side]['selected_derivative_coeffs']]
 M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 epw=radial_power(eta);epw[0]=epw[0]-6
 K=derivative_cauchy(co,wc,eta);ratio=I.rat(64,CELLS)
 rem=K*powc(ratio,NJ+1)/(1-ratio)
 maxv=0;largest=None
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);ej=radial_jet(epw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  pj=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  dr0=jm(ja(jc(C(0,1)),js(invr,-1)),R0)
  dr1=ja(js(R0,hc[0]/hc[1]),js(jm(invr,R1),-2))
  ur=ja(js(jm(xj,pj),C(0,1)),ja(js(dr0,co[0]),js(jm(dr1,P1),co[1])))
  wj=ja(js(R0,wc[0]),js(jm(R1,P1),wc[1]))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   dr2=ja(js(R1,hc[n]/hc[n+1]),js(jm(invr,R2),-(n+2)))
   ur=ja(ur,js(jm(dr2,P2),co[n+1]));wj=ja(wj,js(jm(R2,P2),wc[n+1]))
   R0,R1=R1,R2;P0,P1=P1,P2
  defect=ja(wj,jm(ej,ur));delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*powc(delta,j) for j,v in enumerate(defect)),I())+rem
  if vb.h>maxv:maxv=vb.h;largest=cell
  if cell%128==0:print(json.dumps({'side':side,'cell':cell,'elapsed':time.time()-started}),flush=True)
 rec={'side':side,'M':M,'control':'exact decimal newbeta minus exact decimal beta', 'eta_linf_upper':I(0,max(e.abs().h for e in eta),True).record(),'cauchy_majorant':K.record(),'cauchy_tail':rem.record(),'source_defect_sup_upper':I(0,maxv,True).record(),'largest_cell':largest}
 records.append(rec);print(json.dumps(rec),flush=True)
 (OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE_PARTIAL.json').write_text(json.dumps(records,indent=2))
result={'scope':'Exact outward whole-wall W+eta*d_r V bound for selected width-4 C089 departure; actual J error requires base V residual and physical reciprocal estimate','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','records':records,'input_sha256':{str(p.relative_to(OUT.parents[5])):hashlib.sha256(p.read_bytes()).hexdigest() for p in [base_source,OUT/'MINIMAL_WIDTH4_INPUT.json']},'elapsed_seconds':time.time()-started}
(OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'done':True,'elapsed':time.time()-started}),flush=True)

```


# Complete packet component A1/minimal_width4_directional_norm_certificate.py

```python
"""Exact all-angle trial J,C,linear error and finite nonlinear remainder.
Physical discrepancy is bounded separately by derivative_certificate.py and A2.
"""
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;A2=OUT.parent/'A2'
src=OUT/'minimal_width4_angular_arithmetic.py'
exec(compile(src.read_text(encoding='utf-8'),str(src),'exec'),globals());out=OUT
fixture=json.loads((OUT/'MINIMAL_WIDTH4_INPUT.json').read_text())
cur={s:{'control':d['current_control'],'coeffs':d['current_coeffs']} for s,d in fixture['sides'].items()}
upd={'new_response':{s:{'control':d['new_control'],'coeffs':d['new_coeffs']} for s,d in fixture['sides'].items()}}

def linpoly(side):
 co=[C(dec(z[0]),dec(z[1])) for z in fixture['sides'][side]['selected_derivative_coeffs']]
 return pcomb(Ps,[c*cip(-(n+1))/ha[n] for n,c in enumerate(co)])
fp=trialpoly(cur['plus']);fm=trialpoly(cur['minus']);wp=linpoly('plus');wm=linpoly('minus')
np=trialpoly(upd['new_response']['plus']);nm=trialpoly(upd['new_response']['minus'])
def pairreal(xp,xm,yp,ym):
 diag=integ(pmul(xp,[v.conj() for v in yp])).r+integ(pmul(xm,[v.conj() for v in ym])).r
 cross=(e4*osc(pmul(xp,[v.conj() for v in ym]))).r+(e4*osc(pmul(yp,[v.conj() for v in xm]))).r
 return 2*pi*(diag-cross)*(4*pi)*(4*pi)
cp=pscale(wp,I.rat(1,2));cm=pscale(wm,I.rat(-1,2))
lp=padd(fp,wp);lm=padd(fm,wm)
rp=padd(np,pscale(lp,-1));rm=padd(nm,pscale(lm,-1))
forward=lambda x:sum(x,C())*4*pi
Jd=forward(padd(wp,pscale(wm,-1)));Cd=forward(padd(cp,pscale(cm,-1)))
Rnorm=4*pi*normpair(fp,fm);Jnorm=4*pi*normpair(wp,wm);Cnorm=4*pi*normpair(cp,cm)
record={'scope':'EXACT trial values including all angles and forward point; actual physical enclosures require certified field/source errors','Rnorm':Rnorm.record(),'Jnorm':Jnorm.record(),'Cnorm':Cnorm.record(),'linear_residual_norm':(4*pi*normpair(lp,lm)).record(),'nonlinear_remainder_norm':(4*pi*normpair(rp,rm)).record(),'slope_Re_RJ':pairreal(fp,fm,wp,wm).record(),'C_R_pairing':pairreal(cp,cm,fp,fm).record(),'J_forward_real':Jd.r.record(),'J_forward_imag':Jd.i.record(),'C_forward_real':Cd.r.record(),'C_forward_imag':Cd.i.record(),'eta_convention':'exact decimal endpoint minus exact decimal start','input_hashes':{str(p.name):hashlib.sha256(p.read_bytes()).hexdigest() for p in [src,OUT/'MINIMAL_WIDTH4_INPUT.json']}}
(OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json').write_text(json.dumps(record,indent=2));print(json.dumps(record),flush=True)

```


# Complete packet component A1/minimal_width4_endpoint_norms.py

```python
"""Exact endpoint norms using only the selected compact coefficient fixture."""
from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent;src=p/'minimal_width4_directional_norm_certificate.py'
exec(compile(src.read_text().split('record={')[0],str(src),'exec'),globals())
rows=[{'case':0,'trial_f_norm':Rnorm.record()},{'case':1,'trial_f_norm':(4*pi*normpair(np,nm)).record()}]
record={'scope':'Exact all-angle endpoint trial norms from the minimal selected width-4 fixture, physical error separate.','records':rows,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [src,p/'MINIMAL_WIDTH4_INPUT.json']}}
(p/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json').write_text(json.dumps(record,indent=2),encoding='utf-8');print(json.dumps(record,indent=2))

```


# Complete packet component A1/minimal_width4_physical_enclosures.py

```python
"""Exact arithmetic binding of A1 reciprocal proof to A1/A2 whole-wall data."""
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;A2=OUT.parent/'A2'
src=OUT/'minimal_width4_angular_arithmetic.py'
code=src.read_text().split("source=json.loads((out/'CERT_INPUTS.json')")[0]
code=code.replace('P=256','P=512')
exec(compile(code,str(src),'exec'),globals());out=OUT
def load(p):return json.loads(p.read_text())
def interval(d):
 bits=d['denominator_power_two'];assert bits<=P
 return I(int(d['lo_num'])<<(P-bits),int(d['hi_num'])<<(P-bits),True)
def upper(d):
 v=interval(d);return I(v.h,v.h,True)
trace0=load(A2/'TRACE_REFINED_P512_00.json');trace1=load(A2/'TRACE_LARGER_P512_01.json')
dsrc=load(OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json');norms=load(OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json');an=load(OUT/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json')
factor_point=8192*pi;factor_l2=factor_point*(4*pi).sqrt()
error0=I();error1=I();jerror=I();jpoint=I();rows=[]
for t0,t1,ds in zip(trace0['records'],trace1['records'],dsrc['records']):
 assert t0['side']==t1['side']==ds['side']
 b0=upper(t0['sup_value_upper']);b1=upper(t0['sup_dmu_upper']);d0=upper(ds['source_defect_sup_upper']);eta=upper(ds['eta_linf_upper'])
 B=d0+eta*(I.rat(45,29)*b1+7*b0)
 q0=upper(t0['whole_wall_L2_upper']);G0=upper(t0['whole_wall_gradient_L2_upper']);q1=upper(t1['whole_wall_L2_upper'])
 sqrtA=(512*pi).sqrt();srcL2=sqrtA*d0+eta*(9*G0+7*q0)
 e0=16*(4*pi).sqrt()*sqrtA*q0;e1=16*(4*pi).sqrt()*sqrtA*q1
 ej=16*(4*pi).sqrt()*sqrtA*srcL2;ep=16*sqrtA*srcL2
 error0=error0+e0;error1=error1+e1;jerror=jerror+ej;jpoint=jpoint+ep
 rows.append({'side':t0['side'],'B_source_over_sqrtA_upper':B.record(),'current_far_error_upper':e0.record(),'new_far_error_upper':e1.record(),'jacobian_far_error_upper':ej.record(),'jacobian_point_error_upper':ep.record()})
E0=I(error0.h,error0.h,True);E1=I(error1.h,error1.h,True);EJ=I(jerror.h,jerror.h,True);EP=I(jpoint.h,jpoint.h,True)
nr=interval(norms['Rnorm']);nj=interval(norms['Jnorm']);nc=interval(norms['Cnorm'])
before=nr.enlarge(E0);after=interval(an['records'][1]['trial_f_norm']).enlarge(E1)
linear=interval(norms['linear_residual_norm']).enlarge(E0+EJ)
nonlin=interval(norms['nonlinear_remainder_norm']).enlarge(E0+E1+EJ)
slope=interval(norms['slope_Re_RJ']).enlarge(E0*nj+EJ*nr+E0*EJ)
cr=interval(norms['C_R_pairing']).enlarge(E0*nc+(EJ/2)*nr+E0*(EJ/2))
record={'scope':'AUTHOR exact complete-PDE selected width-4 departure enclosures from PROOF.md §§3–4; independent review required','normalization':'f=4pi FF1 at normalized k1; norms and point errors divide by original k','side_errors':rows,'R_current':before.record(),'R_updated':after.record(),'strict_actual_decrease':after.h<before.l,'actual_ratio_upper':(after/before).record(),'Jnorm':nj.enlarge(EJ).record(),'Cnorm':nc.enlarge(EJ/2).record(),'linear_residual_norm':linear.record(),'finite_nonlinear_remainder_norm':nonlin.record(),'slope_Re_RJ':slope.record(),'strict_first_order_descent':slope.h<0,'C_R_pairing':cr.record(),'total_J_point_error':EP.record(),'total_C_point_error':(EP/2).record(),'J_forward_real':interval(norms['J_forward_real']).enlarge(EP).record(),'J_forward_imag':interval(norms['J_forward_imag']).enlarge(EP).record(),'C_forward_real':interval(norms['C_forward_real']).enlarge(EP/2).record(),'C_forward_imag':interval(norms['C_forward_imag']).enlarge(EP/2).record(),'uniform_remainder_K':'NOT_ESTABLISHED; finite selected full-step remainder only','input_hashes':{str(p.relative_to(OUT.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [A2/'TRACE_REFINED_P512_00.json',A2/'TRACE_LARGER_P512_01.json',OUT/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json',OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json',OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json']}}
(OUT/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').write_text(json.dumps(record,indent=2))
print(json.dumps({k:v for k,v in record.items() if k not in ['side_errors','input_hashes']},indent=2))

```


# Complete packet component A1/minimal_width4_optical_consistency.py

```python
"""Reuse optical identities only as checks of actual geometric C, with point errors."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
code=(p/'minimal_width4_directional_norm_certificate.py').read_text().split('record={')[0]
exec(compile(code,str(p/'minimal_width4_directional_norm_certificate.py'),'exec'),globals())
phys=json.loads((p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').read_text())
def as_i(d):return I(int(d['lo_num']),int(d['hi_num']),True)
def up(d):
 v=as_i(d);return I(v.h,v.h,True)
def rad_err(key):return (as_i(phys[key]).h-as_i(phys[key]).l)/(2*S)
E0=sum((up(r['current_far_error_upper']) for r in phys['side_errors']),I())
EJ=sum((up(r['jacobian_far_error_upper']) for r in phys['side_errors']),I())
CP=up(phys['total_C_point_error']);MC=(4*pi*normpair(pscale(fp,I.rat(1,2)),pscale(fm,I.rat(-1,2))))
cm_pair=pairreal(cp,cm,pscale(fp,I.rat(1,2)),pscale(fm,I.rat(-1,2)))
ck=I(1)/(16*pi*pi)
lm=Cd.i-2*ck*cm_pair
lm_error=CP+2*ck*((EJ/2)*MC+(E0/2)*Cnorm+E0*EJ/4)
lhs=lm.enlarge(lm_error)
rhs=as_i(phys['slope_Re_RJ'])*ck/2
trialdef=lm-pairreal(fp,fm,wp,wm)*ck/2
rec={'scope':'Reused optical derivative identity consistency; no separate attainability theorem','actual_L_M_C_enclosure':lhs.record(),'actual_ck_over2_slope_enclosure':rhs.record(),'trial_A4_defect':trialdef.record(),'both_intervals_strictly_negative':lhs.h<0 and rhs.h<0,'actual_C_is_from_same_real_geometry':True,'point_error_used_not_L2_embedding':True}
(p/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))

```


# Complete packet component A1/minimal_width4_angular_bounds.py

```python
"""Exact H2 norms and full physical angular-tail bounds for the selected J/C."""
from pathlib import Path
import json,hashlib,math
p=Path(__file__).resolve().parent
src=p/'minimal_width4_directional_norm_certificate.py'
angular_directional_source=src
code=src.read_text(encoding='utf-8').split('record={')[0]
exec(compile(code,str(src),'exec'),globals())
phys=json.loads((p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').read_text())
def ii_record(d):
    sh=P-d['denominator_power_two'];assert sh>=0
    return I(int(d['lo_num'])<<sh,int(d['hi_num'])<<sh,True)
def upper(d):
    u=ii_record(d);return I(u.h,u.h,True)
EJ=sum((upper(r['jacobian_far_error_upper']) for r in phys['side_errors']),I())
def deriv(a):return [v*n for n,v in enumerate(a)][1:]
def helmholtz_sphere(a,s):
    da=deriv(a);dda=deriv(da)
    aa=padd(padd(dda,pscale(da,2*s)),pscale(a,s*s))
    bb=padd(da,pscale(a,s))
    return padd(padd(a,pscale(pmul([C(1),C(),C(-1)],aa),-1)),pmul([C(),C(2)],bb))
for r in range(len(mom),2*(N+2)+1):
    v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
    mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def poly_norm(a):return (2*pi*integ(pmul(a,[v.conj() for v in a])).r).sqrt()*4*pi
rows=[]
for name,a,b,err in [('J',wp,wm,EJ),('C',cp,cm,EJ/2)]:
    h2=normpair(helmholtz_sphere(a,C(0,-2)),helmholtz_sphere(b,C(0,2)))*4*pi
    eh2=err*I.rat(5862,16)
    pn=poly_norm(a)+poly_norm(b)
    tails=[]
    for M in [16,32,64]:
        cutoff=N+M
        eps=I.rat(8*2**(M+1),math.factorial(M+1))
        trialtail=eps*pn
        physicaltail=trialtail+eh2/I(1+(cutoff+1)*(cutoff+2))
        tails.append({'global_angular_cutoff':cutoff,'trial_translation_tail_upper':trialtail.record(),'actual_tail_upper':physicaltail.record()})
    rows.append({'quantity':name,'trial_H2_norm':h2.record(),'H2_error_upper':eh2.record(),'actual_H2_norm':h2.enlarge(eh2).record(),'tails':tails})
record={'scope':'Actual complete J/C H2 and omitted global angular tails, including all physical feedback; f=4pi FF1, k-normalized1. All norms divide by original k.','spectral_H2_convention':'sum_lm(1+l(l+1))^2|f_lm|^2','proof':'H2 response constant5862 versus L2 constant16 applied to the same explicit trace-discrepancy bound, not an arbitrary L2-to-H2 implication; translation Taylor truncation of exp(plusminus2imu) has sup error<=8*2^(M+1)/(M+1)!, so degree96+M trial projection error is at most that factor times summed local polynomial L2 norms. Physical error tail uses its H2 norm divided by1+(L+1)(L+2).','records':rows,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [angular_directional_source,p/'minimal_width4_angular_arithmetic.py',p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json',p/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json']}}
(p/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))

```


# Complete packet component A1/FINAL_GEOMETRY_BINDING.json

```json
{
  "scope": "Exact coefficient/endpoints binding for selected width-4 departure; full geometric admissibility uses the established Bernstein-box theorem.",
  "eta_matches_A2_exact_step": true,
  "coefficient_segment_in_frozen_box": true,
  "maximum_coefficient_speed": "2",
  "positive_axis_width": "4",
  "negative_axis_width": "20000000000000001/5000000000000000",
  "widths_exceed_pi_via_pi_less_than_22_over_7": true,
  "control_bounds": {
    "plus": {
      "eta_linf_bound": "2",
      "eta_dmu_bound": "8",
      "eta_ddmu_bound": "28",
      "great_circle_second_derivative_bound": "36"
    },
    "minus": {
      "eta_linf_bound": "94364760067581/1250000000000000",
      "eta_dmu_bound": "15098361610813/50000000000000",
      "eta_ddmu_bound": "5284426563784543/2500000000000000",
      "great_circle_second_derivative_bound": "6039344644325193/2500000000000000"
    }
  },
  "input_sha256": {
    "REFINED_ESCAPE_BEFORE.json": "e175cc80bd310a3543acb2f8527d400806ed25a1b16e603f6e52ae0c5d6d6022",
    "REFINED_LARGER_RESPONSE.json": "cce9713c88a6826518d7b7c2cc14ef8034a9c46b0464b680d6d7e614994be032",
    "EXACT_LARGER_STEP.json": "d0719482d70002430b0a109a4d986967559bca86f6b76befadf77f56befca4f4"
  }
}
```


# Complete packet component A1/MINIMAL_CROSS_BINDING.json

```json
{
  "scope": "Exact agreement of compact A1 primal inputs with compact A2 retained wall inputs. Author repeated norm enclosures overlap after exact selected-W collapse; this is not a nonauthor audit.",
  "endpoint_checks": [
    {
      "case": 0,
      "side": "plus",
      "control_and_all_primal_coefficients_exactly_equal": true
    },
    {
      "case": 0,
      "side": "minus",
      "control_and_all_primal_coefficients_exactly_equal": true
    },
    {
      "case": 1,
      "side": "plus",
      "control_and_all_primal_coefficients_exactly_equal": true
    },
    {
      "case": 1,
      "side": "minus",
      "control_and_all_primal_coefficients_exactly_equal": true
    }
  ],
  "norm_interval_overlap_checks": {
    "Rnorm": true,
    "Jnorm": true,
    "Cnorm": true,
    "linear_residual_norm": true,
    "nonlinear_remainder_norm": true,
    "slope_Re_RJ": true,
    "C_R_pairing": true,
    "J_forward_real": true,
    "J_forward_imag": true,
    "C_forward_real": true,
    "C_forward_imag": true
  },
  "input_hashes": {
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382",
    "RETAINED_FROZEN_ENDPOINTS.json": "14448d6dd383893105ab00a394ef8e3861d220a983d090efcf4e98bd2d57911e",
    "MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json": "e72755ba66740e94afab6eb37bc34ea4feee47d36859e568a44981b17eac69a0",
    "REF512_LARGER_DIRECTIONAL_NORMS.json": "10b04548c6e3f3442bc0f4cc1791d07e62c53b8f200da3e86e729448eabd998d"
  }
}
```


# Complete packet component A1/LEXICAL_INPUT_BINDING.json

```json
{
  "scope": "Exact direct lexical parsing of all carrying raw coefficients/controls and selected-W combination; no binary float-roundtrip assumption.",
  "parse_float": "fractions.Fraction",
  "rational_scalar_equalities_checked": 1218,
  "all_equalities_hold": true,
  "input_hashes": {
    "REFINED_ESCAPE_BEFORE.json": "e175cc80bd310a3543acb2f8527d400806ed25a1b16e603f6e52ae0c5d6d6022",
    "REFINED_LARGER_RESPONSE.json": "cce9713c88a6826518d7b7c2cc14ef8034a9c46b0464b680d6d7e614994be032",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/minimal_width4_geometry.py

```python
"""Exact cross-binding of the parent-selected departure; no floating comparison."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
p=Path(__file__).resolve().parent;a2=p.parent/'A2'
paths=[p/'MINIMAL_WIDTH4_INPUT.json']
fixture=json.loads(paths[0].read_text(encoding='utf-8'))
old={s:{'control':d['current_control']} for s,d in fixture['sides'].items()}
new={s:{'control':d['new_control']} for s,d in fixture['sides'].items()}
exacteta=[F(x) for s in ['plus','minus'] for x in fixture['sides'][s]['eta']]
st={'eta':[(x.numerator,x.denominator) for x in exacteta],'positive_axis_width':'4','negative_axis_width':'20000000000000001/5000000000000000'}
eta=[];bounds={}
for side in ['plus','minus']:
    b=[F(str(x)) for x in old[side]['control']]
    n=[F(str(x)) for x in new[side]['control']]
    assert len(b)==len(n)==9
    assert all(F(-1,5)<=x<=F(9,5) for x in b+n)
    e=[v-u for u,v in zip(b,n)];eta+=e
    d=[4*(e[i+1]-e[i]) for i in range(8)]
    dd=[14*(e[i+2]-2*e[i+1]+e[i]) for i in range(7)]
    bounds[side]={'eta_linf_bound':str(max(map(abs,e))),'eta_dmu_bound':str(max(map(abs,d))),'eta_ddmu_bound':str(max(map(abs,dd))),'great_circle_second_derivative_bound':str(max(map(abs,dd))+max(map(abs,d)))}
assert eta==[F(int(x),int(y)) for x,y in st['eta']]
pos=4+F(str(new['plus']['control'][8]))-F(str(new['minus']['control'][8]))
neg=4+F(str(new['minus']['control'][0]))-F(str(new['plus']['control'][0]))
assert pos==F(st['positive_axis_width']) and neg==F(st['negative_axis_width'])
record={'scope':'Exact coefficient/endpoints binding for selected width-4 departure; full geometric admissibility uses the established Bernstein-box theorem.','eta_matches_exact_fixture':True,'coefficient_segment_in_frozen_box':True,'maximum_coefficient_speed':str(max(map(abs,eta))),'positive_axis_width':str(pos),'negative_axis_width':str(neg),'widths_exceed_pi_via_pi_less_than_22_over_7':pos>F(22,7) and neg>F(22,7),'control_bounds':bounds,'input_sha256':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}}
(p/'MINIMAL_WIDTH4_GEOMETRY_BINDING.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))

```


# Complete packet component A1/MINIMAL_WIDTH4_GEOMETRY_BINDING.json

```json
{
  "scope": "Exact coefficient/endpoints binding for selected width-4 departure; full geometric admissibility uses the established Bernstein-box theorem.",
  "eta_matches_exact_fixture": true,
  "coefficient_segment_in_frozen_box": true,
  "maximum_coefficient_speed": "2",
  "positive_axis_width": "4",
  "negative_axis_width": "20000000000000001/5000000000000000",
  "widths_exceed_pi_via_pi_less_than_22_over_7": true,
  "control_bounds": {
    "plus": {
      "eta_linf_bound": "2",
      "eta_dmu_bound": "8",
      "eta_ddmu_bound": "28",
      "great_circle_second_derivative_bound": "36"
    },
    "minus": {
      "eta_linf_bound": "94364760067581/1250000000000000",
      "eta_dmu_bound": "15098361610813/50000000000000",
      "eta_ddmu_bound": "5284426563784543/2500000000000000",
      "great_circle_second_derivative_bound": "6039344644325193/2500000000000000"
    }
  },
  "input_sha256": {
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/check_final_receipt.py

```python
"""Check every selected displayed outer bound against its exact dyadic endpoints."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,datetime
p=Path(__file__).resolve().parent
physical=p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json';angular=p/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json'
r=json.loads(physical.read_text());a=json.loads(angular.read_text())
def endpoints(d):return F(int(d['lo_num']),2**d['denominator_power_two']),F(int(d['hi_num']),2**d['denominator_power_two'])
claims={'R_current':('181.53871580','181.53873368'),'R_updated':('180.21723578','180.21745610'),'Jnorm':('19.16364653','19.17497249'),'Cnorm':('10.86629599','10.87195897'),'linear_residual_norm':('181.10066210','181.11200594'),'slope_Re_RJ':('-263.16161349','-261.10517178'),'finite_nonlinear_remainder_norm':('2.53149140','2.54305556')}
for name,(lo,hi) in claims.items():
    x,y=endpoints(r[name]);assert F(lo)<x<=y<F(hi),(name,x,y)
for name,bound in [('actual_ratio_upper','0.992721885'),('total_J_point_error','0.001597497'),('total_C_point_error','0.000798749')]:assert endpoints(r[name])[1]<F(bound)
for row,lo,hi,tail in zip(a['records'],['553.5448','261.3989'],['557.6945','263.4737'],['0.000123712','0.000061856']):
    x,y=endpoints(row['actual_H2_norm']);assert F(lo)<x<=y<F(hi)
    cut=next(x for x in row['tails'] if x['global_angular_cutoff']==128)
    assert endpoints(cut['actual_tail_upper'])[1]<F(tail)
assert r['strict_actual_decrease'] and r['strict_first_order_descent']
o=json.loads((p/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json').read_text());assert o['both_intervals_strictly_negative']
files=[p/'SELECTED_FOUNDATION.md',p/'FINAL_DEPARTURE_PROOF.md',p/'MINIMAL_WIDTH4_INPUT.json',physical,angular,p/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json']
receipt={'verdict':'CHECKPOINT','original_target':'UNRESOLVED','completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'no_pending_author_computation':True,'minimal_rerun_complete':True,'all_stated_mathematical_outer_enclosures_unchanged':True,'exact_rational_bound_checks_pass':True,'author_only':'Independent final acceptance and root adjudication are separate.','first_open_arrow':'Uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder throughout a nondegenerate neighborhood.','hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in files}}
(p/'FINAL_RECEIPT.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(json.dumps(receipt,indent=2))

```


# Complete packet component A1/FINAL_RECEIPT.json

```json
{
  "verdict": "CHECKPOINT",
  "original_target": "UNRESOLVED",
  "completed_utc": "2026-09-30T05:40:11.571384+00:00",
  "no_pending_author_computation": true,
  "minimal_rerun_complete": true,
  "all_stated_mathematical_outer_enclosures_unchanged": true,
  "exact_rational_bound_checks_pass": true,
  "author_only": "Independent final acceptance and root adjudication are separate.",
  "first_open_arrow": "Uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder throughout a nondegenerate neighborhood.",
  "hashes": {
    "SELECTED_FOUNDATION.md": "4a2fd4bb9b7fd624a10627e97f1b22a8b39d5d7d38ee9428fa69471b36012b27",
    "FINAL_DEPARTURE_PROOF.md": "1e533f2eecfc3b8505eebe60dbef90a6e2aa075edaf4b5e81133462ecd3b2d50",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382",
    "MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json": "ca6c26b48f51021408964cc91091dc239f601f10bc0e3482d77edbc7c8b125b3",
    "MINIMAL_WIDTH4_ANGULAR_BOUNDS.json": "e00056563e568cea7ce3567383b8a0efc15b26eda51acc1f6e1204fc28c8fde8",
    "MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json": "b3633e9495da5972650c140f6c348f722fc4c2b9c0e0632fa4f8f08c4034dbaa"
  }
}
```


# Complete packet component A2/TRACE_REFINED_P512_00.json

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "REFINED_CERT_INPUTS.json",
  "case": 0,
  "records": [
    {
      "side": "plus",
      "M": 96,
      "K": {
        "lo_num": "80323484063145341688915473514375557641102283146840821280195699178103822664561663627033122253072763070338966358462807482791722564875696721115627128850537264918694",
        "hi_num": "80323484063145341688915473514375557641102283764586726876191553278695689592459280993173403788678913745561873221788871542353446632546302396509150170440963683231213",
        "denominator_power_two": 512,
        "display_lo": 5990799.128600676,
        "display_hi": 5990799.128600676
      },
      "tail_value": {
        "lo_num": "9952788105470511117530095887658345446485309842085182848115302139623369715954507092622415883790609136621681841770524029758831774987906749176563",
        "hi_num": "9952788105470511117530095887658345446485309918629348892824334799699043503708194612818654400928071078861067584720295906003167187479212637272468",
        "denominator_power_two": 512,
        "display_lo": 7.423128491603566e-13,
        "display_hi": 7.423128491603566e-13
      },
      "tail_derivative": {
        "lo_num": "107740353068590492920280077997599826364695834084835259356969304990300066228024104207222312287159599705234937606000461268429319511640517403657612323",
        "hi_num": "107740353068590492920280077997599826364695834913436791671808113397427817219570307854420907983532216295968036757109306081899428114060688114565493716",
        "denominator_power_two": 512,
        "display_lo": 8.035642636853596e-09,
        "display_hi": 8.035642636853596e-09
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "379559526031061130031382847773553619853309225732392951126292349502330949094279757605698075630331350123285053010045193394375047133293610480206521",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 2.8308842729125082e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "864017937883281602555613805744415535721846716987809176767468544481024697201268244358370768166048068548920070144788176073390232702815117725479852790",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 6.44414017860249e-08
      },
      "largest_cell": 0,
      "whole_wall_L2_upper": {
        "lo_num": "856797465979743437911627545410168179186975890917495311255370380551781237315443470899974915497169269360626382175380737510060927504341179632936050",
        "hi_num": "856797465979743437911627545410168179186975892839517638408808983806754258411067704964572553858630322794428276900507757596788765622502933595026715",
        "denominator_power_two": 512,
        "display_lo": 6.390287438905844e-11,
        "display_hi": 6.390287438905844e-11
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "312717223947715570957193897558546802218967751517550000206677818302786344429406215479564132868026739567466169486011374693426420791917334031087786317",
        "hi_num": "312717223947715570957193897558546802218967753915637322084542476020146017475976136568419004080326675495859240298573484371926875185736400251500353128",
        "denominator_power_two": 512,
        "display_lo": 2.3323516087171038e-08,
        "display_hi": 2.3323516087171038e-08
      }
    },
    {
      "side": "minus",
      "M": 96,
      "K": {
        "lo_num": "10424263794555904876961034330447370352420507247505036997753567003048161919577636525152802209105064488537999460714051993341066920106009607802984967022304493888298147",
        "hi_num": "10424263794555904876961034330447370352420507248122782903349310230350433889922008345896218394835628799132177848522816199224795384938640566570792292534833182461991465",
        "denominator_power_two": 512,
        "display_lo": 777477112.5171193,
        "display_hi": 777477112.5171193
      },
      "tail_value": {
        "lo_num": "1291658223156514301319633488155540504468334464465993464687179094852128183668065282660937981433028165765959384403868779925305998668608584727086619",
        "hi_num": "1291658223156514301319633488155540504468334464542537630731856824823796258683543831388524706355100787387171203971098761310170571688024713489614642",
        "denominator_power_two": 512,
        "display_lo": 9.633627136557917e-11,
        "display_hi": 9.633627136557917e-11
      },
      "tail_derivative": {
        "lo_num": "13982384788272575385256649599782033895227501768482160111447954727359266463661616408416462354438448898440191187512508666802855336444640588039959385936",
        "hi_num": "13982384788272575385256649599782033895227501769310761643762454679692569328286316766756692592680588180721469307444854248148497891461680098484148435127",
        "denominator_power_two": 512,
        "display_lo": 1.0428538998568752e-06,
        "display_hi": 1.0428538998568752e-06
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1293353865074080159483577206897173123825940217863911473140453974975100761047943861332348581030968694525505458762680439962503824934710781047937624",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.646273811737229e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13984960564979785153385912744395860864413490218997038759190951387842025310008850046716330182130288131280954832429266309455115609564988799591817245467",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.043046010060174e-06
      },
      "largest_cell": 511,
      "whole_wall_L2_upper": {
        "lo_num": "51815745249660809215252675117096619628252898046512741243796709445345127235187078075440808942754082952686989604052402644040447612921664703131431946",
        "hi_num": "51815745249660809215252675117096619628252898049583243318249169087176578296899177316951489575102456265307457009909660486490694377261378594046522762",
        "denominator_power_two": 512,
        "display_lo": 3.8645948331303885e-09,
        "display_hi": 3.8645948331303885e-09
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "40478836639020835055146126593184145436865337164966257394140866381291493183229973726877251678364216798330284518910021094437094698617946586848655140915",
        "hi_num": "40478836639020835055146126593184145436865337167365048437723337693491495407046502315577855631065319454613735182610751623450491219071138650357952650825",
        "denominator_power_two": 512,
        "display_lo": 3.0190495605640837e-06,
        "display_hi": 3.0190495605640837e-06
      }
    }
  ]
}
```


# Complete packet component A2/TRACE_LARGER_P512_01.json

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "LARGER_CERT_INPUTS.json",
  "case": 1,
  "records": [
    {
      "side": "plus",
      "M": 96,
      "K": {
        "lo_num": "120536905361325296608615236080391513850570378105658497166932400785868475477793194938431026401262845164246602131828653614820748885088188973319606276366714639163259060",
        "hi_num": "120536905361325296608615236080391513850570378106276243072528144013392986838302783358068809483453782887423648971071964965404316675825035727800887841962636831378206758",
        "denominator_power_two": 512,
        "display_lo": 8990053108.69197,
        "display_hi": 8990053108.69197
      },
      "tail_value": {
        "lo_num": "14935585675134689530978858747844351149109347592920969629200558901014933798706711258379639166396358875933507701558095138660648663922096921380527488",
        "hi_num": "14935585675134689530978858747844351149109347592997513795245236631014139294251216262502431645028283981372150230361644697515906063467204192022887930",
        "denominator_power_two": 512,
        "display_lo": 1.1139468698518739e-09,
        "display_hi": 1.1139468698518739e-09
      },
      "tail_derivative": {
        "lo_num": "161679848588429461985636285782379078953558560457311342088900221611901089075828536044996505353264355740391068513323745318164187593908688044932978714677",
        "hi_num": "161679848588429461985636285782379078953558560458139943621214721564532488451597166215340608619094749567493722265126284085566471123612980693532336521075",
        "denominator_power_two": 512,
        "display_lo": 1.2058634001413657e-05,
        "display_hi": 1.2058634001413657e-05
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "17102564036907596452742262881067896636591621471938439277621969210445109575505307349865030388715724837690544475533013617352591021591228284184485789",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.2755674996442776e-09
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "166581295521659856475047412113902327707449076292737885909314710081227329478431864251803150700037943792616440715668913033626706854100806947669958914340",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.2424200614452944e-05
      },
      "largest_cell": 0,
      "whole_wall_L2_upper": {
        "lo_num": "599799452268272066173382569716403668606803996060701748473059012474251182437411033620227338869269630168251287938244306238396423491484007630724942114",
        "hi_num": "599799452268272066173382569716403668606803996063772186177144011775946996154385758997967700955016052631394845174274900194551422999565194459692457870",
        "denominator_power_two": 512,
        "display_lo": 4.4735086854040276e-08,
        "display_hi": 4.4735086854040276e-08
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "468064430754398657958044384564427798594809040210710673992912522788333942934220986437873949871221579921128705079476713822126085420352677585113835106373",
        "hi_num": "468064430754398657958044384564427798594809040213109465023605740122774162484567136554593551152708100048444552969222588064192706224148470149107764085005",
        "denominator_power_two": 512,
        "display_lo": 3.49098400872157e-05,
        "display_hi": 3.49098400872157e-05
      }
    },
    {
      "side": "minus",
      "M": 96,
      "K": {
        "lo_num": "9958119153436403703700892528307930546451512109572310478347731744118616170263024737358421301066200641165403906179256761016390655163185070643926830228587355990463326",
        "hi_num": "9958119153436403703700892528307930546451512110190056383943474971420668389158858451105253007446565169945320856079816854172762942506987722524122171448302068755246678",
        "denominator_power_two": 512,
        "display_lo": 742710456.8821965,
        "display_hi": 742710456.8821965
      },
      "tail_value": {
        "lo_num": "1233898790860029847175916380774919927312469270841967050792151636551687042822688905765026756942461052045255463854466429027525643896875290568044164",
        "hi_num": "1233898790860029847175916380774919927312469270918511216836829366523327888695548957105972327507782727905083801762721172000563591483918024211958485",
        "denominator_power_two": 512,
        "display_lo": 9.202837610050046e-11,
        "display_hi": 9.202837610050046e-11
      },
      "tail_derivative": {
        "lo_num": "13357130682315660242800319952800047487432810209617270748689440344477233908133153503321523933438846954254468289862292589427111884561374574012016374595",
        "hi_num": "13357130682315660242800319952800047487432810210445872281003940296810242013399131110523165584175677712819375737481708504216386672612196028955052298960",
        "denominator_power_two": 512,
        "display_lo": 9.96220318198789e-07,
        "display_hi": 9.96220318198789e-07
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1235359577190567778599205606931002698879008004185732242274808160935424146320210270025953757962034570520105322042361370526194023567993121281394548",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.213732652238677e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13359107908304486456838899158239571068767606077864872758850366245566393858813920680509302740909705785878128123878649344763378779370874724859041699729",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.963677864500616e-07
      },
      "largest_cell": 511,
      "whole_wall_L2_upper": {
        "lo_num": "49498671021274269127611515232647952845158643738172699564043458403041286333510202715880502094103582659669926571633015997626536732570046243445199904",
        "hi_num": "49498671021274269127611515232647952845158643741243201641723078329263339704813399159820892040881336032887352507604407289635239669093890645147261184",
        "denominator_power_two": 512,
        "display_lo": 3.6917795421824923e-09,
        "display_hi": 3.6917795421824923e-09
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "38668734082155996193920154508063716208848616386718765637573511312970714651888586802506958120155126610577112836903166990704696505444947700167105573411",
        "hi_num": "38668734082155996193920154508063716208848616389117556681156265745875723999715703969547265496683695631950421726754518564624264453359953131883337218932",
        "denominator_power_two": 512,
        "display_lo": 2.884045944288937e-06,
        "display_hi": 2.884045944288937e-06
      }
    }
  ]
}
```
