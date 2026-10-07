# Independent product, summation, and conditional kernel subaudit

Run: `20260908T190409Z_869843d98142`.

RH_MODE: `AUDIT_RH`.

Allowed history: only the supplied `../prompt.md` and the three required verification skills. No other run, verdict, frozen source directory, canonical state, Git branch, or device was read or changed. Mathematical role uses the mandated gpt-6-astra / ultra pair. No model helper was spawned.

Terminal lane verdict: `PROVED` (assigned mathematical implications only; no final run verdict).

No critical error or mathematical gap was found in the assigned product and all-index summation arguments, or in the two kernel proofs conditional on their stated m=0/2 injectivity premise. This is a bounded subaudit, not the final run verdict. The source's abbreviated ratio is evaluated together with the supplied correction, as instructed.

First unsupported implication in the assigned arguments: none found. The m=0/2 infinite inverse and finite certificate are explicit dependencies audited by the other mathematical agent in this same run. The root has reported that the fresh source-bound 768-bit certificate replay and independent analytic check succeeded. The conditional organization of these two companion files is not itself a mathematical gap once that current dependency check is integrated. Nothing in this report replaces that check with the source's historical PASS claim.

## Theorem, hypotheses, and dependencies checked

For the actual first-order coefficients, the claims checked are the exact C/J/G decomposition, the triangular real DtN commutator, and the two forward-carrier asymptotics in point 8. The asymptotic assumptions are fixed positive R, A, z; alpha_l=A(-i)^l z^l/(2l-3)!!(1+eta_l), eta_l=O(1/l) possibly complex; and finite real C_l satisfying C_l=-(l+1)/R+O(1/l). Their actual values are R=a,b, (A_a,z_a)=(A,b^2/a), (A_b,z_b)=(A a/b,b).

The kernel hypotheses are a,b the first two positive j_1 roots; genuine outgoing smooth Helmholtz W on r>=a; W_R=Psi rho_R with real smooth rho_R on the whole sphere; and the explicitly supplied m=0/2 infinite injectivity statement. No outgoing property is imposed on an imaginary part of a field.

Dependencies reconstructed locally: the angular triangular identity; spherical Wronskian; large-order spherical Hankel and Bessel asymptotics from the supplied exact bounds; the supplied first-order H-row equation and tail estimate for the Y asymptotic; positive Hankel-square identity and its coefficient comparison; and, conditionally, m=0/2 injectivity. The parent auditor handles external source matching, including the DLMF identity, and the other mathematical auditor handles the finite/infinite inverse certificate.

## HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md, in textual order

