# Independent audit of the complete explicit-source B17 proof

Run: `20260910T213931Z_05f1d1aa2cd7`. RH_MODE = AUDIT_RH. Mathematical model policy: inherited gpt-6-astra / ultra. History visibility: the assigned M104 input only. No historic verdict, preparer audit, finite diagnostic, external theorem, or actual-solution existence claim is used as a premise.

This audit read the original S001, S002, S003, S004, S005 in that order, then operative S006, S007, and S009. The source text was read from the supplied `prompt.md` spans. The corresponding restored file sizes were subsequently inspected; the root verifier owns byte restoration and checksum verification. S007 was checked as an author argument, not accepted as an independent verifier verdict. After completing the analytic audit, the root assigned reproduction of S068's finite diagnostics; that separate execution is documented in `finite_checks/execution_report.md` and is not an analytic premise.

## Statement, hypotheses, dependencies, scope

The checked positive mathematical conclusion is B17 for the WHOLE explicit source defined in S001, together with its B18 growth and B19 stability under the stated entire-error envelope. The radii are the first two positive zeros of the specified spherical j1; alpha=a/b, c=alpha^2, and all wall quantities refer to r=a,b. The prescribed spectral heads, cutoffs 128/130/132, theta transport, every parity tail, both reflections, and the complete Q acting on S_l' are retained.

The target asymptotic is

`B Psi1(b+iy) = (h*kappa/(2*sqrt(pi))) delta^(-2) lambda^(7/2) exp(2*lambda) (1+O(sqrt(y)))`,

where delta=iy, lambda=sqrt(-b^3/(4 delta)) has positive real part, h=pi*a^4/[b^5(1-c)^2]>0, and kappa=2[-1/A_b+alpha^(-3)/A_a]/(1-c)<0. Its dependencies are the explicit formulas, the actual scalar class for every fixed cutoff, all-shift closure, the complete spectral identity and remainder estimates, and the computed source normalization. These dependencies are reconstructed below.

This lane does not certify the forced M02 solution, its finite certificate, the actual-to-explicit identity, the seventh-factorial error, the QTAIL necessity argument, or the exact Section 7 moment instance. Those are separate root-coordinated checks. In particular this audit is not a global acceptance of M104 and does not solve the original physical problem.

## Sequential check of S001: complete source and subtraction

1. The source defines real wall Bessel ratios at the fixed radii. Required high y-divisors and high s_j are justified in S002; low inner y-divisors for the complete Q are justified there separately. One need not divide by low y_l(b) to define Q_l.
2. The signs in phi1, P and J and the zero heads are part of the fixed definition. I retained the positive N_j e_j/(2s_j^2) term and the theta_l(r)u_l^0 transport. The distinction between source notation s_j=Q_(j+2)-Q_j and the later outgoing scalar coefficient is explicit.
3. Ev is the sum of the two reflections, not their half-average. For the second derivative, evaluation at -w introduces no extra sign.
4. Expanding L_b-D_alpha L_a gives the two terms defining M1. The coefficient of the inner T is alpha^3 ell_a beta^2=a/(1-c), and the outer coefficient is ell_b b^2=a^2/[b(1-c)]. Thus Psi1=M1+R1 follows by literal addition and subtraction with the actual Q. No leading-term approximation enters this identity.
5. Analytic convergence and the estimates below establish that all defined sums and their needed derivatives are entire. Fixed spectral head changes remain actual finite polynomials throughout the identities.

## Sequential check of S002: K1--K17

### K1--K4: the scalar class and finite algebra

For multiplication of two cutoff Laplace integrals, partition the square into u+v<=T and its complement. The first region gives the stated Volterra convolution; on the second, exp(-n(u+v))<=exp(-nT), and compact kernel norms give the required actual error. Polynomial multiplication is performed at U>T by repeated integration by parts. The boundary polynomial times exp(-nU) is O_T(exp(-nT)), and shortening the remaining integral to T preserves that bound. This proves the claimed rule with an actual error, not just formal moments.

