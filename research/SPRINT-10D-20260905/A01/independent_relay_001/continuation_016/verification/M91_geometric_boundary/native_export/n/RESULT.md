# C016 scoped proof verification

Terminal verdict: **PROVED**, scoped only to Parts 1–3 of this packet.

Run: `20260910T101454Z_0a1dce9c3f6f`. `RH_MODE=AUDIT_RH`.

The original fixed-incidence inverse-obstacle alternatives remain **UNRESOLVED**. This artifact records fresh proof checking; it does not edit or promote canonical project claims.

## Theorem statements and hypotheses

1. Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.
2. Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.
3. Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14.

Part 1 retains real k, a smooth one-sided hypersurface patch, a complex smooth-up-to-boundary Helmholtz solution with zero trace, and a nonzero germ on the adjoining solution side. Part 2 retains fixed k>0 and d, coefficient-one incidence, bounded open obstacles with smooth one-sided boundaries, connected individual exteriors, physical outgoing sound-soft fields, and equality of their complete complex far fields. Exposure to E and transverse normals are required only for the corresponding local conclusions. Part 3 retains the physical ball, fixed k and d, positive radius, and the stated range of ka.

## Proof checks in supplied textual order

### 1. boundary_finite_order §1: Nonzero component, locality, and harmonic lifting

- Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.
- For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.
- The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.
- Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step.

No critical error or gap detected.

### 2. boundary_finite_order §2: Actual boundary normal coordinates

- At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.
- partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.
- The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.
- Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly.

No critical error or gap detected.

### 3. boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients

- Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.
- Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.
- With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.
- The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.
- The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall.

No critical error or gap detected.

### 4. boundary_finite_order §4: Frequency quantities and positivity

- For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.
- Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.
- If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.
- If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.
- Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta.

No critical error or gap detected.

### 5. boundary_finite_order §4.1: Differentiating the height

- T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.
- The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).
- On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.
- These derivative identities hold a.e.; H is locally absolutely continuous on (0,R].

No critical error or gap detected.

### 6. boundary_finite_order §4.2: Euclidean Rellich identity

- Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.
- The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.
- Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.
- On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.
- Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero.

No critical error or gap detected.

### 7. boundary_finite_order §4.3: Finite frequency and polynomial lower bound

- Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.
- Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.
- N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.
- Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).
- Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii.

No critical error or gap detected.

### 8. boundary_finite_order §5: Contradiction with all boundary jets zero

- Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.
- A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.
- Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).
- Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.
- This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate.

No critical error or gap detected.

### 9. boundary_finite_order §6: Source interface

- The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.
- Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.
- Historical statements that another role read sources are provenance only; this audit checks the public source directly.

No critical error or gap detected.

### 10. boundary_finite_order §7: Limitations and examples

- Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.
- For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.
- No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1.

No critical error or gap detected.

### 11. transverse_intersection §1: Local equality and one-sided jets

- The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.
- Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.
- At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.
- Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle.

No critical error or gap detected.

### 12. transverse_intersection §2: Finite nonzero leading term

- Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.
- The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.
- Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.
- For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.
- A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2.

No critical error or gap detected.

### 13. transverse_intersection §3: Polynomial reflection and denominator bound

- Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.
- Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.
- At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.
- Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.
- Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2.

No critical error or gap detected.

### 14. transverse_intersection §4, first paragraph: Connected-set angle constancy

- Continuous outward normals make theta/pi continuous on the exposed transverse locus T.
- The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.
- Thus every connected subset of T, including every connected exposed transverse arc, has constant angle.

No critical error or gap detected.

### 15. transverse_intersection §4: Fixed-field uniform degree and closedness

- At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.
- The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.
- Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.
- For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.
- Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact.

No critical error or gap detected.

### 16. transverse_intersection §4: Relative openness, manifold structure, and finite circles

- Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.
- Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.
- Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.
- Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.
- Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.
- This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected.

No critical error or gap detected.

### 17. transverse_intersection §5: Scope and continued original-target limitation

