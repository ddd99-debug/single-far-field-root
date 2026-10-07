# Fresh sequential mathematical audit
RH_MODE = AUDIT_RH. Visibility: current frozen task packet only; no previous candidate or verdict is a premise. All mathematical roles used the configured gpt-6-astra / ultra pair.
The following deductions were individually checked against the supplied argument. Expansions explain the invoked steps; they do not amend the frozen proof.

## Statement: hypotheses, quantifiers and scope
1. k is arbitrary real >0; c is arbitrary complex, with c=0 separated. The orthonormal physical coordinates are fixed, and no metric-changing surrogate is introduced.
2. Entire means holomorphic on C^3, as explicitly specified in proof Section 2; zero trace is on a relatively open nonempty real saddle patch, which projects to a nonempty open subset of R^2.
3. Group 1 uses Helmholtz, W_YY=0 and the saddle trace. Group 2 ranges over all D'(S^2), automatically finite order on the compact sphere; no measure assumption is allowed.
4. Group 3 additionally uses positive cap height a>0. Group 4's separate whole-boundary theorem uses only entireness, nonzeroness, W_YY=0 and bounded nonempty openness of Omega.
5. The absence of Helmholtz and saddle assumptions from that separate whole-boundary proof is explicitly stated redundancy, not an omitted premise. No result about arbitrary strict-cap distributions or the original inverse problem is claimed.

Critical errors: none. Gaps: none.

## Section 1: Coordinates, exact quotient equations and the sign
1. The transverse matrix (1/sqrt(2))*[[1,1],[1,-1]] has product with its transpose equal to identity; y1^2-y2^2=2XY. In p,q coordinates the two transverse derivative squares acquire factor 2.
2. Q_X=-2Y, Q_Y=-2X, Q_z=1 and Delta Q=0. For A_Y=0, the product rule yields Q L0 A+2A_z-4Y A_X exactly.
3. Constant Y coefficient is z L0 A+2A_z; linear coefficient is -2(X L0 A+2A_X); both must vanish for every Y.
4. X times the first equation minus z times the second cancels L0 and leaves 2(XA_z-zA_X)=0.
5. With p=sqrt(2)X, A_X=sqrt(2)A_p and A_XX=2A_pp, the transformed equations and pA_z-2zA_p=0 have the displayed factors and minus sign.
6. The preliminary quotient restriction is an assumption here, discharged under the annihilator hypothesis in Section 2; no unrestricted quotient claim is inferred.

Critical errors: none. Gaps: none.

## Section 2: Why the transverse annihilator gives exactly this quotient class
1. For entire W with W_YY=0, B=W(X,0,z) and C=W_Y(X,0,z) are entire and Taylor expansion gives W=B+YC globally.
2. F(X,Y)=W(X,Y,2XY) is entire. A real product box in the trace patch permits the one-variable identity theorem first in X for fixed real Y, then in Y for every complex X; hence F=0 on C^2.
3. For X!=0, substituting Y=z/(2X) gives 2XB+zC=0. This is an entire identity and extends across X=0.
4. At z=0 the identity gives B(X,0)=0 for X!=0, and continuity/identity gives it also at X=0.
5. A(X,z)=integral_0^1 B_z(X,tz)dt is entire by locally uniform holomorphic integration and satisfies zA=B(X,z)-B(X,0)=B. No division by a vanishing coordinate is assumed.
6. Substitution gives z(2XA+C)=0; the entire factor 2XA+C vanishes on z!=0 and everywhere. Thus W=(z-2XY)A with A independent of Y; conversely that form has W_YY=0.
7. The general monic graph quotient invoked at the end is A(X,Y,z)=integral_0^1 W_z(X,Y,2XY+t(z-2XY))dt; the vanishing trace and fundamental theorem of calculus give W=QA globally. This is the same integral division argument, and it imposes no general independence of Y.

Critical errors: none. Gaps: none.

