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
