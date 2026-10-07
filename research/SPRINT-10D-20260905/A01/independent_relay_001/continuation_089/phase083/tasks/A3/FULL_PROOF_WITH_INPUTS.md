# C089 A3 complete selected proof packet

This is a complete scoped author candidate, not an original-problem proof. It contains all numerical inputs, certificate source and actual exact output. Final verification/root acceptance remain separate.


# Packet component: STATEMENT.md

SHA256: a1db5b72ca58ef369812729a5c5880fa28c1c4e39e5e7f9baa6eaae1f0aa67ee

# C089 A3 exact selected statement

Scope: one actual nonspherical physical pair; all real smooth complete-wall linear controls. AUTHOR_RESEARCH pending independent acceptance. This is not either alternative of the original unrestricted problem.

Fix the ORIGINAL k>0,d and coefficient-one p=exp(ik x.d). Choose Oe3=d and y=k O^T x. Let D+ and D- be the two radial solids with normalized centers ±2e3 and degree8 Bernstein radii given EXACTLY in PROOF.md §1 and ADJOINT_PROBE.json. They are bounded smooth distinct obstacles with connected exteriors; their complete walls and both physical solutions are retained.

Use s(rtheta)=exp(ikr)f(theta)/(4pi r)+O(r^-2), R=f+−f-, and q_j=partial_nu(p+s_j) on each entire physical wall. For EVERY pair of real C-infinity normal velocities h+,h- on these complete walls, without zonal, bandwidth, Bernstein or finite-parameter restrictions, let J h=F+(−h+q+)−F-(−h-q-), using each full exterior Dirichlet-to-far-field map. Set H=max_j||h_j||_infinity in physical length units.

Then, whenever 190/k−150H≥0,

    ||R+Jh||_L2(S2) > (1000/1001)(190/k−150H).

In particular exact complete-data linear cancellation Jh=−R requires

    H > 19/15/k.

At H≤1/(2k), the full L2 residual is strictly larger than 115000/1001/k.

The proof uses the explicit nonzero global degree24 observation polynomial w whose exact rational coefficients are in ADJOINT_PROBE.json. It establishes Re<R,w>>190/k, ||w||_2<1001/1000, and the sum of the L1 norms of the COMPLETE real physical adjoint wall densities <150. No finite input-control matrix or sampled boundary residual is a premise.

This statement neither prohibits smaller inexact corrections nor supplies a nonlinear remainder bound, an iteration, a same-data pair or original-class uniqueness. It does not assert that the full normal budget is feasible inside the finite discovery box. It concerns the actual Euler derivative at this fixed non-diagonal pair. Approximate, higher-order, non-Lipschitz and isolated-root possibilities remain open.


# Packet component: PROOF.md

SHA256: bc8d37565d78dea79e2d8f5e0fe1b974e2f6a35f450a92294e6b527c0b26bc93

# C089 A3: a complete real-wall witness at the nonspherical second endpoint

AUTHOR_RESEARCH. This standalone scoped candidate has a completed exact integer certificate and is pending final independent verification and root acceptance. It is not original-class uniqueness or a same-data pair. RH_MODE=RETHLAS_ONLY; visibility HISTORY_AWARE_WITH_EXACT_DEPENDENCIES.

## 1. Exact geometry and field normalization

Normalize auxiliary coordinates by y=k O^T x, Oe3=d. The original incident field is exactly exp(iy3), with coefficient one. Use the complete radial solids about c+=2e3 and c-=−2e3, with r=6+sum_{j=0}^8 beta_j binom(8,j)t^j(1−t)^(8−j), t=(1+mu)/2, mu=omega3. The exact finite-decimal coefficients are:

plus = [−0.03787222063511271, 0.8769244502230195, −0.2, −0.2, −0.2, −0.2, −0.2, −0.2, −0.2];

minus = [−0.2, 0.6123484839476737, −0.2, −0.2, −0.2, −0.2, −0.2, 1.6397690588037537, 1.8].

These are nondegenerate finite nonspherical obstacles. Their boundaries are real analytic, their exteriors connected, 29/5≤r≤39/5, |grad_S r|≤8. Their centers are retained separately. Each contains its own exclusive B_(1/4)(±7.5e3) with clearance≥1/20 and excludes the other's exclusive ball with clearance≥29/20; hence distinctness has a fixed physical margin. The selected family is only a laboratory inside the unrestricted original problem.

Let U_j=p+s_j be the actual physical solution and q_j=partial_nu U_j on its complete boundary Gamma_j. The scattered far field is normalized by s(rtheta)=exp(ir)f(theta)/(4pi r)+O(r^-2). Set R=f_+−f_−. For every pair of real C-infinity normal velocities h_j on the complete walls, let J h=F_+(−h_+q_+)−F_−(−h_-q_-), where F_j is the complete exterior outgoing Dirichlet-to-far-field map. No restriction to zonal, Bernstein, finite-bandwidth or analytic h is made in the linear statement.

This response is the actual Euler shape derivative. Extend h nu to a smooth compactly supported ambient vector field and use its small-time flow. Pullback to a fixed exterior makes the variational coefficients and boundary operators differentiable; invertibility of the complete exterior problem gives differentiability of the solution by a norm-small inverse perturbation. Differentiating U_t(x+t h nu+o(t))=0 gives the complete trace v=−h partial_nu U. The incidence derivative is zero and the scattered derivative is outgoing. Exterior uniqueness identifies its full far field with F(−hq). This local derivative identification does not assert a finite step of size h or a uniform nonlinear remainder over an amplitude ball.

## 2. Exact reciprocal real adjoint

Fix any w in L2(S2;C). It is an observation functional, not a replacement of the physical incidence. Define the entire Herglotz testing wave

    H_w(y)=integral_S2 exp(−i theta.y) conjugate(w(theta)) dtheta.

For each actual obstacle let V_j=H_w+z_j have zero complete boundary and outgoing z_j, and put t_j=partial_nu V_j. For an outgoing field v with complete trace g, Green representation gives

    f_v(theta)=integral_Gamma [g partial_nu exp(−i theta.y)−partial_nu v exp(−i theta.y)].

The bilinear outgoing Green identity between v and z_j has zero infinity term. Since z_j=−H_w on the complete wall, it gives integral(g partial_nu z_j+partial_nu v H_w)=0. Integration against conjugate(w) therefore proves exactly

    <F_j g,w> = integral_Gamma_j g t_j.

Here the complex inner product is linear in its first variable. Taking the real part and inserting the physical traces −h_j q_j proves

    Re<Jh,w> = −integral_Gamma+ h_+ Re(q_+t_+)
                +integral_Gamma- h_- Re(q_-t_-).                 (2.1)

All physical responses, both complete walls and the fixed original incidence remain. No normal trace is divided by, and its zeros cause no exception. Herglotz existence can equally be obtained by superposing the standard complete Dirichlet problems; it does not assert that H_w is a measured incidence.

The exterior Dirichlet problems used here require no exclusion of interior eigenvalues. With the outgoing fundamental solution exp(i|x−y|)/(4pi|x−y|), represent the outgoing correction by (D−iS)phi. Its exterior trace operator 1/2+K−iS is Fredholm of index zero on a smooth compact wall. A homogeneous nullvector has zero exterior field by Rellich and connected-exterior uniqueness. The interior jump field has trace −phi and satisfies partial_nu u−iu=0; the imaginary interior Green identity forces its boundary trace to vanish, and then its zero Cauchy data force the interior field to vanish. Thus phi=0 and the operator is invertible. Smooth boundary data give the smooth traces used here. This construction applies separately to each complete wall and to the smooth Herglotz boundary value.

Consequently if A≤Re<R,w>, B≥sum_j||Re(q_jt_j)||_L1 with B≥0, and N≥||w||_2 with N>0, then every real smooth complete-wall h with H=max_j||h_j||_infinity obeys

    ||R+Jh||_2 ≥ (A−BH)/N, whenever A−BH≥0.             (2.2)

When A>0 and B>0, exact cancellation requires H≥A/B. If B=0 and A>0, (2.1) excludes exact cancellation for any finite H without division; the case w=0 supplies no positive A. This is an amplitude-cost statement, not nonmembership of −R in the full unbounded range. No finite-dimensional input truncation enters (2.1) or (2.2).

Literature context only: Harbrecht–Hohage, *Fast Methods for Three-dimensional Inverse Obstacle Scattering Problems*, Theorem 3 and its entire Section 5 proof, https://num.math.uni-goettingen.de/hohage/obstacle3D.pdf, paper_id=Harbrecht_Hohage_2007, theorem_id=Theorem_3, arXiv_id=not supplied. Their source uses FF1 and a 1/(4pi) Herglotz factor and assumes simply connected exterior, which holds for these radial solids. Their statement characterizes the adjoint of the Dirichlet-to-far-field map by the reciprocal Herglotz total-field normal derivative, and the real shape adjoint by multiplication with the physical normal derivative and taking a real part. Our signed identity above is proved directly to avoid a normalization or conjugation import. No external inverse theorem is used.

## 3. Complete physical error bounds

On every current wall, R0=8 bounds distance from its own center, a0=29/10 bounds its radial support function below, and area A_G<512pi. For an outgoing field e with boundary value b, the exterior Morawetz multiplier gives

    ||partial_nu e||_2 ≤ 8||grad_Gamma b||_2+7||b||_2.    (3.1)

For completeness the vector field is

    Q=2Re[((y−c).grad(conj e)+conj e+i|y−c|conj e)grad e]
       −(y−c)(|grad e|²−|e|²).

Its divergence is |e_r−ie|²+|grad_tan^r e|²≥0, and its integral on a large sphere tends to zero by the outgoing expansion. On the obstacle wall decompose grad e into partial_nu e and grad_Gamma b. With H0²=integral((y−c).nu)|partial_nu e|², G=||grad_Gamma b|| and B0=[R0 G+(1+R0)||b||]/sqrt(a0), the boundary inequality is H0²≤R0G²+2B0H0. The positive root and H0≥sqrt(a0)||partial_nu e|| yield C1=2R0/a0+sqrt(R0/a0)<8 and C0=2(1+R0)/a0<7. These explicit inequalities reconstruct the needed A1 §3 dependency; no old verdict is a premise.

Let P_j=p+s_j^a and W_j=H_w+z_j^a be the frozen complete trial total fields; their outgoing additions have their sole singularity at c_j inside the actual obstacle. Their exact decimal-rational outgoing coefficients appear in ADJOINT_PROBE.json. They are legitimate full-exterior trial fields, despite their nonzero boundary residuals. Write e_j=P_j|Gamma, a_j=W_j|Gamma, q_j^a=partial_nu P_j and t_j^a=partial_nu W_j. If the continuous certificate gives sup|e_j|≤e0, sup|d_mu e_j|≤e1, and analogous a0,a1, then the radial metric and (3.1) give

    eps_q ≤ sqrt(512pi)[(40/29)e1+7e0],
    eps_t ≤ sqrt(512pi)[(40/29)a1+7a0].                 (3.2)

