# Independent complete-proof verification

Run: `20260908T172322Z_37820e5f09b0`  
RH_MODE: `AUDIT_RH`  
Terminal verdict: `PROVED`  
Verification JSON verdict: `correct`

The verdict covers exactly the supplied V3 statement and complete proof. It is a scoped analytic proof audit, not a formal proof-assistant certificate, a numerical certificate, or a resolution of the original unrestricted uniqueness problem. Earlier versions and their verdicts were not used as premises. The input was the complete statement and proof in the current task message; no frozen source was edited and no version-diff claim is made.

## Theorem and hypotheses

For each prescribed real k>0, the proof establishes: (i) physical phase wrapping with equal full data for a nonzero L2 Herglotz input on strictly nested concentric balls; (ii) exclusion of Im(zeta g_D) from J_D(Eprime(Gamma;C)) for every nonempty bounded open smooth D with connected exterior, every d in S2, and every unit zeta; (iii) actual complete smooth Dirichlet shells with outer flux outside that distributional range; (iv) at R=2pi/k, one analytic shell with a specified real two-dimensional Dirichlet eigensubspace whose complex outer-flux span has zero intersection with the range. It also proves one-plane-wave calibration for concentric balls and the exact physical nested trace factorization on Eprime(S2).

The exterior normal is directed from material into the exterior. The incident plane wave has coefficient one. All assertions use the same fixed k. Angular and boundary distributions have finite order on their compact manifolds. Section 7 allows D subset H without strict boundary separation; strict closure containment is imposed when the separated shell is invoked.

## Sequential reconstruction

### Section 1: hypotheses and targets

- Fixed real k>0; D nonempty, bounded, open, smooth, connected exterior; normal points into exterior; coefficient-one plane wave and unit zeta are fixed.
- Four scoped conclusions, ball calibration, distributional factorization, and specified two-dimensional shell subspace match the supplied statement; no unrestricted uniqueness conclusion is claimed.
- The incoming operator is conjugate to the outgoing operator; bilinear reciprocity yields the adjoint relation. J is real on real data and complex-linear after extension.

### Section 2: equations (2.1)-(2.3)

- The sphere average of exp(ikx·omega)/(4pi) is j0(kr), with a nonzero L2 density.
- Direct substitution of j0=sin(z)/z and h0=-i exp(iz)/z gives (2.1); the scattered summand is outgoing and the boundary value is zero.
- For R2=R1+pi/k both factors change sign, so total and scattered fields coincide for r>R2.
- 1-2j0/h0=exp(-2ikR); its phase lift has derivative -2k and equal endpoints after a complete turn.
- The annulus has a nonzero complete Dirichlet shell solution. This is an L2-input counterexample, not a single-plane-wave pair.

### Section 3: calibration

- Plane-wave spherical expansion and outgoing Hankel asymptotics give the stated common factor i/k in each far-field coefficient.
- Legendre orthogonality enforces equality degree by degree.
- At fixed positive z, the displayed large-order j_l and y_l formulas imply j_l/h_l ~ i z^(2l+1)/[(2l+1)!!(2l-1)!!]. The primary formulas were verified in the reference stage.
- For two fixed distinct radii the ratio grows as (R2/R1)^(2l+1), excluding equal coefficients; eventual nonvanishing follows from the same asymptotics.
- The common-center translation factor is nonzero and cancels. No general-obstacle diagonalization is asserted.

### Section 4.1: real local Poisson operator

- A smooth compact embedded boundary has an exterior tubular collar; finite components do not prevent choosing a common sufficiently small width.
- Fiberwise Poincare and uniform metric Jacobians bound the first Dirichlet eigenvalue below by a constant times a^(-2); choosing C0 a^2 k^2<1 ensures invertibility.
- The real nonresonant Dirichlet Green inverse defines Q for arbitrary finite-order boundary distributions by its Poisson kernel/transposition.
- The off-diagonal kernel is jointly smooth; hence data in any fixed negative Sobolev space map continuously to every smooth norm away from the inner boundary.
- Only generalized inner traces are used; Q need not be smooth at Gamma.

### Section 4.2: equations (4.1)-(4.7)

- The cutoff commutator has one fixed compact support strictly inside G_D, and its source is smooth for every boundary distribution.
- The zero-boundary outgoing source problem is uniquely solvable for every real k>0 on the smooth connected exterior; local elliptic boundary regularity supplies smoothness up to Gamma and continuity in source norms.
- chi Qmu+wmu solves the homogeneous equation, is outgoing, and has generalized trace mu.
- For real mu the collar term and source are real, so Im(Pmu)=Im(wmu) is smooth, solves homogeneous Helmholtz, and has zero classical Dirichlet trace.
- The resulting classical normal derivative defines a real smoothing J; complex-linear extension agrees with (1.1) on smooth data.
- Continuity H^(-s) to H^m for all s,m and density in a fixed sufficiently negative Sobolev space prove uniqueness and cutoff independence.
- Outside a large ball the Poisson field equals the outgoing smooth-source correction and has a uniform O(r^(-1)) far-field bound.