## Section 3: Complete solution of the quotient equations
1. The invertible complex linear variables u=X+iz, v=X-iz give Vu=iu and Vv=-iv for V=X partial_z-z partial_X.
2. The convergent two-variable Taylor coefficients of VA=0 have factors i(a-b), so every off-diagonal coefficient vanishes.
3. For every R>0, Cauchy gives |b_n|<=M_R/R^(2n). Given S choose R^2>|S|, yielding geometric domination of the diagonal series. F is entire and the local equality A=F(X^2+z^2) extends globally.
4. Differentiation gives A_XX+A_zz=4SF''+4F', A_X=2XF', A_z=2zF'. Equations (1) are therefore XH(S)=zH(S)=0 with H=4SF''+8F'+k^2F.
5. With z=0 and X!=0, H(X^2)=0; every nonzero complex S has a square root, and analyticity includes S=0. Thus H vanishes identically.
6. The coefficient of S^n is 4(n+1)(n+2)b_(n+1)+k^2b_n, including n=0. Recurrence determines all coefficients uniquely from b0.
7. Induction yields b_n=c(-k^2/4)^n/[n!(n+1)!]; factorial convergence is global and permits termwise differentiation on all compact sets.
8. Conversely H=0 gives the exact Helmholtz equation by Section 1, and Q ensures both affine Y dependence and complex saddle trace.
9. Since Phi_k(0)=1, Q(0)=0 and Q_z=1, W_z(0)=c. c=0 gives identically zero; c!=0 gives a nonzero derivative and a nonzero wave.
10. Substituting S=p^2/2+z^2 produces the displayed unnormalized p,z series exactly.

Critical errors: none. Gaps: none.

## Section 4: A disk transform representation with exact normalization
1. The compact disk integral normalized by pi*k^2 is entire in complex X,z, since every parameter derivative is uniformly integrable on compact parameter sets.
2. Odd moments vanish by disk reflections. For n=a+b the angular integral is 2*pi*(2a)!(2b)!/[4^n*a!*b!*n!].
3. Independent polar evaluation: radial integral is k^(2n+2)/(2n+2); dividing by pi*k^2 and multiplying the angular integral gives k^(2n)(2a)!(2b)!/[4^n*a!*b!*(n+1)!], agreeing with (7).
4. The stated angular expression follows from four quadrant beta integrals and the half-integer factorial recurrence, or their integration-by-parts recurrence with integral 2*pi at a=b=0.
5. The exponential coefficient is (-1)^n/[(2a)!(2b)!]; after multiplying the moment it equals the coefficient c(-k^2/4)^n binom(n,a)/[n!(n+1)!] of Phi_k(X^2+z^2).
6. Absolute uniform convergence on compact complex X,z justifies every interchange. This represents the previously classified amplitude, without any spectral existence theorem.

Critical errors: none. Gaps: none.

## Section 5: Explicit intrinsic angular distribution and the Fourier signs
1. The compact distribution a=c/(pi*k^2)*1_Bk delta_0(eta) pairs with exp(i x dot xi) as the disk amplitude. Its distributional derivative transforms as -i*x_j times the amplitude.
2. Consequently i partial_s transforms as multiplication by z and 2 partial_xi partial_eta transforms as -2XY. Thus w has transform QA with the positive Fourier and bilinear conventions.
3. Applying i partial_s to a test gives -i*c/(pi*k^2) integral_B f_s, whose disk boundary integral is -i*c/(pi*k) integral sin(theta)f dtheta.
4. The mixed derivative has two test-derivative minus signs; integrating f_xi_eta on the disk yields +2*c/(pi*k) integral cos(theta) f_eta dtheta. Both signs and constants in (9) are correct.
5. At t=0, d(k omega)/dt=k e_Y. Thus d/dt f(k omega)|0=k f_eta, giving the angular coefficient 2/k in the displayed G.
6. The tangent derivative at C depends only on the restriction of f to the radius-k sphere. Hence w is the pushforward of G and has no sphere-normal derivative component.
7. For rho=k^2-(xi^2+eta^2+s^2), both rho and partial_eta rho vanish on the radius-k equatorial circle. Applying (9) to rho*f gives zero, so rho*w=0.
8. Converting ordinary dtheta to dtheta/(2*pi) multiplies the prefactor to 2c/k, exactly as in (10); no sphere-area density appears.
9. The functional is continuous in the C^1 seminorm, hence a distribution of order at most one. Evaluating entire exponentials or transforming (8) gives the classified wave for every complex x, with compact smooth-seminorm convergence justifying the evaluation.