The reciprocal-polynomial kernels follow from elementary exponential moments, with eventual n greater than the finitely many pole real parts. The reciprocal of c plus a kernel symbol has entire Volterra resolvent because its m-fold convolution has the displayed simplex factorial bound. Multiplication by the original sequence gives 1 modulo its exact cutoff error; c+O(1/n) is eventually bounded away from zero, so division proves the actual reciprocal representation. Finite entries are not inferred from the asymptotic identity.

Taylor expansion under a finite cutoff gives K4, with the polynomial and successive inverse-power coefficients unique. Therefore a nonzero leading asymptotic identifies a true scalar polynomial degree when that degree is nonnegative. The proof never infers K1 from an inverse-power expansion. The same single entire kernel works for all future T.

### K5--K8: complete integer Bessel series and all cutoffs

The supplied normalized Y series has the correct base values cos(r) and cos(r)+r sin(r). Its coefficients obey the normalized defining recurrence: with nu=n+1/2, the relevant coefficient ratios are (nu-k)/nu and k(nu-1), which give the factor 1/[nu(nu-1)]=4/[(2n+1)(2n-1)]. Absolute convergence follows from the eventual term ratio. Thus the series is the actual integer-order y, including its sign-changing tail.

For k>=floor(n/2), k+1>=n/2 and |n-1/2-k|>=1/2; hence the denominator in the tail ratio is at least n/4. At n>=128 and r<=8, the ratio is <=1/2. Every retained positive factor is at least n/2. This proves the whole K6 tail bound, including k near and beyond n; its logarithm is -n log n+O(n), so it beats every prescribed exponential cutoff.

For the retained finite beta integral, cutting t at theta=e^(-T) bounds the missing interval by theta^(n+1/2) times a convergent factorial series and 2/n. Extending the kernel on [theta,1] costs a factorial tail with logarithm -n log n+O_T(n). Under t=e^(-s), the exponent is exactly exp(-ns) exp(s/2) for Y and exp(-ns) exp(-3s/2) for J. This yields K7 and K8 with their stated entire kernels and actual O_T(exp(-Tn)) errors for EVERY fixed T. No Laplace integral to infinity of k_B is used; that integral would in general diverge.

### K9--K12, with operative E1: every shift and actual cutoff errors

The two-step double-factorial ratio gives the parity weight (rho^2/2^(2p))^s/(n+3/2)_(2s)^p. The angular numerator cancels exactly to

`(n+1/2)/[(n+s+1/2)_(s+1) (n+3/2)_(2s)^(p-1)]`.

The denominator has the stated number m_s of factors with rates between 3/2 and 2s+1/2. Finite convolution of the exponential kernels gives its simplex kernel and its exact Laplace transform for n>=0. Differentiating k times cancels the corresponding factorial from the simplex volume and yields E1's bound. Polynomial weights add only a fixed number of derivatives and powers of s. The finitely many small s with boundary terms produce exact retained polynomial parts.

On a complex disk the factorial denominator with index linear in s dominates every fixed exponential in s, including the shifted input kernel exp(-2sz). Hence one entire summed kernel exists. For actual errors this formal normal convergence alone would not suffice; E1 supplies the needed additional argument. Above one fixed n_*, integrating the absolute rational kernels against exp(-nv/2) gives a summable geometric majorant for parity and a factorial-geometric majorant for angular. The same bound applies to all fixed differentiated kernels and polynomial-input terms.

For an arbitrary target T choose U>2T. On the entire complementary region u+v>U, extract exp(-nU/2), retain exp(-n(u+v)/2), and use exp(-2sv)<=1. The preceding summed integral bound makes the FULL complementary convolution O(exp(-nU/2)), uniformly over all s. Rational kernel tails beyond U obey the same estimate. Input errors are bounded by C_U exp(-Un)exp(-2sU); summing the actual rational weights, including retained boundary polynomials, gives at most a fixed polynomial loss in n. The strict cutoff margin absorbs that loss. Finally shortening the one entire output kernel from U to T costs O(exp(-nT)). This checks every cutoff and all shifts, not only fixed shifts or a formal sum.