### Section 5.1: Sobolev exclusion

- Taking real parts of a putative preimage is legitimate because J preserves real distributions.
- Z=Im(zeta U_D)-Im(Pmu) is a real Helmholtz solution up to Gamma with zero Dirichlet and Neumann traces.
- Its zero extension across a smooth boundary patch is a weak homogeneous solution; interior unique continuation and connectedness imply Z=0 on G_D.
- Both scattered terms decay as O(r^(-1)), whereas Im(zeta exp(ikx·d)) equals 1 along an unbounded sequence x=t_n d. This contradiction proves the exclusion.

### Section 5.2: distributional exclusion and nonempty hypothesis

- Section 4 proves the imaginary Poisson field, rather than the rough Poisson field itself, has classical smooth zero Dirichlet trace and normal trace Jmu.
- The same zero-Cauchy-data and decay contradiction applies to every finite-order complex distribution after real reduction.
- Nonemptiness and bounded openness supply a boundary patch; connected exterior is used to continue globally; real k and unit zeta permit the nondecaying ray sequence.
- The empty-boundary exception is accurately separated, and Rellich plus the nonvanishing plane wave excludes equal zero scattering with a nonempty obstacle.

### Section 6: radial normalization (6.1)-(6.4)

- All radii are positive for the prescribed k; a+b<R.
- Differentiating the radial combination and using the spherical Wronskian yields phi_l(R)=0 and phi_l'(R)=1; the primary Wronskian was subsequently verified.
- The l=0 formula simplifies to R sin(k(r-R))/(kr), with phi_0(a)=0 and derivative -R/a=-(1+pi).

### Section 6.1: differentiated convergence

- The j_l power series gives the uniform derivative bound (6.6) on any positive compact interval.
- In the finite Hankel sum, the term l-t divided by the leading term is ((l)_t/(2l)_t)(2z)^t/t! <= z^t/t!, so summing gives exp(M); derivatives cost fixed polynomial factors.
- Since y_l=Im h_l on positive real arguments, (6.8) follows. The l=0 case is harmless.
- The double-factorial ratio is exactly 1/(2l+1). Uniform radial growth is bounded by a polynomial times (R/r)^l+(r/R)^l.
- On the stated annulus the geometric base is <9; fixed angular derivative norms have polynomial growth by spherical elliptic estimates.
- The weighted series converges with every derivative and solves Helmholtz termwise. Analytic elliptic regularity gives a real analytic field on an open annular neighborhood.
- The complete outer traces follow by termwise differentiation.

### Section 6.2: actual inner boundary and eigenfunction

- M0,M1 are finite by convergence and eta is a definite strictly positive real number.
- The elementary bound on -x cos(u)+sin(u), with 15/16<=x<=17/16 and |u|<=1/16, gives a derivative strictly below -Z0/2.
- The eta bounds preserve opposite signs at a-b and a+b and a radial derivative below -Z0/4.
- Each ray has one transverse root. Analytic implicit functions patch by uniqueness, giving an analytic positive radial graph.
- The resulting D is open, bounded, smooth, star-shaped and has connected exterior; its closure lies inside B_R. The shell is connected with both complete boundary components.
- W solves Helmholtz near the shell closure and vanishes on all its boundary. Its outer trace q>=1-eta/15>0 proves nontriviality, so W is a genuine H0^1 Dirichlet eigenfunction.

### Section 6.3: distributional nonmembership

- The exterior spherical Poisson multiplier is h_l(kr)/h_l(kR); the Wronskian gives gamma_l=1/(kR^2 |h_l(kR)|^2)>0.
- The normalized zonal coefficient of q for l>=1 is eta 16^(-l) sqrt(4pi/(2l+1)).
- Smoothing continuity extends this diagonal multiplier identity to all distributions, forcing the stated preimage coefficients.
- Fixed-argument Hankel growth and Stirling yield log|mu_l0|=2l log l+O(l).
- Finite-order distributions on the compact sphere have only polynomially growing harmonic coefficients; the forced growth contradicts this condition for real or complex data.

### Section 7: physical nested factorization