Critical errors: none. Gaps: none.

## Section 6: Exact support, order, non-measure character and the annihilator
1. For c=0 the functional is zero and its support is empty. For c!=0 it annihilates tests supported away from C, so support is contained in C.
2. In every sufficiently small nonpolar arc, a nonzero nonnegative bump h and a test t*h(theta) with transverse cutoff have zero value and derivative h at t=0; G gives (2c/(pi*k^2))*integral cos(theta)h, which is nonzero.
3. Every nonpolar point is therefore in support. Their closure is all of C, including both z-axis poles, so support equals C.
4. A functional of transverse order zero depends only on test restriction to C and would annihilate these t*h tests. The nonzero derivative term proves transverse order one on each nonpolar neighborhood. Every pole neighborhood contains such an arc, so the local order cannot drop to zero there either.
5. psi_n=omega_X sin(n omega_Y) is smooth globally with uniform norm <=1; its C value is zero and t derivative is n*cos(theta). The cos^2 integral is pi, so G(psi_n)=2cn/k^2.
6. For nonzero c those evaluations are unbounded, excluding a finite complex measure and distributional order zero. Combined with the C^1 bound, total order is exactly one.
7. Multiplication by omega_Y^2=t^2 kills both the value and first derivative at C. This proves the annihilator for G without confusing it with support alone.
8. For arbitrary g, compactness of S^2 gives finite distributional order and entire smooth-seminorm dependence of the exponential. Twice differentiating gives W_g,YY=-k^2 W_(omega_Y^2 g).
9. If W_g=0, its origin derivatives are (ik)^|alpha| g(omega^alpha); k!=0 implies every polynomial moment is zero and in particular all spherical-harmonic moments vanish.
10. Smooth harmonic series converge in every C^m norm: integration by parts supplies decay of any power of l(l+1); multiplicity 2l+1 and polynomial C^m bounds on each harmonic are overcome by choosing that power large enough. The finite-order distribution thus annihilates every smooth function, proving injectivity in precisely D'(S^2).
11. Injectivity and k>0 prove both directions of the stated annihilator equivalence.
12. The second-t-derivative point functional at theta=0 is supported at e_X in C and takes value 2 on t^2 times a test equal to one near e_X; support on C therefore does not imply annihilation by omega_Y^2.
13. Classification gives W_g=W_G for every g in the saddle-trace annihilator kernel, and injectivity gives g=G. Conversely every G has both conditions; c=W_z(0) distinguishes this one-dimensional complex line.

Critical errors: none. Gaps: none.