### K13--K17: exact source classes and angular conversion

The Bessel factors imply j in F1(r), reciprocal y in F1(r) times a polynomial, eta and sigma in F2(r^2), Q/alpha^(n+1) in the scalar class with constant 1, and s_n/alpha^(n+1) with constant c-1. The latter is invertible eventually. Lambda=n/r-y_(n+1)/y_n is in the scalar class with degree-one polynomial part.

For n>=128, K6 gives .99<=B_n<=1.30. The elementary first-root brackets 4<a<4.5 and 7.7<b<8 imply alpha<3/5. Consequently Q_(n+2)/Q_n<3/4 and every required high s_n is strictly negative. At the inner wall y0,y1,y2>0; y3=-cos(a)(-1+9/a^2+15/a^4)<0. Then y4/y3>7/a>1 and the next ratio exceeds 9/a-a/7>1. The recurrence preserves a ratio above 1 thereafter. Thus all inner y_l(a) are nonzero, including the actual low Q eigenvalues.

Expanding the explicit N9--N11 finite products gives the two comparison scales gamma_r and c gamma_r and the three cubic scales c^j b^4/r, j=0,1,2. At each of the two walls, the sigma products r^2 gamma_r and r^2 c gamma_r lie in that same cubic list. The plane term j_r sigma_r is included. The lambda commutator is exactly H(lambda V)-lambda H(V); sigma outside and inside the parity tail are both included. K9 therefore applies to every term of D and T.

The explicit Legendre coefficients give K15, with L_n=(2n-1)!!/n!. For example the lower shell coefficient is positive after the prescribed rotation; the signs are not those of unrotated P_l. K10 controls the complete shell sum. The double-factorial gamma identity yields K16 exactly, so comparison Taylor coefficients have the gamma^n/n! form and cubic radiation coefficients the tau^n/[n! Gamma(n+3/2)^2] form. Fixed derivatives are covered by shifts and reciprocal polynomials. These bounds also imply normal convergence on every compact disk, with each derivative. No scalar symbol was replaced by its leading moment.

## Sequential check of S003: T1--T5

T1 follows by applying the displayed summation-by-parts identity to u_l=-phi_(l-2)-phi_l. The alternating adjacent sum of N_j=A_j+A_(j+2) is A_n, with a zero boundary at infinity from factorial decay. It therefore retains the plane-wave term A_n/2.

For T2, multiplication by s_j gives B_j/2+2e_j phi_j plus the two kappa terms. The factor 2 on e_j phi_j is forced by the positive sign of phi1's second term. Summing the kappa pair gives the boundary 2 kappa_n Q_n theta_n u_n minus twice H(Q theta u). A second summation by parts in that last tail cancels the entire e phi sum. The adjacent B_j sum gives Q_n theta_n j_n(a). This recovers T2 including theta transport.

T3 is the exact rotated Legendre operator identity. Substituting T1 into it gives F_b-Q0 F_a=0 in every degree n>=132. Substituting T2 gives G_b-Q0 G_a=-Q_n theta_n F_a in these degrees; the diagonal coefficient uses 4(2n+1)kappa_n=2n(n-1), which fixes the sign. Lower degrees are actual finite defects, not assumed zero. The all-degree qtheta formula avoids dividing by y_l(b).

Directly expanding [Lambda,K] gives 2(2n+1)H((lambda_l-lambda_n)Z_l). Expanding -{Sigma,K} gives the negative diagonal and both positive sigma-tail terms in T. The fixed projections reproduce the stipulated zero heads. Thus T5 is exact. The rejected radial differentiation of two endpoint equalities is indeed invalid; the displayed (r-a)(r-b) perturbation diagnoses precisely that invalid inference and is not used to alter this source.

