# Detailed independent verification

PROVED within the stated bounded scope. Sequential verification of the full proof and denominator-isolation appendix found no critical errors or gaps. The harmonic reduction, finite-jet separation (including antipodal pairs and the order-minus-one endpoint), off-polar exclusion, polar polynomial classification, Laplacian recurrence, and all three implications of Theorem 1 are valid. The appendix establishes all required nonvanishing denominators, and the Bessel asymptotics verify the multiplier hypotheses for the specified reduced transfer. Section 7's matched-load obstruction follows for every nonzero finite jet at the stated centers and every smooth correction. No unsupported implication remains within this scope. No actual aperture-moment limit, moving-wall bridge, or solution of the original physical problem is established.

## statement_checks

### 1. Input hypotheses and verification boundary

**status:** checked

**hypotheses:** ["Real spherical multiplier; a_l eventually nonzero; 0<rho<1; adjacent ratios have the specified positive limits.", "Independent real a,b; Y=(a+i b)·theta; q_± are its only zeros.", "mu is a complex finite-supported distribution of arbitrary finite order; z is complex smooth.", "Source-position evaluation derivatives have positive sign; Delta is dual to the same Laplace-Beltrami operator.", "Application is to the stated reduced regular transfer and conditional matched-load phase equation, not an aperture limit or original sound-soft uniqueness."]

**reasoning:** The proof is usable markdown. The frozen abstract statement and requested section 7/appendix application are the entire audit target. No additional geometric, antipodal, low-degree nonvanishing, or physical limit hypotheses may be imported.

**critical_errors:** []

**gaps:** []

### 2. Section 1, (1.1)–(1.3)

**status:** checked

**reasoning:** For every r with rho<r<1, the second ratio limit implies |a_{l+1}|<=r|a_l| on a tail, hence |a_l|<=C_r r^l. Every fixed derivative of P_l on [-1,1] grows at most polynomially in l (endpoint derivative formula also appears in (3.4)); derivatives of its spherical composition do likewise. The smooth zonal series converges with all fixed derivatives. Finite initial zeros do not affect this.

**critical_errors:** []

**gaps:** []

### 3. Section 1, (1.4)–(1.7)

**status:** checked

**reasoning:** a·theta=b·theta=0 on S^2 gives exactly the two normalized cross-product directions. At those points a,b are tangent. The real kernel makes Im(conj(Y)Tmu)=uTmu_I-vTmu_R. Positive source-position derivative convention is consistent with later formulas. Distributions supported on finitely many points are finite jets by the standard finite-support structure result.

**critical_errors:** []

**gaps:** []

### 4. Section 2, (2.1)–(2.2)

**status:** checked

**reasoning:** Smooth multiplication and differentiation preserve finite support and reality. Distributional divergence satisfies <div V,psi>=-<V,grad psi>, so the minus sign in W gives exactly (2.2).

**critical_errors:** []

**gaps:** []

### 5. Section 2, (2.5)–(2.6)

**status:** checked

**reasoning:** For homogeneous harmonic H_l, a·grad_R3 H_l=grad_S u·grad_S psi_l+l u psi_l. It is harmonic of degree l-1. Since Delta_R3(|x|^2 a·grad H_l)=2(2l+1)a·grad H_l, subtraction with coefficient 1/(2l+1) gives the degree l+1 harmonic component. The two projected formulas and their weighted sum yield A_l and B_l exactly.

**critical_errors:** []

**gaps:** []

### 6. Section 2, (2.4), (2.7)

**status:** checked

**reasoning:** Pair R_Tmu with a real degree-l harmonic and move the smooth real symmetric T kernel to u psi_l and v psi_l; (2.6) yields A_l<F,psi_l>+B_l<W,psi_l>. A constant test function has zero gradient and u,v have degree 1, giving the degree-zero formula and Pi_0 W=0. F=W=0 therefore suffices at every degree even if some a_l vanish.

**critical_errors:** []

**gaps:** []

### 7. Section 2, (2.8)–(2.9)

**status:** checked