- The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.
- The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.
- The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.
- Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus.

No critical error or gap detected.

### 18. sphere_normal_zero §1: Scoped physical lower bound

- The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.
- The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem.

No critical error or gap detected.

### 19. sphere_normal_zero §2: Physical solution and exact normalization

- Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.
- Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.
- For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.
- Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.
- Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.
- Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem.

No critical error or gap detected.

### 20. sphere_normal_zero §3: Full positive Hankel modulus identity

- The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.
- An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.
- Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.
- The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!.

No critical error or gap detected.

### 21. sphere_normal_zero §3: All-mode convergence and tail bound

- The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.
- The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.
- For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.
- The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.
- No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate.

No critical error or gap detected.

### 22. sphere_normal_zero §4: Two modes and strict lower bound

- The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.
- Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.
- The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.
- The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.
- Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.
- Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14.

No critical error or gap detected.

### 23. sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics

- The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.
- The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.
- A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.
- The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests.

No critical error or gap detected.

### 24. sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations

- For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.
- A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.
- The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.
- Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.
- Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks.

No critical error or gap detected.

## Dependencies and public-source instantiations

- **boundary_finite_order §6 / Kenig–Zhao §3.** For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio. Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports. Sources: [source 1](https://arxiv.org/pdf/2102.07281v1)

  Retrieval: Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.

- **transverse_intersection §1 / Rellich and outgoing asymptotics.** For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2). Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E. Sources: [source 1](https://arxiv.org/pdf/1209.0982)

  Retrieval: Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.

- **transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity.** A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary. Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption. Sources: [source 1](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)

  Retrieval: Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.

- **sphere_normal_zero §3 / positive all-degree modulus identity.** For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2). The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound. Sources: [source 1](https://dlmf.nist.gov/10.49#E17)

  Retrieval: Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.

- **sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization.** The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x). These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention. Sources: [source 1](https://dlmf.nist.gov/10.60#E7), [source 2](https://dlmf.nist.gov/10.50#E1), [source 3](https://dlmf.nist.gov/10.49#E1), [source 4](https://dlmf.nist.gov/10.49#E6)

  Retrieval: Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.

## Scope limitations and first open arrow

No unsupported implication was found inside the three scoped proofs. Their constants and degree bounds are solution-dependent, and they give no uniform bound across varying obstacles or a full data fiber. The reflected PDE is not Euclidean continuation through an arbitrary physical wall. Rational constant-angle configurations, tangencies, disjoint or nested walls, and nonexposed contacts are not ruled out. The ball theorem does not assert absence of zeros at arbitrary ka. No historical Newton result, model consensus, or formalization status was used as theorem evidence.

Exactly one first open arrow for the original target is recorded:

> The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.

This arrow is unproved. No exact distinct equal-far-field pair is constructed.

## Reproduction and execution provenance

Read `statement_checks.json` in array order and `reference_checks.json` for exact hypotheses and source matching. They snapshot the corresponding persistent memory channels. Read `ball_audit/BALL_AUDIT.md` for the independent all-degree coefficient derivation. Reproduce the exact arithmetic with the installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'
```

The retained raw log prints `EXACT_RATIONAL_CHECK_PASS` and the exact positive fraction `391812880563/1117994437000000`. Its finite l<=100 recurrence checks are supplementary; the arbitrary-degree result follows from the checked analytic identity. No installation, runtime replacement, branch/control edit, B operation, publication, merger, or Goal-status change was performed.

The mathematical helper roles were explicitly requested as `gpt-6-astra / ultra`. Effective backend identity remains unverified. Historical search scripts, historical source-reading activity, and previous verifier results were not read or relied upon. No Lean build or axiom audit was run or claimed here.

The frozen run input is `prompt.md`, SHA-256 `9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c`. `verification.json` is the machine-readable output; `CHECKSUMS.sha256` covers the final local evidence artifacts and input. Runtime `log.md` is intentionally excluded because it may continue changing as the run finishes.

