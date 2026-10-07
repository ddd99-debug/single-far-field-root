# Executed full signed diagonal-tail attack

Author research after req1 submission; this file is not inside req1. No actual-source singularity or original physical exclusion is claimed. The exact resummed-source formula and its physical analytic-path use are the complete candidate N/S/P; its independent verification is pending as this attack is written.

## 1. A full large-degree expression, not a retained leading term

Let rho(mu,xi)=b+A_b(mu)xi+D xi^2 and let beta be the ACTUAL outer normal density in N Lemma4. For m>=1 define

 F_m(z)=i z^(m+1) h_m(z)/(2m-1)!!
       =exp(iz) sum_(p=0)^m r_(m,p)(-iz)^p/p!,
 r_(m,p)=product_(j=0)^(p-1) [2(m-j)/(2m-j)].

This follows by reversing the COMPLETE finite h_m formula; r_(m,0)=r_(m,1)=1. For 0<=p<=m its real factors belong to [0,1]. Set r_(m,p)=0 for p>m. The product inequality gives

 0<=1-r_(m,p)<=p(p-1)/(2m)

for p<=m because 2m-j>=m, and for p>m the same bound is >=1. Hence, on |z|<=R,

 |F_m(z)-1|<=exp(R) R^2 exp(R)/(2m).

This is an absolute analytic bound. It does NOT justify a relative estimate after signed coefficient extraction and polar integration. In particular no replacement F_m=1 is made in the actual q moments.

Set c_m=(-1)^m N_mm(2m-1)!!. The exact diagonal coefficient obeys

 q_mm/E_m = (2pi c_m/(2m+1)) integral_(-1)^1 (1-mu^2)^m [xi^(m-1)] {rho^(-m-1) F_m(rho) beta(mu,xi)} dmu.

Equivalently, using the coefficient circle at each fixed mu, its local contour integrand is

 (c_m/((2m+1)i)) [(1-mu^2)/(xi rho)]^m F_m(rho) beta(mu,xi)/rho dxi dmu.

The initial coefficient circle can be taken |xi|=r sqrt(1-mu^2), corresponding to the original fixed small w circle. This preserves the known density domain uniformly away from endpoints. Integrals near endpoints are interpreted through the original smooth sphere coefficient, not an assumed uniform beta disk there. A proposed global contour replacement must justify the endpoint passage as well.

The complete sum for general l>=m is N Lemma4, not only this diagonal. A non-superexponential diagonal lower bound would suffice for non-entireness, but failure of that lower-bound method says nothing about the other modes or the actual entire criterion.

## 2. Execute the stationary-phase proposal on the actual canonical geometry

The phase of the displayed complete diagonal integral has stationarity equations

 rho+xi rho_xi=b+2A_b(mu)xi+3D xi^2=0,
 (1-mu^2)rho_mu+2mu rho=(1-mu^2)A_b'(mu)xi+2mu(b+A_b(mu)xi+D xi^2)=0.

These follow by differentiating log[(1-mu^2)/(xi rho)] in BOTH variables. The geometric factor (1-mu^2)^m cannot be treated as forcing localization exactly at mu=0 while ignoring the m-dependent rho factor.

test.py freshly runs the unchanged complete core and angle arithmetic inside phase012, then evaluates the two exact equatorial roots of the first equation with directed intervals. Every canonical profile value used in that directed part includes its entire omitted harmonic tail. The results are

 xi_+ approximately -0.00622268669020848+0.00797780627723444i,
 xi_- approximately  0.00635651304436906-0.00810306884511649i.

Their moduli lie respectively between .01011766883435006 and .01011766883435011, and between .01029878550082149 and .01029878550082155. At mu=0 the second equation reduces to A_b'(0)xi. The complete canonical enclosure gives

 A_b'(0) approximately 50.3386605065628-37.3287791712287i.

The absolute polar residuals lie respectively in (.63406539377860,.63406539377865) and (.64541581573115,.64541581573121). Thus neither equatorial root is a joint stationary point. These are exact interval consequences of the full carrying tail plus arithmetic, not source asymptotics. test.json retains the actual intervals and test.log the full raw carrying output.