**reasoning:** Divide A_l and lB_l by a_l on the nonzero tail and use the two limits: c=(rho^-1+rho)/2>0 and d=(rho^-1-rho)/2>0. Adjacent-degree multiplication bounds the normalized smooth-source block by bounded adjacent ratios times the rapidly decaying smooth harmonic blocks. No inverse of T on arbitrary smooth data is assumed.

**critical_errors:** []

**gaps:** []

### 8. Lemma 2, Section 3.1, (3.2)–(3.4)

**status:** checked

**reasoning:** The addition kernel has C_l=(2l+1)/(4pi). For each fixed Taylor degree, P_l^(r)(1)/r! is asymptotic to l^(2r)/(2^r(r!)^2). Multiplying the scaled normal-coordinate inner-product expansion gives (-1)^r|x-y|^(2r)/(4^r(r!)^2). Higher corrections vanish coefficientwise and only finitely many r matter for each derivative. This proves exactly the finite-jet convergence needed; no uniform convergence at growing derivative order is used.

**critical_errors:** []

**gaps:** []

### 9. Lemma 2, Section 3.1, (3.5) and mixed pairing

**status:** checked

**reasoning:** Pair the differentiated reproducing kernel against the two copies of a real jet. Its degree-N symbol yields the angular average P_N(i omega)P_N(-i omega)=|P_N(i omega)|^2. A homogeneous real polynomial vanishing on all unit directions vanishes identically by radial scaling, so the limit is positive. Degrees N and N+1 have total odd degree, giving zero angular average for their cross term. Lower terms gain at least one inverse power of l after scaling.

**critical_errors:** []

**gaps:** []

### 10. Lemma 2, Section 3.2, (3.6)–(3.7)

**status:** checked

**reasoning:** Away from both the diagonal and antidiagonal, theta=arccos(x·y) is smooth with sin(theta) bounded below. Differentiating the exact integral D times produces finitely many terms bounded by C_D l^D |cos(theta)+i sin(theta)cos(phi)|^(l-D). Near phi=0,pi the squared modulus is at most 1-c dist(phi,{0,pi})^2; away from the endpoints it is uniformly smaller than 1. Integration is O(l^-1/2), and the reproducing prefactor gives O(l^(D+1/2)). This includes all coordinate derivatives used in pairings.

**critical_errors:** []

**gaps:** []

### 11. Lemma 2, Section 3.3, (3.8)–(3.9)

**status:** checked

**reasoning:** Set n=max(ord F,ord W-1). The normalized F symbol has weight c; the normalized W symbol has weight d because lB_l/a_l -> d. The only equal-size mixed top symbols have degrees n and n+1, so their cross limit is zero. Diagonal squared limits add positively; off-diagonal terms lose l^-1/2, including the compensating l^-1 and l^-2 from mixed/W,W coefficients. Finite lower jets vanish after normalization. No convergence rate stronger than the ratio limits is needed.

**critical_errors:** []

**gaps:** []

### 12. Lemma 2, Section 3.3, n=-1 endpoint

**status:** checked

**reasoning:** n=-1 occurs only for F=0 and nonzero atomic W. The positive normalized squared limit is d^2 times the sum of squared weights; the original squared norm is asymptotic to a positive constant times C_l l^-2, hence l^-1. This contradicts decay faster than every power just as the cases n>=0 do.

**critical_errors:** []

**gaps:** []

### 13. Lemma 2, Section 3.4, (3.10)

**status:** checked

**reasoning:** Pushforward by antipodal reflection acts on every degree-l harmonic by (-1)^l, including derivatives. Represent each pair at one point using F_q±iota_*F_-q and W_q±iota_*W_-q. Different representatives are nonantipodal. Apply the preceding argument on even and odd subsequences, recomputing n for each combined pair of distributions. Both combined distributions vanish; adding/subtracting gives F=W=0. No antipodal-separation hypothesis is introduced.

**critical_errors:** []

**gaps:** []

### 14. Section 4, (4.1)–(4.2)

**status:** checked