1. The outgoing Wronskian gives Im(h_l'/h_l)=1/(r^2|h_l|^2)>0. In the supplied positive square polynomial, c_(l+1),m/c_lm=(l+1+m)/(l+1-m)>1 for existing m>=1. Thus |h_l|>|h_1| for l>=2. From a=pi+atan(a), b=2pi+atan(b), and atan(1/r)=pi/2-atan(r), the chosen continuous h_1 phase has increment exactly pi. The higher-degree phase increments lie strictly between zero and pi, proving sigma_l>0. For h_0 the increment b-a=pi+atan(b)-atan(a) is in (pi,3pi/2), proving sigma_0<0. The l=1 transfer is real and nonzero. There is no numerical sampling inference here.

2. The m=0/2 premise is stated on rapidly decreasing Y. The displayed H coefficients match the supplied first-order source. This section explicitly assumes injectivity and does not purport to derive it from a finite nonsingular truncation. Its use here is conditional as declared.

3. For real rho, azimuthal orders p and -p are conjugate. Multiplication by Psi pairs W modes 1+p and 1-p. Rotational projections preserve smoothness and the factorization by Psi, including at its polar zeros. For the 0,2 pair, the polar amplitudes obey W_0=conjugate(W_2), giving X=conjugate(BY) at a. At b, tau X=conjugate(B tau Y); conjugating and eliminating X gives (B diag(tau)-diag(conjugate(tau)) B)Y=0 with the stated order of operators. Smooth harmonic coefficients are rapidly decreasing in both polynomially normalized bases. Conditional injectivity eliminates this pair completely.

4. For the remaining field, Im integral conjugate(W_a)W_b=0 pointwise by the real phase property. Its harmonic expansion equals sum sigma_l |c_lm|^2. Absolute convergence follows from smooth inner data and bounded tau. Removing m=0 removes every l=0 coefficient, so strict positivity kills every l>=2 term. The remaining l=1,m=-1 amplitude must vanish because its m=3 real-phase partner is absent. Only c Psi survives, with c real. Outgoing radial separation gives c h_1(r)Psi/h_1(a), equivalently t_0 i h_1(r)Psi for real t_0. Conversely i h_1(R)=-y_1(R) is real at both roots, so every such field has the required real smooth trace. The proof classifies every azimuthal sector.

5. Adding t i h_1 Psi changes the real speed by t y_1(R)/kappa_R. Expanding f_t partial_r W_t yields exactly the two cross terms and the squared-kernel term displayed in (4.2). Both cross terms have only modes 0,2, since f_p has modes -1,1 and W_p has modes 0,2. The squared-kernel term is a scalar times Psi, hence degree (l,m)=(1,1). Its imaginary coefficient is t^2 y_1(R), using Im(i h_1')=j_1'=kappa_R, and obeys the tau_1 resonance relation. Thus every q_R,l with l>=2 is invariant. Subtracting U_0 adds -kappa_R Psi f to the quadratic forcing; its central quotient is real and does not change these imaginary coefficients. No full outgoing second-order solvability or nonlinear conclusion follows.

## FULL_FIRST_ORDER_KERNEL.md, in textual order

1. The alternative transfer-sign proof is valid. g'=r sin r is negative on (a,2pi) and positive on (2pi,b), so g<0 in (a,b). Then w=-r j_1 is a strictly positive Dirichlet solution of -w''+2w/r^2=w. The displayed ground-state identity holds first on compactly supported smooth functions; density and bounded potential extend its inequality to H_0^1. Adding [l(l+1)-2]/r^2 gives the strictly positive lower bound for l>=2.

2. D_l(a,r)=j_l(a)y_l(r)-y_l(a)j_l(r) has D_l(a,a)=0 and radial derivative 1/a^2>0. A second zero s<=b would make r D_l(a,r), extended by zero, a nonzero H_0^1(a,b) test function with quadratic form zero, contradicting positivity. Thus D_l(a,b)>0, and division by |h_l(a)|^2 yields sigma_l>0 with the correct sign.

3. Smooth azimuthal pair projections preserve outgoing radial transfer and the real-phase property. Parseval applied separately to each pair proves the same nonnegative identity. The p>=3 pairs are killed entirely, the p=2 pair has only a possible l=1,m=-1 mode whose m=3 partner is zero, and p=0 leaves precisely a real multiple of Psi. The p=1 exceptional pair is reduced to the supplied H injectivity, with parity tail sums bounded by rapid decrease. Once that dependency is independently verified, all Fourier projections are accounted for.

4. With normalization c h_1/h_1(a), the speed shift is -c tau_R/kappa_R and is a real constant. For interpolation, the additional -U_0 and the kernel are both degree (1,1). Cross terms with the particular additive field have modes 0,2; kernel squared and kernel/-U_0 cross terms have degree (1,1). Therefore all nonresonant central imaginary coefficients remain unchanged. The real Taylor correction is absorbed by the real second displacement exactly as stated.

## HIGHER_ORDER_ASYMPTOTIC_NOTE.md: dependency for point 8

1. The fixed-z Bessel asymptotic follows from the supplied integral, or its absolutely convergent series, with relative error O(1/l). The positive-square bounds give |h_l(z)|=(2l-1)!!z^(-l-1)(1+O(1/l)). On (0,b], the bound for |j_l| is smaller than the leading lower bound for |h_l| for all sufficiently large l, so y_l cannot vanish; its negative small-z sign fixes the phase. Thus h_l(z)=-i(2l-1)!!z^(-l-1)(1+O(1/l)), uniformly on fixed [a,b].

2. Hence tau_j=xi^(j+1)(1+O(1/j)) and e_j=xi^(j-1)(xi^2-1)(1+O(1/j)). With R_j=(-i)^j[j_j(b)-conjugate(tau_j)j_j(a)]/2, the second term is smaller than the first by O(xi^(2j+1)). This gives R_(j-2)=(-i)^(j-2)b^(j-2)/[2(2j-3)!!](1+O(1/j)), and R_j/R_(j-2)=O(1/j^2).

3. For q_j=(R_(j-2)-R_j)/e_j, the two minus signs from (-i)^(j-2)=-(-i)^j and xi^2-1=-(1-xi^2) cancel. Therefore

   q_j = [xi/(2b^2(1-xi^2))] (-i)^j (b^2/a)^j/(2j-3)!! (1+O(1/j)).

   This independently verifies both the positive constant and the phase in point 8.

4. The actual H-row bound gives |S_j-q_j|<=30j H_(j-2)^* ||S||_infinity. Since H_(j-2)^*=8^(2j-3)/[(2j-5)!!(2j-3)!!], division by the nonzero comparison magnitude for q_j is bounded by a constant times j (64/beta)^j/(2j-5)!!. This tends to zero faster than every geometric sequence, in particular o(1/j). Thus S_j has the stated relative O(1/j) asymptotic, S_(j+2)/S_j=O(1/j^2), and Y_j=S_j-S_(j+2) has precisely the displayed asymptotic. This uses existence of the actual bounded S from the other auditor's certificate boundary, not its historical PASS label.

5. The note's exact load formulas agree with the full product calculation below. Its explicit restrictions on inferring a nonzero product or defect asymptotic are necessary and correctly retained.

## ACTUAL_PRODUCT_REDUCTION.md, in textual order

1. On the boundary, the first-order construction gives W_p=s^2 K_R# + Psi^2 K_R. The total m=0 radial derivative equals outgoing DtN applied to its total trace plus incident derivative minus outgoing DtN applied to incident trace. For incident coefficient (2l+1)i^l j_l, the residual is

   (2l+1)i^l[j_l'-h_l'j_l/h_l] = -i(2l+1)i^l/(R^2 h_l).

   This is exactly the stated G_R. It follows from j_l h_l'-j_l' h_l=i/R^2, and confirms the sign and i-phase.

2. Multiplying f_R=-(Psi K_R+conjugate(Psi)K_R#)/kappa_R by partial_r W_p=P_R+Psi^2 L_R gives the central quotient -(K_R P_R+s^2 K_R# L_R)/kappa_R. Its imaginary part is precisely equation (2), since entire conjugation agrees with ordinary conjugation for real t. The coefficient convention is the positive basis e^(i phi)s P_l', so there is no additional Condon--Shortley sign.

3. Since C and J have real eigenvalues, conjugation fixes C,J and changes i to -i. Substituting P_R=(C_0+iJ_0)(s^2K#)+G and L_R=(C_2+iJ_2)K reproduces all four plus signs within q_R^J and its prefactor -1/(2kappa_R); q_R^G has the stated antisymmetric numerator and -1/(2i kappa_R). For the C terms, inserting C_0(s^2F)=D F+s^2 C_2 F leaves two equal opposite pairs involving s^2 C_2. The only remainder is K D K#-K# D K, with the stated prefactor. Thus the cancellation is exact, not a leading-order approximation.

4. The triangular angular identity is s^2P_l''=-l(l-1)P_l+2 sum_(j<l,j=l mod 2)(2j+1)P_j. Applying C_0 and subtracting C_l times the same identity cancels the degree-l coefficient and gives equation (5), including its sign. Polynomial normalization of P_l'' and P_l does not change the common C_l eigenvalue; the m=2 factor was explicitly removed. All relevant sequences remain supergeometrically decreasing after the polynomial multipliers and triangular sums, so the rearranged entire-function expressions converge locally uniformly.

5. The first-order asymptotic above gives inner alpha_l=A(-i)^l beta^l/(2l-3)!!(1+O(1/l)). Multiplication by tau_l=xi^(l+1)(1+O(1/l)) gives outer alpha_l=A xi(-i)^l b^l/(2l-3)!!(1+O(1/l)); thus the stated A_R,z_R are correct. The derivative recurrence h_l'=h_(l-1)-(l+1)h_l/R and h_(l-1)/h_l=R/(2l-1)(1+O(1/l)) give C_l(R)=-(l+1)/R+O(1/l), as required by the supplement.

6. The source's highest-term ratio omits the ratio E_(l-2)^0/E_l^2 if it is compared with the whole P_l''(iT). The supplied supplement expressly corrects this before submission. The uncorrected expression is exact only at the highest-monomial level. The combined submission uses the corrected expression and an independent all-index proof, so this transparent earlier abbreviation is not an outstanding gap.

7. The exact factorization (10) follows algebraically whenever K(iT) is nonzero. A one-factor asymptotic supplies no lower bound for its bracket, reflected factors, radiation term, or G term. Similarly, Re(tau_l) multiplies the output coefficient of the product; moving it separately to both inputs is unjustified and is explicitly forbidden in the text. The statements about a homogeneous model and finite directional probes are labeled exploratory and are not premises for the eight-point theorem. No noncancellation conclusion is smuggled into the carrier result.

## UNIFORM_SUMMATION_SUPPLEMENT.md, in textual order

1. For Legendre polynomials at iT, each lower power has the same phase after factoring i^n, or i^(l-2) after two derivatives. The exact ratio for consecutive present lower terms is (n-2p+2)(n-2p+1)/[2p(2n-2p+1)T^2], with numerator (l-2p)(l-2p-1) for the second derivative. These are bounded by n/(2pT^2), respectively l/(2pT^2). Iterating yields 1<=E_n^0<=exp(n/(2T^2)) and 1<=E_l^2<=exp(l/(2T^2)) for every index, including indices much larger than T.

2. From c_n/c_(n-1)=(2n-1)/n one obtains c_j/c_m=2^(j-m) product_(n=j+1)^m n/(n-1/2). The logarithmic upper bound by sum 1/(2n-1) gives the stated universal square-root bound, with the deliberately loose B=e sqrt(2) valid also at j=0 and j=m.

3. The identity c_l/(2l-3)!!=(2l-1)/l! and phase (-i)^l i^(l-2)=-1 reduce the leading K sum to -A T^-2(2x^3+3x^2)e^x, x=zT. The polynomial identity is exact: (2l-1)l(l-1)=2l(l-1)(l-2)+3l(l-1). Consequently its leading term is -2Az^3 T e^(zT), with negative real leading coefficient.

4. With s=1/(2T^2), u=x exp(s), the E error is bounded by the difference of the full positive polynomial-exponential sums at u and x. Since u-x=O(1/T), this is a relative O(1/T), without an index cutoff. The eta error, extended to all l by |eta_l|<=M/l, is at most AM T^-2 sum_(l>=2)(2l-1)(l-1)u^l/l!=O(T^-2 u^2 e^u), again relative O(1/T). This includes the mixed eta/E error and all low/high indices.

5. Writing C_l=-(l+1)/R+b_l, where b_l is bounded at all indices and O(1/l) at large indices, proves both C_(l-2)-C_l=(2/R)(1+epsilon_l), |epsilon_l|<=M/l (after absorbing finitely many cases), and |C_j-C_l|<=M_R(l-j+1). No positivity of exceptional low-index differences is needed.

6. Let m=l-2 and B_l=(4/R)(2l-3)c_m T^m. The highest j=m summand is exactly i^m B_l(1+epsilon_l)E_m^0. For j=m-2n, n>=1, the ratio of the lower summand's magnitude to B_l is bounded by a constant times (2n+3)(4T^2)^(-n)e^(ms). The factor [(2j+1)/(2m+1)]sqrt((m+1)/(j+1)) is uniformly at most 2. Summing the entire geometric series and its first moment for T>=1 gives |r_l(T)|<=M'T^-2 e^(ms), uniformly for every l>=2. The cases l=2,3 have no lower j summands and meet the same estimate.

7. The exact identity (2l-3)c_(l-2)/(2l-3)!!=1/(l-2)! gives the ideal DK sum -(4Az^2/R)e^x, again with negative phase. Multiplying by all correction factors yields exactly the series in section 5. The eta and epsilon corrections, including their product, are bounded by M/(m+2), and sum against e^(ms)x^m/m! to at most M e^u/u. The identity sum u^m/[m!(m+2)]=integral_0^1 t e^(ut)dt proves this bound for u>0. It is O(e^x/T). The E-1 error is e^u-e^x=O(e^x/T), and the lower-j error is O(T^-2 e^u). These absolute majorants include the complete infinite tail.

8. Therefore DK(iT)=-(4Az^2/R)e^(zT)(1+O(1/T)). Since K has a nonzero leading coefficient, it cannot vanish for all sufficiently large positive T, even if errors are complex. Dividing the two expansions gives 2/(RzT)(1+O(1/T)), with all constants and powers correct.

9. The corrected exact highest-term/full-polynomial ratio is [2(C_(l-2)-C_l)/(2l-1)] E_(l-2)^0/E_l^2. In a window l comparable to T each E is 1+O(1/T), so the ratio is 1+O(1/T); the all-index proof above does not need this window argument. No reflected-factor estimate, product lower bound, or actual defect obstruction is asserted by the supplement.

## Scope and reproducibility

The reviewed material supports point 8, conditional only on the actual infinite first-order solution and source identities independently checked elsewhere in this run. The kernel argument also supports point 2 and the invariance part of point 5 once its explicitly stated m=0/2 premise is discharged. It proves neither failure of the actual central range condition nor the original inverse problem.

No numerical computation was used in this subaudit. All checks above are exact symbolic reasoning from the supplied packet. The finite Arb and angular executions are assigned to the parent/other auditor. Reproduce this subaudit by reading the identified source sections in textual order, using the displayed formulas and independent derivations above. `CHECKSUMS.sha256` binds the supplied prompt and this lane's output artifacts. The machine-readable item checks contain no critical errors and no gaps, with delegated dependencies and scope recorded separately.