## Sequential check of S004: B1--B19

### B1--B3: sectorial scalar core, normalization, and actual error

The Fourier integral for I0 follows by absolutely convergent exponential expansions. In a closed right-half-plane sector the local Gaussian approximation has integrated error O(|t|^(-3/2)); the remote interval is exponentially smaller. The Gaussian leading constant is 1/sqrt(2 pi t). The double beta identity has the exact coefficient 1/pi, since each moment is sqrt(pi) Gamma(n+1)/Gamma(n+3/2).

Near its endpoint square, the I0 leading factor contributes 1/(2 sqrt(pi) lambda^(1/2)), and the two beta endpoint moments jointly contribute 1/lambda. Therefore the scalar core has precisely exp(2lambda)/(2 sqrt(pi) lambda^(3/2)). The phase estimate from the same integral remains valid as the argument approaches the negative cut; fixed Euler derivatives add only polynomial factors.

For K_f, polynomial Euler action gives the leading lambda^d. The normalized analytic remainder may be differentiated on slightly larger closed sectors using Cauchy estimates, yielding the required relative O(1/lambda) error. The finite kernel integral gains one inverse power of lambda near s=0 and is exponentially smaller remotely. Choose one sufficiently large cutoff so exp(-T/2) is less than the minimum cosine of the sector angle for lambda. Then the ENTIRE actual scalar error, including any fixed head, has strictly smaller square-root exponential growth. This proves B3 for the actual sequence. It would not follow from all inverse powers alone.

### B4--B6: exterior Borel identities and endpoint estimates

For a positive carrier, absolute rearrangement outside its type disk gives delta^(-1)K_f(-tau/delta). The exponential index is summed by the stated factorial identity. Multiplication by w is -partial_zeta; ordinary differentiation gives the zeta^k term and the full finite subtraction in B5. For the reflected carrier the analogous identity has denominator zeta+b and is bounded near b after applying the same entire scalar core.

The exact real part of sqrt(-1/(x+iy)) is y^(-1/2)f(x/y). Its logarithmic derivative is -1/[2sqrt(1+v^2)]-v/(1+v^2), strictly negative. On v in [0,1] its derivative is uniformly bounded away from zero in magnitude. Hence the local carrier loss produces exp(-c x/y^(3/2)); integrating gives precisely O(y^(3/2)). For x>=y there is a fixed exponential gap on the y^(-1/2) scale. Decreasing the positive radiation scale improves the phase. Fixed derivative powers and remote polynomial losses are absorbed by the gap; actual scalar cutoff errors are controlled separately by one sufficiently large fixed cutoff. This verifies the whole compact parameter interval and its endpoints. E3 correctly restricts comparability constants to fixed positive compact near-endpoint scales.

### B7--B10: the complete radial operator and both u endpoints

On monomials the triangular eigenvalues are (n+2h+1)(n+2h+2), and node differences are exactly 4(h-k)(n+h+k+3/2). Finite divided differences therefore give the barycentric expression. The stated finite beta manipulation reduces it to B7, including its sign, t^2, u^(3/2), and (1-t^2) factors. These constants can already be checked at j=1, but the argument is exact for every j.

The Cauchy estimate on radius 2 gives (2j)!/[16^j j!(j-1)!]<=j/4^j. This sums the entire formula normally on each compact disk. E2 identifies this extension with the actual spectral action: expand an entire antiderivative in Legendre polynomials, use Rodrigues and Cauchy with arbitrarily large radius to obtain geometric coefficient rates stronger than any chosen rate, then differentiate. Thus this is not a surrogate operator.

For u<=1/2, choose gamma<A0<2gamma and bound the WHOLE derivative by C A0^(2j)exp(A0|x|). Its real Laplace integral on Re zeta=b has the uniform positive margin b-A0 t/2. Summing the factorial-j weights is bounded. Separating the subtraction there would be invalid and is explicitly avoided.