**reasoning:** Where u is nonzero, smooth division gives real lambda=mu_R/u and F=0 forces mu_I=v lambda. Where v is nonzero the equivalent division works. Substitution in W gives div((u grad v-v grad u)lambda), and the vector identity gives X=(a×b)×theta. This vanishes precisely at the two zeros of Y.

**critical_errors:** []

**gaps:** []

### 15. Section 4, (4.3) and support exclusion

**status:** checked

**reasoning:** The divergence of a point jet with top polynomial P_N has top polynomial -X(q)·xi P_N under positive evaluation derivatives; any density/coordinate and derivative-of-X contributions have lower order. A nonzero linear polynomial times nonzero P_N cannot vanish. Local tests isolate the finite support points. Thus every off-polar component of mu vanishes when F=W=0, without rotational symmetry assumptions on an external domain.

**critical_errors:** []

**gaps:** []

### 16. Section 5, (5.1)–(5.3)

**status:** checked

**reasoning:** The orthographic chart is smooth at either pole, with coordinate tangent basis e_1,e_2. Writing the rows of A as the components of a,b makes A invertible. Substituting (u,v)=A(x,y) and (mu_R,mu_I)=A(nu_R,nu_I) multiplies both skew combinations defining F and W by det A, with no orthogonality assumption on a,b. Every real point jet has a unique real polynomial in the positive evaluation derivatives.

**critical_errors:** []

**gaps:** []

### 17. Section 5, (5.4)–(5.7)

**status:** checked

**reasoning:** Leibniz gives xP(D)delta=P_xi(D)delta, yP(D)delta=P_eta(D)delta, hence F=0 iff Q_xi-P_eta=0. The inverse metric is delta_ij-x_i x_j, giving (5.5). The quadratic-gradient terms combine exactly into <-x nu_I+y nu_R,x phi_x+y phi_y>=0. Pairing the remaining jets against phi_x and phi_y multiplies Q and P by xi and eta, giving xi Q-eta P=0 with the printed positive signs.

**critical_errors:** []

**gaps:** []

### 18. Section 5, (5.8)–(5.10)

**status:** checked

**reasoning:** Coprimeness of xi,eta implies P=xi H,Q=eta H. Substitution in the first equation leaves eta H_xi-xi H_eta=0. In independent polynomial coordinates zeta=xi+i eta, bar-zeta=xi-i eta, the generator has eigenvalue i(k-j) on zeta^j bar-zeta^k, so its kernel is exactly R[xi^2+eta^2]. Returning by A gives precisely J_m=(D_a+iD_b)(D_x^2+D_y^2)^m delta_q and no atomic term.

**critical_errors:** []

**gaps:** []

### 19. Section 5, (5.11)–(5.13)

**status:** checked

**reasoning:** The orthographic Laplacian is (delta_ij-x_i x_j)partial_ij-2x_i partial_i. On a degree-N evaluation jet, dual Euler action multiplies by N and the summed quadratic derivative term multiplies by N(N-1). With N=2m+1 this yields Delta J_m=J_{m+1}-N(N+1)J_m, exactly. Iteration gives the displayed monic products, whose triangular degrees span all real polynomials. Thus the coordinate kernel equals p(Delta)eta_q, including arbitrary finite orders.

**critical_errors:** []

**gaps:** []

### 20. Section 6, completion of Theorem 1

**status:** checked

**reasoning:** A smooth correction gives rapid normalized blocks by section 2; Lemma 2 forces F=W=0; sections 4 and 5 give the claimed two-pole classification. Conversely the classification has F=W=0 and all harmonic blocks of R_Tmu vanish, including l=0 and the exceptional multiplier degrees. Taking z=0 gives the remaining implication. Completeness of spherical harmonics applies to the resulting smooth field.

**critical_errors:** []

**gaps:** []

### 21. Section 6, (6.1) and nonzero countertest

**status:** checked

