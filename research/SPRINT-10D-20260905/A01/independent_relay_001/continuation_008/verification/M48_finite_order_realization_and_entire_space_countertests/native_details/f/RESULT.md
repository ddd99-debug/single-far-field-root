# Scoped independent function-space and linear-interpolation audit

Run: `20260908T225959Z_73c5a4228ddb`.
RH_MODE: `AUDIT_RH`.
Allowed history: the supplied statement, supplied complete proof packet, and current repository verification instructions only. Model/effort: inherited required `gpt-6-astra` / `ultra`. This helper used no subagents, installations, Git, Goal, control-state mutations, or other-workspace writes.

Scope: the manuscript entitled *Whole-boundary composition fails in the proposed global entire angular spaces*, in its textual order, followed by `LINEAR_SCALE_DIAGNOSTIC.md`, in its textual order. The corresponding two exact statement groups were compared with these arguments. The canonical seed's finite certificate and infinite inverse are dependencies checked by the parent audit; their historical status strings were not used as premises here.

The scoped conclusion is that the audited deductions are correct, given the specified canonical construction and the proved fixed-radius radial interpolation facts. No genuine critical error, gap, or false displayed equality was found in these two manuscripts. This report is not an adjudication of the complete submitted packet or the original uniqueness problem.

## Hypotheses and dependencies

The nonlinear countertest needs real nonzero kappa_R, the exact canonical coefficient equations, nonzero real-radius Hankel transfers, the canonical A1 coefficient estimate justified by its bounded infinite inverse, and the explicitly given real velocity formula. Its additive assertion needs small nonzero real epsilon and nonzero complex lambda. Its log-radius assertion needs any fixed nonzero real epsilon. Its Banach norm test uses arbitrary R,A>0 and finite p>0 and the separately specified direction t.

The linear diagnostic needs the first two positive j_1 zeros, the complete degree-one trace compatibility, all nonresonant determinants nonzero, and the normalized large-degree limits J_l(R)=1+O(1/l), U_l(R)=1+O(1/l) at a,b. It makes no finite-azimuthal-support hypothesis. The analytic counterexample fixes eta in (0,1).

No external-paper theorem is cited directly in these two scoped manuscripts; their imports are the explicit supplied canonical and radial carrying proofs. Primary-source verification for those carrying proofs belongs to the parent audit. The identity theorem, fundamental theorem of algebra, Cauchy estimates, and orthogonal harmonic expansions are used in their standard stated contexts.

## Sequential checks: nonlinear countertest

1. **Section 1, definitions and quantifiers.** On Q, Psi_minus is a holomorphic coordinate, not an antiholomorphic conjugate. K_R# is entire when K_R is entire. The real restriction agrees with the canonical real velocity. Additive radius positivity requires only a bound on the real-sphere velocity, uniformly independent of v and lambda. The Helmholtz condition on v is stronger than needed for the pole argument; this harmless redundancy introduces no gap.

2. **Section 2, complete addition formula.** The polynomial addition identity restricted to theta.theta=1 gives sum_m |Y_lm(theta)|^2=(2l+1)P_l(||theta||^2)/(4pi). The argument u=||theta||^2 is at least one. The Legendre integral gives P_l(u)<=(2u)^l. Cauchy-Schwarz thus bounds the complete degree-l sum by C(2l+1)(sqrt(2)A||theta||)^l/l!. Summation is normally convergent and of finite exponential type after absorbing the polynomial degree factor. All azimuthal multiplicities are included.

3. **Section 2, K_R nonvanishing.** If K_R vanished identically, multiplication by the m=2 polynomial factor and smooth harmonic orthogonality force T_R,l Y_l=0 at every l>=2. Since all transfers are nonzero, Y_l=0. The full original canonical system, including its low rows, then forces j_l(b)-bar(tau_l)j_l(a)=0 for every l. The supplied beta integral yields j_l(b)>=b^l/(2E_l) eventually, while |j_l(a)|<=a^l/E_l and |tau_l|<=xi^(l+1)exp(b^2/(l+1)). Their ratio is at most 2xi^(2l+1)exp(b^2/(l+1)), which tends to zero and contradicts that equation. The argument works at each radius.