## Section 7: Strict-cap exclusion for all finite orders
1. For a>1 the cap is empty on the unit sphere and g=0. For 0<a<=1 its compact support lies in the open region omega_z>a/2, so a smooth cutoff can equal one on a neighborhood of support and be supported in that larger cap.
2. A distribution on compact S^2 admits a finite C^m seminorm bound after a finite smooth coordinate partition. A compactly supported chart refinement provides bounded smooth coefficients for coordinate derivatives.
3. Each derivative of chi*exp(-kt omega_z) is exp(-kt omega_z) times a polynomial in t of degree <=m with uniformly bounded coefficients on cutoff support, where omega_z>=a/2.
4. Thus the pairing is bounded by C(1+t)^m exp(-ka*t/2) for t>=0. Equality with W_g(0,0,it) follows since (1-chi) is zero near support.
5. Fixed k>0 and a>0 make this upper bound tend to zero for every finite m; no common bound on distribution order is used.
6. On x=(0,0,it), Q=it, S=-t^2 and every term of Phi_k(-t^2) is nonnegative real, with constant term 1. Therefore |W|=|c|t Phi_k(-t^2)>=|c|t.
7. For c!=0 growth contradicts decay; c=0 and injectivity give g=0. Independently, the full-circle support includes omega_z=-1 and cannot lie in any positive cap.
8. The conclusion is explicitly limited to distributions first classified using omega_Y^2 g=0; no omitted assumption or passage to unrestricted cap injectivity occurs.

Critical errors: none. Gaps: none.

## Section 8: All real regular zeros and no complete bounded wall
1. Phi_k is nonzero entire with real coefficients and Phi_k(0)=1. Its zeros cannot accumulate at any finite complex point; this includes a prospective accumulation of positive zeros at 0.
2. At S0>0 the ODE divides by 4S into a regular homogeneous linear second-order ODE. Zero initial value and zero derivative would imply the zero solution throughout connected (0,infinity), contradicting its continuous value 1 at 0. Positive zeros are therefore simple.
3. For real coordinates S=X^2+z^2>=0; since Phi_k(0)!=0, Phi zeros occur exactly at the stated positive levels. Nonzero c times the product vanishes precisely on the saddle or these cylinders.
4. At a saddle-only zero the gradient is c Phi*(-2Y,-2X,1), nonzero because its third component is c Phi.
5. At a cylinder-only zero the gradient is 2c Q Phi'*(X,0,z), nonzero because S>0, Q!=0 and Phi'!=0.
6. At an intersection both product factors vanish and the whole gradient vanishes. These cases exhaust all real zeros. The origin has W_z=c; c=0 makes every gradient zero.
7. For the general whole-boundary theorem, if an entire W vanished on a nonempty real open Omega, a real product box and three successive one-variable identity theorems would give W=0 on C^3. Thus a nonzero W has a nonzero point inside Omega.
8. The fixed X0,z0 fiber through that point is nonempty bounded open in R. Its component containing Y0 is an interval (alpha,beta) with finite distinct endpoints.
9. Each endpoint is in the closure of Omega by points inside that interval. If it belonged to Omega, openness would extend the interval past the endpoint, contradicting maximality. Hence both endpoints belong to the full three-dimensional boundary.
10. W restricted to this line is complex affine in Y and nonzero at Y0. Vanishing at two distinct finite real endpoints would force both affine coefficients zero, contradiction.
11. The argument requires neither Helmholtz, saddle trace, smoothness, connectedness, spectral simplicity nor zero regularity. It rules out every complete bounded zero boundary for the classified nonzero family.

Critical errors: none. Gaps: none.

