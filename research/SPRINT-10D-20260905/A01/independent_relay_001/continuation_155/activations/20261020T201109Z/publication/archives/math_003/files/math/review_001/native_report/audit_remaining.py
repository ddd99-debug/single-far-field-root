from audit_support import check, append

check('Part B.1: source identity and complete outgoing normalization', [
 'Zero extension gives (Delta+k^2)U_D^0=gamma delta_Gamma; subtract p and add S gamma to obtain an entire outgoing homogeneous solution.',
 'The supplied entire-outgoing uniqueness argument forces that solution to vanish, yielding both identities P1 without a resonant inverse.',
 'The addition coefficient ik follows from the spherical radial Wronskian and the sign -delta.',
 'Substituting j_l=(kr)^l J_l/(2l+1)!! and H_l=i(kr)^(l+1)h_l/(2l-1)!! gives exactly the minus sign and factor 1/(2l+1) in P2.'
])
check('Part B.2: infinite tail and representation sphere', [
 'Reindexing the finite Hankel formula gives b_lj=(1/j!) product 2(l-h)/(2l-h), including H_0=exp(it). Each factor is between zero and one.',
 'Fixed derivatives of the polynomial are bounded by exp(|t|); derivatives of its exponential factor add only the fixed factor 2^a on bounded real intervals.',
 'Cauchy-Schwarz in the full harmonic row and the addition identity control the angular sum. Fixed spatial derivatives introduce only powers of l on compact annuli.',
 'For R>r0 the displayed polynomially weighted geometric series is summable. Differentiation term by term is legal, so the resulting v solves Helmholtz.',
 'Equality with the original expansion outside the enclosing radius fixes the actual outgoing germ, with no new source density.',
 'r0<s<r_c gives smooth real sphere traces and the standard exterior two-term Green formula; neither trace term is removed.'
])
check('Part B.3: escape path and global minimum', [
 'All vanishing first partial derivatives of P force each squared coordinate to be 0 or -1/2, incompatible with P=0.',
 'Writing t=b^2 gives 32t^2-8t+3=32(t-1/8)^2+5/2, so the nested roots are defined.',
 'The squared comparison D-(1-4b^2)^2=16b^4+2 gives a>b also for b^2<1/4; direct substitution gives P(Z)=0.',
 'v=a-b tends to infinity and has v-prime(0)=-1, so an interior attained minimum exists.',
 'At a stationary point u-prime=2 and v-prime=0; differentiating F(u,v)=0 gives u^3=3uv^2+v.',
 'For w=u/v, positive v gives w>sqrt(3) and v^2=1/[w(w^2-3)]. Substituting in F reduces to G(w^2)=0.',
 'G-prime=6(s-1)(s-4), its endpoint signs and monotonicity above 4 identify exactly one relevant root and thus every possible stationary point.',
 'This proves the global minimum c_star and r_c<r_star. In particular all of the real outer wall lies outside the representation sphere.'
])
check('Part B.4: one complex branch and zero propagation', [
 'For every allowed signed permutation, |X|-|Y|>=r_c>s; the real part of each source radicand is therefore strictly positive.',
 'Compact source sphere makes T_s open and all kernel derivatives locally uniform. The principal root agrees with the real physical branch.',
 'Collision implies equality of outgoing fields outside K by full far-field uniqueness; the outer Dirichlet trace of U_D is then zero.',
 'The real overlap of the continued outgoing solution and the exterior of D is connected (both are radial exterior domains), so equality extends to the real outer wall.',
 'P has real coefficients and nonzero real gradient at HZ(0). Its implicit complex graph has a real wall patch as a totally real real-coordinate patch.',
 'Successive one-variable identity theorems give a complex surface zero germ. The path lies in one connected component of Q intersect T_s, so that germ propagates along every finite point of the path.'
])
check('Part B.5: complete Green tail versus fixed plane', [
 'Vlead.Vlead=4(1+sqrt(2)) is strictly positive real. Uniform compact-source expansion gives the displayed principal square-root asymptotic.',
 'Its modulus grows linearly in b and imaginary part is bounded. At fixed k the single kernel is O(1/b).',
 'The normal derivative has one further ratio (z-xi).nu/w=O(1), so it is also O(1/b). Both actual sphere trace integrals are bounded.',
 'Signed coordinate permutation invariance permits a path with d.H(e1-e2)=-beta<0; no change to the original d or k is made.',
 'The coefficient-one plane then has modulus exp(k beta b), inconsistent with p+V=0 and V=O(1/b).',
 'Together with Part A and rho b0<r_c this proves the closed ratio exclusion interval.'
])
check('Part B.6: full resonance-space pairing', [
 'On the shell the inner boundary value of U_D is zero and both values of w are zero. Green pairing gives orthogonality to every eigenfunction, without selecting a multiplicity.',
 'Real shell energy gives Im integral conjugate(f)h=0. The outgoing difference on the exterior of K has boundary data f and h-g_K.',
 'The inner normal of the truncated exterior is -nu_K; the outgoing flux is +k||F_D-F_K||^2, giving the claimed negative sign for g_K.',
 'If f=0 exterior uniqueness forces equal far fields. Exclusion therefore implies f is nonzero.',
 'Cauchy-Schwarz and the orthogonality functional give the distance bound for the full image of E.'
])
check('Part B.7: calibration and diagnostic volume-source ansatz', [
 'The notation alpha is naturally the limsup l-th-root growth of the complete moment row; this convention should be stated explicitly in a revision.',
 'Under this convention a root below r_c supplies an intermediate exponential bound and repeats the own-wall sphere contradiction, so alpha_K>=r_c.',
 'Scaling the actual field gives gamma(rho y)=rho^{-1}gamma_K(y;rho k,d), dS scales by rho^2 and the moment polynomial by rho^l. Thus M_l scales by rho^(l+1).',
 'Rb>=Rmax, exp(-1/20)>19/20 and Rmax^2>3/4 give b0^2>1/2>r_c^2. This is consistent with, rather than excluding, the rho=1 diagonal.',
 'For the stated specific L2 volume-source ansatz, S_Sigma gamma_K=p in K forces v=-p on Gamma. Uniqueness makes v the actual scattered field outside D.',
 'Compact volume-source rows have root at most a. The actual row lower bound is rho r_c>a, since c_star>9/20 and r_star<1 imply r_c>r_star/2.',
 'This only rules out that particular proposed dual density, not all dual densities or the full target.'
])
check('Part C.1: original joint operator and strong convergence', [
 'Convexity gives rho K+(1-rho)B_rstar subset K (with closures or limiting boundary points as appropriate), hence the positive two-wall separation.',
 'Both observation pieces are separated from Gamma, so the absolute kernel bound 1/(4pi distance) gives the stated Hilbert-Schmidt estimate.',
 'If T f=0, interior analyticity extends the zero from the ball throughout D. Single-layer trace continuity gives exterior zero Dirichlet data; exterior uniqueness and the normal jump force f=0.',
 'A=T* T is compact, nonnegative and injective; its positive eigenvalues are <=C0<C and tend to zero. Thus Q=I-A/C is positive with norm exactly one.',
 'Every spectral multiplier tends to zero as L grows and is bounded by one. Completeness and dominated convergence give strong, not norm, convergence Q^L to zero.'
])
check('Part C.2-C.4 and Claim 3: missing exact test and coefficient definitions', [
 'For any specified finite L2 row tau, the polynomial construction telescopes exactly: T* h=(I-Q^L)tau.',
 'The filter multiplier (1-(1-lambda/C)^L)/sqrt(lambda) is at most sqrt(L/C), so the proposed norm estimate is valid.',
 'Conjugating T* yields the nonconjugated physical kernel because the Hilbert inner product is linear in its first variable.',
 'However the supplied input never defines t^+_lm, t^-_nnu, or c_n. It only defines tau through the still-undefined t^+, and later uses the still-undefined t^- and c_n.',
 'The identities M_lm=integral gamma t^+_lm and integral gamma t^-_nnu=c_n conjugate(Y_nnu(d)) are therefore not instantiated for defined functions in the submitted packet.'
], gaps=[
 'The promised explicit dual certificate is missing the definitions of t^+_lm, t^-_nnu and c_n throughout the supplied statement, Part C and embedded carrying body. Consequently the target tau, the normalization of the finite inner expansion, and the known-data identity used to identify A_l are not fully specified. These phases, conjugations and k/double-factorial factors cannot be fixed merely by the names of the tests. This is a repairable definition/dependency gap in Claim 3, not a counterexample to ROT or the physical exclusion.'
])
check('Part C.3: full discarded inner-degree tail', [
 'The Bessel bound gives (kr)^n/(2n+1)!! times the fixed exponential. The Hankel normalization gives (2n-1)!!/(ks)^(n+1) times exp(kS).',
 'After multiplication by ik, the ratio of double factorials cancels the addition-theorem factor 2n+1. Each whole degree is bounded by E/(4pi s_min) times (a/s_min)^n.',
 'Summing n>N gives E/(4pi s_min) times 2^(-N), including N=0 and all multiplicities.',
 'Cauchy-Schwarz in the volume and then over target m yields the displayed row residual estimate.',
 'For any specified target tests the strong convergence permits L first, then the geometric bound permits N. This proves no complexity estimate for L, as acknowledged.'
], dependencies=['explicit test definitions unresolved in preceding record'])
check('Part C.4: actual known contribution and stated limitation', [
 'Once the test normalizations are supplied consistently, pairing the finite representation with gamma gives the claimed bilinear surface integral residual.',
 'Linear-first Hilbert convention gives <y,h>=integral p conjugate(h), agreeing with the chosen beta densities.',
 'The full plane expansion has coefficient 4pi i^n j_n(k|y|)Y_nnu(yhat) conjugate(Y_nnu(d)). Matching the displayed a requires c_n=4pi i^n k^n/(2n-1)!!.',
 'The elementary norm estimate alone cannot bound the exponentially weighted full A row; the stated OPEN-D limitation is accurate.'
], dependencies=['missing normalization gap in Part C.2-C.4'])
check('Part D.1: selection and paid correlation', [
 'For specified finite target rows, least positive L_l exists by strong convergence. After its choice the least N_l exists by the explicit geometric tail.',
 'The residual bound is r1^l. Pairing with gamma and using ROT gives ||A_l||+||e_l||<=C_ROT sqrt(2l+1)(rho b0)^l+(||gamma||+1)r1^l.',
 'Since rho b0<r1, this is bounded by Cprime sqrt(1+l)r1^l, without separate smallness of the two known terms.',
 'The argument uses ROT before noncollision and is not circular. It remains dependent on the missing definitions in Part C.',
 'There is also a conjugation mismatch: this section replaces the bilinear residual integral by <gamma,e_l> despite the linear-first Hilbert convention declared in Part C.'
], errors=[
 'The displayed exact identity M_l=A_l+<gamma,e_l> uses the wrong conjugation under the declared Hilbert inner product (linear in the first variable). Conjugating the polynomial identity produced e_l itself in t^+=...+e_l, so the correct remainder is integral_Gamma gamma e_l=<gamma,conjugate(e_l)>, not <gamma,e_l>=integral_Gamma gamma conjugate(e_l). The residual is generally complex and is not asserted real. The same Cauchy-Schwarz estimate survives after correcting the formula, so this is a local identity error rather than a refutation of the exclusion theorem.'
])
check('Part D.2-D.3: remaining two-wall limitation', [
 'J1 is covariant under real simultaneous rotations; its extension requires a common cross-kernel analytic domain. Inner/outer separation tends to zero with 1-rho, so the self-chord domain cannot be reused without a bound.',
 'Equality of complete far fields and their outgoing spherical coefficients gives equality of all M_l at the same k; exact scaling then gives J2.',
 'The root bounds r_c<=alpha_K<=b0 and J2 imply rho b0>=r_c as a necessary collision condition, and do not permit iteration at the second frequency.',
 'The text correctly declines to stack imaginary-centered strips without fresh chord control.',
 'For U=P h, restriction of Helmholtz to P=0 gives 2 grad P.grad h+(Delta P)h=0. A characteristic point makes this tangential but does not prescribe h or its amplitude.',
 'OPEN-C155 is outside the scoped theorem; no error is inferred from that explicitly open obligation.'
])
check('Part D.4: energy corollary and curved remainder', [
 'The carrying collision-energy result is k^2 Rmax^2>pi^2/(1-rho)^2+6; its independent reconstruction follows in textual order below.',
 'rho<=rho_new is excluded by Part B. For rho>rho_new the right side strictly exceeds its value at rho_new, which is k_new^2 Rmax^2.',
 'Thus k<=k_new excludes every ratio, including the endpoint. rho_new>rho_star gives k_new>k_dagger by monotonicity.',
 'The conservative remaining set preserves both the curved inequality and the ratio/frequency restrictions.'
])
print('Persisted ordered Parts B-D checks and all findings so far.')
