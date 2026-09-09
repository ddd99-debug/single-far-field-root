# Independent complete verification

Run_id: 20260909T024016Z_5848a3131db8

Terminal verdict: PROVED

Native JSON verdict: correct

RH_MODE: AUDIT_RH

Model policy: gpt-6-astra / ultra. Both delegated mathematical audits explicitly requested this exact pair.

## Theorem and hypotheses

Let a<b be the first two positive zeros of spherical j_1. At frequency one use entire power-series interpretations:
U_0=(x+i y)j_1(sqrt(x^2+y^2+z^2))/sqrt(x^2+y^2+z^2);
V_n=(x+i y)I_1(n sqrt(x^2+y^2))/sqrt(x^2+y^2) cos(sqrt(1+n^2)z), n>=1;
U_epsilon=U_0+sum epsilon^n V_n.
I_1(w)=sum_(m>=0)(w/2)^(2m+1)/(m!(m+1)!).
There is epsilon_0>0 such that:
1. Joint analytic local family on a fixed neighborhood containing both base spheres, Helmholtz; all Eulerian coefficients globally entire on C3.
2. For small real signed epsilon, two positive strictly nested real analytic radial zero graphs, analytic past both poles, smooth one-sided star-shaped balls with connected exteriors; nontrivial annular field with two independent real components and analytic pullbacks in every fixed C^m norm.
3. For 0<epsilon<epsilon_0, L=-log epsilon, smooth continuation in real cylinder rho<L, and U_epsilon(x,0,0)>=exp(-3)/(8pi sqrt(L))(L-x)^(-1/2)-C_L near L. No global smooth Helmholtz extension agrees on annulus.
4. All outgoing Cauchy coefficients and Taylor jets vanish; no alternative globally entire incident plus outgoing exterior field representation for positive epsilon.
5. For R>0 and fixed integer m>=0, lim ||V_n||_(C^m(closed B_R))^(1/n)=e^R, exact parameter radius e^-R and zero common globally entire radius.
Auxiliary countertest only: first tangent V_1 is not canonical W_p-U_0; not the original coefficient-one-plane physical pair, uniqueness result, or epsilon=1 assertion. No claim for every negative/complex nonzero epsilon. Complete submitted eight-section proof is the sole mathematical input; no prior verdict is a premise.

## Verification boundary

The submitted five-item statement and all eight proof sections were checked in textual order. The native input is preserved in prompt.md. The mathematical authority for this verdict is the submitted proof and the exact deductions below. Only the directly cited FC4 comparison was read from retained local material; no previous verifier verdict or canonical-route history was used as a premise. The section about canonical velocities is treated as contextual scope information, not a result about the unspecified canonical family.

The acceptance applies to the explicit auxiliary family only. It does not solve or refute the original fixed-plane problem, determine the canonical higher jets, or supply a family at epsilon=1. Negative and complex parameters are covered by the failure of Taylor-series convergence in the global topology, but individual noncontinuation was proved only for small positive parameters.

## Sequential checks

### Section 1: statement and entire quotient definitions

1. For q=x^2+y^2 the bracket is sum_{m>=0} n^(2m+1) q^m / [2^(2m+1)m!(m+1)!], whose radius is infinite. Its q=0 value is n/2, including nonzero complex points of the null cylinder.

2. Multiplying this entire function by x+i y and cos(sqrt(1+n^2) z) preserves entire holomorphy on C^3. The Eulerian coefficient is V_n and the n-th derivative is n! V_n.

3. The statement fixes frequency one, small signed real parameters for boundary assertions, and positive parameters only for individual nonextension. No target quantifier is silently strengthened.

Critical errors: none. Gaps: none.

### Section 2: integral representation (2.1)

1. At real rho>0, u=phi+v yields exp(i phi); the Fourier coefficient of exp(n rho cos v) at mode -1 is I_1(n rho). Expand exp((n rho/2)e^{iv}) exp((n rho/2)e^{-iv}); surviving powers give exactly the supplied I_1 series.

2. The compact angular integral defines an entire function. Equality on an open real set of a totally real R^3 implies equality of the entire extensions (apply one-variable identity theorem successively on a small real box). Thus equality holds on the axis and complex null cylinder.