These bound the actual physical normal errors in L2, including all omitted modes. The gradient norm estimate is ||grad_Gamma e||≤sqrt(512pi)(5/29)sup|d_mu e|. It is a complete continuous boundary estimate, not a sample holdout.

Hence the full-wall density error is bounded, with the product term retained, by

    ||Re(q_jt_j)−Re(q_j^at_j^a)||_L1
       ≤ eps_q||t_j^a||_2+eps_t||q_j^a||_2+eps_q eps_t. (3.3)

The actual numerator can be bound more sharply than a generic far-field norm error. The outgoing physical-to-trial difference has trace −e_j, so §2 gives

    |<f_j−f_j^a,w>|≤sqrt(512pi)e0(||t_j^a||_2+eps_t).  (3.4)

Equations (3.2)–(3.4) are the exact bridge from finite outgoing trial functions to the full physical adjoint. There is no approximate physical load substituted silently.

## 4. Exact witness, continuous integrals, and all tails

The witness is the finite GLOBAL polynomial w(theta)=sum_{n=0}^{24} w_n P_n(theta3), with every decimal string in ADJOINT_PROBE.json interpreted as an exact rational. Its numerical selection as an approximation to R/||R|| is not a premise. It need not have norm exactly one: the program evaluates ||w||²=4pi sum|w_n|²/(2n+1) outward. The carrying inputs are this complete coefficient array, the two exact geometries, the two primal outgoing arrays and the two adjoint outgoing arrays. A hash without those arrays is not a mathematical definition.

Let H_n be the spherical outgoing Hankel function. The finite outgoing fields are sum c_n H_n(r)/H_n(6)P_n(mu), n≤72. Their radial recurrence is H_0=−i exp(ir)/r, H_1=−exp(ir)(1+i/r)/r, H_(n+1)=(2n+1)H_n/r−H_(n−1). It has the exact terminating inverse-power formula

    H_n(r)=exp(ir)sum_{m=0}^n i^(m−n−1)(n+m)!/[2^m m!(n−m)! r^(m+1)].

The regular J_n=Re H_n on the real axis has the entire series

    J_n(r)=r^n/(2n+1)!! sum_{m≥0} (−r²)^m/
       [2^m m! product_{j=1}^m(2n+2j+1)].

The positive identity is

    |H_n(r)|²=r^-2 sum_{m=0}^n
      (2m)!(n+m)!/[2^(2m)(m!)²(n−m)!] r^(-2m).