For u>=1/2 and t in its fixed positive compact interval, s=tu and zeta/s stay in bounded ranges. The subtraction in the exact derivative formula grows at most geometrically in j times (1+j); the same is true of the nonpolynomial prefactor. The entire j majorant is summable with j!(j-1)! in the denominator. The nonpolynomial factor is one BF at a scaled argument. Its carrier is gamma tu and its radiation scale is dilated by tu. The loss b-gamma tu is at least b(1-u), giving the full y^(3/2) factor. Termwise Borel passage first holds in a real Laplace half-plane. Operative E4 then extends it on the CONNECTED intersection Re zeta>A0 t_max/2 and |zeta|>gamma t_max. This intersection contains b+iy. The original-to-operative domain correction S009 is mathematically necessary and sufficient for this argument; no continuation inside the type disk is required.

The actual normalized Q symbol gives B9 with its essential exp(s) factor: exp(s) compensates the difference between l and l+1 in the eigenvalue. Its cutoff error contains every actual finite eigenvalue. For an arbitrary multiplier bounded by M rho^(l+1), node separation gives the stated all-j divided-difference bound. Substituting the factorial coefficient rate C A^m and summing j gives

`n! |[w^n]QF| <= C M rho^(n+2) A^n exp(A^2(1+rho^2)/(4n+10))`.

Letting A decrease to the input type proves the sharp carrier contraction, with no epsilon in the resulting bound. The scalar spectral error consequently has strictly smaller OUTPUT type and Borel transform bounded near b. The Q-kernel dilation integral has carrier loss b(1-exp(-s)); its entire spectral correction obeys the all-j estimate just established. Fixed additional comparison-kernel parameters can be integrated using the same compact bounds. This establishes B10 and the full Q upper for the actual products in E_a, including all spectral and scalar errors.

### B11--B14: independent recovery of the surviving coefficient

The leading comparison spectral term follows directly from -phi_(l-2):

`U_l^0(r) ~ C_r gamma_r^l/(2l-3)!!`, with `C_r=a^2/[2b^3 r(1-c)]`.

The second phi term is relatively O(l^(-2)). In v_(n+2), -P_n u_n is uniquely dominant. Here Q_(n+2)/Q_n=c(1+O(n^(-2))), phi_n/u_n=O(n^(-2)), theta_(n+2)/theta_n=O(n^(-4)), and u_(n+2)/u_n=O(n^(-2)). Substitution into each other term yields at least the asserted relative O(n^(-2)); the added theta_(n+2)(r)u_(n+2) transport is relatively O(n^(-7)). The adjacent radial ratio R_(n+2)/R_n=(a/r)^2(1+O(n^(-2))) gives B11. The comma in its printed numerator is read as the stated multiplication; E7 makes that interpretation explicit.

For the full T sum, lambda_(n+2)-lambda_n=-2/r+O(n^(-2)), so the first parity term gives (8n/r+O(1))V_(n+2). All later terms are bounded in this normalization by the complete six-power two-step ratio and the uniform O(s+1) bound on lambda differences. At b,

`sigma_n(b)/theta_n=(2n+1)/b (1+O(n^(-2)))`,

because the 1/n terms in j_n(b)y_n(b) cancel and eta_a/eta_b is exponentially small. Combining this with 2 kappa_n=n(n-1)/(2n+1) gives the diagonal ratio -2(1-c)(2n+1)^2/(cb)+O(1). Plane and other sigma-tail terms are bounded: j_n/U_n=O(n^(-2)), U_(n+2)/U_n=O(n^(-2)), and sigma_(n+2)/sigma_n=O(n^(-4)). At a all sigma terms are exponentially smaller.

Every later angular shell is relatively O(n^(-5)), since each two-degree source ratio costs O(n^(-6)) while the rising angular weight recovers at most one power per step. A summable majorant is the stated factorial-geometric series. The exact conversion factor divides the two retained b terms by (2n+1)(2n+3). Their sum is

