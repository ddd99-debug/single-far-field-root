# Sequential verification record

Run `20260910T111007Z_b8ce28d06255`; RH_MODE = AUDIT_RH. Current supplied packet and public primary literature only. All pending dependencies in the initial sequential records were discharged before final verdict. Every listed step was checked in the supplied textual order.

## Statement and phase proof §1: frozen scope

1. Extracted exact coefficient-one incidence exp(iz), a=3, k=1, g and mu closed rational boxes, exterior radial normal, q_mu and q_mumu at fixed g.
2. The quantifier is every real pair in the box, with local exclusion conditioned only on an actual q=0. A physical zero exists by a separate complete root dependency; no floating pair is identified as exact.
3. Forward references to the supplied root and second-wall proofs are tracked as dependencies to be discharged; original endpoint A/B is explicitly open. Historical byte-copy statements are not used as mathematical evidence.

Critical errors: none. Gaps: none.

## Phase proof §2: retained notation and analytic facts

1. The two-block ell2 norm and normalized phi_l=sqrt(2l+1)P_l are fixed consistently; q_N uses the first block and D_l=i/(9j_l h_l).
2. The full off-diagonal operator norm equals max of its block norms since ||(Bv,Cu)||²=||Bv||²+||Cu||².
3. The supplied resolvent error controls low retained coefficient differences; high true normal modes instead use the auxiliary exciting-field trace. These are distinct estimates, with the latter controlling derivatives.

Critical errors: none. Gaps: none.

## Phase proof §3: independent Legendre derivative bounds and convergence

1. Parity telescoping of P_(m+1)'-P_(m-1)'=(2m+1)P_m gives nonnegative Legendre coefficients; repeat after differentiating and use |P_m|<=1.
2. The ODE at 1 gives 2P_l'(1)=l(l+1); its derivative gives 4P_l''(1)=(l(l+1)-2)P_l'(1), hence the stated w2; l=0,1 vanish as required.
3. Polynomial derivative weights times rho^l are summable. Cauchy–Schwarz with ||c||ell2<10 yields uniform tails also in the parameter box, allowing twice differentiated infinite q series.

Critical errors: none. Gaps: none.

## Phase proof §4: full derivative error estimates

1. For l>=1 the alternating j_l lower bound gamma_l>0 and positive Hankel-modulus bound give |D_l|<=(2l+1)/(3gamma_l). D_0 has zero derivative contribution.
2. The squared retained evaluation norm is sum_(1..N)(2l+1)^3 w_r(l)^2/(9gamma_l²). Multiplying by delta_beta controls exactly the retained error.
3. The high true coefficient bound maps the auxiliary trace by (2l+1)rho^l/(3gamma); orthonormal point evaluation contributes another sqrt(2l+1), producing exactly equation (6).
4. Squared w1 has degree 4 and squared w2 degree 8; after multiplying (2l+1)^3 the degrees are 7 and 11. Newton finite differences with binomial generating functions evaluate complete infinite sums, not finite truncations.
5. The e1,e2 comparisons are strict integer endpoint tests; mathematical validity of differentiation is not inferred from an undifferentiated residual.

Critical errors: none. Gaps: none.

## Phase proof §5: interval calculation and sign test

1. The second Legendre derivative recurrence is obtained by differentiating the three-term recurrence twice; intersection with ±w2 is valid on the entire real mu interval.
2. Component inflation by e1 and e2 encloses the corresponding complex disks. H=Im(q2 conjugate(q1)) equals Im(q2)Re(q1)-Re(q2)Im(q1), with the displayed sign correct.
3. Im(q1)<-2 implies nonzero q1; positive norm² permits interval division. All three rational corollaries pass the supplied raw-JSON Fraction checker.
4. Full fresh regeneration is running with the explicitly permitted interpreter and already installed base NumPy; no installed files were modified.

Critical errors: none. Gaps: none.

## Phase proof §6: physical application and transfer to fixed incidence

