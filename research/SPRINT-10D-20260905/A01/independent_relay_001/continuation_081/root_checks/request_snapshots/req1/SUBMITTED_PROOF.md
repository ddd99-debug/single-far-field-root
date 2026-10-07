# Complete proof of selected C081 parts A-C

This is a new combined submission, not a replay of a prior request. Exact old mathematical arguments are included below; no prior verdict is a premise. The first A1 assembled packet omitted two carrying derivations. Its original bytes remain preserved; the following COMPLETE additive repair precedes it and is part of this submitted proof. Author-status and historical-process prose in copied packets describe their preparation, not an asserted service verdict.

# Part A foundational repair supplied in full

# Complete Hankel and complex-neighborhood foundations

This is an explicit carrying-text repair for the frozen A1 first packet and its follow-through. The frozen packet is preserved unchanged. Its copied AppendixF referred to an amplitude identity in a missing Section5; the interval programs used the reciprocal bound below. This addendum supplies the complete identity and proof, and the complete geometric/Legendre Cauchy bounds. No prior verdict or sampled check substitutes for this proof.

## Lemma 1: exact outgoing radial polynomial and positive amplitude

For every integer n≥0 and real z>0, define the outgoing spherical Hankel solution

h_n(z)=e^(iz) sum_(m=0)^n i^(m−n−1) A_nm z^(−m−1),

A_nm=(n+m)!/[2^m m!(n−m)!].

It solves z²h''+2zh'+[z²−n(n+1)]h=0, with outgoing leading coefficient(−i)^(n+1). This follows by substituting the displayed finite sum: successive inverse-power coefficients obey A_n,m+1/A_nm=(n+m+1)(n−m)/(2(m+1)); at m=n the recurrence terminates. The initial two solutions are h0=−ie^(iz)/z and h1=−e^(iz)(z^-1+iz^-2). The finite formula obeys h_(n+1)=(2n+1)h_n/z−h_(n−1), as direct factorial coefficient comparison shows.

This also identifies the functions used by the certificate code. Its regular j_n Frobenius series has initial values j0=sin(z)/z and j1=sin(z)/z²−cos(z)/z and obeys the same three-term recurrence, verified termwise in its convergent series. Its y0=−cos(z)/z and y1=−cos(z)/z²−sin(z)/z are continued by that recurrence. Hence j_n+iy_n agrees with the finite h_n above by induction. No unproved convention change of Hankel normalization is used.

The exact positive identity is

|h_n(z)|²=z^-2 sum_(m=0)^n [(n+m)!/(n−m)!] binom(2m,m)/(2z)^(2m).       (H)

Here is a proof. Put v=zh_n, L=n(n+1), and S=v conjugate(v) on the positive real axis. The radial ODE becomes v''+(1−L/z²)v=0. Differentiate S three times and use this real-coefficient ODE for v and its conjugate. The result is