`-2(1-c)/(cb)*(2n+1)/(2n+3) + 8n/[b(2n+1)(2n+3)] + O(n^(-2))`.

Its constant and inverse-n terms are exactly -2(1-c)/(cb) and 2/(cbn). The inner ratio is 2/(an)+O(n^(-2)). The radial transport yields alpha^n v_(a,n+2)/v_(b,n+2)=alpha^(-3)(1+O(1/n)). These facts establish B12 with both radii and all tails.

For normalization, theta_(l-2) has leading b^(2l-3)/[(2l-3)!!(2l-5)!!], while 2 kappa_(l-2)~l/2. Inserting these and C_r into B11 and comparing with (b^4/r)^l/[(2l+1)!!]^3 gives the degree-ten coefficient 128 a^4/[b^10 r(1-c)^2]. Multiplication by L_l and K16 gives degree nine with coefficient 16 pi a^4/[b^10 r(1-c)^2]. Two derivatives contribute tau_r^2/[(n+3/2)^2(n+5/2)^2], yielding degree five and coefficient h_r=pi a^4/[b^2 r^3(1-c)^2]. At r=b this is exactly h.

In W1, the outer T ratio cancels the degree-five -2A term because a^2/(b(1-c))*2(1-c)/(cb)=2. The surviving outer inverse-n coefficient is -2/[(1-c)A_b]. The inner coefficient is 2 alpha^(-3)/[(1-c)A_a]. Multiplying by h gives h*kappa. Since A_a=cos(a)<0<A_b=cos(b), kappa is strictly negative. The transport error multiplies an already inverse-n term and affects only degree three or lower. K4 uniqueness and the established actual class elevate these calculations to genuine polynomial degrees; they are not merely a signed summand heuristic.

### B15--B17: the WHOLE remainder, derivative, and lower

The leading U coefficient gives n!u_(r,n)=C_r(2n-1)gamma_r^n(1+O(1/n)). After two derivatives the leading w-exponential coefficient is 2C_r gamma_r^3=ell_r gamma_r^2. The remaining maximal polynomial degree is zero. In D the commutator is O(U_n/n), hence its maximal Taylor polynomial degree is zero. The plane term at b gives exactly -2w exp(bw); at a its carrier is a=c beta and therefore smaller. K1 retains all kernel and actual cutoff terms, so B15 is a complete decomposition.

Each E_b product has constant maximal comparison polynomial part and radiation degree at most five. Its whole Borel transform is O(H5); the comparison kernel integrals have the endpoint gain, and genuine smaller comparison carriers have smaller type. After inner dilation, alpha tau_a=tau; the complete Q bound yields B(Q E_a)=O(H5) using the same full product-parameter estimates. L_a is one w factor times the inner T of radiation degree four, so the COMPLETE Q-D_alpha contribution is O(y^(3/2)H_(4,1))+O(1)=O(y^(1/2)H5)+O(1). These three estimates prove B16 for all of R1. No E7 envelope for R1 is assumed.

B3 and B14 give delta^(-1)lambda^(5/2)exp(2lambda) times h*kappa/(2sqrt(pi)). Applying -partial_delta produces the positive leading factor delta^(-2)lambda^(7/2)exp(2lambda), since lambda'=-lambda/(2delta). All other differentiated terms have a relative O(1/lambda) bound by the analytic sector estimate. The reflected carrier is bounded near b. The resulting M1 has size comparable to H5/y, while the full R1 is O(H5), a relative O(y). It cannot cancel the nonzero complex leading coefficient. This proves the claimed B17, with relative O(sqrt(y)) governed by the model error.

### B18--B19 and the Section 7 boundary