4. **Section 2, finite exponential type.** The actual row estimate, bounded S, and factorially decreasing q imply A1 for S and Y. The geometric transfer bound and finite Legendre polynomial coefficient bounds give finite type for K_R. Multiplication by Psi or Psi_minus introduces only a polynomial factor, absorbed by a larger finite exponential constant. This deduction uses the actual canonical direction, not an arbitrary analytic replacement.

5. **Section 3, latitude and roots.** Nonzero entire K_R has a real t_0 in (-1,1) with K_R(t_0) nonzero. The displayed map theta(z) is holomorphic on C*, lies in Q, and its circle |z|=s_0 is exactly the real latitude. Substitution gives the displayed Laurent-linear f_R and quadratic radius equation. Its leading and constant coefficients are nonzero, so both roots, with multiplicity, are finite and nonzero. Positive real radius excludes them from the real latitude for sufficiently small epsilon.

6. **Section 4, pole and extension uniqueness.** At a zero of multiplicity m, lambda h_0(rho(z)) has principal term -i lambda/[c(z-z_0)^m]. The entire incident composition is holomorphic at that point because rho(z)theta(z) is holomorphic and equals zero. Therefore it cannot cancel the pole. Any purported G in O(Q) would restrict to a holomorphic function on C*. Equality on the real-latitude circle implies equality throughout C* minus the finite radius-zero set, a connected domain. The genuine pole then contradicts holomorphy of G(theta(z)). This is a legitimate analytic continuation of the positive real radius and involves no branch substitution.

7. **Section 4, open-product conclusion.** A finite monopole is an outgoing mode on every positive real radius, smooth on inward collars, and arbitrarily small under scalar multiplication in the stipulated outgoing coefficient space. A product neighborhood containing the independent continuous shape and monopole directions contains nonzero small parameters in both. Fixing the incident at U_0 suffices to contradict an O(Q)-valued boundary map. The manuscript correctly restricts this conclusion to the specified product-domain formulation and does not exclude correlated exact solutions.

8. **Section 5, log-radius composition.** R exp(epsilon f_R/R) is positive on the real sphere and nonzero holomorphic on Q. Along the latitude curve f_R=Az+B/z with A,B nonzero. Solving Az+B/z=(R/epsilon)(x-i pi/2) selects a root z=c_x/A+O(1/x), so ||theta(z)||=O(x). At these exact points rho=-iR exp(x), and the monopole magnitude is R^(-1)exp(R exp(x)-x). This exceeds every bound C exp(A_0(1+||theta||)^p) with finite positive p. The finite-order union is closed under subtraction, so linearity in the field establishes the stated failure of a product-domain finite-growth formulation. No failure in O(Q) is inferred.

9. **Section 6, Taylor coefficients.** Multiplying the exponential and reciprocal series gives exactly a_n=-i exp(iR)(-1)^n R^(-n-1) sum_(j=0)^n(-iR)^j/j!. The finite sum tends to exp(-iR), so |a_n|>=(1/2)R^(-n-1) eventually. Direct optimization gives ||t^n||_(A,p)=(n/(Ape))^(n/p). Thus the norm root tends to infinity for every fixed A,p>0. The series has zero radius in each stated Banach space even though every coefficient belongs to it. Multiplication by epsilon only shifts the index and leaves this conclusion unchanged.

10. **Section 7, scope.** The canonical pole and growth results use the exact canonical first velocity; the zonal Banach example is kept separate. No finite table substitutes for an infinite estimate, no original plane-wave pair is constructed, and no excluded all-growth continuation claim is imported.

## Sequential checks: normalized linear diagnostic

11. **Cramer formulas and normalized scales.** Put xi=a/b and Dcal_l=J_l(b)U_l(a)-xi^(2l+1)J_l(a)U_l(b). Exact substitution yields

    alpha_lm/E_l = b^(-l)[U_l(a)F_b,lm-xi^(l+1)U_l(b)F_a,lm]/Dcal_l,

    beta_lm D_l = a^(l+1)[xi^l J_l(a)F_b,lm-J_l(b)F_a,lm]/Dcal_l.