To verify it without a special-function oracle, put M=r²|H_n|² and L=n(n+1). The radial ODE gives M'''+4(1−L/r²)M'+4LM/r³=0. The finite expression for H_n makes M an even inverse-power polynomial with constant coefficient1; its coefficients obey c_(m+1)=(2m+1)(n−m)(n+m+1)c_m/[2(m+1)], which is exactly the displayed factorial expression. Its first and last terms imply |1/H_n(6)|≤min(6,6^(n+1)/(2n−1)!!). These formulas justify the explicit finite majorants implemented in interval_primitives.py and adjoint_certificate.py; no numerical special-function call is a premise.

At center c_j, expand exp(−ic_j t) conjugate(w(t)) in Legendre coefficients b_n. Then exactly

    H_w(c_j+r omega)=4pi sum_{n≥0}(−i)^n b_n J_n(r)P_n(mu).

The program encloses b_0,...,b_60 by integrating the degree110 exponential Taylor polynomial times exact Legendre polynomials and the exact conjugate polynomial w. The remainder is bounded by 9·2^111/111! times W=sum|Re w_n|+|Im w_n|, multiplied by 2n+1 for each b_n. Polynomial integration uses integral_-1^1 t^(2m)=2/(2m+1), so neither quadrature convergence nor floating arithmetic is a premise. For n>60, |b_n|≤(2n+1)W. The regular-wave bound

    |J_n(r)|≤|r|^n/(2n+1)!! exp(|r|²/[2(2n+3)])

and J_n'=nJ_n/r−J_(n+1) give the complete value, radial derivative and composed mu-derivative tails added explicitly in the certificate. For the real wall |r|≤8, |r'|≤8 and |P_n'|≤n(n+1)/2. After n=61 the ratio of the radial majorants is bounded geometrically; the program's factors of two dominate the additional polynomial derivative weights. No regular-wave cutoff is interpreted as the actual Herglotz field.

All meridian integrals cover both poles and all azimuths. Split [-1,1] into 512 rational cells of halfwidth 1/512, evaluate Taylor jets of order20 at their rational centers with outward dyadic denominator 2^256, and add complex Cauchy remainders on radius rho=1/64. In that tube |r|>28/5, |r|<8, |P_n(z)|≤(5/4)^n. For the last bound the tube lies inside the Bernstein ellipse with parameter5/4: its minimum support-function excess over the segment [-1,1] is 1/40>1/64; the Legendre Laplace integral then gives |P_n|≤(5/4)^n. The Bernstein derivative bound gives |r(z)−r(mu0)|≤8rho(1+2rho)^7<1/6; |z|≤65/64; the square-root chart satisfies |sqrt(1−z²)|≤33/32 and |sqrt(1−z²)−sqrt(1−mu0²)|≤3/16. The chart need not be analytic at the poles: the axisymmetric Herglotz function is analytic in (r,mu) by its regular series, and the chart is used solely for its modulus bound. Therefore the sum of absolute imaginary Cartesian coordinates of y(z) is <2.

Here is an explicitly branch-free analyticity proof at both poles. Write Y=y3 and T=y.y. Define the solid zonal polynomial Z_n(Y,T)=rho^n P_n(Y/rho), where rho²=T. This is a genuine polynomial, defined without rho by Z_0=1, Z_1=Y and Z_(n+1)=[(2n+1)Y Z_n−n T Z_(n−1)]/(n+1). The regular quotient A_n(T)=J_n(rho)/rho^n is an entire power series in T by the displayed regular series. Therefore each GLOBAL Herglotz term J_n(rho)P_n(Y/rho)=Z_n(Y,T)A_n(T) is entire in (Y,T). For the composed wall, Y=c+r(z)z and T=c²+r(z)²+2cr(z)z are polynomials in z; the finite global sum defining H_w is consequently analytic across z=±1. Its radial derivative is analytic by the same formulas. The finite LOCAL regular sum used by the code is analytic directly because J_n(r(z)) and P_n(z) are analytic; the full local series also converges locally uniformly by its factorial tail. Thus the square roots in the preceding modulus estimate select values only, and never supply the Cauchy analyticity premise.

The pointwise modulus estimate yields |H_w(y(z))|≤4pi W exp(2)<32pi W. The omitted LOCAL regular tail on this tube is at most 8pi W sum_{n≥61}10^n/(2n−1)!!<4pi W: the first term is tiny and subsequent ratio≤10/123. Thus the FINITE regular sum used by jet_regular is bounded by Ki=36pi W on the entire Cauchy circle. Its radial derivative has complete-field bound <96pi W because |omega(z)|<3; the omitted radial tail is <4pi W, hence the finite radial sum is <100pi W<3Ki. This explicitly includes the complex-tube truncation issue; real-axis tails alone would not justify these Cauchy bounds.

The finite outgoing part has a termwise majorant from the displayed inverse powers, |exp(ir)|<2, |P_n|≤(5/4)^n and |1/H_n(6)|. Radial differentiation multiplies each term's majorant by 1+5(m+1)/28. If K is the resulting total bound, the value remainder is K(1/8)^21/(1−1/8); the differentiated jet remainder is 64K(1/8)^20[21−20/8]/(1−1/8)^2. Exact local regular tail bounds are added to the source values and derivatives.

For q^a the code does not assume the trial trace vanishes. If F(mu)=P(r(mu),mu), v_r=partial_r P and s=sqrt(r²+(1−mu²)r'²), then

    partial_nu P=(s/r)v_r−[(1−mu²)r'/(rs)]F'(mu).       (4.1)

The same formula is used for W. This retains the tangential residual. Each complete cell encloses q^a,t^a, the density |Re(q^at^a)|, their squared norms and area element r s. Upper cell integrals are multiplied by the exact cell length and 2pi. Thus the L1 bound covers every wall point and all real controls, not only the chosen quadrature or optimizer basis.

The exact trial far-field pairing is computed independently by finite polynomial integration with the full translation phases exp[ic_j(1−mu)], including their Taylor remainders. Pi is enclosed by the Machin arctangent formula with alternating-series error. Every carrying arithmetic operation is integer/Fraction outward arithmetic. The executed decimal_binding_check.py compares all696 source decimal tokens against a Fraction JSON decoder and proves that Fraction(str(parsed_value)), as used in the certificate, equals every original exact decimal token. TAIL_INEQUALITIES.json independently checks the displayed rational tail and complex-tube inequalities. Floating enclosure values in JSON are display values only; exact integer numerators and denominator 2^256 carry the enclosures.

Output semantics are one-sided where stated: the raw `density_L1_sum` is the interval-arithmetic expression "trial density integral plus nonnegative error budget", and only its upper endpoint bounds the actual density L1 sum. Its lower endpoint is not claimed as an actual-density lower bound. FINAL_BOUNDS.json forms an actual lower endpoint by subtracting the product-error upper endpoints from the trial-integral lower endpoints. The raw budget entries enclose a computed lower-bound expression; they are not upper bounds on the actual residual norm. No carrying conclusion uses the invalid interpretation.

## 5. Nonlinear scope and hostile tests

The estimate (2.2) is linear at one actual nonspherical pair. It does not forbid inexact corrections, many small steps, large velocities, an isolated root, higher-order or non-Lipschitz mechanisms. A uniform bound ||nonlinear remainder||≤K H² cannot be assumed for H=max||h||_infinity over all smooth walls: the shape Hessian contains the order-one exterior Dirichlet-to-Neumann operator on hq, so rapidly oscillating h require derivative control. Any future nonlinear bound must specify a stronger norm X and an actual valid neighborhood.

Direct numerical hostile checks in adjoint_probe.py compare (2.1) with independently solved radial constant responses on each complete wall. Both signs, global phase factors, conjugation and 4pi normalization agree to approximately 10^-13; these checks diagnose implementation but are not the proof. The exact certificate must pass independently. Neither a common translation gauge nor a finite matrix cokernel is counted as a new obstruction. The current coefficients lie on several old optimizer box faces, so no feasible direction is asserted merely from an unconstrained Jacobian.

A separate tested nonlinear repair uses the SAME fixed original-plane and Herglotz trial fields on perturbed radial walls, where these finite trials remain defined away from their own interior centers. Exact reciprocity gives <f_new−f_trial,w>=−integral_Gamma_new P_trial partial_nu V_w,new. Substituting the complete adjoint correction yields the rigorous sufficient estimate

    |<f_new−f_trial,w>|
      ≤ ||P_trial||_Gamma_new [||partial_nu W_trial||_Gamma_new
          +8||grad_Gamma_new W_trial||+7||W_trial||].    (5.1)

It does not continue a true field through its material wall. It may certify a finite radial neighborhood once all norms on every moved wall are bounded. The current nonlinear_tube_probe.py is explicitly UNVALIDATED sampling and not such a bound. Even a later finite neighborhood exclusion would remain scoped and would not solve the original uniqueness problem.

## 6. Statement and exact original scaling

The actual 1630-second integer execution completed and is preserved in ADJOINT_CERTIFICATE.json with raw log. Its exact lower numerator is

    22049505717987824330527308342104797529160509773159887916148349377082724735796514 / 2^256

and its complete density upper bound is

    16963685454190385191429697726610620936539370554976370246802223718932086502649916 / 2^256.

The exact witness-norm upper endpoint is

    115792089237316196540199994062290175698737426127889579280033825593417318050511 / 2^256.

These give Re<R,w>>190, sum||Re(q_jt_j)||_L1<150 and ||w||_2<1001/1000. The nonzero density-product errors were included: on the plus wall they are <0.070086 with primal/adjoint L2 normal errors <0.002649 and <0.002354; on the minus wall they are <0.069625 with errors <0.002176 and <0.002105. These decimal upper figures are only readable relaxations of the exact integers in the raw certificate. The actual numerator error from both PDE corrections is <0.000027. No numerical PDE inverse is assumed.

Therefore the selected carrying statement is (2.2) with the exact convenient constants A=190, B=150, N=1001/1000 at the exact walls above, for ALL pairs of real C-infinity normal controls on their COMPLETE walls. In particular at normalized H≤1/2,

    ||R+Jh||_2 > 115000/1001,

and exact complete linear cancellation requires H>19/15. The sharper ratio of the raw certified endpoints is approximately1.299806, while the floating exploratory ratio1.465940 is not claimed as a certified threshold.

Returning to fixed original k,d, choose the rotated same w. The actual numerator is A/k, the density L1 bound remains B because two normal derivatives contribute k² and surface measure contributes k^-2, and the physical normal budget is H_phys. Hence

    ||R_original+J_original h||_2 ≥ (A/k−B H_phys)/N.

The strict bounds actually executed imply an exact first-order cancellation requires H_phys>19/(15k), and H_phys≤1/(2k) implies ||R_original+J_original h||_2>115000/(1001k). This preserves the coefficient-one original plane and full data. It is not a restriction or resolution of either alternative in the original complete theorem.

## 7. Reproduction and first open arrow

Run adjoint_probe.py to reproduce the explicitly unvalidated selection and checks. The carrying ADJOINT_PROBE.json is frozen with SHA256 c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043. Run adjoint_certificate.py with the installed interpreter, retaining raw logs and exact integer JSON; then run tail_inequalities.py, decimal_binding_check.py and freeze_bounds.py. Complete proof includes this text, all certificate source files and all frozen arrays; no verifier label or unavailable source is a premise. The completed raw certificate SHA256 is b32471096d4e8005852e5a0eccb2021aa484488ba169f458241cde552ff1d0e1. The nonlinear and azimuthal hostile tests are separately labeled and are not dependencies of this linear theorem.

First open physical arrow after a successful scoped linear certificate: realize further nondegenerate actual residual-reducing corrections with a uniform stronger-norm cost and nonlinear remainder, or close a rigorously different physical mechanism. The original arbitrary-smooth-obstacle fixed-plane problem remains UNRESOLVED.


# Packet component: ADJOINT_PROBE.json

SHA256: c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043


```json
{
  "status": "UNVALIDATED",
  "M": 72,
  "Q": 240,
  "NW": 24,
  "w_coefficients": [
    [
      -0.04673808847149277,
      0.0379392677568404
    ],
    [
      0.05467923750691232,
      -0.1167638911055579
    ],
    [
      0.07263888039018432,
      0.043901623375527
    ],
    [
      0.0848557388739996,
      0.19629166285956148
    ],
    [
      -0.38202059569934455,
      0.17579478318495192
    ],
    [
      -0.27028797621082346,
      -0.40880470065922186
    ],
    [
      0.25263109921831545,
      -0.3233327813038509
    ],
    [
      0.2860480412074201,
      0.0650432391491622
    ],
    [
      0.08089713984047252,
      0.16416899945568691
    ],
    [
      -0.018549738004191758,
      0.07060242934749904
    ],
    [
      -0.01681421921336628,
      0.004039913537912704
    ],
    [
      -0.002818533454814423,
      -0.005690915226602329
    ],
    [
      0.0005867223956437439,
      -0.0016837291515398151
    ],
    [
      0.00030505597097168444,
      -4.4913595417871917e-05
    ],
    [
      3.603787421192103e-05,
      6.840210630217191e-05
    ],
    [
      -6.348407088048931e-06,
      1.4467963817166255e-05
    ],
    [
      -2.625753687701559e-06,
      8.166947749825587e-08
    ],
    [
      -2.2193528092321431e-07,
      -4.4029425323680156e-07
    ],
    [
      4.392753594701369e-08,
      -6.566954386841544e-08
    ],
    [
      1.1531487436254716e-08,
      1.7719171875143042e-09
    ],
    [
      5.241667958940023e-10,
      1.60189280975536e-09
    ],
    [
      -1.5708870838454277e-10,
      1.619820909581115e-10
    ],
    [
      -2.790208560587835e-11,
      -8.555589703059601e-12
    ],
    [
      -6.39678684253697e-13,
      -3.585561339301779e-12
    ],
    [
      3.4806372642351115e-13,
      -2.5859144044710395e-13
    ]
  ],
  "residual_norm": 190.42327482006064,
  "w_norm": 1.0,
  "real_pairing": 190.4232748200606,
  "shapes": [
    {
      "side": "plus",
      "center_z": 2.0,
      "beta": [
        -0.03787222063511271,
        0.8769244502230195,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2
      ],
      "forward_coefficients": [
        [
          -0.0074953015105317,
          -0.01811034531133624
        ],
        [
          0.14268393778193872,
          0.5190168147322086
        ],
        [
          -0.34208360208998057,
          0.061572673369938366
        ],
        [
          0.045287812872003355,
          0.8109717919642947
        ],
        [
          -1.6535891532110583,
          0.1175950134059757
        ],
        [
          -0.17166086956850002,
          -1.749542619027639
        ],
        [
          1.3758724963122715,
          -0.031604891949717044
        ],
        [
          -0.19089330822595083,
          0.7872718304553757
        ],
        [
          -0.2688667577420021,
          -0.24876689636557114
        ],
        [
          0.15724312538970575,
          0.008213713337993282
        ],
        [
          -0.08759482514081032,
          0.04430420530975784
        ],
        [
          0.02817249707225434,
          -0.06686309342928878
        ],
        [
          0.01772769349487697,
          0.045980181843980526
        ],
        [
          -0.02769808310252323,
          -0.013688898976229928
        ],
        [
          0.01848716960203285,
          -0.0048779389512205095
        ],
        [
          -0.0070377508410466635,
          0.010022263845150743
        ],
        [
          -0.0005990517940425822,
          -0.008048807618556746
        ],
        [
          0.0036251579937330936,
          0.003873651846591003
        ],
        [
          -0.00340171050228574,
          -0.00046832933139059825
        ],
        [
          0.001885306120197672,
          -0.0011658013085570286
        ],
        [
          -0.0004665103924414488,
          0.0013715064520522086
        ],
        [
          -0.00032489451496529734,
          -0.0008976240650891462
        ],
        [
          0.0005301481223004412,
          0.0003318453081474244
        ],
        [
          -0.0004038579733735681,
          4.356697193435409e-05
        ],
        [
          0.0001874728234911282,
          -0.0001863636808740062
        ],
        [
          -1.980540681473743e-05,
          0.00017269767168781995
        ],
        [
          -5.9928405672477076e-05,
          -9.792377998378285e-05
        ],
        [
          7.03497841350721e-05,
          2.694678647890042e-05
        ],
        [
          -4.70005550910773e-05,
          1.4200466198159622e-05
        ],
        [
          1.8423850930220217e-05,
          -2.6287670371852604e-05
        ],
        [
          1.1263448951042327e-06,
          2.1147328931136536e-05
        ],
        [
          -9.113597898727333e-06,
          -1.0635195903246696e-05
        ],
        [
          8.997649471796887e-06,
          1.938925050278008e-06
        ],
        [
          -5.438593795764225e-06,
          2.5733010597442757e-06
        ],
        [
          1.7835574143787208e-06,
          -3.5218899355375975e-06
        ],
        [
          4.9078654762351e-07,
          2.5640615751685267e-06
        ],
        [
          -1.2858059949019454e-06,
          -1.1551680755110905e-06
        ],
        [
          1.1332270869005131e-06,
          9.750663410068318e-08
        ],
        [
          -6.295753977427722e-07,
          3.989690020579868e-07
        ],
        [
          1.6826436888194298e-07,
          -4.6068278865646316e-07
        ],
        [
          9.693324031104255e-08,
          3.1016140952734444e-07
        ],
        [
          -1.7501627329550912e-07,
          -1.2550540980408214e-07
        ],
        [
          1.4185472834014775e-07,
          -3.0073265750910063e-09
        ],
        [
          -7.306989835363449e-08,
          5.7810143945530004e-08
        ],
        [
          1.514087153203792e-08,
          -5.9560293851105716e-08
        ],
        [
          1.5902656478715404e-08,
          3.755445845944537e-08
        ],
        [
          -2.3376152338775214e-08,
          -1.3614978270625102e-08
        ],
        [
          1.7725746874063133e-08,
          -2.0276341922969914e-09
        ],
        [
          -8.506351826377167e-09,
          8.087217083377086e-09
        ],
        [
          1.2405403192452958e-09,
          -7.657210858906492e-09
        ],
        [
          2.4081278055376695e-09,
          4.557575359026693e-09
        ],
        [
          -3.0898078563765693e-09,
          -1.4701520858626586e-09
        ],
        [
          2.2157039637445155e-09,
          -4.3923059515681236e-10
        ],
        [
          -9.927958933270559e-10,
          1.1088017398367003e-09
        ],
        [
          8.085099292298207e-11,
          -9.819773202679416e-10
        ],
        [
          3.4948679936958266e-10,
          5.545513571165188e-10
        ],
        [
          -4.05939687020962e-10,
          -1.5729656405568057e-10
        ],
        [
          2.7715976380305186e-10,
          -7.641832353013262e-11
        ],
        [
          -1.1585640287155277e-10,
          1.5005207735270143e-10
        ],
        [
          1.288375155622929e-12,
          -1.2565631491885499e-10
        ],
        [
          4.9414792768828114e-11,
          6.750278361295634e-11
        ],
        [
          -5.2866069714893946e-11,
          -1.6554345175037742e-11
        ],
        [
          3.426271859784449e-11,
          -1.1939635006405232e-11
        ],
        [
          -1.3089621037218169e-11,
          1.9805045557099024e-11
        ],
        [
          -1.058444246202435e-12,
          -1.5699294659095862e-11
        ],
        [
          6.636937158386995e-12,
          8.000457669058956e-12
        ],
        [
          -6.310819915584934e-12,
          -1.749420718914734e-12
        ],
        [
          3.6185135438277775e-12,
          -1.4461339156047247e-12
        ],
        [
          -1.0858855589595292e-12,
          2.129284610412696e-12
        ],
        [
          -2.69931735712362e-13,
          -1.5599430788464053e-12
        ],
        [
          5.609941788426992e-13,
          7.739925538411728e-13
        ],
        [
          -3.4984239453978095e-13,
          -2.550929870696112e-13
        ],
        [
          1.0647920804244791e-13,
          4.359185085462999e-14
        ]
      ],
      "adjoint_coefficients": [
        [
          -0.003964109766770046,
          0.0026181352320557095
        ],
        [
          0.17725895630939434,
          0.11665929348418257
        ],
        [
          -0.11844276061875882,
          0.031073502108830305
        ],
        [
          -0.09138922495726337,
          0.13164597953544374
        ],
        [
          0.3526173682658486,
          -0.059972824135123684
        ],
        [
          -0.7326877513780014,
          -0.14602369645659122
        ],
        [
          0.6450150633902471,
          0.22084233091977998
        ],
        [
          -0.3477616007987106,
          -0.19187544186905192
        ],
        [
          0.09940770526639829,
          0.13896229333444166
        ],
        [
          0.03057959892782629,
          -0.07250728577451607
        ],
        [
          -0.07497992442152512,
          0.018596070341932627
        ],
        [
          0.06834888865324512,
          0.01428540103793725
        ],
        [
          -0.04011180198762991,
          -0.02454498321293565
        ],
        [
          0.012654415481326606,
          0.019802819578850994
        ],
        [
          0.004191561238531122,
          -0.010006493856055891
        ],
        [
          -0.010135252477895379,
          0.0016831107313477506
        ],
        [
          0.009052061875028434,
          0.0028023224385004116
        ],
        [
          -0.00523295900616393,
          -0.0038213252133570026
        ],
        [
          0.0016053208211891828,
          0.002857633734806911
        ],
        [
          0.0005951497967359415,
          -0.0013480495257789358
        ],
        [
          -0.0013491537770763346,
          0.00015706867547867308
        ],
        [
          0.001184160829103093,
          0.00044248786890331115
        ],
        [
          -0.0006736970965503815,
          -0.0005494658162673139
        ],
        [
          0.00019929500478152527,
          0.0003934907543814895
        ],
        [
          8.371806209320489e-05,
          -0.0001768977481656647
        ],
        [
          -0.0001775763477152481,
          1.367410737107447e-05
        ],
        [
          0.00015328083525965522,
          6.477615841051805e-05
        ],
        [
          -8.587893007669611e-05,
          -7.595898937311765e-05
        ],
        [
          2.4412871880431455e-05,
          5.280157455482896e-05
        ],
        [
          1.1696830954846013e-05,
          -2.2854829019242213e-05
        ],
        [
          -2.3275083004535506e-05,
          9.85946167018185e-07
        ],
        [
          1.9762900983077664e-05,
          9.15483834235876e-06
        ],
        [
          -1.0903168924289432e-05,
          -1.029273393413921e-05
        ],
        [
          2.9662002746805592e-06,
          6.988220084920273e-06
        ],
        [
          1.6275242114053367e-06,
          -2.9260811798192975e-06
        ],
        [
          -3.0488286486761577e-06,
          3.142467391134459e-08
        ],
        [
          2.546711448714396e-06,
          1.270268089379975e-06
        ],
        [
          -1.3830014160568143e-06,
          -1.3799320707862962e-06
        ],
        [
          3.583747492639651e-07,
          9.180013568747646e-07
        ],
        [
          2.2584051794858504e-07,
          -3.7259280432016256e-07
        ],
        [
          -3.997894242866701e-07,
          -8.048241409032607e-09
        ],
        [
          3.285305834638666e-07,
          1.7445301975507672e-07
        ],
        [
          -1.7553011014997855e-07,
          -1.839401250450212e-07
        ],
        [
          4.3092855817519756e-08,
          1.2010737868673572e-07
        ],
        [
          3.12765287664048e-08,
          -4.7282561696346e-08
        ],
        [
          -5.251642199002089e-08,
          -2.59569883025773e-09
        ],
        [
          4.2456992864348734e-08,
          2.3815995075637913e-08
        ],
        [
          -2.2306538439175328e-08,
          -2.4442898861114297e-08
        ],
        [
          5.156374394795003e-09,
          1.5681370678416992e-08
        ],
        [
          4.324895877665099e-09,
          -5.986337774742615e-09
        ],
        [
          -6.912462100638551e-09,
          -5.37995206091757e-10
        ],
        [
          5.4981013129030074e-09,
          3.2397865893976524e-09
        ],
        [
          -2.8389725896611007e-09,
          -3.2429885508213227e-09
        ],
        [
          6.13392734323991e-10,
          2.0452415807938145e-09
        ],
        [
          5.97378140008471e-10,
          -7.564565861161099e-10
        ],
        [
          -9.116924503395471e-10,
          -9.623695520945188e-11
        ],
        [
          7.133435706767914e-10,
          4.397004797368563e-10
        ],
        [
          -3.616152905056389e-10,
          -4.2970069270052834e-10
        ],
        [
          7.216728700407673e-11,
          2.662349769389009e-10
        ],
        [
          8.256610189015066e-11,
          -9.50649782016835e-11
        ],
        [
          -1.2032017512321117e-10,
          -1.6062767094077835e-11
        ],
        [
          9.225160399711282e-11,
          5.922143463184619e-11
        ],
        [
          -4.5469949457501256e-11,
          -5.61305825180474e-11
        ],
        [
          7.895962574103254e-12,
          3.37436800326872e-11
        ],
        [
          1.1449045953091856e-11,
          -1.1347389782774879e-11
        ],
        [
          -1.5388337452824627e-11,
          -2.452499857653844e-12
        ],
        [
          1.1063651255313252e-11,
          7.163482699797593e-12
        ],
        [
          -4.891950608018626e-12,
          -6.1802680141539314e-12
        ],
        [
          4.733310712798468e-13,
          3.317586646764904e-12
        ],
        [
          1.3471590230991902e-12,
          -9.866292645544587e-13
        ],
        [
          -1.3505203729673553e-12,
          -8.86097002997372e-14
        ],
        [
          7.100213033337006e-13,
          2.527227941725595e-13
        ],
        [
          -1.9645600007497586e-13,
          -1.0646520758969969e-13
        ]
      ],
      "adjoint_wall_sample_max": 4.227007483726119e-13,
      "density_L1": 27.52173821219151,
      "density_L2": 2.7761480916834236,
      "physical_q_L2": 20.59152112293581,
      "adjoint_q_L2": 7.528290597426177,
      "radial_constant_direct_pairing": -17.26856856145716,
      "radial_constant_adjoint_pairing": -17.26856856145722,
      "duality_discrepancy": 6.039613253960852e-14
    },
    {
      "side": "minus",
      "center_z": -2.0,
      "beta": [
        -0.2,
        0.6123484839476737,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        1.6397690588037537,
        1.8
      ],
      "forward_coefficients": [
        [
          0.03605967019417782,
          -0.024709077606105315
        ],
        [
          0.04856558880677555,
          0.5530897845979212
        ],
        [
          -0.22040150926742946,
          0.009071733468557384
        ],
        [
          -0.08452437555325583,
          0.9449049105902095
        ],
        [
          -1.7053552273291577,
          -0.07630856218905982
        ],
        [
          -0.022721868320658672,
          -1.7716785755381728
        ],
        [
          1.411778588587605,
          -0.013247053046054443
        ],
        [
          -0.004353679424106784,
          0.8599075314489129
        ],
        [
          -0.3130794552846511,
          0.09612392200895867
        ],
        [
          -0.15612468071306973,
          0.12921543381718892
        ],
        [
          -0.3503613885049455,
          -0.010039676146931822
        ],
        [
          -0.20685914894089283,
          -0.23598489861808453
        ],
        [
          -0.06315362298443469,
          -0.22991662455553621
        ],
        [
          0.03740335271148029,
          -0.2292189529004428
        ],
        [
          0.1452169018134747,
          -0.15088778930325605
        ],
        [
          0.16593902037233657,
          -0.04528088209921888
        ],
        [
          0.14887017778059763,
          0.03148985376352549
        ],
        [
          0.10299998637281754,
          0.09062242013044
        ],
        [
          0.041240979403383976,
          0.10985034990291824
        ],
        [
          -0.00924030472130286,
          0.09932716257255925
        ],
        [
          -0.044905294670375705,
          0.07160058268419492
        ],
        [
          -0.06034680817835571,
          0.035301554297020914
        ],
        [
          -0.057891195362768495,
          0.0029167528312869584
        ],
        [
          -0.04436523858733863,
          -0.020496039511377236
        ],
        [
          -0.02537199223514457,
          -0.03262514756766856
        ],
        [
          -0.007012115296997517,
          -0.03414041170549489
        ],
        [
          0.0070943567775534596,
          -0.028304471056884262
        ],
        [
          0.015401556601756525,
          -0.018502816609414753
        ],
        [
          0.017930866541624735,
          -0.00806220630655712
        ],
        [
          0.016061165939590998,
          0.0006611938456708975
        ],
        [
          0.011559637008295322,
          0.006474183760794766
        ],
        [
          0.006186319939972381,
          0.009118644322438193
        ],
        [
          0.001316214327214452,
          0.009102063190058903
        ],
        [
          -0.002245079673111964,
          0.007292971261405136
        ],
        [
          -0.004207664852959124,
          0.004635507988591985
        ],
        [
          -0.004704899777753879,
          0.0019381029053940732
        ],
        [
          -0.0041187755844270995,
          -0.00025501500935940196
        ],
        [
          -0.002919637143634972,
          -0.0016774866285811222
        ],
        [
          -0.0015456433909736417,
          -0.00230479323363928
        ],
        [
          -0.0003231714009821807,
          -0.0022777675852576904
        ],
        [
          0.0005591278461847845,
          -0.0018184267267571971
        ],
        [
          0.0010420437572170305,
          -0.0011599162143840478
        ],
        [
          0.0011643505538497562,
          -0.0004962286312129762
        ],
        [
          0.0010220364917947293,
          4.244847750273371e-05
        ],
        [
          0.0007306018751778513,
          0.0003937372929104374
        ],
        [
          0.00039585516027907487,
          0.0005525261803788291
        ],
        [
          9.660450534983525e-05,
          0.0005525930229562159
        ],
        [
          -0.00012153148758362105,
          0.0004470128760110894
        ],
        [
          -0.00024382219178784525,
          0.00029136856932446834
        ],
        [
          -0.0002788432042614989,
          0.0001321674445915658
        ],
        [
          -0.00024897056054611663,
          9.50112533848274e-07
        ],
        [
          -0.00018140804207378595,
          -8.673490392257598e-05
        ],
        [
          -0.00010131555537814518,
          -0.00012890942159335687
        ],
        [
          -2.7670278461225152e-05,
          -0.00013295137002586978
        ],
        [
          2.827159883541894e-05,
          -0.00011100148270808142
        ],
        [
          6.248372456493225e-05,
          -7.600296191570751e-05
        ],
        [
          7.643355521941728e-05,
          -3.892921335052377e-05
        ],
        [
          7.48633639044851e-05,
          -7.334110830159568e-06
        ],
        [
          6.369148686778228e-05,
          1.493445400343111e-05
        ],
        [
          4.841670521446881e-05,
          2.7190571603993466e-05
        ],
        [
          3.31796859795863e-05,
          3.092134729787571e-05
        ],
        [
          2.0450551769887456e-05,
          2.8700830101910498e-05
        ],
        [
          1.1188936480233704e-05,
          2.326353049777346e-05
        ],
        [
          5.27053590843679e-06,
          1.6878874211304204e-05
        ],
        [
          1.983854056544973e-06,
          1.1058593392024465e-05
        ],
        [
          4.525752448014979e-07,
          6.544939770848739e-06
        ],
        [
          -8.982978358675972e-08,
          3.479408460309725e-06
        ],
        [
          -1.8065204503335597e-07,
          1.6424504131192266e-06
        ],
        [
          -1.2591438538026403e-07,
          6.755378759643741e-07
        ],
        [
          -6.041412434152815e-08,
          2.3483605421540404e-07
        ],
        [
          -2.126755311209893e-08,
          6.553151752376792e-08
        ],
        [
          -5.192057014382896e-09,
          1.3290886810982368e-08
        ],
        [
          -6.875682633347085e-10,
          1.502292190709838e-09
        ]
      ],
      "adjoint_coefficients": [
        [
          -0.08789833681163857,
          -0.005959623178554835
        ],
        [
          0.12434133887857536,
          -0.08302134435668092
        ],
        [
          -0.0815236907826451,
          -0.04791762780575514
        ],
        [
          -0.6355179203943296,
          -0.3373790719119424
        ],
        [
          0.642718877601634,
          0.6264698890703718
        ],
        [
          -0.07183588636945908,
          -0.550961203261054
        ],
        [
          -0.04431111164884801,
          0.15615041980833017
        ],
        [
          -0.019868988736386168,
          -0.14371430035864255
        ],
        [
          -0.10771170485000224,
          0.037611376894984984
        ],
        [
          -0.011416442209524136,
          0.03064561718130785
        ],
        [
          -0.030426627693265866,
          0.015568510699564051
        ],
        [
          -0.006054603504068429,
          0.03469673153298447
        ],
        [
          0.005040202513294927,
          0.011711069170280095
        ],
        [
          0.0022504186320390146,
          0.010228277050489287
        ],
        [
          0.008590112124864605,
          0.004465275084384878
        ],
        [
          0.006064318870105416,
          -0.0017440760038104548
        ],
        [
          0.005510594978013422,
          -0.002073454197543594
        ],
        [
          0.004867768785068094,
          -0.004133482734680448
        ],
        [
          0.003062181050839091,
          -0.003936841754520188
        ],
        [
          0.0022837700986410208,
          -0.003360076555201905
        ],
        [
          0.0010731091328481086,
          -0.002834034860329606
        ],
        [
          0.00016335751071190534,
          -0.0018239065192679014
        ],
        [
          -0.0004764451593801239,
          -0.001081353064449894
        ],
        [
          -0.0009794433075446026,
          -0.00036122834214911476
        ],
        [
          -0.0011486319541452674,
          0.00020071089575499803
        ],
        [
          -0.0011344974762342453,
          0.0005400932068144462
        ],
        [
          -0.000947391598469875,
          0.0007320201763621269
        ],
        [
          -0.0006561027346111443,
          0.0007475716062782054
        ],
        [
          -0.00034917730316934813,
          0.0006509983956702781
        ],
        [
          -6.707140778498478e-05,
          0.00048465223089813494
        ],
        [
          0.0001426187372327089,
          0.0002881552018325949
        ],
        [
          0.0002668470411775802,
          0.00010592031052841584
        ],
        [
          0.00030953381298750107,
          -4.071206191539634e-05
        ],
        [
          0.00028546865600104275,
          -0.00013690866964741205
        ],
        [
          0.0002196809982432254,
          -0.00018150192372386897
        ],
        [
          0.0001355628954554527,
          -0.00018271445375557416
        ],
        [
          5.356723884105045e-05,
          -0.00015265990126091708
        ],
        [
          -1.2347713601235823e-05,
          -0.00010603280840359393
        ],
        [
          -5.5568422941843806e-05,
          -5.5660934296839695e-05
        ],
        [
          -7.532444232962968e-05,
          -1.129224847179927e-05
        ],
        [
          -7.544912936599397e-05,
          2.1208140737677833e-05
        ],
        [
          -6.207560636208355e-05,
          3.990665536188601e-05
        ],
        [
          -4.1850170792675156e-05,
          4.579651963203153e-05
        ],
        [
          -2.059514585078668e-05,
          4.184001329858256e-05
        ],
        [
          -2.457133686159848e-06,
          3.1811870957760724e-05
        ],
        [
          1.0286235794424452e-05,
          1.9376335762931268e-05
        ],
        [
          1.7064865210586794e-05,
          7.488433987660672e-06
        ],
        [
          1.85744640029807e-05,
          -1.9268993196539326e-06
        ],
        [
          1.6240440104963785e-05,
          -7.987408467450508e-06
        ],
        [
          1.1727505540156e-05,
          -1.0685480850708799e-05
        ],
        [
          6.554770918531928e-06,
          -1.0613770052922347e-05
        ],
        [
          1.8656862157106804e-06,
          -8.666199893607725e-06
        ],
        [
          -1.6597287472675135e-06,
          -5.7823836690067795e-06
        ],
        [
          -3.7789877866648837e-06,
          -2.7630355151393562e-06
        ],
        [
          -4.5875314076244935e-06,
          -1.7069196652446675e-07
        ],
        [
          -4.38914403742053e-06,
          1.6939353164538864e-06
        ],
        [
          -3.569133126607763e-06,
          2.759928584951594e-06
        ],
        [
          -2.493702588083117e-06,
          3.121602358688021e-06
        ],
        [
          -1.4463095063351e-06,
          2.9645271866580433e-06
        ],
        [
          -6.013719933189149e-07,
          2.4990857093177573e-06
        ],
        [
          -2.8721707998611832e-08,
          1.9120880037278216e-06
        ],
        [
          2.820996115583089e-07,
          1.3400971882266936e-06
        ],
        [
          3.8922378598190495e-07,
          8.624646941440226e-07
        ],
        [
          3.673454920729163e-07,
          5.087013041059023e-07
        ],
        [
          2.846145586430546e-07,
          2.73407217740815e-07
        ],
        [
          1.901060901587961e-07,
          1.3260717608455995e-07
        ],
        [
          1.1102664873297046e-07,
          5.719081642349056e-08
        ],
        [
          5.659849843503935e-08,
          2.1450789536005543e-08
        ],
        [
          2.485025898862756e-08,
          6.7574632498160335e-09
        ],
        [
          9.147758629635034e-09,
          1.6842528042170967e-09
        ],
        [
          2.6881764438863546e-09,
          2.9403675494021844e-10
        ],
        [
          5.723069070413077e-10,
          2.459092358115771e-11
        ],
        [
          6.780257032558855e-11,
          -1.2310830383482614e-12
        ]
      ],
      "adjoint_wall_sample_max": 1.714637006793723e-12,
      "density_L1": 102.37663372068558,
      "density_L2": 6.764233487984398,
      "physical_q_L2": 20.84410118263049,
      "adjoint_q_L2": 11.233249938840542,
      "radial_constant_direct_pairing": 46.109881465784895,
      "radial_constant_adjoint_pairing": 46.10988146578491,
      "duality_discrepancy": 1.4210854715202004e-14
    }
  ],
  "density_L1_sum": 129.8983719328771,
  "density_L2_sum": 9.540381579667821,
  "linear_exact_cancellation_normal_Linf_cost_lower": 1.4659404270167358,
  "budget_bounds": [
    {
      "H": 0.05,
      "lower_L2": 183.92835622341676,
      "ratio_R": 0.9658922019759337,
      "max_admissible_K_if_X_budget_equals_H": 73571.34248936668
    },
    {
      "H": 0.1,
      "lower_L2": 177.4334376267729,
      "ratio_R": 0.9317844039518677,
      "max_admissible_K_if_X_budget_equals_H": 17743.343762677287
    },
    {
      "H": 0.25,
      "lower_L2": 157.94868183684133,
      "ratio_R": 0.8294610098796694,
      "max_admissible_K_if_X_budget_equals_H": 2527.1789093894613
    },
    {
      "H": 0.5,
      "lower_L2": 125.47408885362206,
      "ratio_R": 0.6589220197593392,
      "max_admissible_K_if_X_budget_equals_H": 501.89635541448826
    },
    {
      "H": 1,
      "lower_L2": 60.524902887183515,
      "ratio_R": 0.3178440395186784,
      "max_admissible_K_if_X_budget_equals_H": 60.524902887183515
    }
  ],
  "elapsed_seconds": 0.8957104682922363
}
```


# Packet component: interval_primitives.py

SHA256: fb7ae5cf8060a7905384a11033dc1892f0736a8e23f1507a75a5be0880a80c4f


```python
# Derived from phase074 exact dyadic arithmetic and Taylor-jet implementation; all new outputs A3.
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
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
# Historical source loading removed; standalone interval primitives only.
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


# Packet component: adjoint_certificate.py

SHA256: 219d5ee9cb7c367458629ff4245f2da989fbfcc664444ec179597271c0f64f0e


```python
"""Exact outward integer certificate for the frozen GLOBAL polynomial witness.
Run uses only standard library. No floating numerical claim is a premise.
"""
import json, math, time
from pathlib import Path
import interval_primitives as z
from interval_primitives import I,C,ii,cc,cip,dec,crabs,padd,pscale,pmul,integ,pcomb,jc,ja,js,jm,ji,je,jzero,power,radial_power,radial_jet,hconstants,odddf,S,P,NJ
O=Path(__file__).resolve().parent
src=json.loads((O/'ADJOINT_PROBE.json').read_text())
CELLS=512;NL=60

def atan_inv(n):
 a=I()
 for m in range(160):a=a+I.rat((-1)**m,(2*m+1)*n**(2*m+1))
 return a.enlarge(I.rat(1,321*n**321))
PI=16*atan_inv(5)-4*atan_inv(239)
def ephase(c,NT=110):
 return [cip(-n).scale(I.rat(c**n,math.factorial(n))) for n in range(NT+1)]
def pleg(N):
 p=[[C(1)],[C(),C(1)]]
 for n in range(1,N):p.append(pscale(padd([C()]+pscale(p[-1],C(2*n+1)),pscale(p[-2],C(-n))),C(I.rat(1,n+1))))
 return p[:N+1]
LP=pleg(max(NL,len(src['w_coefficients'])-1))
wc=[C(dec(a),dec(b)) for a,b in src['w_coefficients']]
W=sum((crabs(w) for w in wc),I())
wp=pcomb(LP[:len(wc)],wc)
wnorm2=4*PI*sum(((w.r.sq()+w.i.sq())*I.rat(1,2*n+1) for n,w in enumerate(wc)),I())
wnorm=wnorm2.sqrt()

def translate(c):
 # Conjugate global density times exp(-i c mu), projected exactly through a
 # finite exponential Taylor polynomial plus explicit integral remainder.
 poly=pmul(ephase(c),[v.conj() for v in wp])
 tail=I.rat(9*2**111,math.factorial(111))*W
 out=[]
 for n,p in enumerate(LP):
  v=integ(pmul(poly,p)).scale(I.rat(2*n+1,2))
  er=tail*(2*n+1)
  out.append(C(v.r.enlarge(er),v.i.enlarge(er)))
 return out

def hrad_cauchy(co):
 k=I()
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):
   pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  k=k+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return k

def jet_eval(jet,delta,rem,deriv=False):
 if deriv:
  v=jet[1];rad=sum((crabs(jet[n])*n*power(delta,n-1) for n in range(2,NJ+1)),I())+rem
 else:
  v=jet[0];rad=sum((crabs(jet[n])*power(delta,n) for n in range(1,NJ+1)),I())+rem
 return C(v.r.enlarge(rad),v.i.enlarge(rad))

def jet_out_and_rad(rj,xj,co,hc):
 invr=ji(rj);ei=je(js(rj,C(0,1)))
 hh=[js(jm(ei,invr),C(0,-1)),js(jm(ei,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1))]
 pp=[jc(1),xj]
 val=jzero();rad=jzero()
 for n in range(len(co)):
  if n>=2:
   hh.append(ja(js(jm(invr,hh[-1]),2*n-1),js(hh[-2],-1)))
   pp.append(js(ja(js(jm(xj,pp[-1]),2*n-1),js(pp[-2],-(n-1))),I.rat(1,n)))
  der=ja(js(hh[0],C(0,1)),js(jm(invr,hh[0]),-1)) if n==0 else ja(hh[n-1],js(jm(invr,hh[n]),-(n+1)))
  val=ja(val,js(jm(hh[n],pp[n]),co[n]/hc[n]));rad=ja(rad,js(jm(der,pp[n]),co[n]/hc[n]))
 return val,rad,pp

def jet_regular(rj,xj,b):
 invr=ji(rj);ep=je(js(rj,C(0,1)));em=je(js(rj,C(0,-1)))
 sin=js(ja(ep,js(em,-1)),C(0,I.rat(-1,2)));cos=js(ja(ep,em),I.rat(1,2))
 jj=[jm(sin,invr),ja(jm(sin,jm(invr,invr)),js(jm(cos,invr),-1))]
 pp=[jc(1),xj];val=jzero();rad=jzero()
 for n in range(len(b)):
  if n>=2:
   jj.append(ja(js(jm(invr,jj[-1]),2*n-1),js(jj[-2],-1)))
   pp.append(js(ja(js(jm(xj,pp[-1]),2*n-1),js(pp[-2],-(n-1))),I.rat(1,n)))
  der=js(jj[1],-1) if n==0 else ja(jj[n-1],js(jm(invr,jj[n]),-(n+1)))
  factor=cip(-n)*b[n]*4*PI
  val=ja(val,js(jm(jj[n],pp[n]),factor));rad=ja(rad,js(jm(der,pp[n]),factor))
 return val,rad

def complex_pairing():
 value=C()
 for sg,sh in zip([1,-1],src['shapes']):
  co=[C(dec(a),dec(b)) for a,b in sh['forward_coefficients']];hc=hconstants(len(co)-1)
  fp=pcomb(pleg(len(co)-1),[v*cip(-n-1)/hc[n] for n,v in enumerate(co)])
  c=int(sh['center_z']); integrand=pmul(pmul(fp,[v.conj() for v in wp]),ephase(c))
  value=value+integ(integrand)*z.expi(c)*sg*8*PI*PI
  # all factors finite; exponential integral error times crude polynomial sup.
  F=sum((crabs(v/hc[n]) for n,v in enumerate(co)),I())
  er=I.rat(9*2**111,math.factorial(111))*F*W*16*PI*PI
  value=C(value.r.enlarge(er),value.i.enlarge(er))
 return value.r

def run():
 start=time.time();records=[];B=I();pair=complex_pairing()
 ratio=I.rat(64,CELLS);delta=I.rat(1,CELLS)
 # Global analytic regular-wave tail after NL=60 on real radius<=8.
 n0=NL+1
 tt=I.rat((2*n0+1)*8**n0,odddf(2*n0+1))*2*4*PI*W
 tailv=tt/(1-I.rat(8,2*n0+1))
 # Composed mu derivative: |r'|<=8, |P_n'|<=n(n+1)/2.
 taild=tailv*(I.rat(8*(n0+2),5)+n0*(n0+1)) * 2
 tailrad=tailv*I.rat(n0+3,5)*2
 for sh in src['shapes']:
  beta=[dec(v) for v in sh['beta']];pw=radial_power(beta);c=int(sh['center_z'])
  co=[C(dec(a),dec(b)) for a,b in sh['forward_coefficients']]
  ca=[C(dec(a),dec(b)) for a,b in sh['adjoint_coefficients']]
  hc=hconstants(len(co)-1);bc=translate(c);phase=z.expi(c)
  # |Im y(z)|<2 on 1/64 tube; exact Herglotz bound <=36*pi*W.
  Ki=36*PI*W
  kf=z.cauchy_bound(co,hc);ka=z.cauchy_bound(ca,hc)-2+Ki
  kfr=hrad_cauchy(co)+3;kar=hrad_cauchy(ca)+3*Ki
  def rm(k):return k*power(ratio,NJ+1)/(1-ratio)
  def drm(k):return k*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
  rf,raf,rrf,rra=rm(kf),rm(ka),rm(kfr),rm(kar)
  df,da=drm(kf),drm(ka)
  maxef=maxgf=maxea=maxga=0
  bsum=I();qn2=I();tn2=I()
  for cell in range(CELLS):
   x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
   rj=radial_jet(pw,x0);fo,fr,_=jet_out_and_rad(rj,xj,co,hc)
   ao,ar,_=jet_out_and_rad(rj,xj,ca,hc);ai,air=jet_regular(rj,xj,bc)
   plane=je(js(jm(rj,xj),C(0,1)))
   fj=js(ja(fo,plane),phase);frj=js(ja(fr,js(jm(xj,plane),C(0,1))),phase)
   aj=ja(ao,ai);arj=ja(ar,air)
   ef=jet_eval(fj,delta,rf);gf=jet_eval(fj,delta,df,True)
   ea=jet_eval(aj,delta,raf+tailv);ga=jet_eval(aj,delta,da+taild,True)
   vf=jet_eval(frj,delta,rrf);va=jet_eval(arj,delta,rra+tailrad)
   maxef=max(maxef,crabs(ef).h);maxgf=max(maxgf,crabs(gf).h)
   maxea=max(maxea,crabs(ea).h);maxga=max(maxga,crabs(ga).h)
   xx=I(x0.l-delta.h,x0.h+delta.h,True)
   ri=jet_eval(rj,delta,I()).r;rpi=jet_eval(rj,delta,I(),True).r
   sin2=1-xx.sq();ss=(ri.sq()+sin2*rpi.sq()).sqrt()
   qf=(vf*ss/ri)-(gf*sin2*rpi/(ri*ss))
   qa=(va*ss/ri)-(ga*sin2*rpi/(ri*ss))
   measure=4*PI*delta*ri*ss
   bsum=bsum+measure*(qf*qa).r.abs()
   qn2=qn2+measure*(qf.r.sq()+qf.i.sq());tn2=tn2+measure*(qa.r.sq()+qa.i.sq())
   if cell%64==0:print(json.dumps({'side':sh['side'],'cell':cell,'elapsed':time.time()-start}),flush=True)
  area=(512*PI).sqrt()
  eq=area*(I(0,maxgf,True)*I.rat(40,29)+I(0,maxef,True)*7)
  et=area*(I(0,maxga,True)*I.rat(40,29)+I(0,maxea,True)*7)
  qn=qn2.sqrt();tn=tn2.sqrt()
  berr=eq*tn+et*qn+eq*et
  pairerr=area*I(0,maxef,True)*(tn+et)
  B=B+bsum+berr;pair=pair.enlarge(pairerr)
  rec={'side':sh['side'],'forward_trace_sup':I(0,maxef,True).record(),'forward_trace_deriv_sup':I(0,maxgf,True).record(),'adjoint_trace_sup':I(0,maxea,True).record(),'adjoint_trace_deriv_sup':I(0,maxga,True).record(),'primal_normal_error_L2':eq.record(),'adjoint_normal_error_L2':et.record(),'primal_trial_normal_L2':qn.record(),'adjoint_trial_normal_L2':tn.record(),'trial_density_L1':bsum.record(),'density_product_error':berr.record(),'actual_pairing_error':pairerr.record(),'cauchy_forward':kf.record(),'cauchy_adjoint':ka.record()}
  records.append(rec);print(json.dumps(rec),flush=True)
 result={'status':'EXACT_INTEGER_OUTPUT_REQUIRES_PROOF_REVIEW','bits':P,'cells':CELLS,'jet_order':NJ,'local_regular_cutoff':NL,'global_w_degree':len(wc)-1,'w_norm':wnorm.record(),'actual_pairing':pair.record(),'density_L1_sum':B.record(),'cost_lower':(I(pair.l,pair.l,True)/I(B.h,B.h,True)).record(),'regular_tail_value':tailv.record(),'regular_tail_derivative':taild.record(),'records':records,'elapsed':time.time()-start}
 result['budget_bounds']=[{'H':str(H),'lower':((I(pair.l,pair.l,True)-dec(H)*I(B.h,B.h,True))/wnorm).record()} for H in ['0.05','0.1','0.25','0.5','1']]
 (O/'ADJOINT_CERTIFICATE.json').write_text(json.dumps(result,indent=2))
 print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2),flush=True)
if __name__=='__main__':run()

```


# Packet component: ADJOINT_CERTIFICATE.json

SHA256: b32471096d4e8005852e5a0eccb2021aa484488ba169f458241cde552ff1d0e1


```json
{
  "status": "EXACT_INTEGER_OUTPUT_REQUIRES_PROOF_REVIEW",
  "bits": 256,
  "cells": 512,
  "jet_order": 20,
  "local_regular_cutoff": 60,
  "global_w_degree": 24,
  "w_norm": {
    "lo_num": "115792089237316196540199994062290175698737426127889579280033825593417318049793",
    "hi_num": "115792089237316196540199994062290175698737426127889579280033825593417318050511",
    "denominator_power_two": 256,
    "display_lo": 1.0,
    "display_hi": 1.0
  },
  "actual_pairing": {
    "lo_num": "22049505717987824330527308342104797529160509773159887916148349377082724735796514",
    "hi_num": "22049511943665061016029984555048949864970956580192921428428720369773838937187137",
    "denominator_power_two": 256,
    "display_lo": 190.4232479370616,
    "display_hi": 190.4233017030596
  },
  "density_L1_sum": {
    "lo_num": "13244974401775839399871252161607756138191908012727246362827863315612081785404064",
    "hi_num": "16963685454190385191429697726610620936539370554976370246802223718932086502649916",
    "denominator_power_two": 256,
    "display_lo": 114.38583144164735,
    "display_hi": 146.50124689799202
  },
  "cost_lower": {
    "lo_num": "150507290448802582734818226656796085358125948740811469464592639322787405468136",
    "hi_num": "150507290448802582734818226656796085358125948740811469464592639322787405468137",
    "denominator_power_two": 256,
    "display_lo": 1.2998063290864152,
    "display_hi": 1.2998063290864152
  },
  "regular_tail_value": {
    "lo_num": "1440116616864703687163240426603886",
    "hi_num": "1440116616864703687163240426603977",
    "denominator_power_two": 256,
    "display_lo": 1.2437089842235948e-44,
    "display_hi": 1.2437089842235948e-44
  },
  "regular_tail_derivative": {
    "lo_num": "11183369599924542953034859856835137120",
    "hi_num": "11183369599924542953034859856835843792",
    "denominator_power_two": 256,
    "display_lo": 9.658146487886748e-41,
    "display_hi": 9.658146487886748e-41
  },
  "records": [
    {
      "side": "plus",
      "forward_trace_sup": {
        "lo_num": "0",
        "hi_num": "4633145527150752019961864174329807831787438672780802267499174698020294",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.00126257127558e-08
      },
      "forward_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "5519677772805807977178039305290694728549597609685369796403898189884437731",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.766886761575926e-05
      },
      "adjoint_trace_sup": {
        "lo_num": "0",
        "hi_num": "4116547874969138614010802496561865452222712222823046471064741105362356",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.555120131334933e-08
      },
      "adjoint_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "4904536273756250338519203426946008838124468492893798645713496611279201540",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.235640194473381e-05
      },
      "primal_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "306642080178315031966454609265509920639200960479624667234294545410086883503",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.002648212690504714
      },
      "adjoint_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "272468225619518463743930189326649637921073401625922715311053159395695279608",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.002353081522357664
      },
      "primal_trial_normal_L2": {
        "lo_num": "2330322460114313491934143260357905437181077358461445904455056575448035901886281",
        "hi_num": "2438824632307289623829482184293661536760943067316531084146776948308694024874269",
        "denominator_power_two": 256,
        "display_lo": 20.125057553269563,
        "display_hi": 21.062100600921987
      },
      "adjoint_trial_normal_L2": {
        "lo_num": "847240389633259648693640918685190929941233195235600611612539263162144310538702",
        "hi_num": "897162180904450162001743054886544112212267280660289137005192116483800494958190",
        "denominator_power_two": 256,
        "display_lo": 7.316910811556722,
        "display_hi": 7.748043815546966
      },
      "trial_density_L1": {
        "lo_num": "2289150978504797530584618682027067166730792933030808921221279003109637056085817",
        "hi_num": "4164571804681823034655466857830187206873604555559838295569084681060012010825877",
        "denominator_power_two": 256,
        "display_lo": 19.76949369842681,
        "display_hi": 35.965944065026086
      },
      "density_product_error": {
        "lo_num": "0",
        "hi_num": "8115351005277902606321446198270573972898237223273612005956322476571141981513",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.07008553916533511
      },
      "actual_pairing_error": {
        "lo_num": "0",
        "hi_num": "1440156874068777181734056971403526523969844511897411984214929483743657998",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2437437510235883e-05
      },
      "cauchy_forward": {
        "lo_num": "1145777265782992666943884295475401509823630000592616624585908329429883725136775723",
        "hi_num": "1156773122926641489554050963820705782928155142933819174143654733532033654103701563",
        "denominator_power_two": 256,
        "display_lo": 9895.125593897172,
        "display_hi": 9990.087669597462
      },
      "cauchy_adjoint": {
        "lo_num": "1019728689295802166349422459328229778369299528493478522953213042442893133753365583",
        "hi_num": "1030724546437711658726980823953104084823530585648961888756731154103454492213540041",
        "denominator_power_two": 256,
        "display_lo": 8806.54884122408,
        "display_hi": 8901.510916909348
      }
    },
    {
      "side": "minus",
      "forward_trace_sup": {
        "lo_num": "0",
        "hi_num": "3661837405410418451961984436521057142833286426304293610321888490332055",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.1624245054474086e-08
      },
      "forward_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "4534951386306445544751580207711223983793055239593042284182466619725499491",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.916460456130168e-05
      },
      "adjoint_trace_sup": {
        "lo_num": "0",
        "hi_num": "3546053143158503205125390681737767974885612555761704893131907606345614",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.062431264963928e-08
      },
      "adjoint_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "4386743821011152346397130532087109131895876971608098391507122288081757562",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.7884659046271365e-05
      },
      "primal_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "251895616215583295026789621272314847028537451177215706464307795072059769660",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.0021754129999271587
      },
      "adjoint_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "243664461869235031481892991852214662873332328858952506281263824409168606663",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.002104327363589097
      },
      "primal_trial_normal_L2": {
        "lo_num": "2359856620211623331868235071937933100675309265736866979686003312664470119511432",
        "hi_num": "2467767570825059185227588433767550676147045306266167074504752898745850335364631",
        "denominator_power_two": 256,
        "display_lo": 20.380119538003076,
        "display_hi": 21.31205669644118
      },
      "adjoint_trial_normal_L2": {
        "lo_num": "1283101952194126526061574613020219800199331732011012132519041628547655658646889",
        "hi_num": "1318569378144063326148181462827495988215828471110607750198786317219031535975436",
        "denominator_power_two": 256,
        "display_lo": 11.08108473251921,
        "display_hi": 11.387387401238195
      },
      "trial_density_L1": {
        "lo_num": "10955823423271041869286633479580688971461115079696437441606584312502444729318247",
        "hi_num": "12782936344639660851845628737768545454640654908815253750106037477621836615030638",
        "denominator_power_two": 256,
        "display_lo": 94.61633774322054,
        "display_hi": 110.39559290135097
      },
      "density_product_error": {
        "lo_num": "0",
        "hi_num": "8061953863623402322280684813617701052212853378004589121145237773666734811888",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.06962439244964659
      },
      "actual_pairing_error": {
        "lo_num": "0",
        "hi_num": "1672681744273974156372415104764378699433671240603805276115333999141960617",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.4445561482579423e-05
      },
      "cauchy_forward": {
        "lo_num": "1994736012454015092822017989207558505007033089145696513398300627630641584970636045301",
        "hi_num": "1994747008312322623374189785116616732216937836519282781563330690890629210932867926928",
        "denominator_power_two": 256,
        "display_lo": 17226876.426469844,
        "display_hi": 17226971.388555598
      },
      "cauchy_adjoint": {
        "lo_num": "83964853014500380987775328536926086304343960697448326687825184294930246410230133872",
        "hi_num": "83975848871642217789583553226913803437864203182002034457370331130524968070668686252",
        "denominator_power_two": 256,
        "display_lo": 725134.6233369552,
        "display_hi": 725229.5854126398
      }
    }
  ],
  "elapsed": 1630.0187423229218,
  "budget_bounds": [
    {
      "H": "0.05",
      "lower": {
        "lo_num": "21201321445278304866503077918485855628478899414956285159319172418603148222360608",
        "hi_num": "21201321445278304866503077918485855628478899414956285159319172418603148222492222",
        "denominator_power_two": 256,
        "display_lo": 183.098185592162,
        "display_hi": 183.098185592162
      }
    },
    {
      "H": "0.1",
      "lower": {
        "lo_num": "20353137172568785615110970139596422488123809729558984701552874080114651404599855",
        "hi_num": "20353137172568785615110970139596422488123809729558984701552874080114651404726209",
        "denominator_power_two": 256,
        "display_lo": 175.7731232472624,
        "display_hi": 175.7731232472624
      }
    },
    {
      "H": "0.25",
      "lower": {
        "lo_num": "17808584354440227860934646802928123067058540673367083328253979064649160951317741",
        "hi_num": "17808584354440227860934646802928123067058540673367083328253979064649160951428168",
        "denominator_power_two": 256,
        "display_lo": 153.7979362125636,
        "display_hi": 153.7979362125636
      }
    },
    {
      "H": "0.5",
      "lower": {
        "lo_num": "13567662990892631603974107908480957365283092246380581039422487372206676862514118",
        "hi_num": "13567662990892631603974107908480957365283092246380581039422487372206676862598249",
        "denominator_power_two": 256,
        "display_lo": 117.1726244880656,
        "display_hi": 117.1726244880656
      }
    },
    {
      "H": "1",
      "lower": {
        "lo_num": "5085820263797439090053030119586625961732195392407576461759503987321708684906873",
        "hi_num": "5085820263797439090053030119586625961732195392407576461759503987321708684938410",
        "denominator_power_two": 256,
        "display_lo": 43.92200103906958,
        "display_hi": 43.92200103906958
      }
    }
  ]
}
```


# Packet component: tail_inequalities.py

SHA256: 78918a3d58df1f6680d306f3065f42235973502b091e7d15de31dac6169ce6d8


```python
"""Exact rational hostile checks for every stated tail majorant."""
from fractions import Fraction as F
from pathlib import Path
import math,json
O=Path(__file__).resolve().parent
def odd(n):
 v=1
 for j in range(1,n+1,2):v*=j
 return v
n=61
checks={
 'bernstein_complex_radial_change_lt_one_sixth': 8*F(1,64)*(1+F(2,64))**7<F(1,6),
 'complex_radial_modulus_lt_eight': F(39,5)+F(1,6)<8,
 'imag_cartesian_l1_lt_two': F(1,6)*F(33,32)+F(39,5)*F(3,16)+F(1,6)*F(65,64)+F(39,5)*F(1,64)<2,
 'root_shift_bound': F(129,4096)<F(3,16)**2,
 'root_modulus_bound': 1+F(129,4096)<F(33,32)**2,
 'complex_value_tail_lt_4piW': 2*F(8,7)*F(10**n,odd(2*n-1))<1,
 'complex_radial_tail_lt_4piW': 2*F(8,7)*F(10**n,odd(2*n-1))*(F(n,5)+1)<1,
 'complex_weighted_tail_ratio_lt_one_eighth': F(10,2*n+1)*F((n+2)**2,n*n)<F(1,8),
 'real_weighted_tail_ratio_lt_one_eighth': F(8,2*n+1)*F((n+2)**2,n*n)<F(1,8),
 'radial_tail_factor_suffices': F(8,7)*(F(n,5)+1)<F(2*(n+3),5),
 'composed_tail_factor_suffices': F(8,7)*(8*(F(n,5)+1)+F(n*(n+1),2))<2*(F(8*(n+2),5)+n*(n+1)),
}
# exp(2)<8 by exact Taylor plus geometric remaining-tail bound.
part=sum((F(2**m,math.factorial(m)) for m in range(21)),F(0))
rem=F(2**21,math.factorial(21))/(1-F(2,22))
checks['exp2_lt8']=part+rem<8
# The sequence ratios and polynomial-growth ratios decrease for n>=61;
# all checks at61 thus cover the entire infinite tails.
assert all(checks.values()),checks
data={'method':'EXACT_RATIONAL','first_omitted_degree':61,'checks':checks,'complex_value_tail_fraction_without_8piW':str(F(8,7)*F(10**n,odd(2*n-1))),'complex_radial_tail_fraction_without_8piW':str(F(8,7)*F(10**n,odd(2*n-1))*(F(n,5)+1))}
(O/'TAIL_INEQUALITIES.json').write_text(json.dumps(data,indent=2));print(json.dumps(data,indent=2))

```


# Packet component: TAIL_INEQUALITIES.json

SHA256: e044a8697d64e064bbc10abc6631cceb0611e2482ee2938840cdc45facabdaea


```json
{
  "method": "EXACT_RATIONAL",
  "first_omitted_degree": 61,
  "checks": {
    "bernstein_complex_radial_change_lt_one_sixth": true,
    "complex_radial_modulus_lt_eight": true,
    "imag_cartesian_l1_lt_two": true,
    "root_shift_bound": true,
    "root_modulus_bound": true,
    "complex_value_tail_lt_4piW": true,
    "complex_radial_tail_lt_4piW": true,
    "complex_weighted_tail_ratio_lt_one_eighth": true,
    "real_weighted_tail_ratio_lt_one_eighth": true,
    "radial_tail_factor_suffices": true,
    "composed_tail_factor_suffices": true,
    "exp2_lt8": true
  },
  "complex_value_tail_fraction_without_8piW": "13107200000000000000000000000000000000000000000000000/96765959571792913557231171017935234784818300021749615323536030838859359240727345085230262623",
  "complex_radial_tail_fraction_without_8piW": "5242880000000000000000000000000000000000000000000000/2932301805205845865370641545998037417721766667325745918895031237541192704264465002582735231"
}
```


# Packet component: decimal_binding_check.py

SHA256: efae16f07ad86df5d0c5f3d012830e111a72641bf447d9cbb7dd64601f1404db


```python
"""Checks parsing never changes any carrying decimal-rational input."""
from pathlib import Path
from fractions import Fraction
import json,hashlib
O=Path(__file__).resolve().parent
p=O/'ADJOINT_PROBE.json';raw=p.read_bytes()
ordinary=json.loads(raw)
exact=json.loads(raw,parse_float=Fraction)
count=0
def walk(a,b,path):
 global count
 if isinstance(b,Fraction):
  assert Fraction(str(a))==b,(path,str(a),str(b));count+=1
 elif isinstance(b,dict):
  for k in b:walk(a[k],b[k],path+'/'+k)
 elif isinstance(b,list):
  for i,v in enumerate(b):walk(a[i],v,path+'/'+str(i))
walk(ordinary,exact,'')
o={'status':'EXACT_RATIONAL_BINDING_PASS','decimal_count':count,'input_sha256':hashlib.sha256(raw).hexdigest(),'interpretation':'Every JSON decimal token equals Fraction(str(value)) used by executed certificate, checked against parse_float=Fraction.'}
(O/'DECIMAL_BINDING.json').write_text(json.dumps(o,indent=2));print(json.dumps(o,indent=2))

```


# Packet component: DECIMAL_BINDING.json

SHA256: da9c3a11f92acd648e25253acc8a65bd2693e269ab55cca1fcffb3a1ddde89e2


```json
{
  "status": "EXACT_RATIONAL_BINDING_PASS",
  "decimal_count": 696,
  "input_sha256": "c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043",
  "interpretation": "Every JSON decimal token equals Fraction(str(value)) used by executed certificate, checked against parse_float=Fraction."
}
```


# Packet component: freeze_bounds.py

SHA256: 3811a672acdc7d63d9923586931646d91e37aab48699a93d9ce2c3a0c4c86224


```python
"""Freeze final carrying rational constants from completed exact integer output."""
import json,math,hashlib
from fractions import Fraction as F
from pathlib import Path
O=Path(__file__).resolve().parent
c=json.loads((O/'ADJOINT_CERTIFICATE.json').read_text())
S=1<<c['bits']
lo=lambda r:F(int(r['lo_num']),1<<r['denominator_power_two'])
hi=lambda r:F(int(r['hi_num']),1<<r['denominator_power_two'])
A=lo(c['actual_pairing']);N=hi(c['w_norm'])
B=sum((hi(r['trial_density_L1'])+hi(r['density_product_error']) for r in c['records']),F(0))
B_lo=max(F(0),sum((lo(r['trial_density_L1'])-hi(r['density_product_error']) for r in c['records']),F(0)))
assert B==hi(c['density_L1_sum'])
assert A>190 and 0<N<F(1001,1000),(A,N)
B_round=10*(B.numerator//(10*B.denominator)+1)
assert 0<B_round<=300,B_round
out={'status':'EXACT_RATIONAL_CONSTANTS_FROZEN_PENDING_INDEPENDENT_ACCEPTANCE','actual_pairing_lower':str(A),'actual_w_norm_upper':str(N),'actual_density_L1_lower':str(B_lo),'actual_density_L1_upper':str(B),'simple_constants':{'A':190,'B':B_round,'N':'1001/1000'},'normal_budget_exact_cancellation_strict_lower':str(F(190,B_round)),'budget_lower_expressions':[{'H':str(H),'strict_lower':str((190-B_round*H)*F(1000,1001)),'display':float((190-B_round*H)*F(1000,1001))} for H in [F(1,20),F(1,10),F(1,4),F(1,2),F(1)] if 190-B_round*H>0],'binding':{p:hashlib.sha256((O/p).read_bytes()).hexdigest() for p in ['ADJOINT_PROBE.json','ADJOINT_CERTIFICATE.json','adjoint_certificate.py','interval_primitives.py','TAIL_INEQUALITIES.json','DECIMAL_BINDING.json']},'semantics':'Only designated one-sided upper/lower endpoints carry. The normal-budget lower expressions are lower bounds, not two-sided residual enclosures.'}
(O/'FINAL_BOUNDS.json').write_text(json.dumps(out,indent=2))
statement=f'''# C089 A3 exact selected statement