## Section 9: Scope, exact checks and next-system interface; RESUME specialization
1. The stated construction violates cap support, measure character and complete bounded zero-boundary requirements by Sections 6–8. No physical incident field, exterior radiation solution, obstacle pair or far-field equality is constructed.
2. The finite checks are explicitly confined to coefficients/residuals; the convergent analytic classification remains their separate all-order justification.
3. omega_Y^3 g=0 gives W_g,YYY=(ik)^3 W_(omega_Y^3 g)=0 by the same compact pairing differentiation. Thus W is a polynomial of degree at most two in Y, with entire X,z coefficients; 'quadratic' here includes lower degrees.
4. The saddle trace supplies the GLOBAL entire monic quotient A established by Section 2's integral argument. For each fixed X!=0,z, polynomial division of the degree-at-most-two W by z-2XY has zero remainder at the saddle root, so A is affine in Y there.
5. Consequently the already entire function A_YY vanishes on the open set X!=0 and hence everywhere. a0=A(X,0,z), a1=A_Y(X,0,z) are entire, including X=0. This expands the author's invoked exact graph division; it adds no new premise, singular quotient or different proof route.
6. The general product rule adds -4X A_Y and Q A_YY to Section 1's formula: Q(L0A+A_YY)+2A_z-4Y A_X-4X A_Y.
7. The coefficient contributions are zL0a_j, -2XL0a_(j-1), z(j+2)(j+1)a_(j+2), -2Xj(j+1)a_(j+1), 2a_j,z, -4a_(j-1),X, -4X(j+1)a_(j+1). The two a_(j+1) terms combine to -2X(j+1)(j+2)a_(j+1), giving (15).
8. Equation (15) is the zero-residual coefficient system in the continuing Helmholtz context. For an arbitrary polynomial quotient its left side is the residual coefficient and need not vanish; the supplied code correctly checks that identity without asserting all sample quotients solve Helmholtz.
9. With a_j=0 outside 0..m, coefficients above m+1 vanish identically and there are no omitted endpoint terms. For m=0, j=0 and j=1 reproduce (1), with the j=1 equation divided by -2.
10. For m=1 the j=0 equation is zL0a0+2a0,z-4Xa1=0; j=1 is zL0a1+2a1,z-2XL0a0-4a0,X=0; j=2 divided by -2 is XL0a1+2a1,X=0. These are exactly RESUME.md's equations.
11. No classification, existence beyond already included lower-degree examples, or cap exclusion for the cubic annihilator class is asserted; its solution/classification problem remains open within this packet.

Critical errors: none. Gaps: none.

## Section 9 scope sentence: full great-circle support does not impose the second annihilator
1. The explicit G with nonzero c has full-circle support and omega_Y^2 G=0. Add the Section 6 second-transverse-derivative point functional H at e_X. Away from e_X, G+H agrees locally with G, so its support contains the dense punctured circle and hence the full circle. Meanwhile omega_Y^2(G+H)=omega_Y^2 H is nonzero. Thus the stronger reading 'support equals the full circle' also does not imply the annihilator.

Critical errors: none. Gaps: none.

## Complete check_saddle.py: exact arithmetic and every assertion
1. All coefficients are Fraction values; multiplication uses exponent addition and exact accumulation. The derivative map is injective on the nonzero differentiated monomials, so assigning rather than accumulating in deriv does not lose collisions. Zero coefficients are removed consistently.
2. radial_power(n) expands (X^2+z^2)^n by integer binomials; coefficient(k,n) implements precisely the analytic recurrence. helm adds all three second derivatives and k^2 multiplication.
3. For each of 3 nonzero rational k and 15 truncation degrees N, the first assertion compares the whole residual to k^2*b_N*Q*S^N. The second separately requires this residual to be nonzero. The remaining four assertions check W_YY=0, XA_z-zA_X=0, XL(A)+2A_X=X*remainder and zL(A)+2A_z=z*remainder. Because A has no Y dependence, the code's full helm(A) equals L0A.
4. There are exactly 3*15=45 truncation cases and 6*45=270 assertions in that group, including the nonzero residual assertion.
5. circle_mean returns zero for odd exponents and the exact even angular mean otherwise. At b=0 the angular moment is -2i/k times mean(cos^a sin^(c+1)); at b=1 it is 4/k^2 times mean(cos^(a+1) sin^c); at b>=2 both trace and first normal derivative vanish.
6. gaussian_mul uses rational real-imaginary pairs. Multiplication by (ik)^(a+b+c)/(a!b!c!) gives the correct positive-Fourier multivariate Taylor coefficient, which is compared to the independent radial polynomial product.
7. The degree loops enumerate all triples of nonnegative exponents of total degree <=24, exactly binom(27,3)=2925 for each k and 8775 overall. N=12 amplitude suffices: its first omitted amplitude term has total degree 26 and cannot affect a wave coefficient of degree <=24 after multiplication by Q.
8. The disk coefficient loop has 91 pairs a+b<=12 per k and 273 overall. It compares the exact normalized moment times its exponential coefficient with b_(a+b)*binom(a+b,a).
9. For m=0,...,4 the supplied aa are entire polynomial quotients independent of Y. The code constructs the entire direct residual and all predicted coefficients j=0,...,m+1, with zero conventions outside 0..m. Full dictionary equality checks all coefficients of each chosen example. These five checks do not assert that the sample residual is zero or solve the next system.
10. The output file is required to be a fresh simple filename and is opened exclusively. The source hashes itself from unchanged bytes. No random numbers, floats, packages, model calls, network operations or approximate tolerance occur. Arbitrary complex c is handled by mathematical complex linearity, not by these finite c=1 checks.