Since Dcal_l tends to one, these establish all four displayed geometric scales with l-independent constants. Fixed finite degrees only supply finite-dimensional terms, including the chosen compatible degree-one solution. Multiplication by T^l and taking the complete l,m supremum gives exactly T/b, Ta/b^2, Ta, and Ta^2/b; no m-dependent constant is introduced.

12. **Incident normal convergence without a finite azimuthal band.** If both trace sequences are supergeometric, alpha/E and beta D are supergeometric. Also beta/E=(beta D)/(D E), and D E>=1, so the regular incident coefficient divided by E is supergeometric. The needed full-m solid-harmonic bound follows explicitly from the already checked addition identity: for x.x nonzero choose r^2=x.x and theta=x/r; then

    sum_m |H_lm(x)|^2=(2l+1)|x.x|^l P_l(||x||^2/|x.x|)/(4pi)
                      <=(2l+1)(2||x||^2)^l/(4pi).

Continuity extends the bound to x.x=0. Combining this with the exact regular radial power series and its 1/E_l bound proves locally uniform summability on every complex ball, including the null cone and the origin, after absorbing multiplicities into a larger geometric parameter. Holomorphic derivatives converge locally, and the Helmholtz equation passes to the sum.

13. **Complex outgoing radial bound.** For m=l-p, the ratio of the absolute finite-Hankel term to its m=l term is (2|rho|)^p/p! times product_(j=0)^(p-1)(l-j)/(2l-j), at most |rho|^p/p!. Summing and using |exp(i rho)|<=exp(|rho|) gives |h_l(rho)|<=exp(2M)D_l r_0^(-l-1) on r_0<=|rho|<=M. This is an actual complex-radius estimate. Together with supergeometric beta D, the Q addition bound and complete multiplicity, it proves normal convergence on C* times Q and all local derivatives. On the positive real axis, its smooth sphere trace identifies the modal sum with the unique outgoing spherical solution, so radiation and smoothness for every r>0 follow.

14. **Analytic counterexample.** The generating function has its nearest finite t-branch point at (eta+eta^(-1))/2>1 and is analytic near [-1,1] on the positive branch. Subtracting eta t removes precisely l=1. For l>=2, F_a,l=0 and F_b,l=eta^l, so alpha_l/E_l=(eta/b)^l(1+O(1/l)); alpha_l is eventually positive and beta_l real. On the closed real shell the resulting series and its derivatives converge geometrically, giving an actual smooth compatible shell solution.

15. **Uniqueness of the split and growth contradiction.** For any entire incident plus outgoing realization, the degree-l incident radial solution is c_l j_l and the outgoing radial solution is d_l h_l. Equating the shell j/y coefficients gives d_l=-i beta_l and c_l=alpha_l+i beta_l for every nonresonant degree. The free l=1 modes cannot alter this identity at l>=2. For fixed r>b/eta, the beta-integral lower bound j_l(r)>=r^l/(2E_l) holds eventually. Reality of alpha,beta gives |c_l|>=alpha_l and hence incident Legendre coefficients at least c(eta r/b)^l. Conversion to the orthonormal Y_l0 basis multiplies by sqrt(4pi/(2l+1)), which cannot remove exponential growth. This contradicts L2 coefficient decay for a continuous incident field on that sphere. Nonzonal modes cannot cancel this orthogonal zonal obstruction.

## Findings, first open arrow, and reproducibility

Critical errors: none in the assigned manuscripts.
Gaps: none in the assigned manuscripts.
First unsupported line: none in the assigned mathematical deductions. The parent must independently complete the carrying canonical finite-certificate/infinite-inverse and radial dependency audit before issuing the unconditional overall packet verdict.

Reproduction: each displayed algebraic identity above can be derived directly from the supplied definitions. No new numerical calculation or finite sampling was used; this is a sequential analytic audit. Read this report with `statement_checks.json`, `STATE_DELTA.json`, and `DEPENDENCY_GRAPH.mmd`. SHA-256 hashes cover these newly generated artifacts only and make no claim about unseen original source bytes.

Terminal verdict for this explicitly conditional, scoped implication audit: `PROVED`.