3. After splitting the cosine, exponent vectors have bilinear square n^2(cos^2 u+sin^2 u)-lambda_n^2=-1. Differentiation under the compact integral proves the Helmholtz equation.

Critical errors: none. Gaps: none.

### Section 2: base coefficient (2.2)

1. For F(q)=sum c_m q^m, Delta[(x+i y)F(q)]=(x+i y)(4q F''+10F').

2. The displayed coefficients satisfy c_(m+1)=-c_m/[(2m+2)(2m+5)] and c_0=1/3, exactly the recurrence of 4qF''+10F'+F=0.

3. Factorial decay proves an entire function of q and hence a globally entire Helmholtz U_0.

Critical errors: none. Gaps: none.

### Section 3: local joint analyticity and real-cylinder continuation

1. On a complex Euclidean ball of radius R the exponent is at most n sqrt((Re x)^2+(Re y)^2)+lambda_n |Im z| <= sqrt(3)nR, by lambda_n<=sqrt(2)n and Cauchy-Schwarz.

2. Every fixed derivative adds a polynomial in n. On a closed parameter subdisk q<exp(-C_K), the geometric factor q exp(C_K)<1 absorbs every such polynomial, including any fixed number of parameter derivatives.

3. Normal holomorphic convergence on a slightly larger neighborhood gives joint holomorphy and termwise Helmholtz. A single fixed complex ball larger than b+2 supplies the common local disk; varying derivative order does not require reducing the open disk.

4. On a real compact subset of rho<L, real cosine derivatives are bounded by lambda_n powers; the bound n^m exp(-n(L-R)) is summable uniformly, independently of the size of real z. This yields a smooth Helmholtz field on the connected cylinder.

5. Shrinking the same epsilon_0 makes L>b+2 for all positive parameters and includes both perturbed surfaces in the local ball and B_L.

Critical errors: none. Gaps: none.

### Section 4: amplitude convergence and uniform radial implicit functions (4.1)-(4.3)

1. The amplitude quotient is (n/2) sum_{m>=0} [n^2 s^2(1-t^2)/4]^m/[m!(m+1)!]. It is analytic at s=0 and t=+/-1 without division by x+i y.

2. On a compact complex (s,t) neighborhood choose M bounding |s|sqrt(|1-t^2|) and |Im(st)|. The elementary series/integral bound gives quotient modulus <=(n/2)exp(nM) and cosine modulus <=exp(sqrt(2)nM), hence a common summable C n exp(Cn) majorant for sufficiently small epsilon.

3. At a positive root R, cos R is nonzero, sin R=R cos R, j_1'(R)=sin R/R=cos R, and partial_s F(0,R,t)=cos R/R is uniformly nonzero.

4. The analytic implicit function theorem applies at each t in [-1,1]. Compactness supplies finite charts and a common epsilon disk; selecting the unique root in one small s disk makes branches agree on overlaps. A uniform contraction near R also proves this directly on a complex neighborhood of the entire interval.

5. Real coefficients and local uniqueness imply the conjugation identity and hence real r_R for real epsilon,t.

Critical errors: none. Gaps: none.

### Section 4: geometry, whole-boundary zeros, nontriviality and real-component independence

1. Uniform smallness gives r_a>0 and r_b-r_a>(b-a)/2. A radial graph has tangent derivative r v+(dr)v theta; its component orthogonal to theta is r v, so it is an immersion. Positivity makes it injective, with inverse x/|x|.

2. The defining function |x|-r_R(epsilon,z/|x|) has nonzero radial derivative on the boundary. Thus the enclosed domain is a smooth one-sided radial ball. Radial outward paths followed by paths on a large sphere give a connected exterior.

3. Theta_z is a globally analytic function on S^2. Since the amplitude itself vanishes at every graph point, both pole values and the full surfaces are included without dividing by x+i y.

4. Choose a fixed radial point a<s<b with j_1(s) nonzero and positive distance to both endpoints. It stays in the perturbed annulus and U remains nonzero for small signed epsilon. Rotating its azimuth preserves the annulus and nonzero real amplitude; a relation c x A+d y A=0 forces c=d=0.

5. An explicit permitted pullback is r -> r_a(epsilon,t)+(r-a)(r_b(epsilon,t)-r_a(epsilon,t))/(b-a). It is an analytic radial diffeomorphism, and joint holomorphy on a compact collar gives Banach-valued analytic dependence in each fixed C^m norm by uniform derivative bounds.

Critical errors: none. Gaps: none.

### Section 4: first velocities (4.5) and scope

1. Implicit differentiation gives -(R/kappa_R) [I_1(R sqrt(1-t^2))/(R sqrt(1-t^2))] cos(sqrt(2)Rt), exactly (4.5).

2. The endpoint limit I_1(w)/w ->1/2 gives -R cos(sqrt(2)R)/(2kappa_R). At t=0 the value is -I_1(R)/kappa_R, nonzero by the positive series.

3. This is a zonal shape velocity and the first Eulerian coefficient is explicitly V_1. The construction claims no canonical seed matching or original fixed-plane physical pair. Any historical description of retained canonical velocities is not a premise in the five-item theorem.

Critical errors: none. Gaps: none.

### Section 5: integral identity and pointwise estimates (5.1)-(5.2)

1. Expanding exp(tu), odd terms vanish; the even moment pi(2m)!/[2*4^m*m!*(m+1)!] follows from the beta integral or the stated elementary even-power recurrence. Multiplication by t/pi gives exactly t^(2m+1)/[2^(2m+1)m!(m+1)!].

2. For t>=1 and u in [1-1/t,1-1/(2t)], exp(tu)>=exp(t-1), interval length=1/(2t), and 1-u^2>=1/(2t). This proves (5.2) with the stated constant.

3. The same identity gives |I_1(t)/t|<=exp(|t|)/2 for complex t, with removable value 1/2. The positive coefficient series gives positivity and monotonicity for nonnegative real t.

Critical errors: none. Gaps: none.

### Section 5: finite-distance divergence and exact lower constant (5.3)-(5.4)

1. On the positive x axis, (x+i y)/rho=1 and z=0, hence U=j_1(s)+sum exp(-nL)I_1(ns). At s=L, the positive terms dominate exp(-1)/(2pi sqrt(2nL)); their sum diverges. Monotone convergence of the positive tail as s increases to L proves blowup, since j_1 stays bounded.

2. Let A=1/h>=4. The integer block ceil(A)<=n<=floor(2A) has at least A-1>=A/2 members. With h<=L/2, s=L-h>=L/2 and ns>=L/(2h)>=1.

3. On that block exp(-nh)>=exp(-2) and sqrt(2ns)<=sqrt(2nL)<=2sqrt(L/h). Each weighted summand is at least exp(-3) sqrt(h)/(4pi sqrt(L)); multiply by at least 1/(2h) terms to obtain exactly exp(-3)/(8pi sqrt(L)) h^(-1/2).

4. Take C_L=max_{s in [L/2,L]} |j_1(s)|. This is finite and gives the statement's complete lower bound including the base term.

5. The annulus lies in B_L. If a global smooth Helmholtz v agrees there, the difference is a Helmholtz solution in connected B_L vanishing on a nonempty open set, so unique continuation gives equality in B_L. Approaching (L,0,0) then contradicts continuity of v.

Critical errors: none. Gaps: none.

### Section 6: regular spherical modes and vanishing outgoing extraction

1. Projection on a real orthonormal spherical harmonic produces the radial equation f''+(2/r)f'+[1-l(l+1)/r^2]f=0. Smoothness at the origin selects the regular j_l branch and excludes y_l.

2. Both U and the regular test field j_l(r)Y_lm are smooth Helmholtz solutions on B_c. Green's identity with the outward ball normal makes (6.2) exactly zero.

3. For h_l=h_l^(1)=j_l+i y_l and W(j_l,y_l)=1/r^2, an outgoing mode d h_l has integral c^2 d(h_l j_l'-j_l h_l')=-i d. Thus d=i times (6.2), agreeing with the proof's normalization.

4. Each V_n and U_0 is globally regular, so the same integral is zero coefficientwise. Alternatively the integral is identically zero as an analytic function of epsilon on the common local disk. A fixed sphere avoids any moving-surface ambiguity for Taylor jets.

Critical errors: none. Gaps: none.

### Section 6: exclusion of every alternate entire-incident plus outgoing split

1. Uniform convergence r_a->a and r_b->b gives a fixed c, for instance (a+b)/2 after shrinking epsilon_0, with max r_a<c<min r_b. An open round collar around c lies in the annulus.

2. In r>max r_a an outgoing Helmholtz solution has only h_l^(1) radial modes; a globally entire incident field has only j_l modes. Equality with the locally regular U on the open collar gives (alpha_lm-a_lm-d_lm)j_l-i d_lm y_l=0 as an identity in r.

3. The Wronskian is nonzero on r>0, so j_l and y_l are independent on the collar, and d_lm=0 for every mode. No division by j_l(c) or by a boundary eigenvalue is needed.

4. Completeness gives s=0 outside the inner enclosing round sphere; the connected exterior of the radial ball and unique continuation extend s=0 everywhere in that exterior.

5. The putative v would then agree with U on the annulus, contradicting Section 5 for positive epsilon. The alternate gluing argument is also valid: equality extends over the connected overlap before gluing, producing an everywhere regular outgoing solution, whose modes all vanish.

Critical errors: none. Gaps: none.

### Section 7: exact C^m root limits, parameter radii, and scope

1. For real points, |x+i y|=rho and |cos(lambda_n z)|<=1, so |V_n|<=I_1(n rho)<=I_1(nR); at (R,0,0) equality holds. This includes the axis by continuity.

2. For fixed R>0 and sufficiently large n, exp(nR-1)/(2pi sqrt(2nR))<=I_1(nR)<=nR exp(nR)/2. Taking n-th roots proves the limit e^R.

3. Any derivative of total order at most m of (2.1) is bounded by a constant times (1+n)^m exp(nR) on the real closed ball. Any standard C^m sum/max norm dominates the C^0 norm up to a constant independent of n. Upper and lower n-th root limits coincide.

4. Banach-valued Cauchy-Hadamard gives exact radius e^-R. For any nonzero complex epsilon choose R>max(0,-log|epsilon|); the n-th root of ||epsilon^n V_n|| tends to |epsilon|e^R>1, so its terms do not approach zero.

5. Every topology on global entire fields containing the real compact C^0 seminorms therefore has no positive disk of convergence for this parameter Taylor series. Positive real parameters additionally admit no alternative entire extension by Section 5; that stronger conclusion is not inferred for all negative or complex parameters.

6. Fixed finite m is essential to the displayed estimates and is exactly what the statement quantifies; no unbounded derivative order or growing spatial radius is exchanged with the n limit.

Critical errors: none. Gaps: none.

### Section 8: finite FC4 comparison and explicit scope limitations

1. Read only the explicitly cited local comparison, resolved to continuation_009/flat_correction_review/PROOF.md, Section 7, lines 373-455. It displays exactly Psi[j_1(r)+3 e t j_2(r)], a smooth finite Herglotz density, the scalar equation j_1(R+g)+3 e t j_2(R+g)=0, and exact zero on both whole boundaries with outgoing scattered field zero.

2. The finite example is independently consistent: j_1(r)Psi and j_2(r)Psi theta_z are degree-one and degree-two regular spherical waves, respectively. Their scalar root derivative at e=0 is j_1'(R) nonzero. Hence the same uniform IFT constructs both boundaries, and s=0 is an outgoing field.

3. The present infinite family has individual entire coefficients and a local analytic sum, while Section 5 proves finite-distance blowup for every sufficiently small positive parameter. The comparison accurately separates this failure from the finite entire family.

4. No theorem about canonical higher jets, the fixed shape gauge, original plane illumination, epsilon=1, arbitrary obstacles, or every negative/complex nonzero parameter is inferred. The exact auxiliary construction is independent of retained canonical-family assertions.

5. The final provenance paragraph is treated as an author description of how the submitted proof was prepared, not as mathematical evidence. The verification uses direct exact deductions, not numerical experiments or previous verdicts.

Critical errors: none. Gaps: none.

## Dependency checks

No external research paper is cited as a proof premise by the candidate. Ordinary analytic IFT and Helmholtz unique continuation are the stated standard dependencies; spherical harmonic mode calculus and Green's identity are used in Section 6. These were also independently corroborated. The arXiv theorem tool was queried first, then built-in web search. Nonmatching search hits were rejected; retrieval nonmatches were never classified as mathematical counterevidence.

1. **Analytic IFT.** For holomorphic F with free variables (epsilon,t) and unknown s, F=0 and nonzero F_s give a unique local holomorphic root. This is precisely the hypothesis form in [Lebl, Theorem 1.3.8](https://math.okstate.edu/people/lebl/scv-s19/scv.pdf). Here F_s=cos(R)/R. A uniform contraction and compactness, verified above, produce the common disk and t neighborhood. The arXiv hit [Greenbaum, Li and Overton, Theorem 4](https://arxiv.org/html/1903.00785) states a scalar-parameter form; it was not mistaken for the full uniform assertion.

2. **Unique continuation.** [Harrach, Pohjola and Salo, Theorem 2.4(a)](https://msp.org/apde/2019/12-7/apde-v12-n7-p03-s.pdf) gives zero-set uniqueness for H^1 solutions with bounded real coefficient on bounded Lipschitz domains. Apply it with k=1, q=1 on relatively compact balls and propagate along overlapping balls. Smooth local solutions meet the hypotheses; no H^1 assumption on the full blowup ball B_L is needed. No nonresonance assumption or boundary condition is used for this local unique-continuation statement.

3. **Spherical modes and outgoingness.** [Stefanov, Appendix 1.2 Theorem 1.1 and Chapter II Theorem 1.7](https://www.math.purdue.edu/~stefanop/publications/SCATTERING.pdf) provide regular-mode selection and equivalence of outgoingness with the Sommerfeld condition at positive real frequency. Set dimension 3 and frequency 1. Each harmonic projection satisfies its ODE on the full exterior radial interval. This avoids any interchange of large-radius and large-degree limits.

4. **Wronskian and extraction.** [NIST DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1) gives W(j_l,y_l)=r^-2. With h_l=j_l+i y_l and the ball-outward normal, the proof's surface integral of an outgoing mode is -i d_lm. Multiplication by i therefore extracts d_lm correctly.

5. **Local comparison.** The explicitly cited FC4 source resolves to ../../continuation_009/flat_correction_review/PROOF.md, Section 7, lines 373-455. Its field, root equation, two whole zero boundaries, and zero scattered field match Section 8. This is a comparison, not a dependency needed for the infinite-tail countertest.

## Findings and first unsupported implication

Critical errors: 0.

Mathematical gaps: 0.

First unproved or false line in the submitted auxiliary argument: none found.

First open arrow in this declared verification task: none. All five auxiliary conclusions are supported. No assertion about the original project's first open arrow is made.

## Independent audit roles

The analytic_and_poles_audit role reconstructed Sections 1-4. The blowup_outgoing_radius_audit role reconstructed Sections 5-7. Both were read-only, inherited only the submitted task, explicitly used gpt-6-astra / ultra, and reported no mathematical errors or gaps. The root independently reconstructed the complete proof and adjudicated the reference and scope checks. Agreement between agents was not used in place of proof.

## Reproducibility and artifacts

Read prompt.md for the native input, then this report and the chronological statement_checks and reference_checks records under ../../memory/20260909T024016Z_5848a3131db8/. The final machine-readable result is verification.json. The validation and native writer responses are saved in output_receipts.json. The exact deductions above suffice to reproduce the mathematical audit without numerical computation or new tooling.

Run the included verify_artifacts.ps1 with the installed PowerShell to check the final JSON schema, verdict rule, required artifacts, and SHA-256 manifest. This is an artifact-integrity check, not a mathematical certificate. Native log.md may be appended by the runtime after return and is deliberately excluded from the frozen checksum manifest. No mathematical computational claims were made, so there is no numerical source code or numerical certificate. The memory channels are the raw structured verification logs.

No source proof was modified; no package was installed; no Git branch, canonical control state, B workspace, Goal status, or publication was changed.

