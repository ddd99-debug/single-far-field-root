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