- A compact angular distribution paired with the smooth exponential kernel defines a smooth entire Helmholtz incident field.
- For D subset H, G_H subset G_D and boundary H is disjoint from the open D. Smooth up-to-boundary U_D has a legitimate trace on boundary H even at shared or touching parts, with zero trace wherever boundaries coincide.
- U_H^f-U_D^f is outgoing in G_H because the entire incident fields cancel, has boundary data -T_D,H f, and far field (F_H-F_D)f.
- Exterior uniqueness gives F_H-F_D=-G_H T_D,H. Rellich makes G_H injective, proving exact equality of kernels on all Eprime(S2).
- delta_d is the coefficient-one plane-wave input. Under strict containment its zero trace yields the complete shell equations.
- Section 6 disproves the universal range implication from shell equations alone; the proof explicitly does not extend that countertest to an actual prescribed-plane-wave same-data pair.

### Section 8: local inference audit: references completed

- The forward closure-inclusion and the negative open-set non-inclusion implications are written separately, without claiming a biconditional or coverage of boundary contact.
- Finite-codimensional quadratic-form comparisons on L2 do not by themselves compare a single distributional input or prove a zero-kernel claim.
- L2 approximations to delta_d have diverging L2 norm and need not be in V-perp. Even with a smooth basis, subtracting projection generally changes the distributional limit.
- No obstacle result is inferred from the medium theorem, and frequency monotonicity is distinguished from obstacle inclusion.
- Exact hypotheses, factorization normalizations, finite-order definition locator, and both theorem directions were subsequently checked against the primary sources.

### Section 9.1: transverse inner root

- At kR=2pi, j1=-1/(2pi) and y1=-1/(4pi^2), giving phi1=(j1-2pi y1)/k.
- The values at pi/(2k) and pi/k have the stated opposite signs.
- The first zero in that compact interval exists and is interior. ODE uniqueness excludes a simultaneous zero derivative; positivity to its left gives phi1'(a)<0.
- b_* and b are positive. M2 b<=c/4 bounds phi1'<=-3c/4, and integration gives the endpoint sign margins.

### Section 9.2: convergence and polar regularity

- Because a>pi/(2k), the maximum radial growth factor on [a/2,R+a/2] is <8.
- Repeated Markov inequalities give polynomial bounds on all fixed derivatives of P_l and P_l'. The weighted radial-angular series thus converges smoothly on the closed rectangle.
- The integral representation of P_l gives |P_l|<=s^l on a Bernstein ellipse, since its base on the boundary is a convex combination of w and w^(-1). The polynomial maximum principle extends this to its interior.
- Cauchy estimates between nested ellipses give |P_l'|<=C(3/2)^l on E_(4/3).
- The j_l and two finite Hankel formulas retain uniform estimates on a small complex radial neighborhood with base <9 and r separated from zero.
- The resulting 27/32 geometric ratio gives normal convergence and real analyticity across t=+/-1.
- (omega1+i omega2)P_l'(omega3) is a pure degree-l spherical harmonic, equal to -P_l^1 e^(i phi) away from the poles; its global polynomial restriction proves smoothness at the poles without division.

### Section 9.3: common analytic shell and two modes

- Finite M0,M1,MR and the definite eta retain strict endpoint signs and a negative radial derivative for A.
- The unique roots define a_eta(t) analytic on a neighborhood of the closed interval; composing with the global coordinate omega3 gives an analytic radial graph, including the poles.
- D is bounded, star-shaped and has connected exterior with closure strictly in H; the annular neighborhood contains the complete shell closure.
- Each term of Wc+iWs has the radial degree matching its degree-l harmonic. Differentiated convergence proves homogeneous Helmholtz near the closure.
- Both real fields vanish on both entire boundary components and belong to H0^1.
- The outer traces have a positive common bracket. Values at two equatorial points prove independence over both R and C. No assertion about total eigenspace multiplicity is used.

### Section 9.4: complex two-dimensional flux span

- The associated Legendre integral and cosine/sine integrals give exactly N_l^2=(2l+1)/(2pi l(l+1)).
- For every l>=2 the normalized cosine and sine coefficients are -alpha eta16^(-l)/N_l and -beta eta16^(-l)/N_l.
- Orthogonality prevents cancellations between degrees and between the two real harmonic families, even for complex alpha,beta.
- For any nonzero pair, division by gamma_l forces at least one sequence with logarithm 2l log l+O(l), since N_l^(-1) has only square-root growth.
- Such a sequence cannot be the coefficients of any finite-order distribution. Therefore the complex span intersects J(Eprime) only at zero.
- This is the specified two-dimensional eigensubspace on the one shell R=2pi/k, not the whole eigenspace and not a physical prescribed-plane-wave same-data pair.