Scope: one actual nonspherical physical pair; all real smooth complete-wall linear controls. AUTHOR_RESEARCH pending independent acceptance. This is not either alternative of the original unrestricted problem.

Fix the ORIGINAL k>0,d and coefficient-one p=exp(ik x.d). Choose Oe3=d and y=k O^T x. Let D+ and D- be the two radial solids with normalized centers ±2e3 and degree8 Bernstein radii given EXACTLY in PROOF.md §1 and ADJOINT_PROBE.json. They are bounded smooth distinct obstacles with connected exteriors; their complete walls and both physical solutions are retained.

Use s(rtheta)=exp(ikr)f(theta)/(4pi r)+O(r^-2), R=f+−f-, and q_j=partial_nu(p+s_j) on each entire physical wall. For EVERY pair of real C-infinity normal velocities h+,h- on these complete walls, without zonal, bandwidth, Bernstein or finite-parameter restrictions, let J h=F+(−h+q+)−F-(−h-q-), using each full exterior Dirichlet-to-far-field map. Set H=max_j||h_j||_infinity in physical length units.

Then, whenever 190/k−{B_round}H≥0,

    ||R+Jh||_L2(S2) > (1000/1001)(190/k−{B_round}H).

In particular exact complete-data linear cancellation Jh=−R requires

    H > {F(190,B_round)}/k.