**reasoning:** The source derivative of K(theta·q) in tangent a is +(a·theta)K'(theta·q), and likewise for b. The field is Y times a real scalar and is in the exact phase kernel. Evaluation of eta_q on a·theta is |a|^2+i a·b, so eta_q is nonzero. If Teta_q=0, eventual nonvanishing a_l forces eta_q to be a finite harmonic sum, hence smooth and therefore zero when supported at one point: a contradiction. The alternate Legendre-coefficient argument agrees.

**critical_errors:** []

**gaps:** []

### 22. Section 6, (6.2) and order consequences

**status:** checked

**reasoning:** At a pole, (a+i b)·q=0, so grad Y·grad t=-tY, Delta Y=-2Y, Delta t=-2t and |grad t|^2=1-t^2. The product rule gives (6.2). Commutation of T with Delta gives direct sufficiency. The highest nonzero J_m has nonzero order 2m+1, so there are no atoms or genuine order-two exceptions and first-order coefficients must be the same real multiple of a,b. The recurrence fixes conversion of each specified basis element/polynomial; the arbitrary lower polynomial coefficients in (1.8) remain free. Nothing in the theorem determines those coefficients solely from the principal jet.

**critical_errors:** []

**gaps:** []

### 23. Section 7, (7.1), denominator dependency

**status:** checked_against_later_appendix

**reasoning:** The specified regular reduced transfer is real and has a_1=0. Its denominators for l!=1 require verification. The proof supplies a complete denominator-isolation appendix, audited below; the unspecified parent pole theorem is therefore not an unresolved external dependency for the stated application. No identification with an unprovided physical operator is inferred.

**critical_errors:** []

**gaps:** []

### 24. Section 7, (7.2) and (1.2)

**status:** checked

**reasoning:** Write j_l(x)=x^l/(2l+1)!! times S_l(x), where the k-th summand is (-x^2/2)^k/[k! product_{s=1}^k(2l+2s+1)]. The k=1 term is exactly the displayed correction. With t_l=x^2/[2(2l+3)], the absolute tail k>=2 is at most exp(t_l)-1-t_l=O(l^-2). Thus S_l(x)->1, a_l=rho^l S_l(alpha)/S_l(beta), and a_{l±1}/a_l tend to rho^{±1}, with eventual nonvanishing and rho=alpha/beta in (0,1).

**critical_errors:** []

**gaps:** []

### 25. Section 7, (7.3)–(7.4)

**status:** checked

**reasoning:** If a,b were dependent, all Y values would lie on one real line in C, so Im(conj(g_1)g_2) would vanish. The determinant hypothesis therefore ensures independence when deriving Y from those values. Each g_i nonzero places the finite support away from q_±. The contrapositive of Theorem 1 excludes a zero phase residual for every nonzero such mu and every smooth z. z=hY with real smooth h is a valid specialization. Nonantipodality is not needed; the stronger load condition itself would exclude antipodal centers for a degree-one field.

**critical_errors:** []

**gaps:** []

### 26. Section 7 scope paragraphs and Section 8 dependency record

**status:** checked

**reasoning:** The only original-window conclusion asserted is the conditional phase implication for a nonzero finite-jet limit and the stipulated degree-one field. No existence, normalization, or nonvanishing of an aperture moment limit, moving-wall error estimate, or complete sound-soft conclusion is claimed. The direct polar example is confined to zeros of Y and does not refute the off-zero application. The abstract proof uses explicit local derivations; the appendix resolves the reduced-transfer denominator dependency.

**critical_errors:** []

**gaps:** []

### 27. Denominator-isolation appendix, j_1 roots and recurrence (2.1)

**status:** checked

**reasoning:** j_1(z)=(sin z-z cos z)/z^2. Positive roots solve tan z=z and have cos z!=0. The first two lie in (pi,3pi/2) and (2pi,5pi/2), from monotonicity of tan z-z on its positive branches and signs on other intervals. At a root, j_0(z)=cos z and j_1'(z)=j_0(z)!=0. The recurrence gives j_2(beta)=-cos beta, j_3(beta)=-5 cos beta/beta, and j_4(beta)=cos beta(1-35/beta^2)>0, since cos beta>0 and beta>2pi>6.