## External reference checks and exact contexts

All cited paper references were queried with `search_arxiv_theorems` first. No exact Albicker-Griesmaier or Galkowski et al. match was returned; the medium search returned related results from the correct paper rather than the exact theorem. These misses were treated as retrieval limitations. Built-in web search and the public primary PDFs resolved the references. DLMF is a handbook formula reference, and its exact TeX was checked directly.

### Sections 3, 6.3, 9.4: DLMF large-order asymptotics

DLMF takes nu to positive real infinity with fixed nonzero z. Put nu=l+1/2 and use the spherical definitions and Stirling's formula. The proof uses positive fixed real arguments only.

Exact constants and signs agree. The factorial Hankel growth is also reconstructible by dominated convergence in the finite sum (6.7).

Sources: [dlmf.nist.gov/10.19](https://dlmf.nist.gov/10.19), [dlmf.nist.gov/10.47](https://dlmf.nist.gov/10.47).

### Sections 6, 6.1, 9.1-9.2: DLMF explicit formulas and Wronskian

The spherical functions and derivative are with respect to their argument. Multiplication by k from the r derivative gives phi_l'(R)=1 and gamma_l=1/(kR^2|h_l(kR)|^2).

The finite coefficient a_n(l+1/2)=(l+n)!/[2^n n!(l-n)!] gives exactly (6.7). The Wronskian sign and both k normalizations match.

Sources: [dlmf.nist.gov/10.49](https://dlmf.nist.gov/10.49), [dlmf.nist.gov/10.50](https://dlmf.nist.gov/10.50).

### Section 8: Albicker-Griesmaier Theorem 3.2 and Remark 3.3

Pure Dirichlet obstacles, smooth/Lipschitz compact boundaries and connected exterior. G maps H^(1/2) boundary data to the source's outgoing far field; S is the single-layer boundary operator. The factorization does not require interior nonresonance; Theorem 3.2(c) adds that assumption only to claim S is an isomorphism.

The formula matches in the paper's normalization. Its C3=1/(4pi) gives F_AG=4pi F_phys and G_AG=4pi G_phys; in physical normalization the factor is F_phys=-4pi G_phys S*G_phys*. V3 introduces this as 'Its sound-soft factorization', a quotation in source notation, and does not identify that G with Section 7's mathcal G or use the numerical coefficient in a deduction. This source-context distinction is recorded rather than silently conflated.

Sources: [publikationen.bibliothek.kit.edu/1000117730/100668100](https://publikationen.bibliothek.kit.edu/1000117730/100668100).

### Section 8: Albicker-Griesmaier finite-order definition and Lemma 5.2

The order concerns compact self-adjoint operators and the form on a Hilbert space, here angular L2. The exceptional subspace is allowed to depend on the comparison.

The definition, locator, and finite-dimensional limitation in V3 agree exactly. It does not supply a pointwise comparison on delta_d.

Sources: [publikationen.bibliothek.kit.edu/1000117730/100668100](https://publikationen.bibliothek.kit.edu/1000117730/100668100).

### Section 8: Albicker-Griesmaier Theorem 5.3(a)-(b)

D2 is empty; B and D1 are open bounded Lipschitz sets in R^d, d=2 or 3, with R^d minus closure(D1) connected. HB is the Herglotz boundary trace from L2(S^(d-1)) to H^(1/2)(boundary B), in the source's adjoint/duality convention.

Visually verified: (a) closure(B) subseteq D1 implies Re F_D1 <=_fin -HB*HB; (b) B not subseteq D1 implies failure of that inequality. The forward proof repeats closure(B) subseteq D1 and uses compact trace transfer. V3 correctly separates these two different hypotheses; no boundary-contact biconditional is asserted.

Sources: [publikationen.bibliothek.kit.edu/1000117730/100668100](https://publikationen.bibliothek.kit.edu/1000117730/100668100).

### Section 8: Albicker-Griesmaier Theorem 5.5

B,D1,D2 are open bounded Lipschitz sets; k^2 is not a Dirichlet eigenvalue in D1 or B and not a Neumann eigenvalue in D2. Parts(a),(c) use closure(D1) or closure(D2) inside B; converse parts(b),(d) also require connected complement of closure(B union D1 union D2) and piecewise C1 regularity of the tested obstacle boundary.

V3's statement of the additional nonresonance limitation is accurate. It invokes no stronger conclusion or distributional extension from this theorem.

Sources: [publikationen.bibliothek.kit.edu/1000117730/100668100](https://publikationen.bibliothek.kit.edu/1000117730/100668100).

### Section 8: Griesmaier-Harrach Theorem 3.2

d=2 or 3; q1,q2 are real, bounded, compactly supported and strictly greater than -1 almost everywhere. n_j^2=1+q_j. The theorem gives Re integral g conjugate[S_q1^*(F_q2-F_q1)g] >= k^2 integral(q2-q1)|u_q1,g|^2 for all g in V-perp, where V is finite-dimensional.

V3 correctly states the operator, Hilbert-space input restriction, and medium-only scope. It does not apply the theorem to a non-admissible contrast or to delta_d. The initial search paraphrase used >=-1; the actual source definition is >-1 and controls this check. The paper's later erratum addresses Theorem5.3, not the quoted Theorem3.2.

Sources: [www.math.uni-frankfurt.de/~harrach/publications/farfield_monotonicity.pdf](https://www.math.uni-frankfurt.de/~harrach/publications/farfield_monotonicity.pdf).

### Section 8: Galkowski-Marchand-Wang-Zworski phase discussion

The scattering phase is a function sigma(lambda) of frequency for a fixed exterior obstacle. Near sufficiently narrow resonances, the positive Breit-Wigner terms oppose the large-frequency trend. The low-energy discussion separately mentions monotonicity as a function of the obstacle.

The cited distinction is accurate; V3 does not transfer a frequency counterexample into an obstacle-inclusion assertion. Its own Section2 supplies the independent size-winding example.

Sources: [discovery.ucl.ac.uk/10181263/7/Galkowski_23m1547147.pdf](https://discovery.ucl.ac.uk/10181263/7/Galkowski_23m1547147.pdf).

## Dependencies and evidence

Standard analytic dependencies are the nonresonant bounded-domain Dirichlet Green operator and its transposition extension, smooth elliptic boundary regularity, outgoing exterior Dirichlet solvability at real positive frequency, Helmholtz unique continuation, Rellich uniqueness, analytic elliptic regularity, the analytic implicit function theorem, spherical harmonic estimates, and Stirling's formula. Their applications and required assumptions are reconstructed in the ordered checks. In particular, only the imaginary Poisson field is granted smooth classical boundary traces for rough real input.

The main arguments are exact analytic derivations. No floating-point agreement, plot, search absence, model consensus, or hidden formal assumption supplies a proof step. Two gpt-6-astra / ultra supporting auditors independently checked the distributional/nested and shell arguments; the root separately read all sections in order and inspected relevant primary pages. Their agreement is supporting review evidence, not mathematical authority.

## Findings and scope limits

Critical errors: none. Gaps: none. First unproved or false line within the supplied scoped proof: none. All declared verification completion conditions are met.

The shell examples do not provide a prescribed-plane-wave physical same-data pair. Section 9 specifies an eigensubspace and does not determine the dimension of the full eigenspace. The unrestricted uniqueness problem remains outside this verified result. No canonical ledger, workflow state, branch, Goal, or publication was changed.

Section 8 quotes the cited paper's operator normalization. The 1/(4pi) conversion was independently checked and retained explicitly in the reference record; it must not be silently identified with Section 3's unscaled physical far field. No inference in V3 makes that identification.

## Reproducibility and artifact map

- `verification.json`: required strict verdict and summary.
- `statement_checks.jsonl`, `reference_checks.jsonl`, `verification_reports.jsonl`, `failed_checks.jsonl`, `events.jsonl`, `meta.json`: frozen copies of this run's memory records.
- `support/distribution_nested_audit.md` and `support/AG_primary_reference_audit.md`: independent reconstruction notes.
- `references/arxiv_search_raw.json`: real theorem-search requests and responses; no substitute verifier JSON was generated.
- `references/`: downloaded primary PDFs, text extractions, exact DLMF TeX, and inspected page PNGs. Albicker-Griesmaier's PDF has two cover pages: printed pp12-14 are PDF pages14-16. Medium theorem: PDF pages3 and5. Phase distinction: PDF page6.
- `reproduce_reference_checks.ps1`: uses installed tools to re-extract/render source pages and validate output; it installs nothing.
- `STATE_DELTA.json` and `DEPENDENCY_GRAPH.mmd`: scoped result and dependency boundary.
- `CHECKSUMS.sha256`: SHA-256 inventory of the immutable produced artifacts, excluding itself and the runtime-owned `log.md`, which remains open and changing until the worker exits. The runtime archived the original task packet as `prompt.md`; that immutable input is included in the inventory.

To reproduce the mathematical audit, follow the ordered records against the supplied V3 text, check each listed primary formula in its exact context, and repeat the coefficient-growth versus distribution-order comparison. Running a render or JSON validator alone does not prove the mathematics.