At H≤1/(2k), the full L2 residual is strictly larger than {F(1000,1001)*(190-F(B_round,2))}/k.

The proof uses the explicit nonzero global degree24 observation polynomial w whose exact rational coefficients are in ADJOINT_PROBE.json. It establishes Re<R,w>>190/k, ||w||_2<1001/1000, and the sum of the L1 norms of the COMPLETE real physical adjoint wall densities <{B_round}. No finite input-control matrix or sampled boundary residual is a premise.

This statement neither prohibits smaller inexact corrections nor supplies a nonlinear remainder bound, an iteration, a same-data pair or original-class uniqueness. It does not assert that the full normal budget is feasible inside the finite discovery box. It concerns the actual Euler derivative at this fixed non-diagonal pair. Approximate, higher-order, non-Lipschitz and isolated-root possibilities remain open.
'''
(O/'STATEMENT.md').write_text(statement,encoding='utf-8')
print(json.dumps(out,indent=2))

```


# Packet component: FINAL_BOUNDS.json

SHA256: b856d98124d9142f0bbbbefbd07506c753a8aadde234124bed9af9fe94df0d98


```json
{
  "status": "EXACT_RATIONAL_CONSTANTS_FROZEN_PENDING_INDEPENDENT_ACCEPTANCE",
  "actual_pairing_lower": "11024752858993912165263654171052398764580254886579943958074174688541362367898257/57896044618658097711785492504343953926634992332820282019728792003956564819968",
  "actual_w_norm_upper": "115792089237316196540199994062290175698737426127889579280033825593417318050511/115792089237316195423570985008687907853269984665640564039457584007913129639936",
  "actual_density_L1_lower": "13228797096906938094942650030595867863166796922125968161700761755361843908610663/115792089237316195423570985008687907853269984665640564039457584007913129639936",
  "actual_density_L1_upper": "4240921363547596297857424431652655234134842638744092561700555929733021625662479/28948022309329048855892746252171976963317496166410141009864396001978282409984",
  "simple_constants": {
    "A": 190,
    "B": 150,
    "N": "1001/1000"
  },
  "normal_budget_exact_cancellation_strict_lower": "19/15",
  "budget_lower_expressions": [
    {
      "H": "1/20",
      "strict_lower": "182500/1001",
      "display": 182.3176823176823
    },
    {
      "H": "1/10",
      "strict_lower": "25000/143",
      "display": 174.82517482517483
    },
    {
      "H": "1/4",
      "strict_lower": "152500/1001",
      "display": 152.34765234765234
    },
    {
      "H": "1/2",
      "strict_lower": "115000/1001",
      "display": 114.88511488511489
    },
    {
      "H": "1",
      "strict_lower": "40000/1001",
      "display": 39.96003996003996
    }
  ],
  "binding": {
    "ADJOINT_PROBE.json": "c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043",
    "ADJOINT_CERTIFICATE.json": "b32471096d4e8005852e5a0eccb2021aa484488ba169f458241cde552ff1d0e1",
    "adjoint_certificate.py": "219d5ee9cb7c367458629ff4245f2da989fbfcc664444ec179597271c0f64f0e",
    "interval_primitives.py": "fb7ae5cf8060a7905384a11033dc1892f0736a8e23f1507a75a5be0880a80c4f",
    "TAIL_INEQUALITIES.json": "e044a8697d64e064bbc10abc6631cceb0611e2482ee2938840cdc45facabdaea",
    "DECIMAL_BINDING.json": "da9c3a11f92acd648e25253acc8a65bd2693e269ab55cca1fcffb3a1ddde89e2"
  },
  "semantics": "Only designated one-sided upper/lower endpoints carry. The normal-budget lower expressions are lower bounds, not two-sided residual enclosures."
}
```