I repaired this failed equatorial approximation by solving both complex equations in the finite head as an EXPLORATORY localization step. Derivatives of P_l are computed by differentiated exact recurrences; no arbitrary radial or source load enters. The nearest locations found include

 mu approximately .001979391689-.041289098942i,
 xi approximately -.006242056705+.007998678398i,
 rho approximately 5.134625387742-.002906935936i;

and other complex polar points recorded in test.json. This portion uses double arithmetic and degrees through65 and is explicitly NOT a certificate of a root, a complete saddle list, or a source amplitude. Its role was to determine what an actual analytic contour argument would have to reach. Raising precision or extending that cutoff would not supply beta on that contour, so no such substitution was made.

## 3. Try to turn those locations into an actual-source lower bound

The actual beta is supplied by the exact complemented field for small w. Its initial domain is the one inherited from that field, with the whole source included. Neither the resummation nor the stationary equations analytically continue beta to the displayed xi values and complex mu values. The first two coefficients of beta do not determine its value there. Indeed the first regular correction vanishes by the exact signed Wronskian cancellation proved in N, even though beta_0 and beta_1 separately need not vanish. Thus replacing beta by b^2 kappa_b, or replacing F_m by1 in a signed integral without a relative remainder, has no justified downstream conclusion.

I also tested whether Cauchy estimates at the available small xi circles themselves give a lower bound. They give only an upper bound proportional to the reciprocal contour radius to the mth power. The actual unknown beta Taylor coefficients enter every larger m. Their defining infinite complemented equation gives a bounded analytic vector in that disk, not a sign or lower bound after integration. The m=2 cancellation is an actual example of why the absolute majorant cannot be reversed. This is not a new arbitrary-density countermodel.

The first unsupported line of this asymptotic attack is an analytic continuation and noncancellation estimate for the ACTUAL beta on a legitimate deformed two-variable coefficient contour. A geometric stationary point alone does not license that line. No conclusion about actual-source singularity, maximal source domain or failure of the real physical family follows.

## 4. A large-w repair attempt and its continuation-component check

The exact monomial moments define outgoing series for all w in a conic exterior: fixing a small nonzero w_0, |r|>(5a/4)max(1,|w/w_0|) suffices for real theta, with the corresponding harmonic angular factors on complex compact charts. If the limiting q were entire, it would be entire jointly in w and x. I tested whether the quadratic outer radius, which grows as D w^2 on a fixed nonpolar ray, would then force a zero trace at large w within that conic exterior and contradict the outgoing behavior.

That inference is not justified by the old small-w zero trace. At fixed mu, put xi=w Psi and zeta=xi/r. The limiting outer-wall equation is

 D zeta^2 r^2+(A_b(mu)zeta-1)r+b=0.

For small zeta it has two branches: one tends to b, and the other is asymptotic to 1/(D zeta^2). The conic outgoing domain imposes a bound on zeta; it does not identify these two branches. Analytic continuation of the small-w zero trace along the branch near b does not automatically give a zero trace on the large-radius branch. To connect them requires reaching a discriminant point or a wider continuation component, neither provided by the current actual-source estimate. This is a concrete component check on the ACTUAL quadratic wall, not an imposed arbitrary residual. Assuming equality on both branches would repeat precisely the unproved global continuation step.

## 5. Physical use and current boundary

The all-order resummation removes the first-jet error and eliminates higher finite kernel gauges from this analytic-path necessary test. It is not another finite-order physical realization. The entire-slice implication has a common actual-source hypothesis and a full subharmonic proof; the unconditional resummed source still has no proved superexponential or non-superexponential tail. The attempted full signed saddle analysis and large-w repair reach the specific actual-source continuation problem above. The analytic affine family is not excluded; the exponential-gap family and smooth two-frame choices are also not excluded.

First open ORIGINAL physical arrow: construct a nonzero-parameter globally entire incident continuation for an actual distinct admissible pair retaining the full prescribed first field, or a justified coupled repair that supplies it. The fixed coefficient-one plane endpoint remains downstream and is not replaced by this complex limiting source.

Reproduction: run test.py with the installed interpreter. It writes only inside phase012. Its directed and exploratory portions are labeled separately in both source and JSON. No extra numerical precision, package, model or source-domain assumption is used as evidence of an infinite-tail conclusion.