At delta=iy, lambda has argument pi/4, so 2 Re lambda=sqrt(b^3/(2y)); algebraic factors contribute only O(log(2/y)). The path satisfies |b+iy|>b. For the full error envelope, set a0=log(|b+iy|/b)~y^2/(2b^2). Splitting -a0 n in half bounds the envelope by exp(O(a0^(-1/6))) times a geometric polynomial moment. Its logarithm is O(y^(-1/3)), strictly below the B18 scale. This applies to the entire coefficient sum and every fixed head. Therefore the full error cannot cancel the B17 growth.

All comparison products have type at most their maximal carrier, and the full Q maps the inner carrier beta sharply to b. Thus Psi1 has type <=b; the envelope gives the same for E. A factorial coefficient limsup below b would make the Borel series holomorphic near b, contradicting the just-proved growth. The reverse exponential-series bound and Cauchy at radius n/A identify this limsup with exponential type. Even-degree realization requires, and has, evenness for the actual retained source/error; the universal type conclusion itself does not require even E.

The Section 7 analytic implication is valid: an alternating flat moment singular at -1 cannot have the positive-interval K1 representation, since each such cutoff representation plus its exponential error is holomorphic near -1. A nonalternating superalgebraic moment with a proven stretched-exponential lower cannot have an analytic zero germ with every exponential cutoff. The exact original moment's flatness, lower bounds, and nonextendability are NOT independently established by S001--S009 alone. Their original-instance/G1 verification is outside this lane and must be supplied by the root's other check; no author summary is substituted here.

## S005, S006, S007, S009: operative corrections and independence

S005 items 2--11 are consistent with the reconstructed identities and estimates above; its provenance and finite diagnostics are not mathematical premises. Item 12's literal boundedness assertion for radiation-head poles is false: B(exp(bw))(b+iy)=1/(iy). The M104 input explicitly rejects that wording and replaces it by operative E6, so it is not an operative proof error.

E6 correctly separates finite spectral outputs (polynomials whose Borel transforms are bounded near nonzero b), derivative subtractions (bounded on u>=1/2 and combined near u=0), and finite radiation heads multiplied by exp(bw) (fixed-order poles). Each fixed pole is o(y^N exp(c/sqrt(y))) for every fixed N and c>0, so it is absorbed by the required endpoint exponential upper. In the scalar proof the same conclusion follows by including its finitely many coefficients in the actual cutoff error. Therefore the whole H5 estimate does not require the rejected boundedness claim.

E1--E5 and E7 have been checked at their corresponding dependencies above. S007's favorable conclusions do not serve as premises; its mathematical assertions agree with these independently reconstructed calculations within this bounded scope. S009 narrows the holomorphic continuation region to the intersection on which the u<=1/2 real Laplace representation actually converges, and that region still contains the required exterior path. It resolves the domain issue without changing a source definition, coefficient, or target conclusion.

## Findings, first open arrow, and reproduction

No operative critical error or unresolved proof gap was found in the complete explicit-source B17/B19 argument with E1--E7. The rejected radiation-head boundedness statement is a real false historical statement, with the above explicit counterexample, but is not retained as an operative assertion. It must remain distinguished from missing evidence about the forced solution or original moment instance.

There is no first unsupported implication INSIDE the checked B17 chain. The first outside-lane arrow for applying this result is: the fixed actual forced solution and its complete coefficient analysis -> the literal identity Psi_act=Psi1+M7+H3 with the asserted whole-error bounds. This lane makes no finding that this arrow is false or missing from M104; it simply does not audit it. The root is auditing it independently.

Reproduce this lane by reading the assigned original spans in the stated order, checking the finite algebra and all inequalities above, and then reading operative E1--E7 and the exact S009 domain change. No numerical library, calculation log, model consensus, cited external theorem, or execution result is needed for these analytic checks. `findings.json` supplies structured results for root memory; root owns the final native verdict and actual-source synthesis. Separately, the unchanged S068 script reproduced all 2,120 finite rational diagnostic cases with exit 0 and an output byte-identical to S069; see the preserved code, stdout, stderr, execution receipt, and complete comparison in `finite_checks/`.

Terminal lane verdict: CHECKPOINT.