1. The rational box has g>0 and |mu|<1. The balls are disjoint analytic admissible obstacles with connected exterior; r-3<g/2 avoids the second ball.
2. Axisymmetry follows from geometry and incident-field rotational invariance plus physical uniqueness. On each fixed g and genuine critical latitude, q_mu!=0 and the nonreal ratio meet the spherical theorem's exact hypotheses.
3. For O e_z=d and x=k O^T X, composition changes exp(iz) into exp(ik X dot d) with coefficient one. Physical radial normal derivatives multiply by k, phase numerator by k², ratio unchanged. Local lengths scale by 1/k.
4. The full original obstacle inverse target is neither assumed nor concluded.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md exact statement and §1: multiple scattering and physical reconstruction

1. f_l is the negative normalized coefficient of coefficient-one exp(iz); the second center introduces exactly exp(iR). The self-boundary scattered trace is beta, so A=I+K has the correct sign.
2. Finite source sums satisfy Helmholtz; separation yields exponential smoothing of K and locally uniformly differentiated convergence away from source spheres. Invertibility implies beta=f-Kbeta is analytic on each boundary, yielding smooth physical total trace zero.
3. Uniform outgoing domination follows directly from the finite Hankel polynomial: for r>=r*>a, |r exp(-ir)h_l(r)/h_l(a)| <= a exp(r*)(a/r*)^l and |r²(h_l'-ih_l)/h_l(a)| <= (l+1)a exp(r*)(a/r*)^l. The weighted ell2 sums converge. This uses exp(r*), not the nonuniform exp(r) bound.
4. The exterior is connected; outgoing Dirichlet uniqueness identifies the reconstructed solution and entails axial symmetry.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md §2: finite entries and all-degree normalization

1. Normalized spherical harmonics and the Gaunt integral contribute sqrt((2n+1)(2l+1))(2p+1)W. At -e_z, parity is (-1)^p=(-1)^(n+l); the phase (-i)^(l-n-p) equals i^(n-l+p).
2. W uses exact factorials and triangle/parity finite support for all degrees. Reversing source direction adds (-1)^(n+l). R derivatives act only on h_p(R).
3. Independent harmonic-polynomial differentiation preserves all degrees and fixed global polar axes; orthonormal source/target factors are consistent with the unnormalized translation dependency.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md §3: radial and operator-tail estimates

1. The positive finite Hankel-modulus polynomial implies radial monotonicity and the last-term lower bound. A_(l,l-t)/A_ll<=1/t! yields exp(s)(a/s)^(l+1).
2. The Hilbert–Schmidt transfer bound sums the squared pointwise bound (2l+1)|h_l(s*)/h_l(a)|² in measure dmu/2. The auxiliary transfer uses all source degrees, finite exact terms through 40 plus the complete geometric tail.
3. For high regular output degrees only, j_l(b)>=gamma b^l/(2l+1)!! and j_l(a)<=a^l/(2l+1)!! give rho^l/gamma. No low-degree division by j_l(b) is made.
4. Output-high and input-high norms have no missing two-block factor; the decomposition of K-P_N K P_N gives epsilon_out+epsilon_in.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md §4: finite inverse and full resolvent

1. The identity on the infinite complement has inverse norm 1, below the finite bound 16.
2. The exact finite solution beta_N solves P_N(A beta_N-f)=0; its full residual is supported in omitted output and bounded by 2 epsilon_out+epsilon_f.
3. The plane-wave tail squared ratio is 9/((2l+1)(2l+3)), hence the two-block geometric bound is correct.
4. Banach perturbation with 16 epsilon_K<1 gives the complete inverse and delta_beta. The asserted full coefficient norm <3 follows from ||beta_N||<2 and delta_beta.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md §5: genuine normal trace

1. Regular exciting coefficient alpha_l obeys beta_(0,l)=-alpha_l j_l(a). The outgoing Wronskian j_l h_l'-j_l' h_l=i/a² gives q_l=i beta_l/(a²j_l h_l), with exterior radial orientation.
2. j_l(3)>0 for l>=1 by the alternating bound; j_0(3)>1/24 is checked exactly, so D_l is defined. |D_0|=1/sin3<8 explains the separate 64 term.
3. Low error is a retained functional norm times delta_beta. High physical normal modes use the exciting trace on radius b and its norm <10. This avoids applying an unbounded normal derivative to an ell2 error without tail control.
4. The complete weighted infinite series and the fresh exact scalar check establish uniform |q-q_N|<1/10^7.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md §6: validated finite arithmetic

1. Each floating inverse/solution is a guess, converted to exact dyadics. E encloses I-Rhat A over all parameters; its complex magnitude is bounded by |Re|+|Im|.
2. ||E||_F<1 validates an inverse, and ||Rhat||_F/(1-||E||_F) bounds its spectral norm. The integer/Q scaling in code matches this norm.
3. The solution enclosure sums 24 Neumann terms with a nonnegative majorant matrix and a geometric infinity-norm remainder; component squares enclose the norm.
4. Differentiation solves A beta_N'=f'-A' beta_N with the same validated inverse. Center and full-box values are separated correctly. Exact determinant and row-norm conditions are checked.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md §7: Brouwer physical zero

1. Only F_N is differentiated. The physical error enters the map estimate as ||C0|| times a uniform 1/10^7 component bound; both row deviations are strictly below epsilon.
2. Uniform norm-continuity of K from separated smooth kernels, uniform inverse bounds, and the common summable normal-mode tails give continuity of the physical F.
3. X is a nonempty compact convex real rectangle, so continuous T:X->X has a fixed point. Exact nonzero det C0 gives F=0. The resulting mu is strictly inside (-1,1); axial symmetry gives the latitude circle.
4. Fresh execution of root_certificate_library.py and check_exported_assertions.py passed and regenerated exactly the submitted parsed core/tail JSON.

Critical errors: none. Gaps: none.

## ROOT_CERTIFICATE_PROOF.md §8: source and scope boundary

1. External special-function formulas and addition theorem are independently source-checked; standard uniqueness, Banach, and Brouwer are instantiated with the stated domains and norms.
2. The root is a scoped physical critical-circle existence result. It supplies no second obstacle, closed second wall or equal far field. No diagnostic float or historical PASS enters this verification.

Critical errors: none. Gaps: none.

## SECOND_WALL_STATEMENT.md and SECOND_WALL_PROOF.md §0: general smooth boundary

1. Tubular metric is block diagonal; Delta=partial_t²+H_t partial_t+Delta_(Sigma_t) with real smooth coefficients. Zero boundary trace kills every tangential derivative.
2. Differentiating the PDE gives U_tt=-H0 q and U_ttt=(H0²-H0'-k²)q-Delta_Sigma q. The derivative of the tangential operator on the zero trace vanishes.
3. F=U/t extends smoothly by integrating U_t along normals. On C, q=0 and c(z)=q_s(0,z)!=0 after shrinking. Re(F/c(z)) has s derivative 1 and t derivative 0.
4. The real IFT captures every possible complex zero in a unique s=psi(t,z), with psi(0,z)=psi_t(0,z)=0. Substitution leaves t²[alpha-Delta_Sigma q/(6c)]+O(t³).
5. The nonzero imaginary coefficient persists uniformly over a smaller z interval; the uniform remainder cannot cancel it for small positive t. This excludes all nearby exterior zeros, not only proposed smooth zero graphs. Reversing tau negates the phase ratio and preserves nonvanishing.

Critical errors: none. Gaps: none.

## SECOND_WALL_PROOF.md §1: spherical normal expansion

1. U_rr=-2q/a follows from the zero tangential trace. Differentiating before restriction yields U_rrr=(6/a²-k²)q-L_mu q/a².
2. The integral extension U(a+t,mu)/t=integral_0^1 U_r(a+st,mu)ds is one-sided smooth, with the stated uniform third-order remainder. No Helmholtz continuation through the obstacle is assumed.

Critical errors: none. Gaps: none.

## SECOND_WALL_PROOF.md §2: real graph and exclusion of every zero

1. For c=q'(mu0), A=Re(F/c) has A_mu=1 and A_t=0 at the critical point. The real IFT on a smooth extension or half-neighborhood gives all A=0 points as mu=psi(t).
2. psi'=0 and alpha=psi''/2 is real. The imaginary t² coefficient is -Im(L_mu q/(6a²c)).
3. Because -2mu0 is real, Im(L_mu q/c)=(1-mu0²)Im(q''/q'); |mu0|<1 prevents degeneration. This coefficient being nonzero excludes every complex zero with t>0 in a smaller product neighborhood.
4. For a C² zero graph only a second-order o(t²) expansion is needed; equality with the unique smooth real-zero graph supplies the displayed necessary condition. Axisymmetry gives azimuthal uniformity.

Critical errors: none. Gaps: none.

## SECOND_WALL_PROOF.md §3: auxiliary annular example

1. The Wronskian-normalized w_l solves the radial equation and satisfies w_l(1)=0,w_l'(1)=1.
2. The finite combination of P0,P1,P2 gives q=mu+i mu², q'(0)=1 and q''(0)=2i. The spherical theorem therefore applies exactly.
3. The field is correctly labeled auxiliary and is never substituted for coefficient-one plane-wave scattering or an equal-far-field pair.

Critical errors: none. Gaps: none.

## SECOND_WALL_PROOF.md §4: floating diagnostic context

1. Finite difference and continuation figures are explicitly diagnostic and are not assumptions of the phase certificate or local theorem.
2. The statement of what they do not certify is consistent. Verification accepts no connected branch, phase sign between samples, or physical root from these diagnostics; current exact root and phase data are independently established elsewhere in the packet.

Critical errors: none. Gaps: none.

## translation_identity/STATEMENT.md and PROOF.md §1: normalizations

1. h0=-i exp(ir)/r and h1=-exp(ir)(1+i/r)/r fix outgoing sign and the finite polynomial normalization.
2. The coefficient recurrences imply h_l'=l h_l/r-h_(l+1) and (r^-1 d/dr)^m h0=(-1)^m r^-m h_m.
3. The radial Wronskian is 1/r² for j,y and i/r² for j,h. Therefore h_m(a_j) cannot vanish at positive real a_j; no unnecessary nonzero assumption on j_m(a_j) is made.

Critical errors: none. Gaps: none.

## translation_identity/PROOF.md §2: full series derivative exchange

1. The regular power series gives |j_l(r)|<=exp(a²/6)a^l/(2l+1)!!. Factorial cancellation gives the Hankel bound exp(|Im z|+|z|)(2l-1)!!|z|^-l-1.
2. On |z-R0|<=delta with b=R0-delta>a, the factor 2l+1 cancels the double-factorial ratio, giving C(a/b)^l.
3. Cauchy bounds permit every fixed number of R derivatives. The regular radial derivative adds at most a polynomial l+1 on positive-r compact intervals, retaining summability. No uniform-in-source-degree bound is inferred.

Critical errors: none. Gaps: none.

## translation_identity/PROOF.md §3: monopole addition theorem

1. The distributional source of -i exp(i|x-c|)/|x-c| is 4pi i delta_c.
2. Projection onto Legendre P_l with sphere norm 4pi/(2l+1) gives radial source i(2l+1)delta_R and flux jump i(2l+1).
3. Regularity at zero and outgoing behavior select j_l below R and h_l above. The Wronskian makes the matched coefficient exactly (2l+1)j_l(min)h_l(max).
4. The uniformly convergent expansion and completeness of Legendre polynomials establish equality, including the center by continuity.

Critical errors: none. Gaps: none.

## translation_identity/PROOF.md §4: solid-harmonic differentiation

1. H_m(y)=|y|^mP_m(y_z/|y|) is a homogeneous harmonic polynomial. Its symmetric tensor is trace free.
2. In H_m(partial)F(y dot y), all contracted terms vanish; the remaining term proves the radial differential identity with no extra factorial.
3. Differentiating with respect to c and using H_m(c-x)=(-1)^mH_m(x-c) cancels the Rayleigh sign.
4. Only after applying Delta_c h0=-h0 is the expression restricted to c=R e_z; this justifies L_m(partial_R) without treating it as a general operator identity.

Critical errors: none. Gaps: none.

## translation_identity/PROOF.md §§5–6: coefficient projection and parity

1. Termwise application of each finite L_m is justified by §2, and division by h_m(a_j) is valid. Uniform convergence permits projection with the exact (2l+1)/2 normalization.
2. R derivatives hold a_j and the source surface amplitude fixed. Target radial derivatives replace j_l by j_l' without dividing by j_l.
3. f_m^-(x)=(-1)^m f_m^+(-x) and target parity yield (-1)^(l+m) with the common +e_z axes. The same factor holds for radial traces.

Critical errors: none. Gaps: none.

## translation_identity/PROOF.md §§7–8: finite evaluation and boundary

1. Both alternating signs in c_mj(-1)^j cancel; the displayed L0 through L4 are consistent.
2. Differentiating exp(iR)Q gives exp(iR)(iQ+Q'), so each fixed-degree entry is a finite Gaussian-rational Laurent polynomial times exp(iR).
3. The center identity L_m h0=(-1)^m h_m confirms low-order signs and agrees with all-degree derivation. Diagnostics and fixed-source-degree convergence do not alone assert a full infinite operator bound; that separate bound is supplied in the root proof.

Critical errors: none. Gaps: none.

## Accompanying root_certificate_library.py: interval linear algebra

1. point verifies exact representability of each numerical inverse entry at Q=2^1024. pdot branches correctly for the signs of point real and imaginary factors and sums raw integer products before floor/ceiling division.
2. posmatvec rounds nonnegative majorant products upwards. enclose_solution encloses Rhat(f-Ax0), sums Eabs^j d for j=0..23, and bounds the remaining terms by e^24||d||infty/(1-e). Adding that radius to each real/imaginary component is conservative.
3. make constructs the two off-diagonal parity-related blocks, f1=-exp(iR)v, f1'=-i exp(iR)v, and D=i/(9 j h). Geometry and denominator checks are in the executed path.
4. scalar_tail_certificate treats the finite HS sum exactly, appends the full rational tail, checks all positivity and perturbation conditions, and uses 64 for D0. The root main validates C0, the finite differentiated solve, and full physical Brouwer deviations.

Critical errors: none. Gaps: none.

## Accompanying dyadic_interval.py: every arithmetic primitive and special-function recurrence

1. I converts Fraction endpoints by floor/ceil; addition, negation, four-corner multiplication, reciprocal (for either sign), square and integer-isqrt formulas are outward. Q divisions in Frobenius sums recover squared physical units.
2. C products and reciprocal use rectangular enclosures and re²+im²; all divisions require a denominator interval excluding zero. abs1up is a conservative complex magnitude majorant.
3. expi uses dyadic midpoint, Taylor terms through degree 180 with exact 3^10 10^181/181! remainder, then component Lipschitz inflation by the full radius. No displayed float enters an enclosure.
4. js at x=3 uses the exact alternating series through term 120 and a symmetric first-omitted-term enclosure; the remaining magnitudes decrease. hank and hp follow the exact outgoing initial values and recurrences.
5. Legendre and first derivative interval recurrences are correct; intersections with valid real-interval bounds retain the exact function. Translation uses exact all-zero 3j factorials, finite parity support and interval square-root normalizations.

Critical errors: none. Gaps: none.

## Accompanying derivative_budget.py and phase_certificate.py

1. poly_tail implements Newton's exact identity with degree+1 values, retaining all forward differences through the polynomial degree.
2. Both w1 and w2 are exact Fractions, and retained kappa sums exclude only the degree-0 derivative contribution. All high modes use the auxiliary exciting-field norm and degree-7/11 complete sums.
3. phase_certificate independently reconstructs the matrix/inverse and checks all scalar bridge inequalities before derivative inflation. Its second-derivative recurrence and intersections are valid.
4. Both derivative-budget slack tests and the final nonzero/phase tests use exact integer endpoints. Stored JSON consists of those endpoints and the exact box metadata.

Critical errors: none. Gaps: none.

## Accompanying check_phase_exact.py, check_exported_assertions.py and raw certificate files

1. Fresh runs of both scripts passed. They check rational comparisons directly on raw integer endpoints with denominator 2^1024.
2. Fresh phase, root core, and root tail JSON each equals the supplied JSON as parsed data; timing and newline formatting are irrelevant and separately hashed.
3. The exact rational corollaries are verified uniformly on the same g0,mu0,epsilon rectangle. Saved strict finite inverse, norm, tail, determinant, Newton row bound and Brouwer deviations agree with the regenerated computation.

Critical errors: none. Gaps: none.

# External-reference checks

## Root §2 and translation proof: scalar outgoing-to-regular addition theorem

Statement: For h_l^(1) spherical waves in standard Y_lm normalization, the translation coefficient is 4pi(-i)^(l-n-q) times h_q^(1)(k|t|)Y_q,m-p(t_hat) and the triple spherical harmonic integral, summed over triangle/parity degrees; for t=-R e_z and both angular orders zero this gives the packet's T_nl.

Context: Dufva–Sarvas–Sten, equations (1)-(4),(41),(46)-(49), scalar h^(1) outgoing/j regular and exp(-i omega t). Translation t=-R e_z because source coordinate is x-R e_z. Y_l0=sqrt((2l+1)/(4pi))P_l.

Application: 4pi Gaunt times Y_p0(-e_z) gives sqrt((2n+1)(2l+1))(2p+1)(-1)^p W; parity and (-i) powers give exactly displayed T_nl, followed by j_n(3)/h_l(3).

Sources: https://www.jpier.org/ac_api/download.php?id=07121203

No critical errors or gaps.

## Root §2 and translation proof: Wigner/Gaunt identities

Statement: For s=(n+l+p)/2 and triangle/parity degrees, the all-zero 3j square is (s!)²(2s-2n)!(2s-2l)!(2s-2p)!/[(s-n)!²(s-l)!²(s-p)!²(2s+1)!]; P_nP_l=sum_p(2p+1)W P_p and integral_-1^1 P_nP_lP_p=2W.

Context: DLMF 34.3.5,34.3.19,34.3.21 use standard Legendre and spherical harmonic normalizations. Triangle and even-sum restrictions give exactly the finite p support.

Application: Squaring removes the 3j sign, and all normalization factors are explicitly retained in T_nl.

Sources: https://dlmf.nist.gov/34.3

No critical errors or gaps.

## Root §§3,5 and translation §§1–2: spherical Bessel/Hankel series and modulus

Statement: h_l^(1)(z)=exp(iz)sum_(q=0)^l i^(q-l-1)(l+q)!/[2^q q!(l-q)!] z^(-q-1); j_l(z)=sum_(p>=0)(-1)^p z^(l+2p)/[2^p p!(2l+2p+1)!!]; for real x>0, |h_l(x)|²=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)²(l-n)!] x^(-2n-2).

Context: DLMF 10.49.1,10.49.6,10.49.17–18 and 10.53.1 use spherical h^(1)=j+i y. The real positive axis is required for the positive modulus sum, and that requirement holds for all physical/tail radii.

Application: The coefficient ratios, alternating real Bessel bounds, positive denominators, fixed-r* radiation domination and exact finite Taylor/recurrence code agree with these formulas.

Sources: https://dlmf.nist.gov/10.49, https://dlmf.nist.gov/10.53

No critical errors or gaps.

## Root §5, second-wall auxiliary example and translation §1: Wronskian and derivative recurrences

Statement: W(j_l,y_l)=1/z² and W(j_l,h_l^(1))=i/z²; f_l'=l f_l/z-f_(l+1)=f_(l-1)-(l+1)f_l/z for spherical cylinder functions.

Context: Standard outgoing h^(1) and ordinary positive radial coordinate; exterior normal on the first ball is increasing r.

Application: Gives q_l=i beta_l/(9j_lh_l), including its sign, and the normalizations w_l'(1)=1 in the auxiliary example.

Sources: https://dlmf.nist.gov/10.50, https://dlmf.nist.gov/10.51

No critical errors or gaps.

## Root §1 and translation §3: plane-wave and monopole additions

Statement: exp(izr)=sum_(l>=0)(2l+1)i^l j_l(z)P_l(r) for -1<=r<=1; for real 0<=r<R, h_0(|x-Re_z|)=sum_(l>=0)(2l+1)j_l(r)h_l(R)P_l(mu).

Context: 10.60.7 is the standard plane-wave expansion; 10.60.1–2 with u=R,v=r and w²=R²+r²-2Rrmu give the monopole identity under r<R.

Application: The exact incident amplitude is one, upper-ball trace gains exp(iR), and h0=sin(w)/w-i cos(w)/w fixes all phases. The packet additionally proves the monopole identity distributionally.

Sources: https://dlmf.nist.gov/10.60

No critical errors or gaps.

## Root §1: physical outgoing exterior Dirichlet uniqueness

Statement: For k>0 and a bounded Lipschitz open obstacle with connected Lipschitz exterior, the outgoing exterior Helmholtz Dirichlet problem has a unique solution in the appropriate local H1 class; hence smooth solutions with identical trace coincide.

Context: Chandler-Wilde et al., Acta Numerica 2012, §2.1, (2.9),(2.12), Lemmas 2.7–2.8, Corollary 2.9, Theorem 2.12. Connected exterior is imposed; obstacle components need not be connected. Browser retrieval errors were recovered by permitted direct primary-literature download.

Application: Two separated analytic balls satisfy the geometry; the reconstructed scattered part satisfies Helmholtz and Sommerfeld, so uniqueness identifies it with the genuine physical solution.

Sources: https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf

No critical errors or gaps.

## Root §§4,7 and second-wall theorem: standard functional/real-analysis ingredients

Statement: If ||A0^-1(A-A0)||<1 on a Banach space, A is invertible with ||A^-1||<=||A0^-1||/(1-||A0^-1(A-A0)||). Every continuous self-map of a nonempty compact convex subset of Euclidean space has a fixed point. If a smooth real function has nonzero derivative in one real variable at a zero, its nearby zeros form a unique smooth graph over the other variables.

Context: Brouwer acts on the real two-dimensional closed rectangle. The perturbation acts on the full two-block ell2 space. IFT acts on Re(F/c), not a complex one-variable equation, and a smooth one-sided extension suffices.

Application: All exact quantitative smallness, nonsingularity, continuity, compactness/convexity and nonzero real-derivative hypotheses are present. No complex IFT is misapplied.

Sources: Standard theorem; actual retrieval evidence retained

No critical errors or gaps.

## Phase Section 3: independent Legendre first and second derivative bounds

Statement: For standard Legendre polynomials normalized by P_n(1)=1, the global real-interval bounds are |P_n'|<=n(n+1)/2 and |P_n''|<=(n-1)n(n+1)(n+2)/8.

Context: Page 1 defines the polynomials as orthogonal with unit weight on (-1,1), normalized by P_n(1)=1; the quoted derivative bounds range over -1<=x<=1.

Application: Exactly matches unnormalized P_l used inside phi_l=sqrt(2l+1)P_l; the orthonormal factor is subsequently included explicitly in every functional norm.

Sources: https://arxiv.org/pdf/1802.03948

No critical errors or gaps.


