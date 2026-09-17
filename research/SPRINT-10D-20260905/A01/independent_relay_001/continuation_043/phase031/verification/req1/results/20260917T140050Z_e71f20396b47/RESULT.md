# Independent scoped proof verification

Run: 20260917T140050Z_e71f20396b47

RH_MODE: AUDIT_RH

Terminal verdict: PROVED

Machine verification verdict: correct

## Statement and hypotheses

The exact submitted statement and proof are preserved in the run's existing prompt.md. The target is only “Actual whole-wall H1 gap and small-capacity reference uniqueness,” parts (A)–(C). Assumptions and quantifiers are extracted in the first ordered check below and in the memory metadata.

## Evidence and dependency boundary

This is an independent mathematical audit of the supplied proof. It uses the reproduced foundation F, the argument in sections 1–7, and the checked primary reference. It does not use author summaries, old certificates, phase009 finiteness, the optional old-section amplitude identity, or frequency pairing. The two helper reviews were explicitly requested with gpt-6-astra / ultra; their checks supplement the root's independent reconstruction.

The only external-paper citation, [Lemma 2.5 of Chandler-Wilde, Hewett, Moiola and Besson (2021)](https://link.springer.com/article/10.1007/s00211-021-01182-y), matches the proof's statement. The required theorem search was attempted first and returned unrelated results; primary-paper web verification then succeeded. Section 2.1, Section 2.2, Definition 2.2, and the full proof of Lemma 2.5 were read. The source's complex anti-dual convention, coercivity condition, compactness, restricted invertibility and two Mosco conditions agree with the submitted specialization. The proof independently supplies recovery and the uniform-inverse contradiction on H1(B_L). No screen-source Sobolev space is substituted for that volume space. The downloaded publisher HTML is reference_primary.html.

## Proof audit in textual order

### 1. Statement: assumptions and quantifiers

- k>0 and coefficient-one plane p with real unit direction; complex Helmholtz incidence q is nonzero in A and eventually nonzero in C.
- Admissible obstacles are bounded open one-sided smooth sets with connected full exterior, allow the empty set and all components consistent with those conditions.
- Whole-boundary homogeneous Dirichlet trace and outgoing scattered field are required; equal data means full complex far field for the same incidence.
- A requires both closures strictly inside B_L and B not subset A, and asserts an actual unnormalized H1 gap.
- B requires reference containment in B_R(c) and sufficiently small energy capacity; competitor has no given common radius bound; threshold must be uniform in center and direction.
- C has two separately quantified cases: common radius plus local C1 incidence convergence; or only reference bounded plus global uniform incidence convergence.
- No implication to unrestricted full-class original uniqueness is requested.

Critical errors: none. Gaps: none.

### 2. Dependency and source boundary

- Only the explicitly reproduced foundation F is mathematically imported from earlier phases; old section5, phase009 finiteness, frequency pairing, and old certificates are expressly excluded.
- The external Mosco lemma is identified as an antecedent; sections1–2 independently prove the ambient-space specialization and the recovery property. Citation accuracy is reserved for the required reference check.

Critical errors: none. Gaps: none.

### 3. F: fixed-domain trace, compactness, connectivity, and a_0

- Compact smooth boundary admits a finite family of charts; reflection/partition extensions give bounded H1 extension for this fixed domain, and Fourier-mode truncation yields the compact L2 embedding.
- A positive obstacle-free spherical collar permits replacement of each path excursion, so connectedness of G_D implies connectedness of X.
- If the a_0 lower bound failed, H1 normalization plus compact L2 convergence, vanishing gradients and vanishing outer trace would force a zero constant limit, contradicting normalization. The outer weight (l+1)/R is equivalent to the sphere H^(1/2) trace norm.
- The argument includes the empty obstacle and makes no uniform moving-domain extension claim.

Critical errors: none. Gaps: none.

### 4. F: exact outgoing radial functions and uniform high modes

- The displayed finite inverse-power coefficients give h_0=-i exp(iz)/z and satisfy the radial recurrence; factoring the top inverse-power coefficient gives precisely the stated B_l product formula.
- Each product factor is 1-h/(2l-h); its deficit sum is bounded by m(m-1)/(2l), and the missing exponential coefficients for m>l are controlled by m^2/l.
- The exponential summation bounds B_l-exp(-iz) uniformly by C_M/l; Cauchy estimates on a larger disk give derivative bounds and a common nonvanishing high-mode neighborhood.
- The Wronskian j_l y_l'-j_l' y_l=1/z^2 proves nonvanishing for positive real arguments. Finitely many low modes then admit a common local complex neighborhood.
- The logarithmic derivative is exactly -(l+1)/R+lambda(i+B_l'/B_l). The perturbation is O(1/l); division by the H^(1/2) to H^(-1/2) weight yields O((l+1)^(-2)) tail norm and compactness. Uniform derivative estimates also give operator-norm analyticity.

Critical errors: none. Gaps: none.

### 5. F: Fredholm, actual real-frequency uniqueness, and local regularity

- Volume L2 compactness and the trace compact perturbation make a_lambda an analytic compact perturbation of the coercive a_0; the Fredholm index is zero.
- The Wronskian gives Im T_k,l=1/(k R^2 |h_l(kR)|^2)>0 with the actual sphere coefficient convention. The imaginary identity forces every trace coefficient to vanish.
- The outgoing series then vanishes exterior to the sphere; weak matching across the sphere and analyticity/unique continuation imply vanishing in the connected exterior.
- The entire outgoing homogeneous case on the full ball is included. Local Neumann inversion proves analytic dependence near k, without any global resolvent assertion.
- Whole homogeneous Dirichlet trace in fixed smooth charts supports the stated elliptic regularity and analytic differentiation. Green representation on a larger sphere supplies the far-field expansion with angular derivatives and Rellich implication.

Critical errors: none. Gaps: none.

### 6. Section 1: capacity cutoff inequality (1)

- For positive capacity the infimum supplies a smooth competitor with energy at most twice capacity. Lipschitz truncation preserves H1 and lowers gradient energy.
- Multiplication by a fixed cutoff supported in B_L and equal to one near the reference ball preserves the value one near K and confines support.
- Integration of div(x/|x|^2)=1/|x|^2 followed by Cauchy–Schwarz gives Hardy with constant 4. Hence ||eta||_L2(B_L) <=2L ||grad eta||_L2(R3) before the fixed cutoff.
- The product rule therefore gives the H1 bound C(R,L) sqrt(cap K) with no K-boundary constant.
- Monotonicity is immediate from test-class inclusion. An interior ball and Hardy give strictly positive capacity for any nonempty open obstacle; empty obstacle uses eta=0.

Critical errors: none. Gaps: none.

### 7. Section 1: zero-extension spaces and recovery

- V_D is closed in H1(B_L) because H1 convergence implies L2 convergence on D.
- For a smooth one-sided boundary, the matching one-dimensional traces in flattened charts characterize zero extension in H1; zero whole inner trace is exactly the necessary and sufficient matching condition.
- A Sobolev function constant zero on the open D has gradient zero almost everywhere there.
- For smooth f, (1-eta_n)f lies in V_Dn and differs from f by eta_n f with H1 norm tending to zero. Density on the fixed ball and a diagonal selection give recovery for each f in H.
- The limiting space is the full H, so weak-limit membership is automatic, with no obstacle Hausdorff convergence needed.

Critical errors: none. Gaps: none.

### 8. Section 2: actual form and uniform restricted inverse

- The fixed-sphere form is a_0 plus a compact H-to-H* operator. Restriction to V_D is the exterior form because both functions and gradients vanish almost everywhere on D.
- The zero-extension identification transfers F's individual-obstacle invertibility to the restricted form.
- Failure of a uniform bound arbitrarily near zero capacity would give capacity-null obstacles and unit vectors v_n with restricted residual tending to zero.
- For any w in H, recovery w_n in V_Dn converts the residual identity and weak compactness into a(v,w)=0.
- Free-obstacle invertibility gives v=0. Compactness gives K_0 v_n ->0 strongly, and testing with v_n gives a_0(v_n,v_n)->0, contradicting coercivity and normalization.

Critical errors: none. Gaps: none.

### 9. Section 2: field comparison, (2)–(4)

- The actual weak equation (2) is tested only in V_D; it does not discard the distribution supported on the obstacle boundary for arbitrary tests.
- Integration by parts for the free entire plane gives a(p,w)=f_p(w) for all H tests.
- The comparison p_D=(1-eta)p lies in V_D. Its residual is the bounded form applied to eta p, and the uniform restricted inverse yields (3), including the norm inside D.
- The bounds |p|=1 and |grad p|=k make the constants uniform in direction.
- C1 convergence of q_n near S_L gives convergence of f_qn in H*: C1 trace convergence controls H^(1/2) values and L2 normal derivatives. The same comparison gives (4).

Critical errors: none. Gaps: none.

### 10. Section 2: actual scattered-field estimate (5)

- A fixed collar outside B_R is disjoint from every reference obstacle. H1 smallness of s_D on this collar and the homogeneous Helmholtz equation give small Cauchy data on S_r2 by fixed-domain interior estimates.
- In the sequence case both u_Dn-p and q_n-p tend to zero on the collar, so the same estimate applies to the actual s_n=u_Dn-q_n.
- Outgoing Green representation from S_r2 is valid for all exterior x. Kernel and normal-derivative bounds are uniform on |x|>=M>r2, with decay at infinity and positive separation at finite radii.
- For the plane, |p|=1 gives uniform nonvanishing outside M once capacity is small. For general q_n this conclusion requires a global nonvanishing bound and is expressly not inferred from local convergence.

Critical errors: none. Gaps: none.

### 11. Section 3: unbounded common exterior and its boundary

- Outside a common enclosing sphere the outgoing difference has zero far field, hence vanishes; analyticity propagates equality exactly through the unbounded common-exterior component E.
- If x is in boundary(E) and G_A, x cannot be in the open B because B has a neighborhood disjoint from E. If x were in G_B, a small connected common-exterior ball meeting E would belong to E, contradicting x being a boundary point. Thus x is in boundary(B).
- U_B has continuous zero whole boundary values by fixed-obstacle regularity; equality along E forces U_A(x)=0. On closure(A), the zero extension u_A also has zero value.
- A connected component of {U_A!=0} cannot cross boundary(E). Every selected component disjoint from E lies inside any slightly larger ball enclosing both closures, since the exterior of that ball is connected and belongs to E.

Critical errors: none. Gaps: none.

### 12. Section 3: nontriviality of M

- A one-sided smooth open set is regular open, A=int(cl A). Therefore the open B cannot lie in cl A unless B is contained in A.
- B not subset A consequently supplies a nonempty ball in B minus cl A, outside E.
- If U_A vanished on this ball, analyticity and connectedness of G_A would make U_A identically zero there. Then the entire q would be outgoing outside a ball, and free-obstacle uniqueness would force q=0, contrary to the assumption.
- Thus a nonzero actual component outside E exists, and the selected union M is a bounded nonempty open subset of B_L minus cl A, compactly confined away from S_L.

Critical errors: none. Gaps: none.

### 13. Section 3: complex radial truncation and H_0^1(M)

- Multiplying the continuous zero-extended actual solution by the fixed smooth cutoff gives a compact H1 function v. Fixed smooth-obstacle regularity and zero boundary value imply it is Lipschitz on this compact region.
- Every boundary point of the union M has v=0. If a sequence of selected points had a limit with |v|>=epsilon, a connected nonzero neighborhood of the limit would lie in the same selected component, hence the limit would be interior to M.
- Consequently the support of w_epsilon lies compactly inside M. Complex radial truncation is Lipschitz and creates no jump because it vanishes near the whole boundary of M.
- The truncation derivative is uniformly bounded by a constant times |grad v|, converges to grad v at each nonzero point in M, and is zero off M. Dominated convergence yields L2 convergence of both values and derivatives.
- The weak limit is w=1_M u_A with grad w=1_M grad u_A. Mollification of each compactly supported truncation gives H_0^1(M), hence H_0^1(B_L), without nodal-boundary regularity or finitely many nodal components.

Critical errors: none. Gaps: none.

### 14. Section 3: actual energy identity (6)

- M lies in G_A, so the actual U_A satisfies Helmholtz there.
- Approximation of w by compact smooth tests in M is legitimate since w is H_0^1(M), U_A is H1 on M, and w and its gradient agree with U_A and its gradient there.
- Testing with w gives ||grad w||_2^2=k^2||w||_2^2. No global source-free equation for the zero extension is inferred.

Critical errors: none. Gaps: none.

### 15. Section 4: support-volume lower bound

- Normalize only temporarily to ||v||_2=1. The energy identity gives ||grad v||_2=k.
- Plancherel implies the Fourier mass on |xi|>2k is at most 1/4.
- Cauchy–Schwarz on the complementary Fourier ball gives ||v_lo||_infinity^2 <= (2pi)^(-3)(4pi/3)(2k)^3 =4k^3/(3pi^2).
- Since v vanishes off M, 1<=2|M| ||v_lo||_infinity^2+2||v_hi||_2^2 implies |M|>=3pi^2/(16k^3).

Critical errors: none. Gaps: none.

### 16. Section 4: actual unnormalized plane gap (7)

- Return to the unnormalized w and let f=p^(-1)w. Smooth multiplication preserves H_0^1(B_L) and |p|=1 preserves the L2 norm.
- The restriction derivative formula gives grad f=1_M p^(-1)(grad e-ik d e), e=u_A-p. Thus ||grad f||_2<=||grad e||_2+k||e||_2=E_k(e).
- The reverse triangle inequality on M gives ||f||_2=||w||_2>=sqrt(|M|)-||e||_2>=sqrt(v_k)-E_k(e)/k.
- Zero extension to (-L,L)^3 and the one-coordinate Dirichlet inequality give ||f||_2<=(2L/pi)||grad f||_2.
- Combining these inequalities gives exactly E_k(e)>=sqrt(v_k)/(2L/pi+1/k). Its proof needs no lower bound on the actual amplitude and is valid for general nonzero q.

Critical errors: none. Gaps: none.

### 17. Section 5: confinement of every original competitor

- The exterior scattered-field estimate and |p|=1 give a fixed radius M outside which |U_A|>=1/2 for small reference capacity.
- If a nonempty competitor closure reached that radius, compactness supplies x_0 of maximum norm r_max>=M; x_0 is a boundary point outside the reference.
- The ray (1+s)x_0, s>0, is outside both obstacles and connected to infinity, so it lies in E. Equality of actual fields along the ray and the continuous zero trace of U_B force U_A(x_0)=0.
- This contradicts nonvanishing, so cl B is inside B_M. For C's globally uniform incidence convergence, |q_n|>=1-o(1) everywhere combines with the same scattered-field estimate; local convergence alone is not used for this step.

Critical errors: none. Gaps: none.

### 18. Section 6: small-capacity contradiction and nesting order

- If B failed for a fixed k,R,d at every positive threshold, choose distinct same-incidence pairs with reference capacities tending to zero.
- Confinement places both obstacles in one fixed ball for all sufficiently large indices.
- When B_n is not subset A_n select C_n=A_n; otherwise distinctness makes B_n a proper subset and select C_n=B_n. In either ordering the other obstacle is not contained in C_n, and cap(cl C_n)<=cap(cl A_n).
- For L larger than the common bound, the actual field of C_n tends to p in H1 by (3). Part A gives a fixed positive lower bound for the same unnormalized E_k norm, a contradiction.
- An empty member produces the exact plane and zero far field. Rellich and connectedness for a nonempty counterpart would force its field to be the plane, contradicting its whole zero trace.

Critical errors: none. Gaps: none.

### 19. Section 6: center and direction uniformity

- Plane comparison constants are uniform in d because |p|=1 and |grad p|=k. Alternatively orthogonal rotations preserve the balls, capacity, equation and data equality.
- With y=x-c, multiplying U(y+c) and s(y+c) by exp(-ik c dot d) restores the coefficient-one plane exp(ik y dot d).
- The far-field factor is exp(ik c dot (hat x-d)), as obtained from |y+c|=|y|+c dot hat y+o(1). It preserves equality.
- Translation invariance of the energy-capacity test definition then makes the threshold depend only on k,R.

Critical errors: none. Gaps: none.

### 20. Section 6: both sequence clauses of C

- The first sequence clause already gives a common radius; the second obtains it for large indices from global incidence nonvanishing and confinement.
- The same nesting ordering selects C_n with vanishing capacity in a fixed ball without changing q_n.
- Local C1 convergence to the nonzero plane makes q_n nonzero eventually and gives actual field convergence by (4). Part A for that very q_n still compares to the fixed p and contradicts the convergence.
- No radius-parameter exchange, surrogate field, or equality on bounded common-exterior components enters this argument.

Critical errors: none. Gaps: none.

### 21. Section 7: exact incident-field countertest and scope

- The perturbing complex wave vector k(sqrt(1+n^2),in,0) has bilinear square k^2, so the second exponential is an exact Helmholtz solution.
- On any fixed complex compact, every fixed derivative is at most a polynomial in n times exp(-n^2+C n), which tends to zero.
- At (0,-n/k,0), the plane is one and the perturbation is exp(-n^2)exp(n^2)=1; therefore q_n=0 there.
- This disproves global nonvanishing from local convergence alone, not the existence or nonexistence of a physical equal-data pair.
- The final repeated scoped statement matches the submitted target. Positive-capacity limits, global full-class uniqueness, endpoint sequences and conditional geometric bounds are not claimed.

Critical errors: none. Gaps: none.

### 22. Assumption-use and complete dependency audit

- k>0 is used in the outgoing real-frequency operator, Fourier cutoff, positive support constant and E_k division.
- Whole-boundary trace and one-sided smoothness support zero extension, boundary zeros, regular openness, fixed-obstacle regularity and the truncation construction; no nonvanishing normal derivative is required.
- Connected full exterior is used for unique continuation and fixed-obstacle solvability; common far-field equality for the same q gives actual field equality on E.
- Nonzero q is essential to obtain a nontrivial compact restriction; coefficient-one plane modulus one is essential to the unnormalized gap comparison and arbitrary-competitor confinement.
- Small energy capacity, containment of the reference and the stated incidence convergence supply fixed-space recovery and actual field convergence. The second C clause explicitly strengthens incidence control to cover the unbounded competitor.
- No required target hypothesis is suspiciously unused, no excluded history result is a premise, and all conclusions remain scoped to A–C.

Critical errors: none. Gaps: none.

## Scope limitations

The result concerns the exact hypotheses in (A), the existential small-capacity threshold in (B), and the two separate incidence/radius hypotheses in (C). It neither evaluates a numerical threshold nor proves unrestricted single-plane uniqueness. It gives no scattering counterpair, positive-capacity degeneration exclusion, endpoint sequence, collar/chord bounds or formalized Lean theorem. The global-incidence requirement in the one-bounded-member version is retained.

## First unproved or false line

None identified within the submitted scoped theorem. No first open arrow remains for this verification task. The original broader uniqueness problem is outside this audit and receives no status change.

## Reproducibility

1. Read the unchanged prompt.md and compare its target with the hypotheses above.
2. Reconstruct the deductions in the ordered checks. Full timestamped records are in ../../memory/20260917T140050Z_e71f20396b47/statement_checks.jsonl; independent component-restriction cross-checks are explicitly marked there.
3. Inspect ../../memory/20260917T140050Z_e71f20396b47/reference_checks.jsonl for the exact theorem-search query, unmatched results and primary-source comparison. Recheck the named definitions and Lemma 2.5 using reference_primary.html or the publisher URL.
4. Inspect verification.json and ../../memory/20260917T140050Z_e71f20396b47/verification_reports.jsonl for the strict zero-error/zero-gap verdict. The output is validated and written with the required verifier tools.
5. Verify CHECKSUMS.sha256 against the result artifacts and referenced memory records. Its entries are relative to this run directory.

No numerical certificate, executable mathematical computation or Lean build is asserted. The incident-field countertest and displayed constants were checked algebraically. No runtime or package was installed or changed; no branch, canonical state, other workspace, publication, merge or Goal status was modified.