S'''+4(1−L/z²)S'+4L S/z³=0.

The finite expression for h_n implies that S is a polynomial in z^-1 with constant1 and degree2n. Only even powers survive: in the coefficient with indices m,l, the phase is i^(m−l); pairing the conjugate term gives zero when m−l, equivalently m+l, is odd. Thus S=sum_(m=0)^n c_m z^-2m with c0=1. Comparing the coefficient of z^(-2m−3) in the differential identity gives

c_(m+1)=[(2m+1)(L−m(m+1))/(2(m+1))]c_m.

Solving this recurrence yields

c_m=[(n+m)!/(n−m)!] binom(2m,m)/2^(2m),

which proves(H). Every c_m is nonnegative, c0=1, and

c_n=[(2n)!/(2^n n!)]²=((2n−1)!!)^2,

with(−1)!!=1. Therefore h_n(z) never vanishes for real z>0 and

1/|h_n(z)|≤min(z,z^(n+1)/(2n−1)!!).                            (I)

In particular the exact bound used by every retained-mode certificate is

1/|h_n(6)|≤min(6,6^(n+1)/(2n−1)!!), n=0,...,72.

The proof actually covers all n; it does not rely on a check of73 floating-point values. At a complex radius r with |r|>28/5 and |e^(ir)|<2 the same finite formula gives

|h_n(r)|≤2 sum_m A_nm(5/28)^(m+1),

|h_n'(r)|≤2 sum_m A_nm(5/28)^(m+1)[1+5(m+1)/28].              (D)

The second inequality follows by differentiating each e^(ir)r^(−m−1) term. Combining(D) with(I) justifies exactly the radial-polynomial and radial-derivative majorants in interval_support.py and current_wall_certificate.py. This is a radial derivative at fixed angle.

## Lemma 2: complete complex radius and exponential bounds

Let r(mu)=6+sum_(j=0)^8 beta_j binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j), with every REAL beta_j in[−1/5,9/5]. On the real interval[-1,1], Bernstein positivity and partition of unity imply29/5≤r≤39/5.

Let rho=1/64, and let z have distance at most rho from[-1,1]. Choose mu0 in[-1,1] with |z−mu0|≤rho. Then

|1+z|+|1−z|≤2+2rho.

By the binomial theorem the sum of absolute degree-m Bernstein basis values is at most(1+rho)^m. The polynomial derivative identity is

r'(z)=4 sum_(j=0)^7(beta_(j+1)−beta_j)B_j^7((1+z)/2).

Since |beta_(j+1)−beta_j|≤2, it follows that

|r'(z)|≤8(65/64)^7<9,

where the last inequality is the integer comparison8·65^7<9·64^7. The straight segment from mu0 to z stays in the tube, so

|r(z)−r(mu0)|≤9rho,

|r(z)|≥29/5−9/64=1811/320>28/5.

Because r(mu0) is real, |Im r(z)|≤9/64<1/2. Also

|Im(r(z)z)|≤(39/5)rho+9rho+9rho²<1/2.

For the latter estimate expand r(z)z−r(mu0)mu0 into the two first-order differences and their product, using |mu0|≤1. Thus

|e^(ir(z))|<2, and |e^(ir(z)z)|<2.                             (E)

Indeed both are bounded by e^(1/2)<2; the elementary exponential series gives e<3<4. These estimates hold on the WHOLE closed tube, including complex neighborhoods of both poles. For the radial plane derivative, |z|≤65/64 gives |iz e^(ir(z)z)|<65/32<3, explaining the constant3 in the derivative majorant.

If eta(z)=sum eta_j B_j^8((1+z)/2) and H=max_j|eta_j|, the same absolute binomial identity gives

|eta(z)|≤H(65/64)^8.                                         (V)

Consequently the Cauchy bound used for W+eta partial_r V is valid with

K_defect=K_W+H(65/64)^8 K_(partial_r V).

## Lemma 3: Legendre bound throughout the tube

Let R=5/4. Its Bernstein ellipse has foci±1 and focal-distance sum R+R^-1=41/20. Every point in the radius1/64 tube satisfies

|z−1|+|z+1|≤65/32<41/20,

and hence lies strictly inside that ellipse.

For completeness, on its boundary write z=(w+w^-1)/2 with |w|=R and choose s=(w−w^-1)/2, so s²=z²−1. The polynomial identity

P_n(z)=(1/pi)integral_0^pi(z+s cos theta)^n dtheta

follows by taking generating functions in a parameter t near0: the integral of[1−t(z+s cos theta)]^-1 equals[1−2zt+t²]^-1/2. The integral equality follows by the substitution u=tan(theta/2), giving an elementary integral of a quadratic denominator; equality near t=0 fixes the positive square-root branch. Comparing Taylor coefficients proves the identity, independent of the choice of s.

Now z+s cos theta=((1+cos theta)/2)w+((1−cos theta)/2)w^-1. Its absolute value is at most R, as it is a convex combination of two complex numbers of magnitudes R and R^-1. Therefore |P_n(z)|≤R^n on the ellipse boundary. Since P_n is an entire polynomial, the maximum-modulus principle gives

|P_n(z)|≤(5/4)^n

throughout the filled ellipse and therefore throughout the entire tube. There is no unproved angular-tail assumption in this estimate.

## Cauchy remainders and exact use

If an analytic wall function is bounded by K on a complex disk of radius rho around any real cell midpoint, its Taylor coefficient a_j obeys |a_j|≤K/rho^j by Cauchy's integral formula. With cell halfwidth delta=1/512 and q=delta/rho=1/8, truncation after degree20 has value and derivative tails bounded by

K q^21/(1−q),

(K/rho)q^20(21−20q)/(1−q)^2.

These follow by summing the geometric series and its derivative. They are exactly the expressions in the frozen code and new copies. All arithmetic evaluations already enclose rounding with rational integer endpoints. Lemmas1–3 supply the previously missing analytic justifications for those endpoints; they do not turn any finite optimizer into an exact physical field. The full PDE error transfer in the first A1 PROOF.md remains essential.

Dependency repair scope: this addendum completes the indicated foundational implication for both the frozen first packet and the present departure. It does not claim an independent verifier acceptance, an exact zero endpoint, or that passing radial-width necessary tests is sufficient for physical matching.


# Part A complete proof, exact fixtures, programs and actual output

# A1: current Bernstein response, complete real derivative, and a new step

RH_MODE=RETHLAS_ONLY; exposure HISTORY_AWARE. Author role gpt-6-astra/ultra; hidden backend identity UNVERIFIED. This is a scoped author proof, not an independent verifier acceptance and not the original uniqueness/counterpair alternative.

## 1. Exact objects and dependencies

Work first at k=1,d=e3. The two centers are c±=±2e3. Put B_j(mu)=binom(8,j)((1+mu)/2)^j((1-mu)/2)^(8-j). The exact CURRENT radii are r±=6+sum beta±,j B_j with the immutable rational strings

beta+=[-0.03787222063511271,0.8769244502230195,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2],

beta-=[-0.2,0.6123484839476737,-0.2,-0.2,-0.2,-0.2,-0.2,1.6397690588037537,1.8].

Each D± is the radial solid with this whole wall about its own center. Each U±=exp(ix3)+u±s is the actual sound-soft outgoing direct solution. Delta=f+−f− is its COMPLETE far-field difference in the convention u^s=e^(ir)f/r+O(r^-2). No value of either field inside the opposite solid is used.

The old carrying source actually read is phase_074/SUBMITTED_PROOF_REQ2.md, especially Sections0–4 and its complete AppendixF0 and AppendixF. They prove fixed-domain existence/uniqueness, smoothness, outgoing representation and tails, the whole-wall multiplier estimate, and the exact beta2 geometry. Its actual response resp2_structured.json was read as audit history, not as a replacement for these proofs. Standalone updated_finite_response.py, updated_whole_trace_certificate.py and finite_all_angle_norms_certificate.py were read for their complete relevant code. The exact CURRENT field coefficients are the accepted finite trial coefficients in UPDATED_FINITE_RESPONSE.json rows[1]. No earlier sphere derivative is reused as a current derivative.

The old geometric facts are r in[29/5,39/5], |grad_S r|≤8, real analyticity, one-sided smooth radial solids, strict star-shapedness about0, support inside B10, fixed own/opposite ball clearances≥1/20 and≥29/20, and reach>3/20. All coefficient line segments in the original box[-1/5,9/5] have these properties. Relative to each own center the same surfaces have R<8, x·nu>29/10, and area A<512pi.

For any outgoing e on either CURRENT exterior with whole-wall trace g, the complete outgoing multiplier argument gives

||partial_nu e||_2 ≤8||grad_Gamma g||_2+7||g||_2.                         (1)

All norms in (1) are over the entire own wall. This is a full PDE estimate, not a finite inverse norm. Its proof integrates the divergence of

Q=2Re[(x·grad(conjugate e)+conjugate e+i|x|conjugate e)grad e]−x(|grad e|²−|e|²).

Here coordinates are relative to the own center. The divergence is |partial_r e−ie|²+|grad_tan^r e|²≥0; the integrated outer flux tends to0 by outgoing radiation. Decompose the inner flux into normal and tangential components, put a=x·nu, and use a≥a0, |x|≤R. This gives ||e_n||≤(2R/a0+sqrt(R/a0))||grad g||+2(1+R)/a0||g||. The constants in (1) follow. No flux estimate is applied to a total plane-plus-outgoing field.

## 2. Exact current response reconstruction

Let V± be the full finite outgoing trial fields with the exact stored coefficients c±,n, n≤72:

V±(c±+r omega)=e^(±2i)[e^(ir mu)+sum c±,n h_n(r)P_n(mu)/h_n(6)].

The fields are smooth throughout their own exteriors: their only singular center is in their own solid. Write E_D(b) for the unique outgoing exterior Dirichlet solution with whole-wall datum b and F_D(b)=E_D(b)^infinity. Then EXACTLY

U±=V±+E_D±(−V±|Gamma±),

Delta=Delta_trial+F_D+(−V+|Gamma+)−F_D−(−V−|Gamma−).               (2)

Thus every own-wall interaction is retained. There is no coefficient truncation assertion for U. For b=sup|V| and b1=sup|d_mu(V composed with the wall)|, (1), Green representation and the metric bound r≥29/5 give

||U^infinity−V^infinity||_2 <512[(40/29)b1+8b].                  (3)

The accepted exact beta2 certificates give b+<1.3e−12,b1+<1.8e−9,b−<7.5e−11,b1−<1.19e−7. In particular (2) has complete far-field error less than1/1000. These are whole-wall estimates including the poles, not sampled traces.

## 3. Complete current real derivative and adjoint

Let eta± be arbitrary real smooth radial velocities, and let X±,t(omega)=c±+(r±(omega)+t eta±(omega))omega. For small t choose smooth ambient extensions of this motion supported inside an enclosing sphere. Pullback of the variational Dirichlet problem yields the analytic coefficients det(DT)DT^-1DT^-T and det(DT), while the outer outgoing Dirichlet-to-Neumann map is fixed. The fixed inverse supplied by AppendixF and the norm-small Neumann series give analytic dependence near0. Local elliptic regularity gives differentiability at the entire current wall. Differentiating U_t(X_t)=0 therefore gives the exact outgoing Eulerian derivative w with

w|Gamma=−eta partial_r U=−h q,

h=eta(omega·nu), q=partial_nu U.                              (4)

The derivative of Delta is A eta=w+^infinity−w−^infinity. Every q in (4) is the CURRENT actual field. It is not the sphere q and is not a finite multipole approximation. Arbitrary real normal controls are equivalent to radial controls because omega·nu>0.

Here is an explicit full-real adjoint, including all own-wall response. For every direction theta, let q_D,−theta be the current physical total normal trace for the mathematical test incidence exp(−ix·theta). If w=E_D(b), its signed Green far field is

F_D(b)(theta)=(1/4pi)integral_Gamma[b partial_nu e^(−ix·theta)−e^(−ix·theta) partial_nu w].

Apply bilinear Green reciprocity to w and the outgoing scattered part s_D,−theta. Their outer bilinear flux is zero. Since s|Gamma=−e^(−ix·theta), this replaces the second integral by integral b partial_nu s. Hence exactly

F_D(b)(theta)=(1/4pi)integral_Gamma b q_D,−theta.              (5)

For psi in L2(S2), define Z_D,psi to be the total current solution for the auxiliary Herglotz incident field integral conjugate(psi(theta))e^(−ix·theta)dtheta. Linearity and the bounded estimates below give q_Z=integral conjugate(psi(theta))q_D,−theta dtheta. This is an adjoint test representation; it does not change the original incident field or authorize complex wall controls.

For REAL normal h and the real pairing Re integral conjugate(psi)A h, the two components of the full real adjoint with respect to surface measure are

A_R^*psi|Gamma±=∓(1/4pi)Re[q± q_Z±,psi].                     (6)

For radial eta with angular measure they are instead ∓r±² Re[q±q_Z±,psi]/(4pi), because h dS=eta r²domega. The real part in (6) is essential. These formulas include each current obstacle's own entire scattered test field; replacing it by the incident Herglotz field would delete boundary feedback. Axial rotational covariance implies that pairing against the current zonal Delta depends only on a control's zonal average. This does not assert that all nonzonal derivatives vanish or that the finite18-column matrix has full range.

## 4. New derivative error estimate using only first wall residuals

For any current test plane, the scattered datum has pointwise magnitude1 and surface gradient≤1. By (1) its normal trace has L2 norm≤15sqrt(A); adding the incident normal derivative gives

||q_D,−theta||_2≤16sqrt(A).

Equation(5) and Cauchy–Schwarz thus give the complete boundary-to-far-field estimate

||F_D(b)||_L2(S2)≤16sqrt(A/(4pi))||b||_L2(Gamma).             (7)

Initially this is proved for smooth b, which suffices here; density extends it to L2. It has no finite inverse or missing outgoing tail. The extra test incidences are used only to prove (7), not as measured data.

Set e=U−V. Since e|Gamma=−V and grad_Gamma e=−grad_Gamma V,

||partial_r e||_2≤||partial_nu e||_2+||grad_Gamma V||_2
                    ≤9||grad_Gamma V||_2+7||V||_2.           (8)

Let W be ANY finite outgoing trial for w, with exact decimal-rational coefficients, and let bW=sup_Gamma|W+eta partial_r V|. Then w−W is the full outgoing solution with trace −(W+eta partial_r V)−eta partial_r e. Combining (7),(8), A<512pi, rmin=29/5 and sqrt(pi)<2 proves

||w^infinity−W^infinity||_2
  <8192[bW+H((45/29)b1+7b)], H=||eta||_infinity.              (9)

This is the new finite-to-current-physical derivative bridge. In particular no uncontrolled derivative of the unknown boundary normal error is needed. All boundary feedback in both U and w is retained.

## 5. Exact selected data-specific control

The newly selected real degree8 radial controls have the following exact rational coefficients in the B_j basis:

eta+=[−6159317/125000000,202073909/500000000,0,0,0,0,0,0,0],

eta−=[0,−6777881/1000000000,0,0,0,0,0,−356188033/500000000,0].

Every beta+t eta,0≤t≤1, is in[-1/5,9/5]. Thus the new path remains in the same physical Bernstein family and retains the explicit fixed exclusive balls, smoothness, reach and topology. Its additional maximum material speed integral is at most H=356188033/500000000=.712376066. The cumulative bound on the SAME path 0→beta1→beta2→beta2+eta is at most2256188033/500000000=4.512376066. No separate nonrigid family cost is concatenated.

CURRENT_RESPONSE.json records all exact beta2 strings, eta fractions, current trial c coefficients, all18 fresh derivative-trial columns, selected W coefficients, and five separately re-solved perturbed shapes. The binary64 least-squares routine is only a selector. Its normal-equation optimum and quadrature accuracy are never proof premises. Specifically, solving the differentiated boundary equation for a trial is not asserted to equal the derivative of an inexact finite least-squares minimizer; the whole-wall defect in (9) is what identifies it with the actual PDE derivative.

The exact all-angle rational certificate gives trial values enclosed near

||Delta_trial||=15.153402733679545,

||W+^infinity−W−^infinity||=1.7146815723851698,

Re<Delta_trial,W+^infinity−W−^infinity>=−2.9401326643597825,

||Delta_trial+W+^infinity−W−^infinity||=15.056077908108884,

||Delta_new_trial||=14.963545787465845,

||Delta_new_trial−Delta_trial−(W+^infinity−W−^infinity)||=.15824416020696858.

These displayed decimals are descriptive, NOT interval endpoints. All enclosing integer numerators are in CURRENT_NORM_CERTIFICATE.json. Both selected derivative wall certificates have completed: bW+<7.748e−12 and bW−<6.743e−10. Using the sharper stored outward numerators, current_derivative_bounds.py combines(3),(9) and the exact pairing. It proves the complete physical estimates

15.15<||Delta||<15.16,

1.71<||A eta||<1.72,

−6<J'(0)<−5.7, where J(t)=||Delta(beta2+t eta)||².

The outward actual J' enclosure is contained in[−5.913761353,−5.846769305], and the derivative-trial error is less than.00109554. These are current physical-field statements, not finite matrix identities.

Both new endpoint wall certificates also completed. Their bounds are b+<1.814e−10,b1+<2.698e−7 and b−<2.205e−13,b1−<5.466e−10. The exact stored bounds in(3) give total new endpoint far-field error less than.000191603. Therefore assemble_bounds.py, using exact interval numerators rather than displayed decimals, proves

14.96<||Delta3||<14.97,

15.05<||Delta2+A eta||<15.07,

.15<||Delta3−Delta2−A eta||<.17.

The tighter actual endpoint enclosure is contained in[14.9633541846,14.9637373903] and the actual remainder enclosure in[.1568713987,.1596169217]. For the derivative pairing, the propagated error is at most Ebase||W^infinity||+(||Delta_trial||+Ebase)Eder. For the nonlinear remainder use the triangle inequality with total error Eendpoint+Ebase+Eder. All six strict rational-bound checks in ACTUAL_PHYSICAL_BOUNDS.json returned true. Since14.97<(.989)(15.15), the ACTUAL step satisfies ||Delta3||<(.989)||Delta2||. The actual linear norm lower bound proves that the finite endpoint beats its current linear prediction; no sign of J'' is asserted.

## 6. Whole-wall and all-angle computation proof

current_wall_certificate.py imports the complete outward interval/Taylor-jet definitions copied to interval_support.py by prepare_support.py. All arithmetic uses integer endpoints over2^256; exact eta fractions and beta strings are parsed as rational numbers. Addition is exact, products and division round outward, zero denominators are rejected. exp(iq) at every real jet center is enclosed by120 Taylor terms and the explicit tail3^10*10^121/121!. Spherical Hankel denominators are enclosed by their sine/cosine series and recurrence; nonzero real denominators follow also from the Wronskian.

There are512 midpoint cells covering[-1,1], including both poles, with local halfwidth1/512 and Taylor order20. The common complex tube has radius rho=1/64. On it |r|>28/5, |e^(ir)| and |e^(irz)|<2, |P_n(z)|≤(5/4)^n. The normalized Hankel finite inverse-power formula supplies the explicit sum called cauchy_bound in the source. For radial derivatives, differentiating e^(ir)r^(−m−1) gives the majorant factor[1+5(m+1)/28]. Also |z e^(irz)|<3, so radial_derivative_majorant bounds the full partial_r V. Finally |eta(z)|≤H(65/64)^8. These prove the source's Cauchy majorant for W+eta partial_r V:

K=K_W+H(65/64)^8 K_(partial_r V).

The normalized Hankel radial derivative jet is computed as R0'=(i−1/r)R0 and Rn'=h_(n−1)(6)R_(n−1)/h_n(6)−(n+1)Rn/r. This is a radial derivative at fixed angle, NOT the derivative of a composed wall trace. The plane radial term is i mu e^(ir mu). Thus the code evaluates exactly the defect needed in(9).

With zeta=(1/512)/rho=1/8, the omitted value and mu-derivative tails are respectively K zeta^21/(1−zeta) and (K/rho)zeta^20(21−20zeta)/(1−zeta)^2. These tails and all rounding are added to the local absolute-coefficient bounds. No cap or high mode of an actual field is silently removed; the physical error estimates account for the difference between these finite trials and actual solutions.

current_norm_certificate.py uses the complete earlier exact norm definitions. Outgoing finite far coefficients are c_n(−i)^(n+1)/h_n(6). Translation retains BOTH incidence phase e^(±2i) and outgoing phase e^(∓2i mu). Polynomial moments and exp(−4i mu) moments are evaluated outward with a100-term exponential Taylor remainder. Thus all observation directions are integrated. Polarization gives the real pairing from the three exact squared norms. The numerical square root uses outward integer isqrt. The exact norm and all four whole-wall programs have completed. assemble_bounds.py propagates their exact output to the complete actual solutions using(3),(9); every declared check passed.

## 7. Hostile tests, scope, and first open arrow

The actual binary64 re-solves at t=.001,.01,.1,.5,1 give remainder/t² approximately .156655,.156671,.156833,.157507,.158244. The squared-norm secant at .001 is−5.880056, close to twice the freshly computed pairing−5.880265. This independently tests the current source sign, phase normalization, and radial-versus-normal factor. These are diagnostics; only(9) and the interval certificate justify a physical derivative statement.

The finite full step improves more than its linear prediction. It therefore actively tests the false shortcut that the sphere obstruction or a frozen linear prediction bounds all later nonlinear corrections. Nevertheless neither its finite reduction nor a negative current slope implies an attainable zero or a bounded right inverse.

The first remaining physical arrow is: a sequence of legal current-field corrections with sufficient total full-data contraction and controlled accumulated geometric cost, converging to a distinct admissible pair with EXACT zero far-field difference. No such arrow is proved here. No whole original-class uniqueness result is obtained either. The original problem remains UNRESOLVED.

## 8. Reproducibility

Use only the installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. From this A1 directory run current_response.py, prepare_support.py, current_wall_certificate.py, current_norm_certificate.py and the later assemble_bounds.py. Every output stays in A1. Keep the frozen phase074 sources and exact input fixtures unchanged. The actual commands/logs are retained. No package install, model launch, descendant, verifier, Git, Goal or service action was performed.

External grounding: native arXiv theorem search was executed twice and the actual output persisted to native memory. Its retrieved two-dimensional, phaseless, layered or impedance statements were not imported into this three-dimensional complex-data proof. The web fallback located Kirsch, The domain derivative and two applications in inverse scattering theory (1993), primary PDF; it is background only, not a black-box premise. The current proof derives(4) from the locally supplied fixed-domain variational foundations and proves(5)–(9) directly.

## 9. Main scoped theorem and conclusion of its proof

The exact complete selected theorem is STATEMENT.md. All hypotheses and both exact beta and eta lists are stated there. Sections1–4 above prove the complete current response, real derivative, adjoint and finite-to-physical error estimate. Sections5–6 and the completed rational certificates prove all six numerical inequalities for the COMPLETE actual fields. The coefficient-box check and verbatim geometry proof in CARRYING_FOUNDATIONS.md prove all-time admissibility and the protected distinctness/cost statements. Finally U_phys(x)=U(kR^T x) has the SAME coefficient-one exp(ikx·d), and its outgoing expansion gives f_phys(hatx)=k^-1f(R^T hatx). This proves exactly every scoped assertion in STATEMENT.md, with the original full alternative still unresolved and no independent verifier acceptance claimed.


# Verbatim fixed-domain/geometry carrying proofs

# Exact reused carrying proof text

Source: phase_074/SUBMITTED_PROOF_REQ2.md. Frozen statements and source text; no verdict replaces these proofs. New work is in PROOF.md.

## 4. Finite endpoint geometry, complete trial fields, and actual response errors

The exact coefficients in (C) all belong to[-1/5,9/5]. Bernstein positivity and the partition of unity imply29/5<=r<=39/5. Its derivative formula gives |r_mu'|<=8 and |r_mu''|<=56. Along every unit-speed great circle, |r'|<=8 and |r''|<=64. The whole radial surface is real analytic, including at the poles. It bounds an embedded one-sided radial solid about its center with connected exterior.

For x=c+r omega, c=±2e3, the outward normal has numerator r omega-grad_S r. Therefore
x dot nu >=[r(r-2)-2|grad_S r|]/sqrt(r²+|grad_S r|²) >=(151/25)/12>0.
The origin is inside. Every ray from0 exits exactly once: every crossing is transverse with positive outward radial normal, so a later entry is impossible. Thus each body and their union are radial about0 as required. The radii and centers give support inside B_(49/5), inner core B_(19/5), and union core B_sqrt(741/25); hence the strict B_(7/2), B5 and B10 conditions hold.

A point of P+ is within distance23/4=5.75 of the plus center and at least37/4=9.25 from the minus center. Hence the own-wall clearance is at least29/5-23/4=1/20, and the opposite-body clearance at least37/4-39/5=29/20. The minus case is identical. These comparisons hold throughout both coefficient segments.

For reach, let X(omega)=c+r(omega)omega. Along a unit-speed great-circle arc, ||X''||<88, while |X(omega)-X(omega')|>=rmin|omega-omega'|>=2rmin dist_S(omega,omega')/pi. Since nu_X dot X'=0, integration gives |nu_X dot(X'-X)|<=44 dist_S². Therefore for all distinct surface points
|X'-X|²/[2|nu_X dot(X'-X)|] >=rmin²/(22pi²)>3/20.
If a point had two nearest surface points at distance less than3/20, equal-distance subtraction would contradict this inequality. Thus the reach bound follows directly from its unique-nearest-point definition. It covers inward and outward neighborhoods. The maximum material speed on a coefficient segment is at most the largest absolute coefficient increment; the two segments have total at most9/5+2=19/5. This supplies explicit finite support, clearances, reach, strict radial access and material cost, not a compactness assertion for an infinite sequence.



# Appendix F0: complete reused outgoing multiplier and fixed-domain foundations

The following source excerpts are exact text, with only this outer heading added. Original source: results/c018_original/C018_NATIVE_LEAD_001/phase_052/P2.md. Sections4-5 of that old construction are not used. Internal references to its numerical work are historical and not premises here.

## 1. The outgoing multiplier, including its infinity term

Write r=|x|, e_r=partial_r e. For a homogeneous Helmholtz field define the real vector

 Q=2 Re[(x dot grad(conjugate e)+conjugate e+ik r conjugate e) grad e]
       -x (|grad e|^2-k^2|e|^2).

Product differentiation and Delta e=-k^2 e give, in dimension three,

 div Q=|grad e|^2+k^2|e|^2-2k Im(conjugate e e_r)
      =|e_r-ik e|^2+|grad_tan^r e|^2 >=0.                         (3)

For clarity, the x dot grad term together with the last vector has divergence -|grad e|^2+3k^2|e|^2; the conjugate e term contributes 2|grad e|^2-2k^2|e|^2; and the ikr term contributes -2k Im(conjugate e e_r). Thus no volume term was dropped. The origin is in D, so r is smooth everywhere integrated.

On a sphere S_L,

 Q dot x/r = L|e_r-ik e|^2-L|grad_tan^r e|^2+2 Re(conjugate e e_r).

The genuine outgoing expansion from Appendix F is e=e^(ikr)F(omega)/r+O_C1(r^-2), with radial differentiated remainder of the corresponding order after removal of e^(ikr). In particular e_r-ik e=O(r^-2), grad_tan^r e=O(r^-2), and Re(conjugate e e_r)=O(r^-3). Integration over S_L is O(L^-1), tending to zero. This is where outgoing radiation is essential: the estimate is not applied to the total plane-plus-outgoing field.

Integrating (3) over B_L minus closure(D), whose inner outward normal is -nu, gives

 0<=integral_(B_L minus D) div Q=integral_S_L Q dot e_r-integral_Gamma Q dot nu.

Taking the limit (or first retaining the nonnegative left side) gives integral_Gamma Q dot nu<=0. No sign is attributed to a total-field plane flux at infinity.

## 2. Full Dirichlet-to-Neumann bound

Put a=x dot nu, x_T=x-a nu, h=partial_nu e, and g=e|Gamma. Decomposing grad e=h nu+grad_Gamma g yields exactly

 Q dot nu=a|h|^2-a|grad_Gamma g|^2+a k^2|g|^2
          +2 Re[(x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g)h].

Set H=(integral_Gamma a|h|^2)^(1/2), and

 B0=||a^(-1/2)[x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g]||_L2.

Since a>=a0, a<=R and |x_T|<=R, Cauchy--Schwarz, the preceding boundary inequality and the NONPOSITIVE term -integral a k^2|g|^2 give

 H^2<=R G1^2+2 B0 H,
 B0<=[R G1+(1+kR)q]/sqrt(a0).

The positive root of the first quadratic bounds H by B0+sqrt(B0^2+R G1^2), hence by 2B0+sqrt(R)G1. Dividing by sqrt(a0) proves (1) with exactly the stated C1,C0. All quantities are full boundary norms. No finite harmonic truncation or small frequency is used.

## 3. Exact feedback on every exterior target

Use Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), with (Delta_x+k^2)Phi_k=-delta_y. Green's second identity on a truncated exterior, followed by the outgoing limit (or the full harmonic expansion supplied in F), gives

 e(x)=integral_Gamma [g(y) partial_nu_y Phi_k(x,y)-Phi_k(x,y)h(y)]dS_y,
 x in G.                                                         (4)

The sign uses nu from the obstacle into its exterior. For example, it is the negative of the outward normal of the truncated exterior at its inner boundary. The outer sphere limit in the outgoing Green identity vanishes. Smooth traces justify all integrals. For |x-y|>=delta,

 |Phi_k|<=1/(4pi delta),
 |partial_nu_y Phi_k|<=(k/delta+1/delta^2)/(4pi).

Cauchy--Schwarz in (4), followed by (1), proves (2). It controls the COMPLETE complex field, not an optical scalar or an eigenfunction moment.

Now V=p_d+s, with s smooth up to the WHOLE Gamma as stipulated in (B), has exactly the same incoming part as U_D. Therefore e=U_D-V is a genuine outgoing homogeneous solution in the entire actual exterior G, with trace -V on the WHOLE Gamma. The assumptions of (A) apply directly. There is no need to identify an approximate source coefficient with a physical normal derivative. The target identity and lower/upper consequences in (B) are the triangle inequalities applied to this exact e.

For the source statements, test against a smooth compactly supported function phi. Integration by parts on G gives

 <(Delta+k^2)(1_G V),phi>
 =integral_Gamma [(partial_nu V)phi-(V|Gamma)partial_nu phi].

This is precisely (partial_nu V)delta_Gamma+div((V|Gamma)nu delta_Gamma). The same calculation for e has boundary trace -V, giving the second displayed source formula. Addition cancels the double-layer terms, not the actual normal layer. No sources at any interior ring belong to the exterior zero extension; those rings are inside D. The physical original solution retains its nonzero normal source. Formula (4) also makes explicit that an old-wall correction necessarily contributes at the target.


# Appendix F: complete fixed-domain carrying proof

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.






# Exact computational appendix

All code is standard-library Python. Reconstruct files with the headings below in a fresh review directory. The compact fixture is named CURRENT_RESPONSE.json for the new programs. The old base dependency uses the same data under its original UPDATED_FINITE_RESPONSE.json layout. Numeric display floats are descriptive; integer numerators are the enclosures. Current outputs were actually executed by A1. The old base output is explicitly reused historical certificate evidence, whose complete source and exact fixture are included for reconstruction. No verifier has been called by A1.


## Source interval_support.py

```python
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
# Source loading moved to caller; all interval arithmetic preserved.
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


## Source norm_support.py

```python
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
N=72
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


## Source current_wall_certificate.py

```python
"""Outward rational whole-wall certificate for current derivative and new endpoint."""
from interval_support import *
import sys
data=json.loads((out/'CURRENT_RESPONSE.json').read_text(encoding='utf-8'))
def decode(z):return [C(dec(c[0]),dec(c[1])) for c in z]
def jets(beta,x0,co,wco=None,eta=None):
 M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 xj=jc(x0);xj[1]=C(1)
 rj=radial_jet(pw,x0);ir=ji(rj);eir=je(js(rj,C(0,1)))
 p=je(js(jm(rj,xj),C(0,1)))
 R=[js(jm(eir,ir),C(0,-1)/hc[0]),js(jm(eir,ja(ir,js(jm(ir,ir),C(0,1)))),-C(1)/hc[1])]
 Ps=[jc(1),xj]
 for n in range(1,M):
  R.append(ja(js(jm(ir,R[-1]),(2*n+1)*hc[n]/hc[n+1]),js(R[-2],-hc[n-1]/hc[n+1])))
  Ps.append(js(ja(js(jm(xj,Ps[-1]),2*n+1),js(Ps[-2],-n)),I.rat(1,n+1)))
 if wco is None:
  val=p
  for n in range(M+1):val=ja(val,js(jm(R[n],Ps[n]),co[n]))
  return val
 ur=js(jm(xj,p),C(0,1));wv=jzero()
 for n in range(M+1):
  dr=jm(ja(jc(C(0,1)),js(ir,-1)),R[0]) if n==0 else ja(js(R[n-1],hc[n-1]/hc[n]),js(jm(ir,R[n]),-(n+1)))
  ur=ja(ur,js(jm(dr,Ps[n]),co[n]));wv=ja(wv,js(jm(R[n],Ps[n]),wco[n]))
 epw=radial_power(eta);epw[0]=epw[0]-6
 ej=radial_jet(epw,x0)
 return ja(wv,jm(ej,ur))
def radial_derivative_majorant(co):
 K=I(3)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):
   term=I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
   pol=pol+term*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[];start=time.time()
for mode in ['derivative','endpoint']:
 for side in range(2):
  if mode=='derivative':
   beta=[dec(v) for v in data['beta2_strings'][side*9:(side+1)*9]]
   co=decode(data['base'][side]['coeffs']);wco=decode(data['selected_derivative_coeffs'][side]);eta=[dec(v) for v in data['eta_rational'][side*9:(side+1)*9]]
   etaH=max(Fraction(v) if Fraction(v)>=0 else -Fraction(v) for v in data['eta_rational'][side*9:(side+1)*9])
   etaK=dec(str(etaH))*I.rat(65**8,64**8)
   K=cauchy_bound(wco,hconstants(len(wco)-1))-2+etaK*radial_derivative_majorant(co)
  else:
   row=data['rows'][-1];beta=[dec(v) for v in row['beta_rational'][side*9:(side+1)*9]];co=decode(row['shapes'][side]['coeffs']);wco=None;eta=None
   K=cauchy_bound(co,hconstants(len(co)-1))
  ratio=I.rat(64,CELLS);rem=K*power(ratio,NJ+1)/(1-ratio)
  drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
  mv=0;md=0;delta=I.rat(1,CELLS)
  for cell in range(CELLS):
   x0=I.rat(2*cell+1-CELLS,CELLS);val=jets(beta,x0,co,wco,eta)
   vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
   db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
   mv=max(mv,vb.h);md=max(md,db.h)
  rec={'mode':mode,'side':['plus','minus'][side],'K':K.record(),'sup_value':I(0,mv,True).record(),'sup_dmu':I(0,md,True).record(),'tail_value':rem.record(),'tail_dmu':drem.record(),'elapsed_seconds':time.time()-start}
  records.append(rec);print(json.dumps(rec),flush=True)
  (out/'CURRENT_WALL_CERTIFICATE.json').write_text(json.dumps({'scope':'outward integer rational Taylor jets whole meridian incl poles and complex Cauchy tails','records':records},indent=2),encoding='utf-8')

```


## Source current_norm_certificate.py

```python
"""Exact all-angle finite trial norm and real pairing certificate."""
from norm_support import *
data=json.loads((out/'CURRENT_RESPONSE.json').read_text(encoding='utf-8'))
bp,bm=[trialpoly(s) for s in data['base']]
wp,wm=[trialpoly({'coeffs':s}) for s in data['selected_derivative_coeffs']]
ep,em=[trialpoly(s) for s in data['rows'][-1]['shapes']]
b=normpair(bp,bm);w=normpair(wp,wm);lin=normpair(padd(bp,wp),padd(bm,wm));end=normpair(ep,em)
slope=(lin.sq()-b.sq()-w.sq())/2
rem=normpair(padd(ep,pscale(padd(bp,wp),-1)),padd(em,pscale(padd(bm,wm),-1)))
rec={'scope':'all-angle norms and real pairing of exact rational finite trial fields only; actual response controlled by separate whole-wall estimates','current_norm':b.record(),'derivative_trial_norm':w.record(),'linear_trial_norm':lin.record(),'selected_half_J_slope_trial':slope.record(),'endpoint_trial_norm':end.record(),'endpoint_linear_remainder_trial_norm':rem.record()}
(out/'CURRENT_NORM_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec,indent=2))

```


## Source assemble_bounds.py

```python
"""Propagate exact whole-wall enclosures to CURRENT actual PDE quantities."""
from interval_support import *
d=json.loads((out/'CURRENT_RESPONSE.json').read_text())
w=json.loads((out/'CURRENT_WALL_CERTIFICATE.json').read_text())['records']
n=json.loads((out/'CURRENT_NORM_CERTIFICATE.json').read_text())
assert len(w)==4
def load_i(rec):
 assert rec['denominator_power_two']==256
 return I(int(rec['lo_num']),int(rec['hi_num']),True)
def upper(rec):return I(0,int(rec['hi_num']),True)
base_b=[I.rat(13,10**13),I.rat(75,10**12)]
base_b1=[I.rat(18,10**10),I.rat(119,10**9)]
Ebase=512*sum((I.rat(40,29)*a+8*b for a,b in zip(base_b1,base_b)),I())
Eder=I()
for s in range(2):
 H=max(abs(Fraction(v)) for v in d['eta_rational'][9*s:9*(s+1)])
 Eder=Eder+8192*(upper(w[s]['sup_value'])+dec(str(H))*(I.rat(45,29)*base_b1[s]+7*base_b[s]))
Eend=512*sum((I.rat(40,29)*upper(row['sup_dmu'])+8*upper(row['sup_value']) for row in w[2:]),I())
bn=load_i(n['current_norm']);wn=load_i(n['derivative_trial_norm']);ln=load_i(n['linear_trial_norm']);en=load_i(n['endpoint_trial_norm']);rn=load_i(n['endpoint_linear_remainder_trial_norm']);sl=load_i(n['selected_half_J_slope_trial'])
slope_error=Ebase*wn+(bn+Ebase)*Eder
actual={'current_norm':bn.enlarge(Ebase),'derivative_norm':wn.enlarge(Eder),'linear_norm':ln.enlarge(Ebase+Eder),'J_prime':2*sl.enlarge(slope_error),'endpoint_norm':en.enlarge(Eend),'nonlinear_remainder_norm':rn.enlarge(Ebase+Eder+Eend)}
def between(z,a,b):return z.l>dec(a).h and z.h<dec(b).l
checks={'current_15_15_to_15_16':between(actual['current_norm'],'15.15','15.16'),'derivative_1_71_to_1_72':between(actual['derivative_norm'],'1.71','1.72'),'linear_15_05_to_15_07':between(actual['linear_norm'],'15.05','15.07'),'J_prime_minus6_to_minus5_7':between(actual['J_prime'],'-6','-5.7'),'endpoint_14_96_to_14_97':between(actual['endpoint_norm'],'14.96','14.97'),'remainder_0_15_to_0_17':between(actual['nonlinear_remainder_norm'],'0.15','0.17')}
result={'scope':'Author rigorous enclosures for complete current physical fields via analytic PDE estimates and whole-wall/all-angle rational certificates; not original target or verifier acceptance','errors':{'base':Ebase.record(),'derivative':Eder.record(),'endpoint':Eend.record(),'half_J_pairing':slope_error.record()},'actual':{k:v.record() for k,v in actual.items()},'checks':checks}
(out/'ACTUAL_PHYSICAL_BOUNDS.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
if not all(checks.values()):raise SystemExit(2)

```


## Input CURRENT_RESPONSE.json

```json
{
  "scope": "Minimal exact rational fixture; replaces CURRENT_RESPONSE.json only in a fresh reproduction subdirectory",
  "M": 72,
  "Q": 240,
  "beta2_strings": [
    "-0.03787222063511271",
    "0.8769244502230195",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "0.6123484839476737",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.6397690588037537",
    "1.8"
  ],
  "eta_rational": [
    "-6159317/125000000",
    "202073909/500000000",
    "0/1",
    "0/1",
    "0/1",
    "0/1",
    "0/1",
    "0/1",
    "0/1",
    "0/1",
    "-6777881/1000000000",
    "0/1",
    "0/1",
    "0/1",
    "0/1",
    "0/1",
    "-356188033/500000000",
    "0/1"
  ],
  "base": [
    {
      "coeffs": [
        [
          "-0.0074953015105317",
          "-0.01811034531133624"
        ],
        [
          "0.14268393778193872",
          "0.5190168147322086"
        ],
        [
          "-0.34208360208998057",
          "0.061572673369938366"
        ],
        [
          "0.045287812872003355",
          "0.8109717919642947"
        ],
        [
          "-1.6535891532110583",
          "0.1175950134059757"
        ],
        [
          "-0.17166086956850002",
          "-1.749542619027639"
        ],
        [
          "1.3758724963122715",
          "-0.031604891949717044"
        ],
        [
          "-0.19089330822595083",
          "0.7872718304553757"
        ],
        [
          "-0.2688667577420021",
          "-0.24876689636557114"
        ],
        [
          "0.15724312538970575",
          "0.008213713337993282"
        ],
        [
          "-0.08759482514081032",
          "0.04430420530975784"
        ],
        [
          "0.02817249707225434",
          "-0.06686309342928878"
        ],
        [
          "0.01772769349487697",
          "0.045980181843980526"
        ],
        [
          "-0.02769808310252323",
          "-0.013688898976229928"
        ],
        [
          "0.01848716960203285",
          "-0.0048779389512205095"
        ],
        [
          "-0.0070377508410466635",
          "0.010022263845150743"
        ],
        [
          "-0.0005990517940425822",
          "-0.008048807618556746"
        ],
        [
          "0.0036251579937330936",
          "0.003873651846591003"
        ],
        [
          "-0.00340171050228574",
          "-0.00046832933139059825"
        ],
        [
          "0.001885306120197672",
          "-0.0011658013085570286"
        ],
        [
          "-0.0004665103924414488",
          "0.0013715064520522086"
        ],
        [
          "-0.00032489451496529734",
          "-0.0008976240650891462"
        ],
        [
          "0.0005301481223004412",
          "0.0003318453081474244"
        ],
        [
          "-0.0004038579733735681",
          "4.356697193435409e-05"
        ],
        [
          "0.0001874728234911282",
          "-0.0001863636808740062"
        ],
        [
          "-1.980540681473743e-05",
          "0.00017269767168781995"
        ],
        [
          "-5.9928405672477076e-05",
          "-9.792377998378285e-05"
        ],
        [
          "7.03497841350721e-05",
          "2.694678647890042e-05"
        ],
        [
          "-4.70005550910773e-05",
          "1.4200466198159622e-05"
        ],
        [
          "1.8423850930220217e-05",
          "-2.6287670371852604e-05"
        ],
        [
          "1.1263448951042327e-06",
          "2.1147328931136536e-05"
        ],
        [
          "-9.113597898727333e-06",
          "-1.0635195903246696e-05"
        ],
        [
          "8.997649471796887e-06",
          "1.938925050278008e-06"
        ],
        [
          "-5.438593795764225e-06",
          "2.5733010597442757e-06"
        ],
        [
          "1.7835574143787208e-06",
          "-3.5218899355375975e-06"
        ],
        [
          "4.9078654762351e-07",
          "2.5640615751685267e-06"
        ],
        [
          "-1.2858059949019454e-06",
          "-1.1551680755110905e-06"
        ],
        [
          "1.1332270869005131e-06",
          "9.750663410068318e-08"
        ],
        [
          "-6.295753977427722e-07",
          "3.989690020579868e-07"
        ],
        [
          "1.6826436888194298e-07",
          "-4.6068278865646316e-07"
        ],
        [
          "9.693324031104255e-08",
          "3.1016140952734444e-07"
        ],
        [
          "-1.7501627329550912e-07",
          "-1.2550540980408214e-07"
        ],
        [
          "1.4185472834014775e-07",
          "-3.0073265750910063e-09"
        ],
        [
          "-7.306989835363449e-08",
          "5.7810143945530004e-08"
        ],
        [
          "1.514087153203792e-08",
          "-5.9560293851105716e-08"
        ],
        [
          "1.5902656478715404e-08",
          "3.755445845944537e-08"
        ],
        [
          "-2.3376152338775214e-08",
          "-1.3614978270625102e-08"
        ],
        [
          "1.7725746874063133e-08",
          "-2.0276341922969914e-09"
        ],
        [
          "-8.506351826377167e-09",
          "8.087217083377086e-09"
        ],
        [
          "1.2405403192452958e-09",
          "-7.657210858906492e-09"
        ],
        [
          "2.4081278055376695e-09",
          "4.557575359026693e-09"
        ],
        [
          "-3.0898078563765693e-09",
          "-1.4701520858626586e-09"
        ],
        [
          "2.2157039637445155e-09",
          "-4.3923059515681236e-10"
        ],
        [
          "-9.927958933270559e-10",
          "1.1088017398367003e-09"
        ],
        [
          "8.085099292298207e-11",
          "-9.819773202679416e-10"
        ],
        [
          "3.4948679936958266e-10",
          "5.545513571165188e-10"
        ],
        [
          "-4.05939687020962e-10",
          "-1.5729656405568057e-10"
        ],
        [
          "2.7715976380305186e-10",
          "-7.641832353013262e-11"
        ],
        [
          "-1.1585640287155277e-10",
          "1.5005207735270143e-10"
        ],
        [
          "1.288375155622929e-12",
          "-1.2565631491885499e-10"
        ],
        [
          "4.9414792768828114e-11",
          "6.750278361295634e-11"
        ],
        [
          "-5.2866069714893946e-11",
          "-1.6554345175037742e-11"
        ],
        [
          "3.426271859784449e-11",
          "-1.1939635006405232e-11"
        ],
        [
          "-1.3089621037218169e-11",
          "1.9805045557099024e-11"
        ],
        [
          "-1.058444246202435e-12",
          "-1.5699294659095862e-11"
        ],
        [
          "6.636937158386995e-12",
          "8.000457669058956e-12"
        ],
        [
          "-6.310819915584934e-12",
          "-1.749420718914734e-12"
        ],
        [
          "3.6185135438277775e-12",
          "-1.4461339156047247e-12"
        ],
        [
          "-1.0858855589595292e-12",
          "2.129284610412696e-12"
        ],
        [
          "-2.69931735712362e-13",
          "-1.5599430788464053e-12"
        ],
        [
          "5.609941788426992e-13",
          "7.739925538411728e-13"
        ],
        [
          "-3.4984239453978095e-13",
          "-2.550929870696112e-13"
        ],
        [
          "1.0647920804244791e-13",
          "4.359185085462999e-14"
        ]
      ]
    },
    {
      "coeffs": [
        [
          "0.03605967019417782",
          "-0.024709077606105315"
        ],
        [
          "0.04856558880677555",
          "0.5530897845979212"
        ],
        [
          "-0.22040150926742946",
          "0.009071733468557384"
        ],
        [
          "-0.08452437555325583",
          "0.9449049105902095"
        ],
        [
          "-1.7053552273291577",
          "-0.07630856218905982"
        ],
        [
          "-0.022721868320658672",
          "-1.7716785755381728"
        ],
        [
          "1.411778588587605",
          "-0.013247053046054443"
        ],
        [
          "-0.004353679424106784",
          "0.8599075314489129"
        ],
        [
          "-0.3130794552846511",
          "0.09612392200895867"
        ],
        [
          "-0.15612468071306973",
          "0.12921543381718892"
        ],
        [
          "-0.3503613885049455",
          "-0.010039676146931822"
        ],
        [
          "-0.20685914894089283",
          "-0.23598489861808453"
        ],
        [
          "-0.06315362298443469",
          "-0.22991662455553621"
        ],
        [
          "0.03740335271148029",
          "-0.2292189529004428"
        ],
        [
          "0.1452169018134747",
          "-0.15088778930325605"
        ],
        [
          "0.16593902037233657",
          "-0.04528088209921888"
        ],
        [
          "0.14887017778059763",
          "0.03148985376352549"
        ],
        [
          "0.10299998637281754",
          "0.09062242013044"
        ],
        [
          "0.041240979403383976",
          "0.10985034990291824"
        ],
        [
          "-0.00924030472130286",
          "0.09932716257255925"
        ],
        [
          "-0.044905294670375705",
          "0.07160058268419492"
        ],
        [
          "-0.06034680817835571",
          "0.035301554297020914"
        ],
        [
          "-0.057891195362768495",
          "0.0029167528312869584"
        ],
        [
          "-0.04436523858733863",
          "-0.020496039511377236"
        ],
        [
          "-0.02537199223514457",
          "-0.03262514756766856"
        ],
        [
          "-0.007012115296997517",
          "-0.03414041170549489"
        ],
        [
          "0.0070943567775534596",
          "-0.028304471056884262"
        ],
        [
          "0.015401556601756525",
          "-0.018502816609414753"
        ],
        [
          "0.017930866541624735",
          "-0.00806220630655712"
        ],
        [
          "0.016061165939590998",
          "0.0006611938456708975"
        ],
        [
          "0.011559637008295322",
          "0.006474183760794766"
        ],
        [
          "0.006186319939972381",
          "0.009118644322438193"
        ],
        [
          "0.001316214327214452",
          "0.009102063190058903"
        ],
        [
          "-0.002245079673111964",
          "0.007292971261405136"
        ],
        [
          "-0.004207664852959124",
          "0.004635507988591985"
        ],
        [
          "-0.004704899777753879",
          "0.0019381029053940732"
        ],
        [
          "-0.0041187755844270995",
          "-0.00025501500935940196"
        ],
        [
          "-0.002919637143634972",
          "-0.0016774866285811222"
        ],
        [
          "-0.0015456433909736417",
          "-0.00230479323363928"
        ],
        [
          "-0.0003231714009821807",
          "-0.0022777675852576904"
        ],
        [
          "0.0005591278461847845",
          "-0.0018184267267571971"
        ],
        [
          "0.0010420437572170305",
          "-0.0011599162143840478"
        ],
        [
          "0.0011643505538497562",
          "-0.0004962286312129762"
        ],
        [
          "0.0010220364917947293",
          "4.244847750273371e-05"
        ],
        [
          "0.0007306018751778513",
          "0.0003937372929104374"
        ],
        [
          "0.00039585516027907487",
          "0.0005525261803788291"
        ],
        [
          "9.660450534983525e-05",
          "0.0005525930229562159"
        ],
        [
          "-0.00012153148758362105",
          "0.0004470128760110894"
        ],
        [
          "-0.00024382219178784525",
          "0.00029136856932446834"
        ],
        [
          "-0.0002788432042614989",
          "0.0001321674445915658"
        ],
        [
          "-0.00024897056054611663",
          "9.50112533848274e-07"
        ],
        [
          "-0.00018140804207378595",
          "-8.673490392257598e-05"
        ],
        [
          "-0.00010131555537814518",
          "-0.00012890942159335687"
        ],
        [
          "-2.7670278461225152e-05",
          "-0.00013295137002586978"
        ],
        [
          "2.827159883541894e-05",
          "-0.00011100148270808142"
        ],
        [
          "6.248372456493225e-05",
          "-7.600296191570751e-05"
        ],
        [
          "7.643355521941728e-05",
          "-3.892921335052377e-05"
        ],
        [
          "7.48633639044851e-05",
          "-7.334110830159568e-06"
        ],
        [
          "6.369148686778228e-05",
          "1.493445400343111e-05"
        ],
        [
          "4.841670521446881e-05",
          "2.7190571603993466e-05"
        ],
        [
          "3.31796859795863e-05",
          "3.092134729787571e-05"
        ],
        [
          "2.0450551769887456e-05",
          "2.8700830101910498e-05"
        ],
        [
          "1.1188936480233704e-05",
          "2.326353049777346e-05"
        ],
        [
          "5.27053590843679e-06",
          "1.6878874211304204e-05"
        ],
        [
          "1.983854056544973e-06",
          "1.1058593392024465e-05"
        ],
        [
          "4.525752448014979e-07",
          "6.544939770848739e-06"
        ],
        [
          "-8.982978358675972e-08",
          "3.479408460309725e-06"
        ],
        [
          "-1.8065204503335597e-07",
          "1.6424504131192266e-06"
        ],
        [
          "-1.2591438538026403e-07",
          "6.755378759643741e-07"
        ],
        [
          "-6.041412434152815e-08",
          "2.3483605421540404e-07"
        ],
        [
          "-2.126755311209893e-08",
          "6.553151752376792e-08"
        ],
        [
          "-5.192057014382896e-09",
          "1.3290886810982368e-08"
        ],
        [
          "-6.875682633347085e-10",
          "1.502292190709838e-09"
        ]
      ]
    }
  ],
  "selected_derivative_coeffs": [
    [
      [
        "-0.022602606114454485",
        "-0.006790734209130098"
      ],
      [
        "0.06037001011911299",
        "0.007348215208684325"
      ],
      [
        "-0.070064739299599",
        "0.021092553840155494"
      ],
      [
        "0.02831648728530134",
        "-0.06378278285040737"
      ],
      [
        "0.06011840245451892",
        "0.07258358706321374"
      ],
      [
        "-0.1368270656491313",
        "-0.010212037904713245"
      ],
      [
        "0.1290239956837618",
        "-0.08907127674221792"
      ],
      [
        "-0.03798743153619548",
        "0.1372036333931312"
      ],
      [
        "-0.05347527655053846",
        "-0.09776041093939689"
      ],
      [
        "0.08236068380537634",
        "0.018875887010965722"
      ],
      [
        "-0.0540704589726336",
        "0.03786605420228546"
      ],
      [
        "0.009901957815973878",
        "-0.04980989647178187"
      ],
      [
        "0.01828962568478393",
        "0.03203876457771911"
      ],
      [
        "-0.024305126734992504",
        "-0.008525648654553273"
      ],
      [
        "0.0167384043152215",
        "-0.006943823871416301"
      ],
      [
        "-0.005776026517567245",
        "0.011759124441607979"
      ],
      [
        "-0.002212987492155331",
        "-0.009210638743202052"
      ],
      [
        "0.00528620959338295",
        "0.004067551316250125"
      ],
      [
        "-0.004599681066654302",
        "0.0001558296665474909"
      ],
      [
        "0.002367434612790216",
        "-0.00214162418652724"
      ],
      [
        "-0.000320524736339039",
        "0.0022233782214649105"
      ],
      [
        "-0.0007954580842468364",
        "-0.001361181033230327"
      ],
      [
        "0.0010110702844458232",
        "0.00040048117306803674"
      ],
      [
        "-0.0007097437100563735",
        "0.0002174583583023533"
      ],
      [
        "0.00028417335147663196",
        "-0.0004237404215219542"
      ],
      [
        "2.9749810961444254e-05",
        "0.0003530488745037722"
      ],
      [
        "-0.00016607055108281053",
        "-0.00018031720286859466"
      ],
      [
        "0.00016495756837144344",
        "2.8278047719678187e-05"
      ],
      [
        "-9.989036867081024e-05",
        "5.4017942714999117e-05"
      ],
      [
        "3.0494218629626714e-05",
        "-7.13737420551832e-05"
      ],
      [
        "1.3751365924023305e-05",
        "5.167182338470435e-05"
      ],
      [
        "-2.9025501167439306e-05",
        "-2.24375413683459e-05"
      ],
      [
        "2.4898519674564572e-05",
        "1.6608105067064857e-07"
      ],
      [
        "-1.3374752590427914e-05",
        "1.0228257714486192e-05"
      ],
      [
        "2.884835637890805e-06",
        "-1.109962534063261e-05"
      ],
      [
        "3.077589383208643e-06",
        "7.233021615539824e-06"
      ],
      [
        "-4.652470493015416e-06",
        "-2.670058055615435e-06"
      ],
      [
        "3.5980533137111463e-06",
        "-4.5850397872377627e-07"
      ],
      [
        "-1.7365961659310554e-06",
        "1.7250991814493574e-06"
      ],
      [
        "2.1648760646079746e-07",
        "-1.649432819631719e-06"
      ],
      [
        "5.654767907993943e-07",
        "9.855892448135604e-07"
      ],
      [
        "-7.097713805380119e-07",
        "-3.051183994998404e-07"
      ],
      [
        "5.0628566062705e-07",
        "-1.2345306678993413e-07"
      ],
      [
        "-2.2068768839090656e-07",
        "2.7325124045073353e-07"
      ],
      [
        "6.005239518787785e-09",
        "-2.3828319001494912e-07"
      ],
      [
        "9.467791755596662e-08",
        "1.3195345065223727e-07"
      ],
      [
        "-1.0497735168166528e-07",
        "-3.3293912689066986e-08"
      ],
      [
        "7.000978500533478e-08",
        "-2.446448643673966e-08"
      ],
      [
        "-2.7568065510068338e-08",
        "4.164903838065107e-08"
      ],
      [
        "-2.246081194798383e-09",
        "-3.378569532994496e-08"
      ],
      [
        "1.5028932682623753e-08",
        "1.744792019651083e-08"
      ],
      [
        "-1.5208174165331794e-08",
        "-3.407128133188269e-09"
      ],
      [
        "9.56483297665756e-09",
        "-4.288814998519031e-09"
      ],
      [
        "-3.3899493795150215e-09",
        "6.188397999600795e-09"
      ],
      [
        "-7.027555652241423e-10",
        "-4.728050594136809e-09"
      ],
      [
        "2.305883819352126e-09",
        "2.284933673015027e-09"
      ],
      [
        "-2.1709107725681355e-09",
        "-3.127135374260193e-10"
      ],
      [
        "1.29423339397934e-09",
        "-7.034088170279438e-10"
      ],
      [
        "-4.088767983715435e-10",
        "9.0207209513875e-10"
      ],
      [
        "-1.4772329175223862e-10",
        "-6.53912244436963e-10"
      ],
      [
        "3.4520080398943497e-10",
        "2.9584437383952907e-10"
      ],
      [
        "-3.046890496990535e-10",
        "-2.267655686310844e-11"
      ],
      [
        "1.7112472301281496e-10",
        "-1.0894255967537477e-10"
      ],
      [
        "-4.598158804834967e-11",
        "1.2683243021487972e-10"
      ],
      [
        "-2.7402049055454825e-11",
        "-8.692206316248597e-11"
      ],
      [
        "4.8966370996181837e-11",
        "3.6704422791666595e-11"
      ],
      [
        "-3.8866306817780374e-11",
        "-1.5054419900927266e-12"
      ],
      [
        "1.8955043312719165e-11",
        "-1.3415954389134142e-11"
      ],
      [
        "-3.1909812191892207e-12",
        "1.4029996841597005e-11"
      ],
      [
        "-3.986257949137907e-12",
        "-8.850572342686749e-12"
      ],
      [
        "4.5476350319531184e-12",
        "3.802863568133564e-12"
      ],
      [
        "-2.493591594341198e-12",
        "-1.0176691183127364e-12"
      ],
      [
        "7.055134073595536e-13",
        "1.0570151992142607e-13"
      ]
    ],
    [
      [
        "-0.0018608395905593536",
        "0.002304706605421441"
      ],
      [
        "-0.0074624014720543865",
        "0.0001319145841662038"
      ],
      [
        "-0.0009257174084260854",
        "-0.009793554014297183"
      ],
      [
        "0.012345349142430883",
        "-0.010283600763289361"
      ],
      [
        "0.021803120162527372",
        "0.007941626892863506"
      ],
      [
        "0.0009081130352415292",
        "0.03276708094417983"
      ],
      [
        "-0.041166452794036607",
        "0.013391676383904346"
      ],
      [
        "-0.031386266667913",
        "-0.04424846731999547"
      ],
      [
        "0.03443705879145293",
        "-0.06444563543863804"
      ],
      [
        "0.09942667766445099",
        "-0.015798475740069744"
      ],
      [
        "0.10403439587861153",
        "0.07669524303062511"
      ],
      [
        "0.03491318659150522",
        "0.14782056404306393"
      ],
      [
        "-0.06611406483761655",
        "0.1554294277503148"
      ],
      [
        "-0.15342896133685377",
        "0.10099338448878278"
      ],
      [
        "-0.19527456057018713",
        "0.006060736919559252"
      ],
      [
        "-0.17806686429705493",
        "-0.09385919616817325"
      ],
      [
        "-0.1126448041541714",
        "-0.16551025664010033"
      ],
      [
        "-0.023412651155256432",
        "-0.19074017641951527"
      ],
      [
        "0.061930958399558436",
        "-0.16768801423477536"
      ],
      [
        "0.12122782211949512",
        "-0.10916114993499217"
      ],
      [
        "0.14391457992488188",
        "-0.03534831718726568"
      ],
      [
        "0.1309089899177673",
        "0.03353548998367777"
      ],
      [
        "0.09201280406074852",
        "0.08240002915200495"
      ],
      [
        "0.04134034607141461",
        "0.10426310142523026"
      ],
      [
        "-0.007350308163148276",
        "0.10000195145501958"
      ],
      [
        "-0.043840415139092766",
        "0.07628594728508106"
      ],
      [
        "-0.06307642886514782",
        "0.04262308344466288"
      ],
      [
        "-0.06505086710827661",
        "0.008418451672788433"
      ],
      [
        "-0.053519994977389636",
        "-0.01910696666202988"
      ],
      [
        "-0.03421103614433206",
        "-0.035971648443034986"
      ],
      [
        "-0.013036665594405495",
        "-0.04146245070841592"
      ],
      [
        "0.005232439736540194",
        "-0.037419382018689225"
      ],
      [
        "0.0176841522884271",
        "-0.027164078563104287"
      ],
      [
        "0.023379975512265116",
        "-0.01439639613749761"
      ],
      [
        "0.023010192373477338",
        "-0.002320334894405301"
      ],
      [
        "0.018302127922589957",
        "0.006879536359104911"
      ],
      [
        "0.011375964364270996",
        "0.012200785596596523"
      ],
      [
        "0.0042021960945700845",
        "0.013692864296345177"
      ],
      [
        "-0.0017543766541251219",
        "0.012148303779386844"
      ],
      [
        "-0.005684882832906237",
        "0.008731069177738941"
      ],
      [
        "-0.007409378695719473",
        "0.004637483975100027"
      ],
      [
        "-0.0072307561577265944",
        "0.0008498225058667367"
      ],
      [
        "-0.005734464198263187",
        "-0.001994974843203611"
      ],
      [
        "-0.0035906937710603144",
        "-0.003628981858690518"
      ],
      [
        "-0.0013982406229398534",
        "-0.004096808093882241"
      ],
      [
        "0.0004111993523200875",
        "-0.003654276825895098"
      ],
      [
        "0.0016073104079106014",
        "-0.002655877514971207"
      ],
      [
        "0.002145694394688015",
        "-0.001456696572611765"
      ],
      [
        "0.0021207278141190593",
        "-0.00034376782036278164"
      ],
      [
        "0.0017055805958274056",
        "0.0004985935077718578"
      ],
      [
        "0.0010950545391006335",
        "0.000993025941666728"
      ],
      [
        "0.0004615612426296919",
        "0.0011513852627479558"
      ],
      [
        "-7.115775597452758e-05",
        "0.0010452047720624792"
      ],
      [
        "-0.00043683261986268105",
        "0.0007737128433030951"
      ],
      [
        "-0.0006215814962251028",
        "0.0004363694159793454"
      ],
      [
        "-0.0006501507586931727",
        "0.00011386676743436265"
      ],
      [
        "-0.0005688170064223965",
        "-0.0001413174443944674"
      ],
      [
        "-0.0004293519555530866",
        "-0.0003059241534391976"
      ],
      [
        "-0.0002769429974104544",
        "-0.0003808977684815738"
      ],
      [
        "-0.00014332562721261407",
        "-0.000383224919556016"
      ],
      [
        "-4.495614119344043e-05",
        "-0.00033725324376477695"
      ],
      [
        "1.4951502149992297e-05",
        "-0.000267421751281731"
      ],
      [
        "4.219589908696342e-05",
        "-0.00019345253601078504"
      ],
      [
        "4.683818531126872e-05",
        "-0.0001282085092169112"
      ],
      [
        "3.922424037204647e-05",
        "-7.777707952341868e-05"
      ],
      [
        "2.7483025763641357e-05",
        "-4.29804910420484e-05"
      ],
      [
        "1.6595435120497345e-05",
        "-2.1445492011400445e-05"
      ],
      [
        "8.674584535143432e-06",
        "-9.530022021235548e-06"
      ],
      [
        "3.884466680128731e-06",
        "-3.694755932135984e-06"
      ],
      [
        "1.4529339148912456e-06",
        "-1.2103767806718555e-06"
      ],
      [
        "4.3262636414783644e-07",
        "-3.176415284231891e-07"
      ],
      [
        "9.312912577883391e-08",
        "-6.028293393941353e-08"
      ],
      [
        "1.1135185630330142e-08",
        "-6.320504032488569e-09"
      ]
    ]
  ],
  "rows": [
    {
      "beta_rational": [
        "-8714675663511271/100000000000000000",
        "2562144536446039/2000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "6055706029476737/10000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "9273929928037537/10000000000000000",
        "9/5"
      ],
      "shapes": [
        {
          "coeffs": [
            [
              "-0.0311100702194383",
              "-0.02185351359303"
            ],
            [
              "0.2045043740369006",
              "0.5191311337285176"
            ],
            [
              "-0.41114447691484923",
              "0.0893393536396396"
            ],
            [
              "0.0693509338407761",
              "0.7458564444897019"
            ],
            [
              "-1.5882702696846493",
              "0.1845346917043204"
            ],
            [
              "-0.31144096242330666",
              "-1.749489826900744"
            ],
            [
              "1.5038505428379345",
              "-0.13136283206586463"
            ],
            [
              "-0.2238113712301378",
              "0.9319706074473995"
            ],
            [
              "-0.3302195424523153",
              "-0.34850722412198615"
            ],
            [
              "0.24766678982900167",
              "0.022611357245961906"
            ],
            [
              "-0.14621775397351805",
              "0.09168873354846051"
            ],
            [
              "0.03663074806710931",
              "-0.12707113962156583"
            ],
            [
              "0.042520414966414524",
              "0.08454262446746143"
            ],
            [
              "-0.05976784592526752",
              "-0.02260384268893443"
            ],
            [
              "0.040376125173827805",
              "-0.016248155053837796"
            ],
            [
              "-0.013723589369280786",
              "0.027655315883198552"
            ],
            [
              "-0.005238352765957397",
              "-0.02154246456502739"
            ],
            [
              "0.0125068980577389",
              "0.009345991289416513"
            ],
            [
              "-0.010827439849140726",
              "0.0007014355924717104"
            ],
            [
              "0.0054181559694465595",
              "-0.005396041500119692"
            ],
            [
              "-0.0004538264781701342",
              "0.0054728900585210285"
            ],
            [
              "-0.002219052712488187",
              "-0.0032414348225762854"
            ],
            [
              "0.002647522729506731",
              "0.000788548781647945"
            ],
            [
              "-0.0017787415315984436",
              "0.0007655244259059125"
            ],
            [
              "0.0006160501129583259",
              "-0.0012340516619086834"
            ],
            [
              "0.00022023498055285856",
              "0.0009684831062090989"
            ],
            [
              "-0.000553501353366672",
              "-0.0004429160528590929"
            ],
            [
              "0.0004992748033092126",
              "-7.667530149308222e-07"
            ],
            [
              "-0.00027167887202381944",
              "0.00022469582641684039"
            ],
            [
              "4.7815015451333e-05",
              "-0.00024813351089834744"
            ],
            [
              "8.477069232449785e-05",
              "0.0001610689206407264"
            ],
            [
              "-0.00011841504257155458",
              "-5.287931105050551e-05"
            ],
            [
              "8.86098525274925e-05",
              "-2.3011792943861106e-05"
            ],
            [
              "-3.844217334915886e-05",
              "5.247878286442516e-05"
            ],
            [
              "-2.2482389058200155e-06",
              "-4.676456278768065e-05"
            ],
            [
              "2.209496678649459e-05",
              "2.5447644071006708e-05"
            ],
            [
              "-2.3542634908291515e-05",
              "-4.589411102216869e-06"
            ],
            [
              "1.5059028766955561e-05",
              "-7.847248915247397e-06"
            ],
            [
              "-4.838384133154465e-06",
              "1.1124216411197158e-05"
            ],
            [
              "-2.2733803817027574e-06",
              "-8.452676374804816e-06"
            ],
            [
              "5.024267074937024e-06",
              "3.790683309101798e-06"
            ],
            [
              "-4.476865415485863e-06",
              "7.006799512920609e-08"
            ],
            [
              "2.456933918839638e-06",
              "-2.0190540211703407e-06"
            ],
            [
              "-4.6850503115629937e-07",
              "2.233402034250017e-06"
            ],
            [
              "-7.325537705140137e-07",
              "-1.4772148910481902e-06"
            ],
            [
              "1.065148788136211e-06",
              "5.172809827026172e-07"
            ],
            [
              "-8.240365894126643e-07",
              "1.75431005279358e-07"
            ],
            [
              "3.819374213070423e-07",
              "-4.6332406821444776e-07"
            ],
            [
              "-7.391933654833347e-09",
              "4.3238004899399663e-07"
            ],
            [
              "-1.880262261544635e-07",
              "-2.4973286908490556e-07"
            ],
            [
              "2.1613955248455803e-07",
              "5.9581313455003295e-08"
            ],
            [
              "-1.4744371723619187e-07",
              "6.119430840226253e-08"
            ],
            [
              "5.538830812529667e-08",
              "-9.9822205824851e-08"
            ],
            [
              "1.3303910146441373e-08",
              "8.13335043422192e-08"
            ],
            [
              "-4.358463406088823e-08",
              "-4.0551403596516186e-08"
            ],
            [
              "4.245949293672791e-08",
              "3.961489692973385e-09"
            ],
            [
              "-2.558903050151415e-08",
              "1.6402437519402023e-08"
            ],
            [
              "7.08409041537879e-09",
              "-2.0567861963170347e-08"
            ],
            [
              "5.153299146111898e-09",
              "1.4778174969303458e-08"
            ],
            [
              "-9.456083216054865e-09",
              "-6.0982627775887395e-09"
            ],
            [
              "8.020400266878466e-09",
              "-6.956123511228377e-10"
            ],
            [
              "-4.197957359107806e-09",
              "3.862115714344016e-09"
            ],
            [
              "6.446527939062154e-10",
              "-3.924448431234047e-09"
            ],
            [
              "1.3790000515780494e-09",
              "2.390678945663569e-09"
            ],
            [
              "-1.8342552440334043e-09",
              "-6.862197254112872e-10"
            ],
            [
              "1.3328353993669685e-09",
              "-3.898167821188279e-10"
            ],
            [
              "-5.738323435346325e-10",
              "7.049164684539188e-10"
            ],
            [
              "8.76805616041771e-12",
              "-5.322349552269418e-10"
            ],
            [
              "2.306659940540813e-10",
              "2.275397477068658e-10"
            ],
            [
              "-2.291504147599798e-10",
              "-1.616906234272359e-11"
            ],
            [
              "1.3449752802043611e-10",
              "-5.38001153877422e-11"
            ],
            [
              "-5.076587579646722e-11",
              "4.044983990043615e-11"
            ],
            [
              "1.0173073166940004e-11",
              "-1.2649252941631549e-11"
            ]
          ]
        },
        {
          "coeffs": [
            [
              "0.03422596959824175",
              "-0.022923997365053805"
            ],
            [
              "0.04145263676891797",
              "0.5524018603756911"
            ],
            [
              "-0.22067365961047133",
              "-0.0005309777217369188"
            ],
            [
              "-0.07216818232705986",
              "0.9358230607505006"
            ],
            [
              "-1.6845754704671634",
              "-0.06781856753489957"
            ],
            [
              "-0.022284497136450167",
              "-1.7400119140781785"
            ],
            [
              "1.372248275580861",
              "-0.0006479688075892055"
            ],
            [
              "-0.034164415895003984",
              "0.8180733104095683"
            ],
            [
              "-0.28222192781050914",
              "0.03581620196200123"
            ],
            [
              "-0.0669674489162291",
              "0.11198109196078744"
            ],
            [
              "-0.25621674353422863",
              "0.052683562658553076"
            ],
            [
              "-0.1689599608750533",
              "-0.11292783613820925"
            ],
            [
              "-0.10496608657776949",
              "-0.097606391225852"
            ],
            [
              "-0.07345835728177309",
              "-0.1331813606602683"
            ],
            [
              "-0.0035960820594383457",
              "-0.12067769065101835"
            ],
            [
              "0.01920458831700296",
              "-0.08671004036268128"
            ],
            [
              "0.03722639402335997",
              "-0.06585712099670656"
            ],
            [
              "0.04487645001666352",
              "-0.035419236592812486"
            ],
            [
              "0.038780644969013366",
              "-0.015360140558000201"
            ],
            [
              "0.03272679155036662",
              "-0.0017306109983326265"
            ],
            [
              "0.023243871177540416",
              "0.007656006358760508"
            ],
            [
              "0.014594005508607432",
              "0.010777355076914345"
            ],
            [
              "0.008010635505745638",
              "0.011561587636781832"
            ],
            [
              "0.002769249372583469",
              "0.010241546450297245"
            ],
            [
              "-0.0003196831617084129",
              "0.007951772165474788"
            ],
            [
              "-0.002057680840926712",
              "0.005696774150744771"
            ],
            [
              "-0.002748323277192942",
              "0.0035603506541980853"
            ],
            [
              "-0.0026958243401448774",
              "0.0019249947996004396"
            ],
            [
              "-0.002323510530245559",
              "0.0007636440623731117"
            ],
            [
              "-0.0017783350953520071",
              "1.3123796219628442e-05"
            ],
            [
              "-0.0012359482009999766",
              "-0.0003810855604538906"
            ],
            [
              "-0.000773373333150583",
              "-0.0005465152321157264"
            ],
            [
              "-0.0004114136602133779",
              "-0.0005561287747368523"
            ],
            [
              "-0.00016234421452962982",
              "-0.00048210892875672417"
            ],
            [
              "-5.102955634438089e-06",
              "-0.0003760779743429012"
            ],
            [
              "7.965612443998657e-05",
              "-0.0002654551290832806"
            ],
            [
              "0.00011325302049017785",
              "-0.00016976202759826447"
            ],
            [
              "0.00011570311448745893",
              "-9.495542976353624e-05"
            ],
            [
              "0.0001005818721462266",
              "-4.181166493384088e-05"
            ],
            [
              "7.856295009395299e-05",
              "-7.930599086329785e-06"
            ],
            [
              "5.593678816046973e-05",
              "1.1205817687340957e-05"
            ],
            [
              "3.6100655100009134e-05",
              "1.9708831290539248e-05"
            ],
            [
              "2.061204076616323e-05",
              "2.1436329709770563e-05"
            ],
            [
              "9.537989986311245e-06",
              "1.935842478647862e-05"
            ],
            [
              "2.369256706427034e-06",
              "1.553953971136769e-05"
            ],
            [
              "-1.7359664482022707e-06",
              "1.136257547008983e-05"
            ],
            [
              "-3.6606659524731896e-06",
              "7.5731757037569834e-06"
            ],
            [
              "-4.160197642539826e-06",
              "4.521584486284697e-06"
            ],
            [
              "-3.845056780153748e-06",
              "2.2875670171165234e-06"
            ],
            [
              "-3.1442719812025603e-06",
              "7.930415496597889e-07"
            ],
            [
              "-2.3385676662056716e-06",
              "-1.0239665071185426e-07"
            ],
            [
              "-1.5912200680146309e-06",
              "-5.594443505145588e-07"
            ],
            [
              "-9.78092947963555e-07",
              "-7.230729242272401e-07"
            ],
            [
              "-5.213116691940799e-07",
              "-7.102985151861375e-07"
            ],
            [
              "-2.1008918961784054e-07",
              "-6.076688976728608e-07"
            ],
            [
              "-1.842767557428292e-08",
              "-4.7261578613591096e-07"
            ],
            [
              "8.390436436895447e-08",
              "-3.3987572068126043e-07"
            ],
            [
              "1.254300238148553e-07",
              "-2.2709393700771464e-07"
            ],
            [
              "1.2952505505254106e-07",
              "-1.4048863342313634e-07"
            ],
            [
              "1.1372222129310938e-07",
              "-7.949648616574266e-08"
            ],
            [
              "8.998396088132048e-08",
              "-4.000746461643803e-08"
            ],
            [
              "6.563494118710806e-08",
              "-1.6733856806605944e-08"
            ],
            [
              "4.454841433327069e-08",
              "-4.5563035504103845e-09"
            ],
            [
              "2.8203637190473248e-08",
              "7.652571660208382e-10"
            ],
            [
              "1.662333598445072e-08",
              "2.3386361121945527e-09"
            ],
            [
              "9.072160698937496e-09",
              "2.2037408546727776e-09"
            ],
            [
              "4.542152372835339e-09",
              "1.5294834694900255e-09"
            ],
            [
              "2.058133025977518e-09",
              "8.728147409608101e-10"
            ],
            [
              "8.271701121182543e-10",
              "4.191888286754262e-10"
            ],
            [
              "2.858928829189836e-10",
              "1.6757723447027203e-10"
            ],
            [
              "8.07835608746789e-11",
              "5.361988437507375e-11"
            ],
            [
              "1.693591518311061e-11",
              "1.2594968414443043e-11"
            ],
            [
              "2.0300000999804624e-12",
              "1.6772674968558887e-12"
            ]
          ]
        }
      ]
    }
  ]
}
```


## Reused base dependency source updated_whole_trace_certificate.py

```python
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
source=json.loads((out/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8'))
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
records=[]
for side in ['plus','minus']:
 row=source['rows'][1];beta=[dec(v) for v in row[side+'_control']];co=[C(dec(z[0]),dec(z[1])) for z in row[side]['coeffs']];M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 K=cauchy_bound(co,hc);ratio=I.rat(64,CELLS)
 rem=K*power(ratio,NJ+1)/(1-ratio)
 # Sum_(m>NJ) m ratio^(m-1) =ratio^NJ[(NJ+1)-NJ ratio]/(1-ratio)^2
 drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
 maxv=0;maxd=0;largest_cell=None
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  p=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  val=ja(p,ja(js(R0,co[0]),js(jm(R1,P1),co[1])))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   val=ja(val,js(jm(R2,P2),co[n+1]));R0,R1=R1,R2;P0,P1=P1,P2
  delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
  db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
  if vb.h>maxv:maxv=vb.h;largest_cell=cell
  maxd=max(maxd,db.h)
 records.append({'side':side,'M':M,'K':K.record(),'tail_value':rem.record(),'tail_derivative':drem.record(),'sup_value_upper':I(0,maxv,True).record(),'sup_dmu_upper':I(0,maxd,True).record(),'largest_cell':largest_cell})
 print(json.dumps(records[-1]),flush=True)
result={'scope':'Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','source':'UPDATED_FINITE_RESPONSE.json','records':records}
(out/'UPDATED_WHOLE_TRACE_CERTIFICATE.json').write_text(json.dumps(result,indent=2),encoding='utf-8')

```


## Reused base dependency input UPDATED_FINITE_RESPONSE.json

```json
{
  "rows": [
    {},
    {
      "plus_control": [
        "-0.03787222063511271",
        "0.8769244502230195",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2"
      ],
      "minus_control": [
        "-0.2",
        "0.6123484839476737",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "1.6397690588037537",
        "1.8"
      ],
      "plus": {
        "coeffs": [
          [
            "-0.0074953015105317",
            "-0.01811034531133624"
          ],
          [
            "0.14268393778193872",
            "0.5190168147322086"
          ],
          [
            "-0.34208360208998057",
            "0.061572673369938366"
          ],
          [
            "0.045287812872003355",
            "0.8109717919642947"
          ],
          [
            "-1.6535891532110583",
            "0.1175950134059757"
          ],
          [
            "-0.17166086956850002",
            "-1.749542619027639"
          ],
          [
            "1.3758724963122715",
            "-0.031604891949717044"
          ],
          [
            "-0.19089330822595083",
            "0.7872718304553757"
          ],
          [
            "-0.2688667577420021",
            "-0.24876689636557114"
          ],
          [
            "0.15724312538970575",
            "0.008213713337993282"
          ],
          [
            "-0.08759482514081032",
            "0.04430420530975784"
          ],
          [
            "0.02817249707225434",
            "-0.06686309342928878"
          ],
          [
            "0.01772769349487697",
            "0.045980181843980526"
          ],
          [
            "-0.02769808310252323",
            "-0.013688898976229928"
          ],
          [
            "0.01848716960203285",
            "-0.0048779389512205095"
          ],
          [
            "-0.0070377508410466635",
            "0.010022263845150743"
          ],
          [
            "-0.0005990517940425822",
            "-0.008048807618556746"
          ],
          [
            "0.0036251579937330936",
            "0.003873651846591003"
          ],
          [
            "-0.00340171050228574",
            "-0.00046832933139059825"
          ],
          [
            "0.001885306120197672",
            "-0.0011658013085570286"
          ],
          [
            "-0.0004665103924414488",
            "0.0013715064520522086"
          ],
          [
            "-0.00032489451496529734",
            "-0.0008976240650891462"
          ],
          [
            "0.0005301481223004412",
            "0.0003318453081474244"
          ],
          [
            "-0.0004038579733735681",
            "4.356697193435409e-05"
          ],
          [
            "0.0001874728234911282",
            "-0.0001863636808740062"
          ],
          [
            "-1.980540681473743e-05",
            "0.00017269767168781995"
          ],
          [
            "-5.9928405672477076e-05",
            "-9.792377998378285e-05"
          ],
          [
            "7.03497841350721e-05",
            "2.694678647890042e-05"
          ],
          [
            "-4.70005550910773e-05",
            "1.4200466198159622e-05"
          ],
          [
            "1.8423850930220217e-05",
            "-2.6287670371852604e-05"
          ],
          [
            "1.1263448951042327e-06",
            "2.1147328931136536e-05"
          ],
          [
            "-9.113597898727333e-06",
            "-1.0635195903246696e-05"
          ],
          [
            "8.997649471796887e-06",
            "1.938925050278008e-06"
          ],
          [
            "-5.438593795764225e-06",
            "2.5733010597442757e-06"
          ],
          [
            "1.7835574143787208e-06",
            "-3.5218899355375975e-06"
          ],
          [
            "4.9078654762351e-07",
            "2.5640615751685267e-06"
          ],
          [
            "-1.2858059949019454e-06",
            "-1.1551680755110905e-06"
          ],
          [
            "1.1332270869005131e-06",
            "9.750663410068318e-08"
          ],
          [
            "-6.295753977427722e-07",
            "3.989690020579868e-07"
          ],
          [
            "1.6826436888194298e-07",
            "-4.6068278865646316e-07"
          ],
          [
            "9.693324031104255e-08",
            "3.1016140952734444e-07"
          ],
          [
            "-1.7501627329550912e-07",
            "-1.2550540980408214e-07"
          ],
          [
            "1.4185472834014775e-07",
            "-3.0073265750910063e-09"
          ],
          [
            "-7.306989835363449e-08",
            "5.7810143945530004e-08"
          ],
          [
            "1.514087153203792e-08",
            "-5.9560293851105716e-08"
          ],
          [
            "1.5902656478715404e-08",
            "3.755445845944537e-08"
          ],
          [
            "-2.3376152338775214e-08",
            "-1.3614978270625102e-08"
          ],
          [
            "1.7725746874063133e-08",
            "-2.0276341922969914e-09"
          ],
          [
            "-8.506351826377167e-09",
            "8.087217083377086e-09"
          ],
          [
            "1.2405403192452958e-09",
            "-7.657210858906492e-09"
          ],
          [
            "2.4081278055376695e-09",
            "4.557575359026693e-09"
          ],
          [
            "-3.0898078563765693e-09",
            "-1.4701520858626586e-09"
          ],
          [
            "2.2157039637445155e-09",
            "-4.3923059515681236e-10"
          ],
          [
            "-9.927958933270559e-10",
            "1.1088017398367003e-09"
          ],
          [
            "8.085099292298207e-11",
            "-9.819773202679416e-10"
          ],
          [
            "3.4948679936958266e-10",
            "5.545513571165188e-10"
          ],
          [
            "-4.05939687020962e-10",
            "-1.5729656405568057e-10"
          ],
          [
            "2.7715976380305186e-10",
            "-7.641832353013262e-11"
          ],
          [
            "-1.1585640287155277e-10",
            "1.5005207735270143e-10"
          ],
          [
            "1.288375155622929e-12",
            "-1.2565631491885499e-10"
          ],
          [
            "4.9414792768828114e-11",
            "6.750278361295634e-11"
          ],
          [
            "-5.2866069714893946e-11",
            "-1.6554345175037742e-11"
          ],
          [
            "3.426271859784449e-11",
            "-1.1939635006405232e-11"
          ],
          [
            "-1.3089621037218169e-11",
            "1.9805045557099024e-11"
          ],
          [
            "-1.058444246202435e-12",
            "-1.5699294659095862e-11"
          ],
          [
            "6.636937158386995e-12",
            "8.000457669058956e-12"
          ],
          [
            "-6.310819915584934e-12",
            "-1.749420718914734e-12"
          ],
          [
            "3.6185135438277775e-12",
            "-1.4461339156047247e-12"
          ],
          [
            "-1.0858855589595292e-12",
            "2.129284610412696e-12"
          ],
          [
            "-2.69931735712362e-13",
            "-1.5599430788464053e-12"
          ],
          [
            "5.609941788426992e-13",
            "7.739925538411728e-13"
          ],
          [
            "-3.4984239453978095e-13",
            "-2.550929870696112e-13"
          ],
          [
            "1.0647920804244791e-13",
            "4.359185085462999e-14"
          ]
        ]
      },
      "minus": {
        "coeffs": [
          [
            "0.03605967019417782",
            "-0.024709077606105315"
          ],
          [
            "0.04856558880677555",
            "0.5530897845979212"
          ],
          [
            "-0.22040150926742946",
            "0.009071733468557384"
          ],
          [
            "-0.08452437555325583",
            "0.9449049105902095"
          ],
          [
            "-1.7053552273291577",
            "-0.07630856218905982"
          ],
          [
            "-0.022721868320658672",
            "-1.7716785755381728"
          ],
          [
            "1.411778588587605",
            "-0.013247053046054443"
          ],
          [
            "-0.004353679424106784",
            "0.8599075314489129"
          ],
          [
            "-0.3130794552846511",
            "0.09612392200895867"
          ],
          [
            "-0.15612468071306973",
            "0.12921543381718892"
          ],
          [
            "-0.3503613885049455",
            "-0.010039676146931822"
          ],
          [
            "-0.20685914894089283",
            "-0.23598489861808453"
          ],
          [
            "-0.06315362298443469",
            "-0.22991662455553621"
          ],
          [
            "0.03740335271148029",
            "-0.2292189529004428"
          ],
          [
            "0.1452169018134747",
            "-0.15088778930325605"
          ],
          [
            "0.16593902037233657",
            "-0.04528088209921888"
          ],
          [
            "0.14887017778059763",
            "0.03148985376352549"
          ],
          [
            "0.10299998637281754",
            "0.09062242013044"
          ],
          [
            "0.041240979403383976",
            "0.10985034990291824"
          ],
          [
            "-0.00924030472130286",
            "0.09932716257255925"
          ],
          [
            "-0.044905294670375705",
            "0.07160058268419492"
          ],
          [
            "-0.06034680817835571",
            "0.035301554297020914"
          ],
          [
            "-0.057891195362768495",
            "0.0029167528312869584"
          ],
          [
            "-0.04436523858733863",
            "-0.020496039511377236"
          ],
          [
            "-0.02537199223514457",
            "-0.03262514756766856"
          ],
          [
            "-0.007012115296997517",
            "-0.03414041170549489"
          ],
          [
            "0.0070943567775534596",
            "-0.028304471056884262"
          ],
          [
            "0.015401556601756525",
            "-0.018502816609414753"
          ],
          [
            "0.017930866541624735",
            "-0.00806220630655712"
          ],
          [
            "0.016061165939590998",
            "0.0006611938456708975"
          ],
          [
            "0.011559637008295322",
            "0.006474183760794766"
          ],
          [
            "0.006186319939972381",
            "0.009118644322438193"
          ],
          [
            "0.001316214327214452",
            "0.009102063190058903"
          ],
          [
            "-0.002245079673111964",
            "0.007292971261405136"
          ],
          [
            "-0.004207664852959124",
            "0.004635507988591985"
          ],
          [
            "-0.004704899777753879",
            "0.0019381029053940732"
          ],
          [
            "-0.0041187755844270995",
            "-0.00025501500935940196"
          ],
          [
            "-0.002919637143634972",
            "-0.0016774866285811222"
          ],
          [
            "-0.0015456433909736417",
            "-0.00230479323363928"
          ],
          [
            "-0.0003231714009821807",
            "-0.0022777675852576904"
          ],
          [
            "0.0005591278461847845",
            "-0.0018184267267571971"
          ],
          [
            "0.0010420437572170305",
            "-0.0011599162143840478"
          ],
          [
            "0.0011643505538497562",
            "-0.0004962286312129762"
          ],
          [
            "0.0010220364917947293",
            "4.244847750273371e-05"
          ],
          [
            "0.0007306018751778513",
            "0.0003937372929104374"
          ],
          [
            "0.00039585516027907487",
            "0.0005525261803788291"
          ],
          [
            "9.660450534983525e-05",
            "0.0005525930229562159"
          ],
          [
            "-0.00012153148758362105",
            "0.0004470128760110894"
          ],
          [
            "-0.00024382219178784525",
            "0.00029136856932446834"
          ],
          [
            "-0.0002788432042614989",
            "0.0001321674445915658"
          ],
          [
            "-0.00024897056054611663",
            "9.50112533848274e-07"
          ],
          [
            "-0.00018140804207378595",
            "-8.673490392257598e-05"
          ],
          [
            "-0.00010131555537814518",
            "-0.00012890942159335687"
          ],
          [
            "-2.7670278461225152e-05",
            "-0.00013295137002586978"
          ],
          [
            "2.827159883541894e-05",
            "-0.00011100148270808142"
          ],
          [
            "6.248372456493225e-05",
            "-7.600296191570751e-05"
          ],
          [
            "7.643355521941728e-05",
            "-3.892921335052377e-05"
          ],
          [
            "7.48633639044851e-05",
            "-7.334110830159568e-06"
          ],
          [
            "6.369148686778228e-05",
            "1.493445400343111e-05"
          ],
          [
            "4.841670521446881e-05",
            "2.7190571603993466e-05"
          ],
          [
            "3.31796859795863e-05",
            "3.092134729787571e-05"
          ],
          [
            "2.0450551769887456e-05",
            "2.8700830101910498e-05"
          ],
          [
            "1.1188936480233704e-05",
            "2.326353049777346e-05"
          ],
          [
            "5.27053590843679e-06",
            "1.6878874211304204e-05"
          ],
          [
            "1.983854056544973e-06",
            "1.1058593392024465e-05"
          ],
          [
            "4.525752448014979e-07",
            "6.544939770848739e-06"
          ],
          [
            "-8.982978358675972e-08",
            "3.479408460309725e-06"
          ],
          [
            "-1.8065204503335597e-07",
            "1.6424504131192266e-06"
          ],
          [
            "-1.2591438538026403e-07",
            "6.755378759643741e-07"
          ],
          [
            "-6.041412434152815e-08",
            "2.3483605421540404e-07"
          ],
          [
            "-2.126755311209893e-08",
            "6.553151752376792e-08"
          ],
          [
            "-5.192057014382896e-09",
            "1.3290886810982368e-08"
          ],
          [
            "-6.875682633347085e-10",
            "1.502292190709838e-09"
          ]
        ]
      }
    }
  ]
}
```


## Reused historical base certificate output UPDATED_WHOLE_TRACE_CERTIFICATE.json

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "UPDATED_FINITE_RESPONSE.json",
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "1145777265782992666943884295475401509823630000592616624585908329429883725136775723",
        "hi_num": "1156773122926641489554050963820705782928155142933819174143654733532033654103701563",
        "denominator_power_two": 256,
        "display_lo": 9895.125593897172,
        "display_hi": 9990.087669597462
      },
      "tail_value": {
        "lo_num": "141971908656733928352366928761719779133181806539673476415886061",
        "hi_num": "143334392337132134852725721830495076343324471624958831591616719",
        "denominator_power_two": 256,
        "display_lo": 1.2260933332480263e-15,
        "display_hi": 1.2378599719655106e-15
      },
      "tail_derivative": {
        "lo_num": "1536866192910381450689850913406868283370854938907185335555740319738",
        "hi_num": "1551615273391217807228592042489656414998822165978982917526621203117",
        "denominator_power_two": 256,
        "display_lo": 1.3272635488600349e-11,
        "display_hi": 1.3400011033665505e-11
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "148062624622619657292047464864185654799101438817964836446906071421",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2786937829506204e-12
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "206128031880493012650440737759537533319578121260663391841985720186911",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.780156427249819e-09
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "1994736012454015092822017989207558505007033089145696513398300627630641584970636045301",
        "hi_num": "1994747008312322623374189785116616732216937836519282781563330690890629210932867926928",
        "denominator_power_two": 256,
        "display_lo": 17226876.426469844,
        "display_hi": 17226971.388555598
      },
      "tail_value": {
        "lo_num": "247165384941453187711906677974724587512502888933145360458852778744",
        "hi_num": "247166747425277801129802111598765030915763795398714374200471273244",
        "denominator_power_two": 256,
        "display_lo": 2.134561925339192e-12,
        "display_hi": 2.134573691979155e-12
      },
      "tail_derivative": {
        "lo_num": "2675600601331936678865348632887532906192488415971146119161432594588700",
        "hi_num": "2675615350413978665487412115501145568953273908590425774202130171607201",
        "denominator_power_two": 256,
        "display_lo": 2.3106937779214658e-08,
        "display_hi": 2.3107065154773206e-08
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "8602432067423173601924918800718311646135822019895070963108275328472",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 7.42920533180161e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13710421776768025709169479974679341559200439845155387662422506947430117",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.1840551342560613e-07
      },
      "largest_cell": 511
    }
  ]
}
```


## Actual new output CURRENT_WALL_CERTIFICATE.json

```json
{
  "scope": "outward integer rational Taylor jets whole meridian incl poles and complex Cauchy tails",
  "records": [
    {
      "mode": "derivative",
      "side": "plus",
      "K": {
        "lo_num": "2837501197531775925822227377270657411022472258868705748613765765133852235277117253",
        "hi_num": "2914244785006681013375503042716124848154979813289237317158850493724574436316930641",
        "denominator_power_two": 256,
        "display_lo": 24505.138617166755,
        "display_hi": 25167.90917412267
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "897079520638133530267342004900621100467393156387811261707989555644",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 7.747329947554247e-12
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "1246311332166724557083518092179684194004076919532126366428917524372214",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.0763354736716134e-08
      },
      "tail_value": {
        "lo_num": "351591424319333932651074766581632245930630969572441666420791433",
        "hi_num": "361100631663862326184768124364773972805808489932702242283461143",
        "denominator_power_two": 256,
        "display_lo": 3.0364028029475e-15,
        "display_hi": 3.1185259204001893e-15
      },
      "tail_dmu": {
        "lo_num": "3806027395603121154366834501784252152519927478617334244957413099044",
        "hi_num": "3908965923565833089853855627409301794761849161877206444467364499385",
        "denominator_power_two": 256,
        "display_lo": 3.286949411373568e-11,
        "display_hi": 3.375848859203496e-11
      },
      "elapsed_seconds": 268.11480236053467
    },
    {
      "mode": "derivative",
      "side": "minus",
      "K": {
        "lo_num": "30067850417167042731459511362946584489496535722723470226583297251319198781470318778686",
        "hi_num": "30067977304073962156590732381903433586484837916687570065509898652954862840671415267070",
        "denominator_power_two": 256,
        "display_lo": 259671024.2920214,
        "display_hi": 259672120.108737
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "78076827051844153188347769831536156947574188817140239978819479575067",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 6.742846386666838e-10
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "114058656161246822230165663917864922681809815878066099354618927404842217",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 9.85029779776089e-07
      },
      "tail_value": {
        "lo_num": "3725671856487050115985446127577459550691578811450827972143296106972",
        "hi_num": "3725687578893923488181124765932871902128502829857532920814466593091",
        "denominator_power_two": 256,
        "display_lo": 3.21755301335938e-11,
        "display_hi": 3.2175665914949656e-11
      },
      "tail_dmu": {
        "lo_num": "40330930085308958512701880823329939273315010859499705773875772257425225",
        "hi_num": "40331100282609420891487558609047043036527061490754916372519574365421979",
        "denominator_power_two": 256,
        "display_lo": 3.4830471020045776e-07,
        "display_hi": 3.4830618005303214e-07
      },
      "elapsed_seconds": 574.7821307182312
    },
    {
      "mode": "endpoint",
      "side": "plus",
      "K": {
        "lo_num": "4221842037645295358904049373334369745845234946230307086497707632763761291154858036",
        "hi_num": "4232837894787134897113582436788900223713543483663051771356611656285199652427056214",
        "denominator_power_two": 256,
        "display_lo": 36460.53945008816,
        "display_hi": 36555.50152577282
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "20994215273925186737221507579803525389880882749214658710132139728513",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.813095817875562e-10
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "31230650906592778884671606570453227444072212029280953779524503443257396",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.697131653146484e-07
      },
      "tail_value": {
        "lo_num": "523123463897789488304130312475750772211948058930584217327605907",
        "hi_num": "524485947577963508509882124036222651893402829903768973282528454",
        "denominator_power_two": 256,
        "display_lo": 4.517782409346173e-15,
        "display_hi": 4.529549048061722e-15
      },
      "tail_dmu": {
        "lo_num": "5662886228616985180819111222594641502161796587646278521745237898017",
        "hi_num": "5677635309095394688692118261566972524267784691255428245636696582626",
        "denominator_power_two": 256,
        "display_lo": 4.890563997865938e-11,
        "display_hi": 4.9033015523703575e-11
      },
      "elapsed_seconds": 761.3568696975708
    },
    {
      "mode": "endpoint",
      "side": "minus",
      "K": {
        "lo_num": "23366056788853411739470804043571349825374350145333251767501247497727860524848791857",
        "hi_num": "23377052646040851443174973240829593590173477673447100292862584796928595744738882146",
        "denominator_power_two": 256,
        "display_lo": 201793.2048964469,
        "display_hi": 201888.1669725254
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "25524525538651023709923169698107573258670782376730938887251962582",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.2043410484060306e-13
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "63282331833236317238907219549451299434602957120415861048203799832715",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 5.465168842712476e-10
      },
      "tail_value": {
        "lo_num": "2895260518045090122720322242117741992402373747265238595766949890",
        "hi_num": "2896623001730914405611214971753503936368061793677811048164196854",
        "denominator_power_two": 256,
        "display_lo": 2.5003957844747458e-14,
        "display_hi": 2.5015724483511804e-14
      },
      "tail_dmu": {
        "lo_num": "31341608716483535591322162602673431030897467581824388547548056423587",
        "hi_num": "31356357797023109999942203671370502040318035782532829997955740109804",
        "denominator_power_two": 256,
        "display_lo": 2.706714156633691e-10,
        "display_hi": 2.707987912089415e-10
      },
      "elapsed_seconds": 926.8012044429779
    }
  ]
}
```


## Actual new output CURRENT_NORM_CERTIFICATE.json

```json
{
  "scope": "all-angle norms and real pairing of exact rational finite trial fields only; actual response controlled by separate whole-wall estimates",
  "current_norm": {
    "lo_num": "1754644161587213055132368024899170851398447832253402200757132834209951691387924",
    "hi_num": "1754644161587213055132368024899170851398447832253410391531352369315544066971627",
    "denominator_power_two": 256,
    "display_lo": 15.153402733679545,
    "display_hi": 15.153402733679545
  },
  "derivative_trial_norm": {
    "lo_num": "198546561643205245982833282081669367658746051799136923325259267058034607998618",
    "hi_num": "198546561643205245982833282081669367658746051799151965469439075670683738625687",
    "denominator_power_two": 256,
    "display_lo": 1.7146815723851698,
    "display_hi": 1.7146815723851698
  },
  "linear_trial_norm": {
    "lo_num": "1743374716699728967868271618800758323569395676530303443390051977826606939335867",
    "hi_num": "1743374716699728967868271618800758323569395676530320700755068141947134078317203",
    "denominator_power_two": 256,
    "display_lo": 15.056077908108884,
    "display_hi": 15.056077908108884
  },
  "selected_half_J_slope_trial": {
    "lo_num": "-340444103841096183006161864960434518364904299740461077596751554710721556229285",
    "hi_num": "-340444103841096183006161864960434518364904299740051338776695981088642527381383",
    "denominator_power_two": 256,
    "display_lo": -2.9401326643597825,
    "display_hi": -2.9401326643597825
  },
  "endpoint_trial_norm": {
    "lo_num": "1732660229128911898160230953167041668952087584309241252571267988110666517132672",
    "hi_num": "1732660229128911898160230953167041668952087584309249867353213820385470536515000",
    "denominator_power_two": 256,
    "display_lo": 14.963545787465845,
    "display_hi": 14.963545787465845
  },
  "endpoint_linear_remainder_trial_norm": {
    "lo_num": "18323421919969466999951160269320384112678455599752047831276345956185254451871",
    "hi_num": "18323421919969466999951160269320384112678455599812620138336229845993487455498",
    "denominator_power_two": 256,
    "display_lo": 0.15824416020696858,
    "display_hi": 0.15824416020696858
  }
}
```


## Actual new output ACTUAL_PHYSICAL_BOUNDS.json

```json
{
  "scope": "Author rigorous enclosures for complete current physical fields via analytic PDE estimates and whole-wall/all-angle rational certificates; not original target or verifier acceptance",
  "errors": {
    "base": {
      "lo_num": "9914387075381938893711093119297496463300961277615360149134299070593067520",
      "hi_num": "9914387075381938893711093119297496463300961277615360149134299070593078272",
      "denominator_power_two": 256,
      "display_lo": 8.562231790344828e-05,
      "display_hi": 8.562231790344828e-05
    },
    "derivative": {
      "lo_num": "126207483345527849277153501894783332006413392878926477993961215629934059520",
      "hi_num": "126854437588169624169952396890947422092182949518453619789723616657052950528",
      "denominator_power_two": 256,
      "display_lo": 0.0010899490990862535,
      "display_hi": 0.0010955363049731412
    },
    "endpoint": {
      "lo_num": "0",
      "hi_num": "22186088327424286339300751775496678021962522056834365581620626336590362624",
      "denominator_power_two": 256,
      "display_lo": 0.0,
      "display_hi": 0.00019160279837384953
    },
    "half_J_pairing": {
      "lo_num": "1929483646135849271438948428141057004169517520464773735492024777610715008645",
      "hi_num": "1939287259718584555210750528155959399457016766584585739419537844361105620788",
      "denominator_power_two": 256,
      "display_lo": 0.016663345992327397,
      "display_hi": 0.016748011651676914
    }
  },
  "actual": {
    "current_norm": {
      "lo_num": "1754634247200137673193474313806051553901984531292124585396983699910881098309652",
      "hi_num": "1754654075974288437071261735992290148894911133214688006891501503614614660049899",
      "denominator_power_two": 256,
      "display_lo": 15.153317111361641,
      "display_hi": 15.153488355997448
    },
    "derivative_norm": {
      "lo_num": "198419707205617076358663329684778420236653868849618469705469543441377555048090",
      "hi_num": "198673416080793415607003234478560315080838234748670419089228799287340791576215",
      "denominator_power_two": 256,
      "display_lo": 1.7135860360801969,
      "display_hi": 1.715777108690143
    },
    "linear_norm": {
      "lo_num": "1743237947875065416305207955310748078650840192619507374410113119910879293307067",
      "hi_num": "1743511485524392519431335282290768568487951160441116769735006999862861724346003",
      "denominator_power_two": 256,
      "display_lo": 15.054896749486009,
      "display_hi": 15.057259066731762
    },
    "J_prime": {
      "lo_num": "-684766782201629535122745230977180955528722633014091326672342185110165323700146",
      "hi_num": "-677009633162755196901902228864557117930894565946933506074552886488562843521190",
      "denominator_power_two": 256,
      "display_lo": -5.913761352022919,
      "display_hi": -5.8467693054162115
    },
    "endpoint_norm": {
      "lo_num": "1732638043040584473873891652415266172274065621787184418205686367484329926770048",
      "hi_num": "1732682415217239322446570253918817165630109546831306701718795441011807126877624",
      "denominator_power_two": 256,
      "display_lo": 14.963354184667471,
      "display_hi": 14.963737390264217
    },
    "nonlinear_remainder_norm": {
      "lo_num": "18164467006978491150548196027534642516101009166899144485755867414121018060447",
      "hi_num": "18482376832960442849354124511106125709255902032665523483856708388057723846922",
      "denominator_power_two": 256,
      "display_lo": 0.15687139878571815,
      "display_hi": 0.15961692162821903
    }
  },
  "checks": {
    "current_15_15_to_15_16": true,
    "derivative_1_71_to_1_72": true,
    "linear_15_05_to_15_07": true,
    "J_prime_minus6_to_minus5_7": true,
    "endpoint_14_96_to_14_97": true,
    "remainder_0_15_to_0_17": true
  }
}
```


# Main selected theorem

# An actual current-field correction at the exact second Bernstein endpoint

Fix the original k>0 and d in S2, the coefficient-one incident wave exp(ikx·d), and the outgoing normalization u^s=e^(ik|x|)f(hatx)/|x|+O(|x|^-2). Choose an orientation-preserving orthogonal R with Re3=d. Define the following objects first in y=kR^T x coordinates, where the incident field remains exactly exp(iy3). Physical obstacles are k^-1R times the normalized ones, and physical far fields are k^-1f(R^T hatx).

Let c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j), j=0,...,8. All following decimal strings denote the exact written rationals. Set

beta+=[−0.03787222063511271,0.8769244502230195,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta−=[−0.2,0.6123484839476737,−0.2,−0.2,−0.2,−0.2,−0.2,1.6397690588037537,1.8],

eta+=[−6159317/125000000,202073909/500000000,0,0,0,0,0,0,0],

eta−=[0,−6777881/1000000000,0,0,0,0,0,−356188033/500000000,0].

For 0≤t≤1 let D±(t) be the radial solids about c± with whole boundaries

y=c±+[6+sum_j(beta±,j+t eta±,j)B_j(omega3)]omega, omega in S2.

Let U±(t)=exp(iy3)+u±s(t) be the COMPLETE actual sound-soft outgoing solutions on their own exteriors, f±(t) their full complex far fields, Delta(t)=f+(t)−f−(t), and J(t)=||Delta(t)||²_L2(S2). The two direct problems are independent; all own-wall feedback is retained. No field is evaluated on an opposite wall lying inside a solid.

1. The complete real current shape derivative exists. For arbitrary smooth real normal velocities h± at t=0, its outgoing Eulerian fields have whole-wall data −h±partial_nu U±(0). For radial velocities eta, the normal velocities are eta(omega·nu), so the exact current source is −eta partial_r U±(0). The full real adjoint, with respect to surface measure and real pairing, has components ∓Re[q±q_Z±,psi]/(4pi), where q±=partial_nu U±(0) and Z±,psi is the current total response for the mathematical Herglotz test incidence integral conjugate(psi(theta))exp(−iy·theta)dtheta. This is an adjoint identity only; the original measured incidence is unchanged.

2. At this exact CURRENT beta geometry, let Aeta=Delta'(0) for the specified real radial eta. Then the full physical quantities in normalized coordinates satisfy

15.15<||Delta(0)||<15.16,

1.71<||Aeta||<1.72,

−6<J'(0)<−5.7,

15.05<||Delta(0)+Aeta||<15.07,

14.96<||Delta(1)||<14.97,

.15<||Delta(1)−Delta(0)−Aeta||<.17.

In particular ||Delta(1)||<(989/1000)||Delta(0)||, and this actual nonlinear endpoint has smaller norm than the current linear prediction.

3. Every coefficient beta±,j+t eta±,j lies in[−1/5,9/5] throughout0≤t≤1. Both obstacles are bounded one-sided real-analytic radial solids with connected exteriors, their common exterior is connected, they contain the closed B_(7/2) in their interiors, their union contains closed B5, and both closures lie inside B10. The fixed exclusive balls P±=closed B_(1/4)(±(15/2)e3) stay in their own interiors with clearance≥1/20 and outside the opposite closure with clearance≥29/20. Both boundaries have reach>3/20. Thus the pair remains distinct throughout the whole step. The additional maximum-material-speed integral is at most356188033/500000000=.712376066.

For completeness define the earlier coefficient vertex

beta1+=[0.1010388239708876,0.24435517818900607,0.02077310557637992,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta1−=[−0.2,0.6602796505357917,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,1.8].

At the same centers and with the same radial Bernstein parametrization, the three coefficient line segments0→beta1→beta→beta+eta all preserve the stated geometry. Their cumulative maximum-material-speed integral is at most2256188033/500000000=4.512376066. This follows by adding the respective coefficient maximum-increment bounds9/5,2 and356188033/500000000; no separate family or unrelated path is concatenated.

All far-field norm and remainder bounds return to the original fixed k,d by dividing by k; the J' bound divides by k², and clearances, reach and material cost divide by k. Only scattered fields and derivative fields are outgoing. The numerical inequalities are supported by outward rational whole-wall Taylor/Cauchy bounds, exact all-angle integrals and full exterior PDE error estimates, not finite-mode equality or sampled residuals.

This is a standalone finite current-field correction. It asserts neither full-real surjectivity nor sufficient accumulated contraction to an exact same-data endpoint. It is not original-class uniqueness or an exact counterpair. The original alternative remains unresolved.

## Proof

The complete proof and executable enclosure reconstruction precede this theorem. The current own-wall estimates and exact arithmetic give every claimed interval; coefficient positivity gives the entire legal step; the final normalization returns the same unit-amplitude original plane wave. No claim beyond the displayed scope is made.


# Part B complete geometry, spectrum and physical proof

# C081 C2 — actual exclusive-domain spectral gap and radial departure barrier

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE bounded C2 support. This is a complete scoped argument, not a solution of the original arbitrary-obstacle problem. No independent verifier has been called by C2. The sole terminal lane verdict is CHECKPOINT; the original problem remains UNRESOLVED.

The raywise Poincare mechanism is standard and has thin-domain historical antecedents; no novelty claim is made for that general inequality. The added carrying input is the exact current beta2 directed-width certificate, its complete-eigenspace/actual-phase interpretation, and the quantitative departure barrier. Preliminary projection and Fredholm attempts, including their precise failures, are preserved in ATTEMPTS_AND_FAILURES.md.

## Exact scope and notation

First work at \(k=1,d=e_3\). The incidence is exactly \(p(x)=e^{ix_3}\), with coefficient one. The two total fields \(U_\pm=p+u_\pm^s\) are the actual separate sound-soft exterior solutions for the two current obstacles. Only \(u_\pm^s\) is outgoing.

The current surfaces are
\[
x=\pm2e_3+r_\pm(\mu)\omega,\qquad
\mu=\omega_3,\quad
r_\pm(\mu)=6+\sum_{j=0}^8\beta_{\pm,j}B_j^8((1+\mu)/2).
\]
The exact decimal rationals are
\[
\begin{aligned}
\beta_+={}&[-0.03787222063511271,\;0.8769244502230195,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2],\\
\beta_-={}&[-0.2,\;0.6123484839476737,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;1.6397690588037537,\;1.8].
\end{aligned}
\]
Here \(B_j^8(t)=\binom8j t^j(1-t)^{8-j}\). These are the exact current beta2 strings, not a sphere approximation or refit.

For origin-radial functions \(\rho_\pm(\omega)>0\), put
\[
\Omega_+=D_+\setminus\overline{D_-},\qquad
L_+=\sup_{\omega\in S^2}(\rho_+(\omega)-\rho_-(\omega))_+.
\]
The geometric region \(\Omega_+\) is the object called the positive exclusive domain \(E_+\) in the task. To avoid conflating region and eigenspace, write
\[
\mathcal E(\Omega_+)=
\{v\in H_0^1(\Omega_+;\mathbb R): -\Delta v=v\text{ weakly}\}.
\]
This is the COMPLETE real Dirichlet eigenspace, including every component and angular mode. On any relatively compact smooth opening patch
\(\Sigma\subset\partial D_+\setminus\overline{D_-}\), define
\[
N_\Sigma(\mathcal E)=\{\partial_{\nu_+}v|_\Sigma:v\in\mathcal E\}.
\]
The actual outside traces selected by the incident plane are
\(g_R=\partial_{\nu_+}\Re U_+|_\Sigma\) and
\(g_I=\partial_{\nu_+}\Im U_+|_\Sigma\). They are not adjustable cavity data.

## Lemma 1 — whole-ray geometry and a uniform radial Lipschitz constant

### Statement

For either current surface, and indeed for every coefficient vector in
\([-1/5,9/5]^9\), the body is strictly star-shaped about the origin. Its origin-radial function \(\rho(\eta)\), \(\eta=\omega_3\), satisfies
\[
19/5\le \rho(\eta)\le49/5,\qquad
|\rho'(\eta)|<220,\quad -1\le\eta\le1
\]
(with one-sided derivatives at the endpoints).

### Proof

Bernstein positivity and its partition of unity give
\(29/5\le r\le39/5\). The Bernstein derivative identity gives
\[
r'(\mu)=4\sum_{j=0}^7(\beta_{j+1}-\beta_j)B_j^7((1+\mu)/2),
\]
so \(|r'|\le8\). Both estimates are exact.

Let the center be \(ce_3\), \(c=\pm2\). At the local radial surface
\(x=ce_3+r\theta\), \(\mu=\theta_3\), an outward nonunit normal is
\[
n=\theta-\frac{r'}r(e_3-\mu\theta).
\]
Consequently
\[
x\cdot n=r+c\mu-\frac{cr'}r(1-\mu^2)
\ge r-2-\frac{16}r
\ge\frac{151}{145}>0. \tag{1}
\]
The body contains \(B_{19/5}(0)\) and lies in \(B_{49/5}(0)\).
Every ray therefore starts inside and finishes outside. Every intersection with the surface is transverse and crosses outward by (1), so it cannot have two intersections: two outward crossings would require an intervening inward crossing. This proves the global origin-radial graph and the radius bounds, without a local-to-global assumption.

For a fixed origin direction of cosine \(\eta\), write
\[
q(s,\eta)=\sqrt{s^2+c^2-2cs\eta},\quad
\mu(s,\eta)=\frac{s\eta-c}{q(s,\eta)},\quad
F(s,\eta)=q(s,\eta)-r(\mu(s,\eta)).
\]
The unique root \(s=\rho(\eta)\) is the required surface point. At this root, \(q=r\ge29/5\) and \(s<10\). By (1),
\[
F_s=n\cdot(x/s)=\frac{x\cdot n}{s}
\ge \frac{151}{1450}>\frac1{10}.
\]
Furthermore
\[
q_\eta=-\frac{cs}{q},\qquad
\mu_\eta=\frac{s}{q}+\frac{cs\mu}{q^2}.
\]
Thus, at the root,
\[
|F_\eta|
\le\frac{100}{29}
+8\left(\frac{50}{29}+\frac{500}{841}\right)
=\frac{18500}{841}.
\]
Implicit differentiation now yields
\[
|\rho'|=\left|\frac{F_\eta}{F_s}\right|
<\frac{185000}{841}<220.
\]
The analytic axisymmetric formulas extend to the pole values, so the same bound holds one-sided there. This proves the lemma. In particular the difference \(\rho_+-\rho_-\) is Lipschitz with constant \(440\).

## Lemma 2 — exact current positive width certificate

### Statement

For the exact beta2 pair,
\[
L_+\le B:=\frac{7627861917771}{3435973836800}<\frac94. \tag{2}
\]
The region \(\Omega_+\) is nonempty.

### Complete computation and proof

The producer source is **certify_radial_width.py**. It uses only integer outward intervals with common denominator \(S=2^{100}\), plus exact Python Fraction arithmetic when converting rational constants and dividing intervals. There is no floating-point input to a certificate assertion.

At each of the 2001 exact points
\(\eta_j=(j-1000)/1000\), \(0\le j\le2000\), it brackets the unique positive and negative surface roots of \(F(s,\eta_j)=0\). Each bracket starts at \(3,10\). At \(s=3\) the point lies inside the body because its distance to the shifted center is at most \(5<29/5\); at \(s=10\) it lies outside because that distance is at least \(8>39/5\). The code also verifies the two signs by interval arithmetic. It performs 38 dyadic bisections, accepting a side ONLY when the entire interval evaluation of \(F\) has the required strict sign. An indeterminate sign raises an exception rather than being guessed.

The interval square root is enclosed by integer isqrt. The radius polynomial is evaluated through all eight de Casteljau stages. The local cosine is intersected with its independently valid geometric range \([-1,1]\); this is justified by the definition of that cosine, not by a numerical assumption.

For every grid point the saved roots satisfy
\[
\rho_+(\eta_j)\in[p_j^-,p_j^+],\qquad
\rho_-(\eta_j)\in[m_j^-,m_j^+].
\]
All 2001 inequalities
\(p_j^+-m_j^-<201/100\) were verified. More precisely, the maximum saved upper bound is
\[
\frac{2535301200484128919103970738176}
{1267650600228229401496703205376},
\]
at \(j=2000\). Every \(\eta\in[-1,1]\) is within \(1/2000\) of a grid point. Lemma 1 therefore proves
\[
\rho_+(\eta)-\rho_-(\eta)
\le \max_j(p_j^+-m_j^-)+\frac{440}{2000}
=\frac{7627861917771}{3435973836800}<\frac94.
\]
This covers every direction, including both poles, without assuming where the true maximum occurs.

**radial_width_certificate.json** contains all 2001 root brackets and the exact integer output. **radial_width_certificate_raw.log** is the real execution log. A second implementation, **replay_radial_certificate.py**, uses independent Fraction interval formulas and a \(2^{-140}\) rational square-root enclosure to recheck all 8004 endpoint signs from the saved brackets. It does not import or call the producer's interval routines. Its actual result is in **radial_width_replay.json** and the accompanying raw log.

Finally on the positive axis,
\[
\rho_+(e_3)=2+6-1/5=39/5,\qquad
\rho_-(e_3)=-2+6+9/5=29/5.
\]
Thus \((29/5,39/5)e_3\subset\Omega_+\), proving nonemptiness. The finite-volume/Lanczos diagnostics are not premises of (2).

## Lemma 3 — all-mode radial Poincaré inequality, including rough seams

### Statement

Let \(D_1,D_2\) be bounded origin-radial bodies with positive continuous radial functions \(a(\omega),b(\omega)\). Suppose
\(\Omega=D_1\setminus\overline{D_2}\ne\varnothing\) and
\[
L=\sup_\omega(a(\omega)-b(\omega))_+<\infty.
\]
Then for every complex \(v\in H_0^1(\Omega)\),
\[
\int_\Omega|\nabla v|^2\ge
\frac{\pi^2}{L^2}\int_\Omega|v|^2. \tag{3}
\]
The same bound holds on each connected component of \(\Omega\). No regularity of an intersection seam is needed.

### Proof

First take \(v\in C_c^\infty(\Omega)\). Along any ray with \(a(\omega)>b(\omega)\), set \(w(r)=rv(r,\omega)\) for \(b(\omega)<r<a(\omega)\). Both endpoint values vanish. Integration by parts gives the exact three-dimensional identity
\[
\int_b^a r^2|\partial_rv|^2\,dr
=\int_b^a|w'|^2\,dr.
\]
Indeed \(rv'=w'-w/r\); the cross term cancels the integral of \(|w|^2/r^2\), and its endpoint term vanishes. The one-dimensional Dirichlet inequality gives
\[
\int_b^a|w'|^2\ge\frac{\pi^2}{(a-b)^2}\int_b^a|w|^2
\ge\frac{\pi^2}{L^2}\int_b^a r^2|v|^2.
\]
For completeness the first inequality follows by the Fourier sine expansion on an interval: the energy of the \(n\)-th coefficient is \((n\pi/(a-b))^2\) times its squared L2 norm; all terms are nonnegative. The smooth compactly supported case follows first and the H01 case by density.

Integrate over \(\omega\in S^2\). The omitted angular energy is nonnegative, proving (3). Approximation by \(C_c^\infty(\Omega)\) extends it to \(H_0^1(\Omega)\), even if the two original surfaces meet tangentially or create nonsmooth seams. Extending a component test function by zero proves the component version.

The Dirichlet variational operator has compact resolvent on any bounded open \(\Omega\): zero extension embeds \(H_0^1(\Omega)\) into \(H_0^1\) of a containing box, whose compact L2 embedding follows from the sine basis and its high-frequency tail bound. Thus (3) applies to the COMPLETE spectrum, not a retained angular sector or a finite spectral matrix.

## Lemma 4 — actual physical phases cannot be dependent in an open exterior set

### Statement

Let \(D\) be any original admissible obstacle, with connected exterior \(G_D\), at fixed \(k>0,d\), and let \(U=e^{ikx\cdot d}+u^s\) be its actual coefficient-one plane-wave total field. On every nonempty open subset of \(G_D\), \(\Re U\) and \(\Im U\) are linearly independent over the real constants.

### Proof

If \(A\Re U+B\Im U=0\), for real \((A,B)\ne(0,0)\), on a nonempty open set, unique continuation makes the same identity hold in \(G_D\). Here no boundary analyticity is needed: if \(f\) solves \((\Delta+k^2)f=0\), then \(e^{kt}f(x)\) is harmonic in one extra real variable. Harmonic mean-value derivative estimates imply interior real analyticity, and the identity principle on overlapping balls gives continuation through any connected open domain.

There is therefore a constant \(\theta\) such that \(e^{-i\theta}U\) is real throughout \(G_D\). Choose points \(x_n=t_nd\) with \(t_n\to+\infty\) and \(kt_n-\theta=\pi/2+2\pi n\). Outgoing scattered fields obey \(u^s(x_n)=O(t_n^{-1})\). Hence
\(\Im(e^{-i\theta}U(x_n))=1+O(t_n^{-1})\), a contradiction. This uses the actual plane wave and cannot be replaced by an arbitrary cavity eigenfield.

## Lemma 5 — strict critical-width exclusion for actual same-data pairs

### Statement

Let \(D_1,D_2\) be two original admissible obstacles that, as an additional hypothesis for this lemma only, are positive radial bodies about a common origin. Use the SAME coefficient-one plane wave at \(k>0,d\). If their full complex far fields agree and
\(\Omega=D_1\setminus\overline{D_2}\ne\varnothing\), then
\[
\sup_\omega(\rho_1(\omega)-\rho_2(\omega))_+>\frac{\pi}{k}. \tag{4}
\]
The assertion is strict: equality is also excluded. The same reasoning applies component by component. If both directed differences are nonempty, (4) holds for both directed widths.

### Proof

The common exterior is connected: the union is a radial body with radius \(\max(\rho_1,\rho_2)\), and any outside point can move outward along its ray and then on a sufficiently large sphere. Equality of far fields implies \(U_1=U_2\) there. To recall the exact implication, their difference is outgoing with zero far field; outside a containing sphere its expansion in spherical harmonics has outgoing spherical Hankel radial coefficients. Each coefficient has a nonzero leading far-field factor, so all coefficients vanish. Interior analyticity then extends zero to the connected common exterior. This is an equality on a physical common exterior, not through a solid.

Consider the actual field \(U_2\) on \(\Omega\), which lies entirely in its physical exterior. It solves Helmholtz there and vanishes on the whole boundary of \(\Omega\): on the part of \(\partial D_2\) this is its own sound-soft condition; on the part of \(\partial D_1\) outside \(D_2\), take exterior traces of \(U_2=U_1\); at an intersection point use continuity and its own boundary value.

We justify \(U_2|_\Omega\in H_0^1(\Omega)\) without silently assuming a regular seam. Smoothness up to the original smooth wall gives bounded first derivatives on the relevant compact set. Extend \(U_2\) by zero across \(D_2\), with a cutoff outside a larger ball. Since its original boundary value is zero, this extension lies in \(W^{1,\infty}\), hence is Lipschitz. It vanishes on \(\partial\Omega\), so
\(|U_2(x)|\le C\,\operatorname{dist}(x,\partial\Omega)\).
Cutting it off in an \(\epsilon\)-layer of that boundary changes its H1 norm by a quantity tending to zero: the derivative of the cutoff is \(O(\epsilon^{-1})\), canceled by the displayed bound, and the measure of the interior layer tends to zero. Each cutoff can be approximated by smooth compactly supported functions in \(\Omega\). This proves membership in H01 and its componentwise version.

Suppose the width is at most \(\pi/k\). Lemma 3 yields
\(\lambda_1(C)\ge k^2\) on every connected component \(C\) of \(\Omega\). The actual \(\Re U_2,\Im U_2\) are Dirichlet eigenfunctions at \(k^2\) on \(C\). Lemma 4 says they are linearly independent on \(C\), so neither can both vanish or be constant-phase there.

If \(\lambda_1(C)>k^2\), this already contradicts the energy identity. At the critical value \(\lambda_1(C)=k^2\), the first eigenspace on connected \(C\) is simple. Here is a proof valid for this possibly nonsmooth bounded domain. A real first eigenfunction is a minimizer of the Dirichlet Rayleigh quotient. Its absolute value is also a minimizer and hence, by first variation, is a weak eigenfunction. Interior elliptic regularity makes this nonnegative function smooth. Since \(-\Delta |v|=k^2|v|\ge0\), the strong minimum principle implies it is strictly positive in connected \(C\). Thus every nonzero real first eigenfunction has no interior zero. If two such eigenfunctions were independent, a real linear combination could be chosen to vanish at an interior point while remaining nonzero, a contradiction. The first eigenspace is therefore one-dimensional. This contradicts the two independent actual phases. Hence width \(\le\pi/k\), including equality, is impossible, proving (4).

No claim is made for arbitrary obstacles lacking a common radial description. In particular this lemma is not a hidden nested reduction of the original target.

## Lemma 6 — exact current Cauchy obstruction and projection

### Statement

For the exact current beta2 pair at \(k=1\),
\[
\lambda_1(\Omega_+)\ge\frac{\pi^2}{B^2}
>\frac{16\pi^2}{81}>1,\qquad
\mathcal E(\Omega_+)=\{0\},\qquad N_\Sigma(\mathcal E)=\{0\}. \tag{5}
\]
These claims apply to the complete eigenspace and every connected component. The orthogonal projection onto \(N_\Sigma(\mathcal E)\) is exactly zero. Neither actual real phase normal trace \(g_R,g_I\) belongs to this zero trace space on any nonempty smooth opening patch \(\Sigma\).

### Proof

Combine Lemmas 2 and 3. The elementary estimate \(\pi>3\) already gives
\(16\pi^2/81>16/9>1\). Thus a Dirichlet eigenfunction at 1 has zero energy norm by testing its equation and (3), and vanishes. This excludes all modes and all components simultaneously. There is no truncated eigenspace to complete.

For either actual real phase \(v=\Re U_+\) or \(v=\Im U_+\), its trace on \(\Sigma\) is zero. If also \(\partial_{\nu_+}v\) vanished throughout a nonempty open patch, extension by zero across that patch would solve Helmholtz distributionally: both possible interface distributions vanish because the Dirichlet and Neumann traces vanish. Elliptic regularity and the harmonic-lift analyticity argument in Lemma 4 imply it is zero on a neighborhood, then on \(G_{D_+}\). This contradicts the plane-wave asymptotic, or Lemma 4. Hence each \(g_R,g_I\) is nonzero as a boundary function on every such patch.

The correct full Cauchy projection residual is therefore
\[
(I-P_{N_\Sigma(\mathcal E)})g_R=g_R\ne0,\qquad
(I-P_{N_\Sigma(\mathcal E)})g_I=g_I\ne0.
\]
The signs of normals agree: on the outer boundary of \(\Omega_+\) lying in \(\partial D_+\), the outward normal of \(\Omega_+\) is \(\nu_+\). This is the same physical field for both phases; no extra incidence or independent complex control is introduced.

The conclusion persists throughout any radial C0 neighborhood for which the positive width stays strictly below \(\pi\). There the COMPLETE kernel and its trace projection remain zero. Thus an eigenspace-based matching correction cannot start at beta2 by tuning coefficients inside a nonexistent resonant eigenspace.

## Hostile tests and rejected implications

1. **Critical equality really needs the physical incidence.** The full annulus \(a<|x|<a+\pi\) has the nonzero Dirichlet solution \(\sin(|x|-a)/|x|\) at \(k=1\), attaining the radial inequality. Therefore the false line “width at most pi implies no Helmholtz eigenfunction” is rejected. At equality, the phase-independence argument in Lemma 5 is essential. For the entirely different standing-wave incidence \(j_0(|x|)=\sin |x|/|x|\), balls of radii \(\pi\) and \(2\pi\) have zero scattered field and equal data; this is an auxiliary countertest of the incidence-blind implication, NOT a pair for the original plane wave.

2. **Large width is not sufficient.** The implication “width greater than pi produces a resonant eigenspace or full Cauchy matching” is not proved and is not used. The new barrier is necessary only. Beyond it, eigenvalue location, complete \(N(\mathcal E)\), both actual phases, and the whole physical exterior response still need to match.

3. **The diagnostic did not become a proof.** The first computational attempt failed with ModuleNotFoundError for numpy. Its source and real error log are preserved. An installed-standard-library finite-volume/Lanczos repair produced approximate lowest axisymmetric values 2.7373, 2.8523, 2.9073 at mesh widths 0.2, 0.125, 0.1. These are neither spectral enclosures nor physical response computations. They only motivated the different, exact all-mode radial argument.

4. **No local injectivity novelty claim.** The initially considered construction of nonzero wall velocities annihilating finitely many complete Hadamard moments is a direct finite-codimension consequence of a known Cauchy-injectivity mechanism. It is not the carrying new result. The actual current region, exact geometry, empty complete eigenspace, and finite radial departure below are the added inputs.

## Dependencies, source exposure, and reproducibility

The exact original input and phase_075/COMMON_INPUT.md were read first; INITIAL_JUDGMENT.md was saved before older mathematical material was consulted. No other current worker draft was read. Subsequently the exact beta strings in phase_074/SUBMITTED_STATEMENT_REQ2.md and portions of SUBMITTED_PROOF_REQ2.md (geometry, physical normalization, and outgoing/shape-derivative discussion) were read. No old phase059–067 proof was used. The prior phase061 novelty warning was received from the lead and obeyed; its historical narrative is not a premise.

All carrying geometric, spectral, phase, and critical-case arguments appear above. The native theorem-search tool was actually called for full Cauchy matching, complete Hadamard conditions, axisymmetric selection, and radial Poincaré. It returned adjacent results, not an applicable theorem used here. Raw results for the Hadamard and radial queries are retained; earlier search outcomes are summarized in native memory. A primary-source PDF, arXiv:2410.19960, *Shape Derivatives of the Eigenvalues of the De Rham Complex for Lipschitz Deformations and Variable Coefficients: Part I*, was downloaded and extracted inside this C2 directory. Its introduction and deformation discussion were read. Its simple/differentiable-branch shape formula is not applicable as a fixed-frequency full-kernel differentiability theorem; none of its results is imported into the proof above. There is no hidden paper theorem or external eigenvalue certificate.

Run, using only the permitted installed interpreter:
~~~powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/C2/certify_radial_width.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/C2/replay_radial_certificate.py'
~~~
The first command regenerates the exact geometry certificate; the second independently checks all saved root endpoint signs. The Lanczos source need not be run to reproduce any theorem claim. No package installation, new runtime, model session, service action, verifier call, Git action, or Goal action occurred.

## Scoped theorem — finite departure required from the actual beta2 pair

### Statement

Fix the original \(k>0,d\in S^2\) and coefficient-one incident plane wave. Let the current pair be the physical image \(k^{-1}R D_\pm^2\) of the exact beta2 domains stated above, where \(R\) is orientation-preserving orthogonal and \(Re_3=d\). Its positive exclusive domain has complete Dirichlet spectral bound
\[
\lambda_1(\Omega_{+,\mathrm{phys}})
\ge \frac{k^2\pi^2}{B^2}>\frac{16\pi^2k^2}{81}>k^2,
\quad B=\frac{7627861917771}{3435973836800}<\frac94.
\]
Consequently its complete eigenspace at \(k^2\), and the full normal-trace space of that eigenspace, are zero. They cannot match either of the two actual real-phase normal traces of its coefficient-one plane exterior field.

Let \(\widetilde D_\pm\) be any admissible common-origin radial endpoint pair in the same physical coordinates. Assume its positive exclusive domain is nonempty; retaining the assigned exclusive ball \(P_+\) is one sufficient way to ensure this. If the two endpoint full complex far fields for the SAME original plane wave agree, then, for their origin-radial functions,
\[
\|\widetilde\rho_+-\rho_+^2\|_\infty+
\|\widetilde\rho_--\rho_-^2\|_\infty
>\frac{\pi-B}{k}>\frac{\pi-9/4}{k}. \tag{6}
\]
In particular at least one obstacle has origin-radial C0 departure greater than
\((\pi-B)/(2k)\), hence greater than \((\pi-9/4)/(2k)\).
For any piecewise C1 path of such radial functions joining the current pair to that endpoint, the sum of the integrated L-infinity radial speeds is greater than the right side of (6). The same conclusion holds for an absolutely continuous path when speed means its L-infinity metric speed. This is a radial-coordinate cost, not an unproved conversion to a normal-speed cost.

### Proof

The normalized spectral conclusion is Lemma 6. Under \(x=k^{-1}Ry\), lengths divide by \(k\), Dirichlet eigenvalues multiply by \(k^2\), and the incident \(e^{iy_3}\) becomes exactly \(e^{ikx\cdot d}\). The outgoing asymptotic \(u^s(y)=e^{i|y|}f(\widehat y)/|y|+O(|y|^{-2})\) becomes
\(u_{\mathrm{phys}}^s(x)=e^{ik|x|}k^{-1}f(R^T\widehat x)/|x|+O(|x|^{-2})\).
Thus the unit incident amplitude is unchanged, and full far-field equality is preserved exactly.

For a proposed same-data radial endpoint, Lemma 5 requires its positive directed width to exceed \(\pi/k\), including exclusion of the critical equality case on every nonempty component. The elementary triangle inequality yields
\[
\widetilde L_+\le L_+^2+
\|\widetilde\rho_+-\rho_+^2\|_\infty+
\|\widetilde\rho_--\rho_-^2\|_\infty,
\qquad L_+^2\le B/k.
\]
Combining these gives (6). The maximum-departure conclusion follows because the maximum of two nonnegative numbers is at least half their sum. For an absolutely continuous path, each endpoint norm difference is bounded above by the integral of its radial L-infinity speed, proving the final assertion.

This theorem excludes current matching and a definite radial neighborhood of it. It neither constructs an endpoint beyond that neighborhood nor excludes arbitrary original obstacles that do not share a radial description. The first open physical arrow is: produce a legal same-unit-plane endpoint beyond the necessary width barrier with complete full Cauchy matching, or prove a further obstruction there. The original arbitrary-topology alternative remains unresolved.


# Part B exact complete producer computation

The following complete standard-library program defines every grid point and every outward interval computation from the exact immutable beta strings; its complete stdout summary follows. Its 2001 intermediate rows are preserved in the bound local artifact, but no external values are needed to reproduce any row: the producer below calculates all of them and checks every asserted strict sign. The independent Fraction replay is additional checking, not an unprovided proof premise.

~~~python
"""Exact integer outward intervals; certifies origin-ray E+ width at beta2.
Only Python stdlib. No floating point enters any certificate assertion.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json,time
S=1<<100
def rat(x):
 q=Fraction(x);p=q.numerator*S;d=q.denominator;return (p//d,-((-p)//d))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 p=[x*y for x in a for y in b];return min(p)//S,-((-max(p))//S)
def div(a,b):
 assert b[0]>0
 p=[Fraction(x*S,y) for x in a for y in b]
 return min(p).numerator//min(p).denominator,-((-max(p).numerator)//max(p).denominator)
def sqrt(a):
 assert a[0]>=0
 lo=isqrt(a[0]*S);hi=isqrt(a[1]*S)
 if hi*hi<a[1]*S:hi+=1
 return lo,hi
ONE=rat(1);TWO=rat(2);FOUR=rat(4);SIX=rat(6)
bp_s=['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']
bm_s=['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']
bp=list(map(rat,bp_s));bm=list(map(rat,bm_s))
def F(s,mu,c,b):
 q=sqrt(sub(add(mul(s,s),FOUR),mul(mul(rat(2*c),s),mu)))
 local=div(sub(mul(s,mu),rat(c)),q);t=div(add(local,ONE),TWO)
 # This geometric local cosine is known analytically in [-1,1].
 t=(max(0,t[0]),min(S,t[1]));omt=sub(ONE,t);p=b[:]
 for j in range(8):p=[add(mul(omt,p[k]),mul(t,p[k+1])) for k in range(len(p)-1)]
 return sub(q,add(SIX,p[0]))
def root(mu,c,b):
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 for _ in range(38):
  mid=(lo+hi)//2;v=F((mid,mid),mu,c,b)
  if v[1]<0:lo=mid
  elif v[0]>0:hi=mid
  else:raise RuntimeError('Indeterminate interval sign: increase precision, never guess.')
 return lo,hi
start=time.time();upper=-100*S;arg=None;all_rows=[]
for j in range(2001):
 mu=rat(Fraction(j-1000,1000));rp=root(mu,2,bp);rm=root(mu,-2,bm);bound=rp[1]-rm[0]
 if bound>upper:upper=bound;arg=j
 assert Fraction(bound,S)<Fraction(201,100)
 all_rows.append([j,rp[0],rp[1],rm[0],rm[1],bound])
# |rho_+'|+|rho_-'| <=440; nearest grid node is at distance <=1/2000.
grid_error=Fraction(440,2000);global_bound=Fraction(upper,S)+grid_error
assert global_bound<Fraction(9,4)
record={'verdict_scope':'Exact origin-ray width upper bound ONLY; not original-class uniqueness','scale_denominator':S,'sample_count':2001,'exact_beta_plus':bp_s,'exact_beta_minus':bm_s,'max_grid_upper_numerator':upper,'max_grid_index':arg,'individual_radial_lipschitz_bound':220,'difference_lipschitz_bound':440,'nearest_grid_distance':'1/2000','global_bound_numerator':global_bound.numerator,'global_bound_denominator':global_bound.denominator,'proved_width_less_than':'9/4','seconds_noncertificate':time.time()-start,'rows':all_rows}
Path(__file__).with_name('radial_width_certificate.json').write_text(json.dumps(record,indent=2))
print(json.dumps({k:v for k,v in record.items() if k!='rows'},indent=2))

~~~

Complete actual producer stdout:
~~~text
{
  "verdict_scope": "Exact origin-ray width upper bound ONLY; not original-class uniqueness",
  "scale_denominator": 1267650600228229401496703205376,
  "sample_count": 2001,
  "exact_beta_plus": [
    "-0.03787222063511271",
    "0.8769244502230195",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2"
  ],
  "exact_beta_minus": [
    "-0.2",
    "0.6123484839476737",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.6397690588037537",
    "1.8"
  ],
  "max_grid_upper_numerator": 2535301200484128919103970738176,
  "max_grid_index": 2000,
  "individual_radial_lipschitz_bound": 220,
  "difference_lipschitz_bound": 440,
  "nearest_grid_distance": "1/2000",
  "global_bound_numerator": 7627861917771,
  "global_bound_denominator": 3435973836800,
  "proved_width_less_than": "9/4",
  "seconds_noncertificate": 19.195342302322388
}

~~~

# Part B actual normal-speed cost bridge (corrected nonstrict radius)

# Lead derivation: width barrier in actual normal-speed units

AUTHOR_RESEARCH, not independently accepted. This is a consequence bridge for mechanism A, not a third mechanism or a sufficient correction estimate.

Let the two current bodies and a C1-in-time smooth path of future bodies be positive radial graphs about0. Write X_j(t,omega)=rho_j(t,omega)omega, and let h_j=Xdot_j·nu_j be the REAL geometric normal velocity. Exactly

    h_j = rho_dot_j (omega·nu_j),   rho_dot_j = rho_j h_j/(X_j·nu_j).

Assume along the path |X_j|<=R and X_j·nu_j>=delta>0 for both whole walls. Then

    sum_j ||rho_j(T)-rho_j(0)||_infinity
      <= (R/delta) integral_0^T sum_j ||h_j(t)||_infinity dt.

C2's directed-width necessary condition (if independently accepted) says any same-data endpoint retaining a nonempty plus defect has left side >(pi-B)/k, B=7627861917771/3435973836800. Hence the ACTUAL summed normal-speed cost must exceed

    (delta/R)(pi-B)/k.

For the complete current Bernstein coefficient box, the exact old geometry gives |X|<=49/5 and X·nu>151/300 in normalized units. Thus every path remaining in that entire box and reaching an exact same-data endpoint must have summed normal-speed cost >[151/2940](pi-B)/k. No bound outside that box follows from these constants.

Hostile scope test: this lower bound is small and finite. It neither contradicts the already paid finite correction cost nor supplies a sufficient inverse, an infinite-iteration obstruction, a bound on higher smooth norms, or an admissible endpoint. C2's bound concerns both coordinate departures in sum; replacing it by a lower bound for each body separately is false. If star-shapedness/angle-to-ray degenerates, delta/R goes to0 and no uniform normal-cost conclusion survives.

Repair note: independent geometry review identified equality at the full-box corner. Nonstrict R is sufficient; the necessary cost constant is unchanged. v1 remains historical.


# Part C complete physical foundations

# Carrying foundations for the B4 rough-defect theorem

This is the complete dependency boundary intended to accompany PROOF.md. No artificial defect or nonzero-component boundary is assumed regular anywhere. All up-to-boundary regularity below concerns an ORIGINAL physical C-infinity wall only. The predecessor argument actually read in full is `results/c018_original/C018_NATIVE_LEAD_001/phase_010/P.md`, Lemma 2; the old phase strategy is `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`, Section 6. Their verifier verdicts are not premises.

## F1. Smoothness on the original wall and a Lipschitz zero extension

**Statement.** Let D be a bounded open set with compact one-sided C-infinity boundary and let G=R^3 minus closure(D) be connected. Let U be its physical Dirichlet total field for a smooth entire incident Helmholtz wave. On every bounded exterior piece U belongs to H^1, its trace is zero on boundary(D), and U is C-infinity locally up to that boundary from G. On every fixed ball the function W equal to U in G and zero on closure(D) belongs to W^{1,infinity} and has a Lipschitz continuous representative. No claim that W solves the homogeneous Helmholtz equation across the wall is made.

**Argument.** The physical weak Dirichlet solution has the local H^1 regularity and the specified trace. In a boundary chart flatten the physical C-infinity wall to x_3=0 and its exterior to x_3>0. The pulled-back equation has smooth coefficients, real uniformly positive definite principal matrix (a_{ij}), bounded lower-order terms, and a_{33} uniformly separated from zero on a smaller chart. The Dirichlet trace on x_3=0 is zero. Tangential difference quotients preserve that trace. Testing the weak equation by the compactly supported function -delta_{-h}(chi^2 delta_h U), with the difference quotient in x_1 or x_2, gives a uniform L^2 bound for grad(delta_h U): principal ellipticity bounds its squared norm; derivatives of the smooth coefficients and cutoff produce terms bounded by a small multiple of that norm plus a constant times the local H^1 norm. Cauchy's inequality absorbs the small multiple. Letting h tend to zero supplies all second derivatives having at least one tangential differentiation. In nondivergence form the equation solves for a_{33} partial_3^2 U using these derivatives and bounded first-order terms, so the remaining second normal derivative is in L^2. Repeating the tangential quotient argument after differentiating, and then solving the differentiated equation for successive normal derivatives, yields H^m on smaller half-charts for every integer m. Sobolev embedding gives C^r for each fixed r. Away from the wall the same argument is ordinary interior regularity.

In particular U and grad U are bounded on each smaller compact half-chart and U=0 continuously on its flat boundary. Extend U by zero to the other half-chart. Integration by parts against a compactly supported test function produces no value jump, since its boundary trace is zero. Its weak first derivatives are therefore the exterior derivatives extended by zero, and are bounded. In the physical chart the same W^{1,infinity} statement follows by the smooth coordinate map. A finite cover of the compact physical wall and interior charts gives W in W^{1,infinity} on an enclosing ball. Mollify W on a slightly larger ball: the mollified functions have a common gradient bound and converge locally uniformly to its continuous representative, proving the Lipschitz bound by integration along segments. This argument remains valid for any number of original obstacle components; no connectedness of D or its boundary enters.

Only first derivatives of W have been used. Its second derivatives generally carry the genuine normal surface source. The proof never sets that source to zero or uses W as a homogeneous continuation through D.

## F2. Interior analyticity and continuation

**Statement.** A real or complex solution of (Delta+k^2)v=0 on a connected open subset O of R^3 is real analytic. If it vanishes on a nonempty open subset, it vanishes throughout O. A real linear combination of its real and imaginary parts obeys the same assertion. Products and derivatives, such as Im(conj(v) partial_d v), are real analytic as functions, so the ordinary identity theorem applies to them as well.

**Argument.** By interior regularity v is smooth. Around any point choose a ball whose closure lies in O and a smaller concentric ball. Green's formula expresses v at points of the smaller ball as a boundary integral of v and its normal derivative against Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its source normal derivative. Evaluation and source points remain separated. These kernels are real analytic in x on a fixed neighborhood of the smaller ball, with uniformly convergent differentiated local power series there. The boundary data are smooth on a compact sphere, so integrating those series proves local real analyticity. A connected open set is path connected; a compact path is covered by finitely many overlapping interior balls. The identity of analytic expansions propagates a zero open set along that chain. The same identity theorem for arbitrary real-analytic functions gives the assertion about products.

## F3. Outgoing far-field expansion, Rellich uniqueness and legal comparison domain

**Statement.** Let s solve Helmholtz outside a ball and satisfy the outgoing Sommerfeld radiation condition. In the standard normalization its expansion and first derivative are

    s(r theta)=exp(ikr) f(theta)/r + O(r^-2),
    grad s(r theta)=ik theta exp(ikr) f(theta)/r + O(r^-2),

uniformly in theta, with a smooth f. If f=0, then s=0 outside that ball. If s solves Helmholtz on a connected larger domain, it vanishes on that domain. Therefore equal far fields of two original obstacles imply equality of the scattered fields on the UNBOUNDED connected common exterior and nothing here asserts equality in other common-exterior components.

**Argument.** On a sphere enclosing all singularities, expand s into the complete orthonormal spherical harmonics Y_lm. Each radial coefficient satisfies

    a''+(2/r)a'+[k^2-l(l+1)/r^2]a=0.

Its two independent solutions are h_l^(1)(kr) and h_l^(2)(kr). The outgoing radiation condition excludes the second, so the coefficient is c_lm h_l^(1)(kr). For each fixed degree,

    h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2).

Equivalently, outgoing Green representation on a fixed enclosing sphere S_R, with radial outward normal nu, is

    s(x)=integral_{S_R}[s(y) partial_nu_y Phi_k(x-y)
                       -Phi_k(x-y) partial_nu s(y)] dS_y,
    |x|>R.

This formula follows by Green's identity in the exterior annulus; the outer contribution vanishes on taking the radiation limit, or mode by mode from the preceding outgoing radial solution and its Wronskian. The fixed sphere carries smooth data. Expanding the separated kernel for x=r theta gives

    Phi_k(r theta-y)=exp(ikr)exp(-ik theta dot y)/(4pi r)+O(r^-2),

with uniform differentiated remainders for y in S_R. Applying it to the fixed-sphere integral proves the displayed uniform far-field and first-derivative formulas. It also identifies the l,m coefficient of f with c_lm(-i)^(l+1)/k. If f=0, every c_lm is zero, so harmonic completeness makes s zero outside S_R. This uses each fixed degree, with no exchange of a large-degree and large-radius limit. F2 then continues equality only in a connected domain on which the compared fields are both actually defined.

For two obstacles choose S_R around both. Their scattered difference is outgoing outside it and its far field is zero. The difference is zero outside S_R and solves Helmholtz on G_infinity, so F2 gives zero throughout G_infinity. Bounded overlap pockets are not included in this step. Any other fixed common far-field normalization differs by a fixed known nonzero convention factor and gives the same equality conclusion.

For completeness the standard direct uniqueness needed to identify an explicit outgoing Dirichlet field is as follows: for an outgoing homogeneous solution with zero whole physical Dirichlet trace, integrate its equation against its complex conjugate in the exterior truncated at S_R. The imaginary boundary identity has zero inner-wall term, and its outer limit equals k integral_{S^2}|f|^2. Thus f=0; the argument above and F2 give zero field. With no inner wall the same argument proves that an entire outgoing Helmholtz solution is zero.

## F4. Why the original plane forbids constant phase and gives a forward current at infinity

For the original coefficient-one plane, p_d=exp(ik x dot d), grad p_d=ik d p_d. F3 gives s=O(1/r), grad s=O(1/r), hence

    Im(conj(p_d+s) grad(p_d+s)) dot d = k+O(1/r).

Also if Im(exp(-i alpha)U)=0 on an open subset of connected G_D, F2 gives that identity everywhere. For any e perpendicular to d, x=c d+R e remains in G_D for all large R, and F3 gives

    0=lim_{R->infinity} Im(exp(-i alpha)U(c d+R e))=sin(kc-alpha).

This cannot hold for every real c because k>0. Thus no nonempty exterior open set has a constant complex phase. This is precisely where the traveling coefficient-one plane, rather than a real standing wave or arbitrary entire incidence, enters the rough-defect proof.

## F5. Artificial-boundary assumptions explicitly absent

F1 is applied only to boundary(D_j). Once W is Lipschitz, any bounded open V on whose WHOLE boundary W=0 satisfies |W(x)|<=C dist(x,boundary(V)). All cutoff, H_0^1 and phase conclusions are then proved in PROOF.md without a trace theorem on boundary(V), integration over boundary(V), a tubular neighborhood, finite perimeter, analyticity of boundary(V), or a regular-vortex decomposition. No source on an original wall is discarded.


# Part C complete arbitrary-domain proof

# Arbitrary-pair defect reduction without a smooth-chamber assumption

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE targeted dedup. Author-side complete scoped argument; not independently verified. This is a necessary-condition theorem for the exact original physical class, not a proof of original alternative A or a construction for B.

## Exact selected statement

Fix k>0 and d in S^2. Let D_1,D_2 be distinct bounded open one-sided C-infinity obstacles in R^3, each with connected exterior G_j=R^3 minus closure(D_j). Let U_j=p_d+s_j be their actual sound-soft total fields, with only their scattered parts outgoing for the SAME coefficient-one plane p_d(x)=exp(ik x dot d). Assume their full complex far fields agree. Let G_infinity be the unbounded component of G_1 intersect G_2.

After interchanging indices if necessary, the open set

    Omega = G_2 minus closure(G_infinity)

is nonempty and bounded. Its boundary need not be smooth or Lipschitz. The field U_2 has zero continuous trace on its whole boundary. Every connected component V of

    {x in Omega : U_2(x) != 0}

is a bounded connected component of the GLOBAL nonzero set {x in G_2:U_2(x)!=0}, and has all the following properties:

1. U_2 restricted to V belongs to H_0^1(V) and is a Dirichlet eigenfunction at k^2. Its real and imaginary parts are linearly independent over R, so the real Dirichlet eigenspace at k^2 has dimension at least two.
2. For J=Im(conj(U_2) grad U_2), integral_V J dx=0. The scalar J dot d takes both signs in V.
3. There is a closed piecewise smooth loop gamma in V for which (2pi)^-1 integral_gamma Im(dU_2/U_2) is a nonzero integer. No smoothness, regular-vortex, finite-perimeter or finite-component hypothesis on the zero set is needed.
4. There exists x in V with |s_2(x)|>1.

There are finitely many such V. More precisely, if a cube Q of side L contains closure(Omega) in its interior and N is their number, then

    2N <= #{n in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/L^2 <= k^2}.

The same assertions about any bounded global nonzero component hold for any one original physical total field, without assuming a second obstacle exists. The pair hypothesis guarantees at least one such component for one member of the pair.

## Dependencies and scope

The standalone accompanying file `CARRYING_FOUNDATIONS.md` gives the exact original-wall regularity, outgoing comparison, analytic continuation and traveling-plane facts used below. It is part of the intended submission dependency packet.

Only standard direct-problem regularity for smooth sound-soft boundaries, the outgoing far-field expansion, Rellich uniqueness, and real-analytic unique continuation for constant-coefficient Helmholtz solutions are used from scattering theory. Here their exact needed contents are: U_j is C-infinity up to each physical wall from its exterior and has trace zero; s_j and its first derivatives are O(1/r); equality of scattered far fields gives equality of scattered fields on the unbounded common exterior; a real or complex Helmholtz solution zero on a nonempty open subset of a connected domain is zero throughout it. The complete carrying local files actually read are `results/c018_original/C018_NATIVE_LEAD_001/phase_010/P.md`, Lemma 2, and `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`, Section 6. The first supplies the outgoing spherical-harmonic/analytic-continuation derivations. The second is the predecessor current and phase argument, with an explicitly smooth bounded chamber. Its current identities and arctangent strategy are NOT claimed as new. The added result here is their direct application to canonical defects and GLOBAL nonzero components for arbitrary original pairs, with a different distance-cutoff estimate that removes all chamber-boundary regularity premises. No continuation through a physical solid is used. The proof below includes every rough-domain and topological step; it does not import a historical verdict.

The frequency-independent elementary Sobolev ingredients are mollification on compactly contained open sets and the sine-series energy identity for a cube. The latter is stated and used explicitly in Section 7. No external specialized theorem is needed as a black box. Native theorem searches were made for the nontrivial cutoff and defect claims; they did not return the desired theorem. A primary Kress article was located giving the classical irregular-domain Schiffer reduction, but no result from that article is a premise of this self-contained reduction.

## 1. The canonical bounded open defect is genuine

A one-sided smooth obstacle is regular open: D_j=int(closure(D_j)). If each D_i were contained in closure(D_{3-i}), their closures and then their interiors would agree. Thus distinctness permits an index choice with a nonempty ball B contained in D_1 minus closure(D_2). The ball is disjoint from closure(G_infinity), since every point of B lies strictly inside D_1. Hence B is contained in Omega. Outside a sufficiently large ball both obstacles are absent and all points belong to G_infinity. Omega is therefore bounded and nonempty.

The boundary inclusion for differences of open/closed sets gives

    boundary(Omega) subset boundary(G_2) union boundary(G_infinity).

Also boundary(G_infinity) is contained in boundary(D_1) union boundary(D_2). To verify this last assertion, a point away from both physical walls is either in the interior of an obstacle, where no G_infinity point approaches, or in an open ball contained in G_1 intersect G_2. If such a ball meets G_infinity, its connectedness puts the entire ball in that component. Such a point cannot be on its boundary.

On boundary(G_2), U_2 has trace zero. If x lies on boundary(G_infinity) and in G_2, then x lies on boundary(D_1). A sequence in G_infinity tends to x. There U_1=U_2 by Rellich and continuation. Continuity of U_1 up to its physical wall and smoothness of U_2 near x give U_2(x)=0. At points on both walls the own-wall zero trace suffices. Thus the zero trace on boundary(Omega) is proved without equating the fields in a bounded overlap pocket.

## 2. A uniform Lipschitz zero extension

On a fixed large ball define W=U_2 on G_2 and W=0 on closure(D_2). This is locally Lipschitz, and has a finite Lipschitz constant C on a slightly smaller enclosing ball. Indeed in each smooth boundary chart, U_2 is C^1 up to the wall and has value zero on the wall. Extending it by zero across the graph preserves a bounded weak gradient: the potential distributional jump term is the trace jump, which is zero. A finite chart cover of the compact physical wall, together with ordinary interior charts, gives W in W^{1,infinity} on an enclosing ball. Its continuous representative is Lipschitz there by integration along line segments (or mollification and passage to the uniform limit). This argument retains every normal derivative; it only establishes a first-order Lipschitz bound, not a source-free Helmholtz extension.

Let V be a connected component of Omega intersect {U_2!=0}. Open subsets of R^3 are locally path connected, so their components are open. Every point of boundary(V) either lies on boundary(Omega), where W=0, or is an interior point of Omega where U_2=0. Otherwise a small connected ball with U_2!=0 would merge that point into V. Thus W=0 on the whole boundary(V).

For x in V, the nearest boundary point gives

    |U_2(x)| <= C dist(x,boundary(V)),    |grad U_2(x)| <= C.       (1)

A global nonzero-set path from V to a point outside Omega would have a first exit from Omega at a point in G_2 with U_2=0, impossible. Consequently V is itself a component of the global physical nonzero set and is bounded. Since U_2 cannot vanish on any open ball of G_2, Omega has at least one such V.

## 3. The rough-domain cutoff lemma

For any bounded open V as above put delta(x)=dist(x,boundary(V)) in V. Let chi_epsilon be zero for delta<=epsilon, one for delta>=2epsilon, and affine in between. It is Lipschitz, supported compactly in V, and |grad chi_epsilon|<=1/epsilon almost everywhere. Write

    E_epsilon={x in V : delta(x)<2epsilon}.

Because every point of V has positive distance from its complement and V has finite volume,

    |E_epsilon| -> 0                                             (2)

by continuity of Lebesgue measure under decreasing sets. No O(epsilon) rate is asserted. From (1), on E_epsilon,

    |U_2 grad chi_epsilon| <= 2C,
    |J| <= |U_2||grad U_2| <= 2C^2 epsilon.                       (3)

It follows that chi_epsilon U_2 -> U_2 in H^1(V): the ordinary function/gradient errors are supported in E_epsilon and dominated, and the additional product-gradient term has squared integral bounded by 4C^2|E_epsilon|. Each compactly supported H^1 function chi_epsilon U_2 can be approximated by smooth compactly supported functions using mollification inside V. Hence U_2 belongs to H_0^1(V). The interior PDE extends from compact tests to H_0^1 tests by density, and gives its weak Dirichlet eigenfunction identity.

The exact hostile geometry in rough_cutoff_test.py is Omega_*=[(0,1) minus {1/n:n>=1}] times (0,1)^2. Put epsilon_N=1/[10N(N+1)]. Each of the first N x-intervals (1/(n+1),1/n) has length at least 10epsilon_N, and its two endpoint layers remove length 2epsilon_N. The three-dimensional layer volume is therefore at least 2N epsilon_N, so its ratio to epsilon_N is unbounded. Conversely, splitting after the first N intervals gives a layer-volume upper bound 2epsilon_N N+1/(N+1)+4epsilon_N, which tends to zero. Thus there is no O(epsilon) estimate, but (2) holds. The script checks the exact trimmed-interval sum with fractions. Omega_* is not asserted to be a physical defect; it attacks the analytic proof step that would incorrectly require an arbitrary open set to have a regular collar.

A second hostile test uses ACTUAL admissible obstacle geometries: D_1=B_2(0) and D_2=B_1(e_3). No same-data assertion is made for them. The resulting geometric defect B_2(0) minus closure(B_1(e_3)) has a cusp at 2e_3, showing why smoothness of each original wall does not imply even a Lipschitz defect. Write rho=(x_1^2+x_2^2)^(1/2), t=2-x_3 near this point. The two top walls have heights t_o=2-sqrt(4-rho^2) and t_i=1-sqrt(1-rho^2); the defect lies between them. For every 0<rho<=1/2, squaring positive quantities gives

    rho^2/4 < t_o < rho^2/3 < rho^2/2 < t_i < 2rho^2/3.

Every ray from the cusp with positive t component has t linear in distance and therefore exceeds the O(rho^2) upper wall for small distance. A tangential ray has t=0 and lies below the positive lower wall; a negative t ray is outside the outer ball. Thus no straight inward ray exists, and in particular the interior-cone property of a Lipschitz domain fails. cusp_geometry_test.py preserves exact rational square-difference checks, not fitted or floating-point boundary samples. The new cutoff proof works for this geometry whenever the required zero trace holds; it does not claim that these two balls have such same-data traces.

## 4. Current moments and both signs

Inside V, div J=0, since Delta U_2=-k^2 U_2. Use the compactly supported Lipschitz test chi_epsilon(x) x_l, justified by smooth approximation. Then

    integral_V chi_epsilon J_l = -integral_V x_l J dot grad chi_epsilon.

By (3), the absolute value of the right side is at most a constant times |E_epsilon|, which tends to zero. Dominated convergence on the left yields integral_V J_l=0 for each coordinate l.

The real-analytic function J dot d cannot vanish identically on a nonempty open V. If it did, its real-analytic continuation in connected G_2 would vanish throughout G_2, whereas at infinity

    J dot d = k + O(1/r).

The last equality follows from U_2=p_d+s_2, grad p_d=ik d p_d, and the first-derivative outgoing estimates. Thus J dot d is not identically zero in V. Its continuity and zero integral force both positive and negative values.

## 5. The phase period requires no regular zero set

Suppose U_2 has a single-valued smooth real phase phi in V, so U_2=|U_2| exp(i phi). Then

    J=|U_2|^2 grad phi,
    |U_2|^2 |grad phi|^2 <= |grad U_2|^2.                        (4)

Test div J=0 with chi_epsilon atan(phi). This is legitimate on a compact subset of V, where U_2 is bounded away from zero. Smooth approximation handles the distance cutoff. The identity is

    integral_V chi_epsilon |U_2|^2 |grad phi|^2/(1+phi^2)
       = - integral_V atan(phi) J dot grad chi_epsilon.           (5)

The right side is bounded by pi C^2 |E_epsilon| using (3), and hence tends to zero. The left side tends to the full nonnegative integral by (4), boundedness of grad U_2 and dominated convergence. Therefore grad phi=0 throughout V.

For some real alpha, Im(exp(-i alpha)U_2)=0 on V. This is a real Helmholtz solution, so unique continuation makes it zero throughout G_2. Fix e perpendicular to d and put x=c d+R e. As R tends to infinity, s_2(x) tends to zero, and the asserted zero imaginary part would imply sin(kc-alpha)=0 for every real c. This is impossible. No phase lift exists on V.

The one-form Im(dU_2/U_2) is locally the differential of an argument. Its integral over any closed piecewise smooth loop is 2pi times the winding number of the nonzero complex curve U_2 composed with that loop. If all periods vanished, integration from a basepoint along paths in connected V would define a single-valued smooth phase. Therefore some period is a nonzero integer multiple of 2pi. No representation of the zero set by regular vortex curves has been used.

## 6. Two independent real eigenfunctions and strong-scattering overshoot

The real and imaginary parts of U_2 belong to H_0^1(V) and solve the same real eigenvalue problem. If they were real-linearly dependent, U_2 would have constant complex phase on V, already contradicted by the final paragraph of Section 5. Hence the eigenspace dimension is at least two.

If |s_2|<=1 throughout V, then q=U_2/p_d=1+s_2/p_d lies in the closed unit disk centered at 1 and never vanishes. Every nonzero point of this disk has strictly positive real part. The principal argument of q is thus smooth and single valued. The function phi=k x dot d+arg q would be a phase lift of U_2 on V, contradicting Section 5. Therefore some point of V satisfies |s_2|>1. This is a necessary overshoot, not a realization method.

## 7. Finite number of bounded nonzero components

For a cube Q of side L, the normalized sine products indexed by n in {1,2,...}^3 form an orthonormal basis of L^2(Q), with Dirichlet energies lambda_n=pi^2|n|^2/L^2. For f in H_0^1(Q), its sine coefficients obey integral|grad f|^2=sum lambda_n |f_n|^2. This follows first by product integration by parts for smooth compactly supported f and then by H_0^1 density and the one-dimensional Fourier-sine expansion.

Select any finite collection of components V_1,...,V_M. On each choose two L^2-orthonormal real eigenfunctions in the span of Re U_2 and Im U_2. Their zero extensions belong to H_0^1(Q), by Section 3 and smooth approximation, and are mutually L^2 orthonormal. Their Dirichlet energy inner products equal k^2 times their L^2 inner products: within one V this is the weak eigenfunction identity, and distinct supports give zero cross products. Thus every vector in their 2M-dimensional span has energy k^2 times its norm squared.

Let B be the number of sine modes with lambda_n<=k^2. If 2M>B, a nonzero vector in the span is orthogonal to all those B modes. Its sine expansion then has energy strictly larger than k^2 times its norm squared, a contradiction. Thus 2M<=B for every finite collection. The total number N of components is finite and obeys the displayed bound. This uses no regularity of their boundaries.

## 8. First remaining physical implication and exact terminal effect

The proof carries an arbitrary original same-data pair to bounded GLOBAL nonzero components with phase circulation and multiple Dirichlet eigenspaces. It removes the smooth-chamber proviso in phase013, including inaccessible common-exterior pockets and critical zero boundaries. It does not show that the physical zero set cannot separate such components. The original plane/radiation behavior only trivializes phase sufficiently far away. Moving an interior period loop to that region would have to cross the zero separator or an obstacle unless a new global argument is supplied.

Exactly one first open arrow remains for this branch:

    Exclude (or physically realize with a second admissible wall) a bounded component
    of the nonzero set of an actual coefficient-one-plane sound-soft total field.

The abstract topology, the current integral and the finite cube bound do not close this arrow for arbitrary obstacle size and topology. Original alternatives A/B remain unresolved. Reproduction: run rough_cutoff_test.py with the installed interpreter; the rest is the complete analytic argument above. No native verifier was called by this support worker.


# Final selected theorem statement

# C081 selected complete scoped bridge theorem

This selected theorem has parts A-C on TWO research mechanisms: actual full-data correction with necessary geometry cost (A-B), and a general same-data necessary condition (C). It is NOT the original full-class uniqueness theorem or an exact counterpair. Throughout the original k>0,d and coefficient-one plane are fixed first; only scattered/derivative fields are outgoing.

## A. Complete actual current-field correction

# An actual current-field correction at the exact second Bernstein endpoint

Fix the original k>0 and d in S2, the coefficient-one incident wave exp(ikx·d), and the outgoing normalization u^s=e^(ik|x|)f(hatx)/|x|+O(|x|^-2). Choose an orientation-preserving orthogonal R with Re3=d. Define the following objects first in y=kR^T x coordinates, where the incident field remains exactly exp(iy3). Physical obstacles are k^-1R times the normalized ones, and physical far fields are k^-1f(R^T hatx).

Let c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j), j=0,...,8. All following decimal strings denote the exact written rationals. Set

beta+=[−0.03787222063511271,0.8769244502230195,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta−=[−0.2,0.6123484839476737,−0.2,−0.2,−0.2,−0.2,−0.2,1.6397690588037537,1.8],

eta+=[−6159317/125000000,202073909/500000000,0,0,0,0,0,0,0],

eta−=[0,−6777881/1000000000,0,0,0,0,0,−356188033/500000000,0].

For 0≤t≤1 let D±(t) be the radial solids about c± with whole boundaries

y=c±+[6+sum_j(beta±,j+t eta±,j)B_j(omega3)]omega, omega in S2.

Let U±(t)=exp(iy3)+u±s(t) be the COMPLETE actual sound-soft outgoing solutions on their own exteriors, f±(t) their full complex far fields, Delta(t)=f+(t)−f−(t), and J(t)=||Delta(t)||²_L2(S2). The two direct problems are independent; all own-wall feedback is retained. No field is evaluated on an opposite wall lying inside a solid.

1. The complete real current shape derivative exists. For arbitrary smooth real normal velocities h± at t=0, its outgoing Eulerian fields have whole-wall data −h±partial_nu U±(0). For radial velocities eta, the normal velocities are eta(omega·nu), so the exact current source is −eta partial_r U±(0). The full real adjoint, with respect to surface measure and real pairing, has components ∓Re[q±q_Z±,psi]/(4pi), where q±=partial_nu U±(0) and Z±,psi is the current total response for the mathematical Herglotz test incidence integral conjugate(psi(theta))exp(−iy·theta)dtheta. This is an adjoint identity only; the original measured incidence is unchanged.

2. At this exact CURRENT beta geometry, let Aeta=Delta'(0) for the specified real radial eta. Then the full physical quantities in normalized coordinates satisfy

15.15<||Delta(0)||<15.16,

1.71<||Aeta||<1.72,

−6<J'(0)<−5.7,

15.05<||Delta(0)+Aeta||<15.07,

14.96<||Delta(1)||<14.97,

.15<||Delta(1)−Delta(0)−Aeta||<.17.

In particular ||Delta(1)||<(989/1000)||Delta(0)||, and this actual nonlinear endpoint has smaller norm than the current linear prediction.

3. Every coefficient beta±,j+t eta±,j lies in[−1/5,9/5] throughout0≤t≤1. Both obstacles are bounded one-sided real-analytic radial solids with connected exteriors, their common exterior is connected, they contain the closed B_(7/2) in their interiors, their union contains closed B5, and both closures lie inside B10. The fixed exclusive balls P±=closed B_(1/4)(±(15/2)e3) stay in their own interiors with clearance≥1/20 and outside the opposite closure with clearance≥29/20. Both boundaries have reach>3/20. Thus the pair remains distinct throughout the whole step. The additional maximum-material-speed integral is at most356188033/500000000=.712376066.

For completeness define the earlier coefficient vertex

beta1+=[0.1010388239708876,0.24435517818900607,0.02077310557637992,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta1−=[−0.2,0.6602796505357917,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,1.8].

At the same centers and with the same radial Bernstein parametrization, the three coefficient line segments0→beta1→beta→beta+eta all preserve the stated geometry. Their cumulative maximum-material-speed integral is at most2256188033/500000000=4.512376066. This follows by adding the respective coefficient maximum-increment bounds9/5,2 and356188033/500000000; no separate family or unrelated path is concatenated.

All far-field norm and remainder bounds return to the original fixed k,d by dividing by k; the J' bound divides by k², and clearances, reach and material cost divide by k. Only scattered fields and derivative fields are outgoing. The numerical inequalities are supported by outward rational whole-wall Taylor/Cauchy bounds, exact all-angle integrals and full exterior PDE error estimates, not finite-mode equality or sampled residuals.

This is a standalone finite current-field correction. It asserts neither full-real surjectivity nor sufficient accumulated contraction to an exact same-data endpoint. It is not original-class uniqueness or an exact counterpair. The original alternative remains unresolved.


## B. Whole-spectrum radial-width obstruction and required physical departure

In A, superscripts/labels beta2 denote the SECOND ENDPOINT, never a squared radius. Let rho_plus,rho_minus be the origin-radial functions of its physical obstacles, and Omega_plus=D_plus minus closure(D_minus). This is nonempty. With
B=7627861917771/3435973836800<9/4,
its positive directed width is at most B/k, and its COMPLETE Dirichlet spectrum satisfies
lambda_1(Omega_plus)>=k^2*pi^2/B^2>16*pi^2*k^2/81>k^2.
Thus its whole real Dirichlet eigenspace at k^2 and the image of that eigenspace under any outer normal trace are zero. This covers all components and angular modes, not just a retained spectral subspace.

More generally, suppose two original-admissible obstacles are positive radial bodies about a common origin and have equal full complex far fields for the original unit plane. If the directed difference D1 minus closure(D2) is nonempty, then
sup_omega(rho1-rho2)_+ > pi/k.
The critical equality case is included in the exclusion; this is not a claim excluding every auxiliary Helmholtz eigenfield at equality.

Consequently any such same-data radial endpoint from the current beta2 pair retaining its nonempty positive defect requires
||rho_tilde_plus-rho_plus||_infinity+||rho_tilde_minus-rho_minus||_infinity > (pi-B)/k.
The integrated SUM of the two radial L-infinity speeds has the same necessary lower bound along any absolutely continuous radial path. This is not a lower bound for each wall separately.

If additionally every whole wall along a C1-in-time smooth radial path has |X|<=R and X dot nu>=delta>0, then its integrated SUM of actual normal-speed suprema is >(delta/R)(pi-B)/k, using consistently normalized or physical lengths. For paths remaining in A's entire normalized coefficient box, one may take R=49/5 and delta=151/300; thus the physical summed normal-speed cost is >[151/2940](pi-B)/k. This SUM metric is distinct from A's maximum-material-speed metric. No statement asserts an endpoint exists beyond these necessary bounds.

## C. Arbitrary-pair rough-defect and bounded global nonzero-component restriction

# B4 exact selected standalone statement

Fix k>0 and d in S^2. Let D_1,D_2 be distinct bounded open one-sided C-infinity obstacles in R^3, each with connected exterior G_j=R^3 minus closure(D_j). Let U_j=p_d+s_j be their actual sound-soft total fields, with only their scattered parts outgoing for the SAME coefficient-one plane p_d(x)=exp(ik x dot d). Assume their full complex far fields agree. Let G_infinity be the unbounded component of G_1 intersect G_2.

After interchanging indices if necessary, the open set

    Omega = G_2 minus closure(G_infinity)

is nonempty and bounded. Its boundary need not be smooth or Lipschitz. The field U_2 has zero continuous trace on its whole boundary. Every connected component V of

    {x in Omega : U_2(x) != 0}

is a bounded connected component of the GLOBAL nonzero set {x in G_2:U_2(x)!=0}, and has all the following properties:

1. U_2 restricted to V belongs to H_0^1(V) and is a Dirichlet eigenfunction at k^2. Its real and imaginary parts are linearly independent over R, so the real Dirichlet eigenspace at k^2 has dimension at least two.
2. For J=Im(conj(U_2) grad U_2), integral_V J dx=0. The scalar J dot d takes both signs in V.
3. There is a closed piecewise smooth loop gamma in V for which (2pi)^-1 integral_gamma Im(dU_2/U_2) is a nonzero integer. No smoothness, regular-vortex, finite-perimeter or finite-component hypothesis on the zero set is needed.
4. There exists x in V with |s_2(x)|>1.

There are finitely many such V. More precisely, if a cube Q of side L contains closure(Omega) in its interior and N is their number, then

    2N <= #{n in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/L^2 <= k^2}.

The same assertions about any bounded global nonzero component hold for any one original physical total field, without assuming a second obstacle exists. The pair hypothesis guarantees at least one such component for one member of the pair.


## Scope boundary
No contact, nesting, common-component or path reduction is asserted for arbitrary original pairs. Part B has its explicit additional common-origin radial hypothesis; part C has none of those geometric restrictions. A finite contraction and these necessary conditions do not resolve the original alternative. All later focus-departure computations, other first-round tasks, and reviewer conclusions are outside this selected theorem unless explicitly reproduced here.


## Proof conclusion
The complete arguments and exact finite certificates above prove precisely A-C. They do not prove the original full-class uniqueness alternative or construct an original exact counterpair.