Critical errors: none. Gaps: none.

## run_checks.py, freeze_packet.py, supplied stdout/stderr/JSON, and private reproduction
1. run_checks.py requires all four output paths absent before execution, captures the actual subprocess result, writes raw stdout/stderr exclusively, records timestamps, actual exit code, byte counts and hashes, and checks stdout equals CHECKS.json. The subprocess failure is not hidden.
2. freeze_packet.py --check reads every manifest row, validates containment, uniqueness, hashes and the exact final file inventory, compares the two CHECKS byte streams, requires empty stderr and matching code hashes. Its non-check mode has an explicit refusal to overwrite an existing manifest.
3. The supplied manifest has 13 rows and excludes itself. Every hash matched the explicitly supplied expected value; STATEMENT and PROOF match their frozen hashes. All 14 files, including the manifest, were copied byte for byte into the verifier's new frozen_input namespace.
4. Only the copied freeze script was run, using --check and -B. The original author packet was read only. The check and runner sources were copied unchanged to the new exact_replay namespace and executed using the specifically permitted installed Python with assertions enabled.
5. The fresh replay exited 0 with empty stderr and every expected count. Its 1895-byte CHECKS stdout and JSON are byte-identical to the supplied author JSON; SHA256 is 858f55fc3627430a8a1482c813817f9adf38cb692281d4edb2819f80befc582a.
6. Post-run hashes confirmed no original file or manifest changed. REPRODUCTION.json records command paths, runtime version, timestamps, hashes, counts, and output equality; all raw logs and sources were retained.
7. The historical author records report one successful run and no failures, and are mutually consistent. The verifier does not infer historical theorem truth from those records, fabricate failed author attempts, or confuse its earlier prompt-path observation with an author mathematical failure.
8. The transport/catalog identifier mapping is disclosed and does not change frozen author names or bytes. RESULT, RESUME, FAILURES_AND_LIMITS and SOURCES_AND_SCOPE are consistent with the precise mathematical limitations.

Critical errors: none. Gaps: none.

## Reference audit

No external-paper theorem is cited by the submitted proof. The required arXiv-first citation lookup therefore has no cited target. The elementary foundations were checked in their actual domains and conventions.

A verifier-only primary-source check also corroborated the harmonic foundation: on the unit sphere, degree-wise derivative estimates are polynomial and smooth harmonic coefficients decay faster than every power. Their combination gives convergence in every smooth seminorm. See [R. T. Seeley, Spherical Harmonics, Theorems 4–5, pp. 119–121](https://www.karlin.mff.cuni.cz/~kaplicky/pages/pages/2011z/Se1966.pdf). This corroboration adds no premise to the frozen proof.

## Independent review

A separate gpt-6-astra / ultra reviewer read Sections 1–9 and RESUME.md in order, independently reconstructed the dependencies, and reported no errors or gaps. In particular it supplied the same X!=0 polynomial-division and global A_YY identity check for Section 9. Root inspected the reasoning rather than treating the reviewer conclusion as evidence by itself. The reviewer did not run the computations or control the final native verdict.