**critical_errors:** []

**gaps:** []

### 28. Denominator-isolation appendix, radial operator and min–max

**status:** checked

**reasoning:** For l>=0 the forms Q_l[w]=integral_0^1(|w'|^2+l(l+1)|w|^2/r^2)dr have common domain H_0^1(0,1), because the one-dimensional Hardy inequality bounds the potential integral by 4||w'||_2^2. The regular solutions of the radial eigen-equation are w=r j_l(sqrt(lambda)r); the other solutions fail H_0^1 at zero. Dirichlet data at r=1 identify eigenvalues with squared positive j_l zeros. The compact embedding gives discrete spectrum. For m>l, Q_m>=Q_l+[m(m+1)-l(l+1)]||w||_2^2 because r^-2>=1; min–max gives strict fixed-index monotonicity. The positive zeros are simple by uniqueness for the nonsingular ODE at any positive radius.

**critical_errors:** []

**gaps:** []

### 29. Denominator-isolation appendix, j_4 sign and all degrees at beta

**status:** checked

**reasoning:** Fixed-index monotonicity puts the second j_4 zero above beta, the second j_1 zero. Hence at most one j_4 zero could lie below beta. Its positivity near zero and at beta, together with simple zeros, excludes exactly one such zero; no root is at beta because its value is positive. Thus the first j_4 zero exceeds beta and so do the first zeros of all l>=4. Explicit nonzero values cover l=0,2,3. Only l=1 resonates.

**critical_errors:** []

**gaps:** []

### 30. Denominator-isolation appendix, common interval I and alpha

**status:** checked

**reasoning:** The strict gap between beta and the first j_4 zero controls all l>=4 simultaneously in a neighborhood of beta. Continuity covers the finitely many degrees 0,2,3. j_1'(beta)!=0 gives a neighborhood with nonvanishing derivative and unique root. Rescaling by the nonzero wavenumber implicit in R_*=beta/k gives I. The first zeros for every l>=2 exceed alpha by fixed-index monotonicity, and j_0(alpha)=cos alpha!=0. Thus all denominator and numerator assertions needed by (7.1) hold.

**critical_errors:** []

**gaps:** []

### 31. Global hypothesis-use audit

**status:** checked

**reasoning:** Finiteness of support and finite order enter the polynomial symbol estimates and local algebra. Reality and the source derivative convention are used throughout. Eventual nonzero multipliers allow tail normalization; the ratios with 0<rho<1 provide smoothing and nonzero c,d. Independence of a,b isolates the two poles and makes A invertible. Smoothness of z yields rapid blocks. The backward ratio limit is redundant because it follows from the forward limit on the shifted nonzero tail; this is harmless redundancy. Finite initial zeros and antipodal support are explicitly handled. The matched-load determinant is stronger than needed once a,b independence and off-zero support are known, also harmless.

**critical_errors:** []

**gaps:** []

## reference_checks

### 1. Reference inventory

**status:** checked

**referenced_statement:** The abstract theorem cites no external paper. The named parent pole theorem is supplemented by the supplied denominator-isolation appendix. Standard Hardy and min–max imports are verified below, using arXiv theorem search first.

**context_expansion:** No unprovided parent theorem, physical bridge, author summary, or formalization is accepted as mathematical authority.

**critical_errors:** []

**gaps:** []

### 2. Denominator appendix: Hardy inequality

**status:** checked

**referenced_statement:** For every u in H_0^1(0,1), integral_0^1 |u(r)|^2/r^2 dr <= 4 integral_0^1 |u'(r)|^2 dr.

**arxiv_match_found:** False

**web_match_found:** True

**arxiv_results_assessment:** 1904.07010 Theorem 3.1 is a Heisenberg Sobolev inequality; 1507.07786 Lemma 2.5 has an interior singularity and weighted spaces, not the asserted endpoint domain; math/0302137 Lemma 2.1 concerns D^{1,2}(R^N), not H_0^1(0,1). None is accepted as the stated theorem.

**source:** https://link.springer.com/article/10.1007/s00041-024-10070-6

**source_location:** Gupta, One-Dimensional Discrete Hardy and Rellich Inequalities on Integers (2024), introduction equation (1.1).

**context_expansion:** Use only its continuous half-line inequality for C_c^infinity(0,infinity), not its discrete or higher-derivative inequalities. Extend C_c^infinity(0,1) by zero, then pass to H_0^1(0,1) by density; the estimate makes u_n/r Cauchy in L^2 and identifies the limit with u/r.

**application_check:** This proves the inverse-square form term is finite and bounded by the H_0^1 derivative norm for each finite l, establishing a common closed form domain. The same inequality follows directly by integration by parts and Cauchy–Schwarz on compactly supported smooth functions.

**critical_errors:** []

**gaps:** []

### 3. Denominator appendix: min–max principle

**status:** checked

**referenced_statement:** Closed, densely defined, lower semibounded symmetric forms on a common compactly embedded domain satisfying q_2>=q_1+c||.||^2 have ordered eigenvalues lambda_n(q_2)>=lambda_n(q_1)+c.

**arxiv_match_found:** True

**web_match_found:** True

**source:** https://arxiv.org/pdf/1307.0074

**source_location:** Behrndt, Exner, Lotoreichik, Theorem 2.3(i), with Definitions 2.1–2.2.

**context_expansion:** Form ordering includes domain inclusion and a quadratic-form inequality. Eigenvalues are counted increasingly with multiplicity below essential spectrum; empty essential spectrum has threshold +infinity. Here equal H_0^1 domains and compact embedding meet these requirements. Apply the theorem to Q_l+c||.||^2 <= Q_m, with c=m(m+1)-l(l+1)>0.

**application_check:** The norm shift translates all eigenvalues by c. Since r^-2>=1 on (0,1), the asserted form comparison holds. This proves strict fixed-index growth of the squared radial zeros and hence of the positive zeros. No unrelated Lipschitz-partition hypotheses from later parts of the paper are imported.

**critical_errors:** []

**gaps:** []

### 4. Sections 7 and appendix: spherical Bessel identities

**status:** checked

**referenced_statement:** The standard spherical j_l fixed-argument power series, j_0/j_1 trigonometric formulas, and recurrence/derivative identities used in (7.2) and appendix (2.1).

**reference_type:** Standard identities; no external-paper citation in input.

**arxiv_match_found:** None

**web_match_found:** True

**sources:** ["https://dlmf.nist.gov/10.53.E1", "https://dlmf.nist.gov/10.49.E3", "https://dlmf.nist.gov/10.51.E1", "https://dlmf.nist.gov/10.51.E2"]

**context_expansion:** DLMF uses the same unmodified spherical Bessel j_n of first kind, with integer n; its double factorial series factors into the supplied normalized product. It is not the cylindrical J_n, modified i_n, or singular y_n.

**application_check:** The source identities match exactly. The O(l^-2) tail, root intervals, recurrence substitutions, ratio limits and all-degree denominator isolation were separately derived in the ordered statement checks.

**critical_errors:** []

**gaps:** []

### 5. Sections 2–3: harmonic identities

**status:** checked

**referenced_statement:** Adjacent-degree product decomposition, Legendre endpoint derivative formula, and Laplace integral representation.

**reference_type:** Elementary identities with supplied or directly reconstructible derivations; no external-paper citation.

**context_expansion:** The addition-kernel normalization uses area 4pi. The Laplace integral identity follows by integrating its geometric-series generating function, yielding (1-2xt+t^2)^(-1/2), whose coefficients are P_l(x). Thus the kernel estimate imports no unverified asymptotic theorem.

**critical_errors:** []

**gaps:** []

## Editorial clarification and retrieval records

See evidence/events.jsonl for supplemental review adjudication and raw arXiv retrieval responses. The rejected Hardy retrieval candidates in failed_checks.jsonl are retrieval mismatches, explicitly not proof errors.
