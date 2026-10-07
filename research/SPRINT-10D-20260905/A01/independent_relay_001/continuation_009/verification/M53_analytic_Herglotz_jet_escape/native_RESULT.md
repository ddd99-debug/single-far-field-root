# Independent verification of the analytic incident-curve theorem

Run: 20260909T000405Z_5cb243a43a91. RH_MODE = AUDIT_RH. Mathematical roles: gpt-6-astra / ultra.

Allowed history: the current user-supplied statement and complete carrying proof packet, the verification contract and skills, and primary references retrieved for this audit. Previous verdicts, consensus, and numerical residuals are not mathematical premises.

The declared completion condition is to check the statement and all carrying proof dependencies, persist all findings, replay the finite certificate, and successfully write the strict native verification JSON. This packet records that completed audit.

## Theorem and hypotheses

Analytic Herglotz-valued incident curves with an escaping second jet. Fix k>0, an orthonormal complex spherical-harmonic basis Y_lm and entire regular waves Phi_lm. Assume v=sum c_lm Phi_lm with |c_lm|<=C B^l, finite C,B>0. For any distribution-Herglotz U0,p with E_k mu(z)=<mu,exp(i k z dot omega)> complex-linear pairing, construct jointly holomorphic I on {|Im epsilon|<1} x C^3, solving Helmholtz. Every real-parameter field is distribution-Herglotz, with smooth correction density at nonzero real epsilon and zero correction at zero. Require I(0)=U0, I'(0)=p-U0, I''(0)=2v, I(1)=p and I=(1-epsilon)U0+epsilon p+epsilon^2(1-epsilon)v+O(epsilon^4) in every fixed local spatial C^m norm, with holomorphy in compact-open entire-function topology. If v is not distribution-Herglotz, no strong-D' twice differentiable representing density curve and no uniform finite-order bound for normalized second densities. Explicit example exp(i sqrt(2)x1-x3), k=1. At supplied M47 two-sphere base, applying construction to its exact v2 on the same real polynomial radial graphs preserves actual full complex far-field O(epsilon^3) in each fixed C^m for small real epsilon. No nonzero-parameter equality or graph continuation to one is claimed.

The spherical-harmonic basis is orthonormal and complex; all distribution pairings use the stated complex-linear convention. Spatial complex norms use the Hermitian Euclidean norm, while z dot z and z dot omega are bilinear. Limits and O estimates are in each fixed seminorm, with constants permitted to depend on that seminorm.

## Audit conclusion

The proof is correct under its stated hypotheses and scope. The l log(l+1) damping gives normal convergence on every compact subset of {|Im epsilon|<1} x C^3, hence joint holomorphy, holomorphy into the compact-open entire-function space, all claimed local derivatives, the exact endpoint I(1)=p, and the O(epsilon^4) expansion. The complex-linear harmonic density formula, Fourier representation with exclusion of normal derivatives, strong-distribution obstruction, uniform finite-order bound obstruction, dyadic interpolation, and explicit non-Herglotz example all check. The 768-bit Arb/Acb certificate was independently replayed and matches both supplied certificates in every JSON field; its infinite-tail Neumann argument was checked separately. The M47 carrying proof establishes the full angular coefficient bounds, resonance correction, entire/outgoing decomposition, and genuine O(epsilon^3) far-field agreement for both polynomial incident paths. The curved-right-hand-side supplement correctly retains the cubic incident remainder. Uniform physical solution estimates then transfer the analytic replacement's O(epsilon^4) incident change to the actual far fields. External formulas and theorem assumptions were checked against [Kirsch's primary paper](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf), [DLMF](https://dlmf.nist.gov/10.49), and [the cited distribution-extension paper](https://arxiv.org/pdf/2004.01508). No prior verdict was used as a premise. Acceptance establishes the stated incident-topology counterexample and local auxiliary scattering result; it establishes neither exact nonzero-parameter equality nor graph continuation to one. The original fixed-plane obstacle problem remains unresolved.

First unproved or false line in the theorem and its carrying dependencies: none identified. There is no first open arrow within this declared verification task.

## Dependency boundary

The analytic construction depends on the regular-wave factorial estimate, scalar damping, the directly supplied Fourier-distribution theorem, and the explicit complex-direction plane wave. The physical application additionally depends on the M33 first-order construction and finite/infinite inverse, the M47 second-order construction, the positive-Hankel all-degree sign proof, the complete normalized J/U limits, and the fixed-domain/collar/curved-right-hand-side proofs.

The M39 paired-block equivalence is not needed for the curved incident construction. M45 reflected-sector and conditional Watson claims are not used. The actual M47 v2 is not assumed or concluded to be non-tempered. These exclusions follow the explicit submission boundary and do not narrow the submitted analytic theorem.

The finite certificate was independently replayed with the permitted installed interpreter. All JSON fields match both supplied certificates, including all 128 inverse row-sum enclosures. Its PASS is used only together with the independently checked all-tail Neumann estimate. The complete theorem is not inferred from that finite computation alone.

## Sequential statement and dependency checks

### 1. Main proof §1: complete statement and hypotheses

- k>0, C,B finite positive, and orthonormality are retained; E_k uses complex-linear testing and real S^2.
- The geometric coefficient hypothesis is needed both for normal convergence and real-parameter smoothing.
- The non-Herglotz assumption is used only for item 4 and the explicit example; it is not imposed on the M47 v2.
- The scattering assertion is small-real-parameter O(epsilon^3), not exact equality or a parameter-one graph assertion.

Critical errors: none. Gaps: none.

### 2. Main proof §2: solid-harmonic identity and bound (2)

- Funk-Hecke on the degree-l polynomial kernel gives integral (z dot omega)^l Y_lm = 4pi l!/(2l+1)!! H_lm(z), including complex bases with no conjugation under the stated pairing.
- For Hermitian |z|<=R, |z dot omega|<=R and integral |Y_lm|<=sqrt(4pi).
- The Bessel scalar series is entire in z dot z; |z dot z|<=R^2 and each denominator factor >=2l+3 give the displayed exponential bound.
- Multiplication cancels (2l+1)!! and gives (kR)^l/(sqrt(4pi) l!) times that exponential; the origin is covered by the solid polynomial.

Critical errors: none. Gaps: none.

### 3. Main proof §2: damping estimate (3) and joint normal convergence

- lambda_0=0 and lambda_l>=0; |exp(-epsilon^2 lambda_l)|=exp(((Im epsilon)^2-(Re epsilon)^2)lambda_l).
- A compact parameter set inside the strip admits rho<1, giving the stated bound independently of Re epsilon.
- Summing 2l+1 terms of size C B^l times (2) gives a logarithmic majorant -(1-rho^2) l log l+O(l)+O(log(l+1)); the series is summable.
- Normal convergence of entire summands on product compacts gives joint holomorphy. Larger compact polydiscs and Cauchy estimates justify fixed mixed derivatives and termwise Helmholtz.

Critical errors: none. Gaps: none.

### 4. Main proof §2: entire-function topology, jets and endpoint

- Normal convergence and local Cauchy bounds imply holomorphy with values in the Frechet compact-open space O(C^3).
- Evenness implies V(0)=v, V'(0)=0 and V-v=O(epsilon^2) in every fixed compact derivative seminorm.
- epsilon^2(1-epsilon)(V-v)=O(epsilon^4); derivatives at zero are exactly U0,p-U0,2v.
- epsilon=1 is interior to the strip and the correction factor vanishes there, giving I(1)=p exactly.

Critical errors: none. Gaps: none.

### 5. Main proof §3: smooth density formula (4)

- On S^2 the C^q norms of normalized degree-l harmonics grow at most polynomially in l (rotation differentiation plus addition formula).
- For fixed nonzero real epsilon, -epsilon^2 l log(l+1)+l log B dominates all polynomial factors, so all sphere derivatives converge uniformly.
- The plus-sign Funk-Hecke identity maps (4pi)^(-1)i^(-l)Y_lm to Phi_lm; no conjugate-basis correction is needed.
- Uniform sphere and compact field convergence justify pairing and E_k rho_epsilon=V(epsilon).
- The stated representing distribution gives I for real epsilon!=0; at zero the correction is zero and mu0 represents I(0). No complex-parameter density assertion is used.

Critical errors: none. Gaps: none.

### 6. Main proof §3: density topology obstruction

- Assuming the supplied Fourier/continuity argument, strong-D' twice differentiation passes through E_k and would represent 2v.
- A common |<rho_epsilon,phi>|<=C||phi||C^M extends densities to bounded functionals on separable C^M(S^2).
- A weak-star subsequence along epsilon_j->0 yields a distribution; testing exponentials and using V(epsilon_j)->v represents v, contradiction.
- Normalizing by epsilon^2 instead introduces (1-epsilon), nonzero and bounded away from zero near zero, so the obstruction is unchanged.

Critical errors: none. Gaps: none.

### 7. Main proof §4: explicit escaping example

- zeta=(sqrt(2),0,i) has bilinear square 1, so exp(i zeta dot x) solves Helmholtz for k=1.
- The homogeneous polynomial r^l P_l(zeta dot x/r) is harmonic by the Legendre ODE and zeta dot zeta=1.
- The finite Legendre coefficients give a geometric bound on |P_l(zeta dot theta)| on the real sphere; L2 orthonormal projection and absorption of 2l+1 give |c_lm|<=CB^l.
- The one-variable plane-wave expansion extends to complex argument by locally uniform convergence, yielding the claimed full regular expansion.
- The value exp(t) on x=(0,0,-t) violates the polynomial growth of every E_1 distribution; U0=0 and p=exp(ix3) are admissible endpoint fields.

Critical errors: none. Gaps: none.

### 8. Main proof §5: scattering transfer, conditional on supplied M47 estimates

- For the exact M47 v2, the analytic construction has I-J=epsilon^2(1-epsilon)(V-v2)=O(epsilon^4) on a fixed enclosing ball.
- A uniform linear incident-to-far-field bound on each small graph transfers this to O(epsilon^4) per far field.
- Adding these two changes to the old O(epsilon^3) difference preserves O(epsilon^3) in each fixed observation C^m.
- The full M47 existence and uniform bound are being reconstructed independently; no prior verdict is a premise.

Critical errors: none. Gaps: none.

### 9. Main proof §6: dependency and scope boundary

- M51 Fourier proof and M47 physical construction are carrying mathematical dependencies, checked below.
- No actual-v2 non-tempered assertion, M50 theorem, exact physical equal-data pair, or endpoint admissibility is imported.

Critical errors: none. Gaps: none.

### 10. M51 proof §1-2: Claim A and exclusion of normal derivatives

- Compact-sphere distribution continuity gives one finite C^M bound; exponential tangential derivatives are polynomials in z times exp(i k z dot omega), proving the global growth bound, entire extension and Helmholtz equation.
- A tempered Helmholtz distribution has Fourier transform T killed by |xi|^2-k^2, hence supported on the real k-sphere.
- Since k>0, g=|xi|^2-k^2 is a collar coordinate. A smooth test vanishing on the sphere factors as g psi locally by the fundamental theorem of calculus.
- Cutoffs and support allow using that factorization globally against T, eliminating all normal derivative terms rather than relying on support alone.
- A fixed compact collar extension L induces a continuous sphere distribution nu, with T(phi)=<nu,phi(k omega)>.
- Fourier inversion with the stated convention gives (2pi)^(-3)E_k nu, and testing arbitrary Lf proves injectivity.
- Every polynomially bounded smooth field is tempered; equality with the entire representation establishes the converse and its stated growth.

Critical errors: none. Gaps: none.

### 11. M51 proof §3: finite spherical waves and M47 approximation hypothesis

- Formula (4) uses the same complex-linear plus-sign convention as the main theorem.
- Every finite regular-wave sum has the explicitly given smooth harmonic density.
- The solid-harmonic/Bessel majorant coincides with main §2; geometric coefficients give convergence on every complex compact and all derivatives via Cauchy estimates.

Critical errors: none. Gaps: none.

### 12. M51 proof §4: dyadic interpolation

- Choose p_n with error <=2^(-n^2) in the increasing spatial seminorm; this is justified by the finite-wave approximation hypothesis.
- For 0<|epsilon|<1/4 the bump denominator is positive; only indices within one of log2(1/|epsilon|) are active, with endpoint-flat zero terms harmless.
- Rescaling a dyadic fundamental interval gives a positive lower bound for the denominator and |partial^q chi_n|<=Cq |epsilon|^(-q).
- The partition identity (and its derivatives) permits replacing p_n by p_n-v in every derivative estimate.
- 2^(-n^2) beats |epsilon|^L after any fixed |epsilon|^(-q) loss, giving flatness for every fixed spatial and parameter order.
- The two-sided estimates extend V smoothly at zero with all positive parameter derivatives zero; nonzero-parameter sums remain finite regular waves.
- epsilon^2V added to the affine path proves Claim B with a flat remainder.

Critical errors: none. Gaps: none.

### 13. M51 proof §5: strong topology and weak-star extraction

- The exponential test families for finitely many spatial derivatives and x in a fixed compact are bounded in C^infinity(S^2), proving continuity from strong D' to local C^infinity.
- Twice differentiating a representing strong-D' curve would put 2v in the image.
- Uniform C^M-dual boundedness, separability and Banach-Alaoglu give a subsequential distribution limit tested by exponentials, contradicting the assumed escape.
- Injectivity ensures the normalizing density is not replaceable by a more favorable different representation.

Critical errors: none. Gaps: none.

### 14. M51 proof §6-7 and EXPLICIT_ESCAPE_EXAMPLE.md

- The flat-incident perturbation transfers to flat far-field change under the uniform physical solution bound; M47 reconstructs this bound.
- The explicit example supplies the finite-wave approximation independently of any actual M47 non-tempered claim.
- The cited arXiv paper is related literature rather than a premise of the independently supplied Fourier proof; its exact citation is checked in the reference stage.

Critical errors: none. Gaps: none.

### 15. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §§1–2

Extracted hypotheses k=1, first two simple j1 roots, complex dipole base and plane-minus-base incident derivative. Plus-sign Funk–Hecke gives density Psi/(4pi i). Boundary differentiation gives W_R=-kappa_R Psi f_R. Actual shape regularity is separately supplied in the physical packet and external-reference audit is assigned to root.

Critical errors: none. Gaps: none.

### 16. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §3

Verified all-degree Legendre triangular identity, azimuthal modes 0/2, complex conjugation in X=conj(BY)-p(a), and commutator B diag(tau)-diag(conj(tau)) B. The ansatz is sufficient for existence and need not classify all solutions.

Critical errors: none. Gaps: none.

### 17. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §4

Independently expanded L_(j-2)-L_j. Coefficients are e_j+d_j delta_j+d_(j-2)delta_(j-2), -d_(j-2)delta_(j-2), and -(1+d_j)delta_j. This matches H exactly; residual decay recovers rows 0 and 1.

Critical errors: none. Gaps: none.

### 18. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §5

Checked Hankel-square successive-term bound, beta-integral j_l bound, transfer ratio, e_j>q^(j-1)/5, delta_j/e_j<40q² H_j<15H_j and delta_(j-2)/e_j<40H_(j-2), row bound <=30jH_(j-2), and exact H_(l+1)/H_l. All constants have the asserted range.

Critical errors: none. Gaps: none.

### 19. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §6 and certify_complex_dipole.py

Extracted exact executable from current input packet and reran allowed installed interpreter without installs. Fresh 768-bit Arb/Acb output equals both supplied certificates in every JSON field. Independently checked that rows >=130 and omitted entries (128,130),(129,131) are bounded by 3900 H_128. Therefore finite inverse norm <1000 and Neumann perturbation <10^-197 give full ell-infinity inverse norm <2000.

Critical errors: none. Gaps: none.

### 20. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §7; M47 §2 A1 strengthening

R_j bound C b^j/(2j+1)!! and e_j inverse <=5q^(1-j) give q_j<=C16^j/(2j-3)!!. Since (2j-3)!!>=(j-1)!, q is A1 after absorbing j. The whole-row bound gives S_j<=|q_j|+30jH_(j-2)||S||infty; H_(j-2)<=8^(2j-3)/[(j-2)!(j-1)!], so S is A1. Shifts, polynomial factors and factorial tails preserve A1, giving X,Y<=CA^j/j!. Hence the later strengthening is supported by the actual infinite inverse, not just rapid decrease.

Critical errors: none. Gaps: none.

### 21. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §§7–8

A1 decay and polynomial/geometric harmonic and transfer bounds give compact convergence with every derivative. Outgoing identification via spherical Poisson solution avoids a large-radius interchange. The coordinate-free trace equals |Psi|² K# + Psi²K=2Psi Re(Psi K), so f=-2Re(Psi K)/kappa is real analytic on all S² and vanishes at poles.

Critical errors: none. Gaps: none.

### 22. COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §§9–11

Small real radial graphs remain positive and nested. W=W_p-U0 has the required incident derivative and both complete boundary traces; outgoing uniqueness identifies the common scattered derivative. Scope remains first-order at an auxiliary incidence. This check does not promote it to exact nonzero-parameter equality or endpoint continuation.

Critical errors: none. Gaps: none.

### 23. M47, Entire quadratic incident correction, Section 1

The statement retains entire incidence, real polynomial radial graphs, and local O(epsilon^3) agreement; no claim of Herglotz v_2 or nonzero-parameter equality is imported.

Critical errors: none. Gaps: none.

### 24. M47 Section 2, equations (2.1)–(2.3)

Assuming the supplied M33 bounded infinite inverse and row estimate (independently audited by another helper), 16^l/(2l-3)!! and l H^*_(l-2) are each bounded by C A^l/l!. Fixed shifts, polynomial factors, and triangular parity tails preserve this bound. Thus X,Y have A1 decay. Fixed-radius Hankel ratios and their derivatives add only geometric/polynomial factors. Finite Legendre coefficient bounds imply K_R,A_R,L_R are entire of finite exponential type. Direct multiplication produces exactly m=-1,1,3; multiplication by Psi, conjugate(Psi), or Psi^3 is globally polynomial on the sphere. Orthogonality against Taylor polynomials of total degree below l gives the full harmonic A1 bound; fixed factorial shifts are absorbed geometrically.

Critical errors: none. Gaps: none.

### 25. M47 Section 3, equations (3.1)–(3.8)

The integrated current Im(conjugate(W_p) grad W_p) is divergence-free, and substitution of W_p=-kappa_R Psi f_R gives b^2 kappa_b Im integral conjugate(Psi) Q_b = a^2 kappa_a Im integral conjugate(Psi) Q_a. The Wronskian gives tau=a^2 kappa_a/(b^2 kappa_b), proving delta_+ real. N=8pi/3 and integral |Psi|^4=32pi/15 give the exact 4/5 projection. Formula (3.5) is real and polynomial everywhere, including poles, and its sign yields P_1(F_b)=tau P_1(F_a).

Critical errors: none. Gaps: none.

### 26. M47 Section 4, equations (4.1)–(4.9)

Cramer formulas, resonant choice, and y_l=(h_l-j_l)/i split have correct signs. From J,U in [1/2,2], the quotient of the smaller determinant term to the larger is at most 16(a/b)^(2l+1); hence Delta_l >= (b/a)^l/[8a(2l+1)]. Combining A1 forcing with D_l/l!<=2^l and E_l>=(l+1)! proves A geometric and B A2. The regular sum converges normally on all C^3 by the solid-harmonic series and double-factorial denominator, including origin and all derivatives. For the outgoing sum, B A2 times the Hankel bound is A1 on each fixed [a,M], with all derivatives. Identifying it with the spherical Poisson solution of its smooth inner trace proves outgoing radiation without interchanging an infinite sum with a nonuniform far-radius limit.

Critical errors: none. Gaps: none.

### 27. M47 Section 5, equations (5.1)–(5.3) and actual moving-domain proof

At a zero of j_1, U_0'=kappa_R Psi and U_0''=-2kappa_R Psi/R. The first incident coefficient is p-U_0, so W=W_p-U_0. Substitution of g_R=h_R+f_R+f_R^2/R makes the actual second Taylor trace exactly Z+Q_R+kappa_R Psi h_R=0. The fixed-domain transparent-boundary form is coercive after adding twice the mass form, Fredholm of index zero before that addition, and injective by the strictly positive imaginary DtN form and Cauchy uniqueness. Thus it has a uniform local inverse for the real graph paths. Derivative coefficients have the required smooth inner traces by the supplied collar/strong-Taylor argument; outgoing Dirichlet uniqueness identifies their outgoing parts with the common V_p and Z^s. This gives genuine far-field O(epsilon^3), not merely formal jet cancellation.

Critical errors: none. Gaps: none.

### 28. M47 Section 5 endpoint-preserving path, and Section 6 scope

The cubic path adds v_3=-v_2 and preserves coefficients through epsilon^2. The curved-right-hand-side supplement correctly retains epsilon^3(partial_r v_3-Tv_3) in the remainder's outer condition and glues the remainder to epsilon^3 v_3+P_S(trace e-epsilon^3 trace v_3). This has H1 size O(epsilon^3), yielding the same strong Taylor and far-field estimates. Small real epsilon guarantees positive strictly nested smooth radial graphs. Endpoint incidence p is exact but does not imply endpoint graph admissibility or exact nonzero-parameter equality.

Critical errors: none. Gaps: none.

### 29. HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md Section 1, invoked transfer-sign proof

The positive Hankel-square polynomial strictly increases from l=1 to each l>=2 at every positive radius. The Wronskian gives phase derivative 1/(r^2|h_l|^2). Since h_1=-exp(ir)(1+i/r)/r and consecutive roots obey b-a=pi+atan b-atan a, the l=1 phase increment is exactly pi. Every l>=2 increment is strictly between 0 and pi. The l=0 increment b-a lies strictly between pi and 3pi/2. Thus all signs and nonresonance claims used in M47 hold at every degree. No kernel-classification or later obstruction claim is required.

Critical errors: none. Gaps: none.

### 30. ACTUAL_BESSEL_SYMBOLS_v3.md Section 3, invoked normalized J/U limits

The normalized hypergeometric series have the stated parameters l+3/2 and 1/2-l. For 1<=m<=l the U-series term equals its positive beta integral on [0,1]. The missing [0,delta] integral is bounded by 2 sqrt(delta) delta^l times the displayed convergent series. The remaining m=l+s terms are bounded by A_R^l/[l!(1/2)_l] times a fixed convergent series, and the added integrated density terms m>l have a double-factorial-decaying bound. Both are O_delta(delta^l). This proves the full localized U formula, hence U_l(R)->1; the regular J formula likewise gives J_l(R)->1. M47 uses only these limits, not reflected-sector statements or the conditional Watson interface.

Critical errors: none. Gaps: none.

### 31. PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md Sections 2–4 and COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md Sections 1–5

Exact DtN multipliers satisfy the stated real/imaginary bounds. The finite-sum spherical Poisson estimate integrates (S/r)^(2l+2) to at most S/(2l+1), giving a bounded H^(1/2)-to-H1 collar extension. Matching weak Dirichlet and increasing-r Neumann traces glues the solutions through S, so ordinary interior elliptic regularity applies. Smooth operator inversion gives H1 Taylor remainders. Their volume forcing is O(epsilon^3) in every fixed Sobolev norm; zero inner trace and uniform ellipticity yield strong remainders there, while Poisson gluing yields them across S. The coefficient boundary chain rule uses the straight radial map and has exactly the factor f^2/2. The fixed-sphere Green far-field map is bounded H^(1/2)->C^m for each fixed m. These physical sections require no paired-block sufficiency theorem.

Critical errors: none. Gaps: none.

### 32. Main analytic theorem Section 5, uniform physical perturbation estimate

Choose the fixed ball B to contain the unchanged outer sphere S as well as all small graph obstacles. For any entire Helmholtz incident difference w, the outer functional partial_r w-Tw has X* norm <=C||w||_C1(B). Uniform A_epsilon inverse bounds imply ||u_epsilon||_H1<=C||w||_C1(B); subtracting the incident trace and applying the bounded far-field map gives ||farfield[w]||_C^m<=C_m||w||_C1(B), uniformly for the graph paths. Thus the analytic replacement I-J=O(epsilon^4) changes each actual far field by O(epsilon^4) and preserves the existing O(epsilon^3) difference. No density norm enters.

Critical errors: none. Gaps: none.

### 33. Analytic parameter proof §2

Independent challenge check: for Hermitian |z|<=R, |z dot omega|<=R and |z dot z|<=R². The solid-harmonic integral and Bessel power series give |Phi_lm|<=(kR)^l exp(k²R²/[2(2l+3)])/(sqrt(4pi) l!). For compact parameter sets rho=max|Im epsilon|<1, damping modulus <=exp(rho² l log(l+1)); summing all 2l+1 modes has logarithm <=-(1-rho²)l log l+O(l). Hence normal convergence on every compact of strip times C³; larger compact Cauchy estimates justify all derivatives. Parameter Cauchy integrals converge in every spatial compact seminorm, proving holomorphy into O(C³).

Critical errors: none. Gaps: none.

### 34. Analytic parameter proof §§2–3 exact jets and smooth densities

V is even, V(0)=v and V-v=O(epsilon²) in every fixed spatial seminorm. Multiplication by epsilon²(1-epsilon) gives the claimed second derivative and O(epsilon⁴) remainder, with exact endpoint I(1)=p. For fixed real epsilon!=0, exp(-epsilon² l log(l+1)) B^l defeats all polynomial harmonic C^q bounds. Complex-linear Funk–Hecke sends Y_lm to 4pi i^l Phi_lm without a conjugate, so the displayed rho_epsilon is correct.

Critical errors: none. Gaps: none.

### 35. M51 Fourier representation and analytic parameter §3 density topology obstruction

Independent check of the normal-derivative exclusion: gT=0 with g=|xi|²-k² and grad g nonzero at the sphere forces T to annihilate every test vanishing on the sphere, by collar factorization phi=g psi. Therefore T factors through restriction to kS²; Fourier inversion gives (2pi)^-3 E_k nu and injectivity. E_k maps strong D' continuously to C∞loc because exponential derivative tests on a fixed compact form a bounded C∞ test set. Twice differentiation of a representing curve would thus represent 2v. A uniform C^M bound extends each density to the separable Banach C^M; a weak-star convergent subsequence represents the locally uniform limit v, contradicting nonmembership.

Critical errors: none. Gaps: none.

### 36. Analytic parameter proof §4 explicit complex-direction example

zeta=(sqrt(2),0,i) has bilinear square 1, so exp(i zeta dot x) solves Helmholtz. r^l P_l(zeta dot x/r) is a homogeneous harmonic polynomial; its real-sphere supremum is geometrically bounded by the finite Legendre formula. Expansion coefficients are therefore <=sqrt(4pi)(2l+1)A^l, hence geometric after enlarging A. Factorial Bessel bounds justify the expansion and entire extension. Along x=(0,0,-t), the field has modulus e^t, contradicting the polynomial real-space bound proved directly for every distribution-Herglotz field.

Critical errors: none. Gaps: none.

### 37. Root synthesis: closure of initially deferred carrying dependencies

- The exact finite certificate replay and all-tail argument jointly establish the M33 first-order input, including A1 coefficient decay; the replay alone is not treated as an infinite proof.
- The supplied M47 construction establishes geometric regular coefficients of its exact v2 and genuine O(epsilon^3) agreement for both polynomial paths.
- The full fixed-domain/collar/curved-RHS proof gives uniform incident-to-far-field bounds on an enclosing fixed ball and handles the nonzero cubic incident remainder.
- Consequently the dependency conditions in main §5 and M51 Application D are discharged by supplied and checked mathematics; they are not additional unproved hypotheses.
- The final extra independent analytic/Fourier/topology check found no convention mismatch or missing quantifier. All theorem assumptions and stated limitations are retained.

Critical errors: none. Gaps: none.

## External references and contextual checks

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §2 and FAR_FIELD_TOPOLOGY_ADDENDUM

Kirsch Theorem 2.1 (printed p.83) assumes a C2 obstacle boundary, a real C2 vector deformation, fixed positive k and fixed plane incidence. It gives the outgoing derivative with boundary value -(a dot n)partial_n u. The proof on pp.86-87 establishes H1 convergence of material difference quotients. Direct rendered-page inspection confirms the formulas. The packet does not import a blanket higher-order or C^m theorem: its supplied fixed-domain inverse, incident linearity and smooth-kernel far-field argument separately prove those extensions. Arbitrary entire incident right sides are treated explicitly in the supplied physical/collar/curved supplements.

- [Primary source](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)

The theorem-search queries and returned records are preserved in reference_checks.jsonl. Nonmatching search results were not accepted as evidence.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION §5; HOMOGENEOUS_KERNEL §1; SECOND_ORDER_RANGE_AUDIT §9; physical DtN bounds

DLMF 10.49.17 defines exactly c_nm=(2m)!(n+m)!/[2^(2m)(m!)^2(n-m)!], and 10.49.18 gives j_n(z)^2+y_n(z)^2=sum c_nm z^(-2m-2). The application is on positive real radii, where j,y are real and this equals |j+iy|^2; the proof never replaces that complex-argument analytic sum by a modulus identity. Positivity, coefficient ratios and logarithmic differentiation therefore apply as used.

- [Primary source](https://dlmf.nist.gov/10.49#iv)

The theorem-search queries and returned records are preserved in reference_checks.jsonl. Nonmatching search results were not accepted as evidence.

### ACTUAL_BESSEL_SYMBOLS_v3 §3, carrying M47 §4

DLMF 10.53.1 is the regular double-factorial power series. Dividing by R^l/(2l+1)!! yields denominator (l+3/2)_m and argument -R^2/4. DLMF 10.53.2 splits the singular series at m=l; normalization -R^(l+1)/(2l-1)!! recombines its finite and infinite portions into (-R^2/4)^m/[m!(1/2-l)_m]. That Pochhammer denominator has no zeros for integer l. The supplied beta-integral localization retains all three error contributions and correctly proves J_l,U_l->1 at each fixed positive R.

- [Primary source](https://dlmf.nist.gov/10.53)

The theorem-search queries and returned records are preserved in reference_checks.jsonl. Nonmatching search results were not accepted as evidence.

### M51 proof §7: related literature, not an imported premise

The theorem-search result exactly matches Corollary 1.11, and the primary PDF confirms it. In that paper 'entire solution' means a globally defined solution on R^d, and the initially named Herglotz class is L2; its distribution-extension class is separately defined by (7) with C^infinity(S^(d-1)) dual. The extension uses exp(-ix dot omega); reflection omega->-omega converts to the packet's plus sign, and scaling handles k. Equations (21)-(22) use a real basis and polynomial-growth distribution coefficients. No Sobolev equivalence or minus-sign formula from this source is needed in the packet's independent Fourier proof.

- [Primary source](https://arxiv.org/pdf/2004.01508)

The theorem-search queries and returned records are preserved in reference_checks.jsonl. Nonmatching search results were not accepted as evidence.

### Bessel/Legendre normalization locators in the carrying proofs

Wronskian and spherical recurrence match exactly for h=j+iy. The derivative recurrence with l-1 is used for l>=1, with l=0 handled by its explicit initial formula. The associated Legendre functions used on [-1,1] are the integer-degree Ferrers/Condon-Shortley convention: (-1)^m(1-t^2)^(m/2) P_n^(m)(t). This is distinguished from off-cut associated Legendre branches; the solid-harmonic polynomials and entire scalar amplitudes provide the extensions actually used.

- [Primary source](https://dlmf.nist.gov/10.50.E1)
- [Primary source](https://dlmf.nist.gov/10.51.E1)
- [Primary source](https://dlmf.nist.gov/10.51.E2)
- [Primary source](https://dlmf.nist.gov/14.7.E8)

The theorem-search queries and returned records are preserved in reference_checks.jsonl. Nonmatching search results were not accepted as evidence.

## Scope limitations

Acceptance concerns the stated analytic field curve, its pointwise real-parameter distribution-Herglotz membership, its escaping second jet when the stated extra hypothesis holds, the unconditional explicit example, and local auxiliary two-obstacle agreement to order two. It does not establish exact equality at a nonzero parameter, continuation or admissibility of graphs at parameter one, or a counterexample or proof for fixed-plane obstacle uniqueness. The original global target remains unresolved.

No formal proof assistant was used in this audit; no Lean or axiom-checking claim is made. This is an independently reconstructed mathematical audit with one replayed directed-ball arithmetic subcertificate.

## Reproduction

From the verification workspace, run the supplied certificate with the installed interpreter and a fresh destination:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T000405Z_5cb243a43a91/certificate_audit/certify_complex_dipole.py' --output 'results/20260909T000405Z_5cb243a43a91/certificate_audit/reproduced_certificate.json'
```

The exact copied source, both supplied certificates, fresh_certificate.json, comparison.json and replay.log are in certificate_audit/. Mathematical primary PDFs, rendered inspected pages, retrieval hashes and the read-only retrieval script are in references/. The run-level JSONL files preserve the statement, reference, event and report records. CHECKSUMS.sha256 covers the output packet except itself.

No package, interpreter or runtime was installed or replaced. No B workspace, frozen source, branch, publication, control state or Goal status was modified.

Terminal verdict: PROVED

This verdict is scoped to the submitted theorem as audited above. The machine verifier uses the required binary verdict correct in verification.json.
