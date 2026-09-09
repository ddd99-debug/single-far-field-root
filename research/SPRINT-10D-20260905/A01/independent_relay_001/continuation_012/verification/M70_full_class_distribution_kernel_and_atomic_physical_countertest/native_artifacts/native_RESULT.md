# Independent verification result

Run: 20260909T052534Z_f52194a13078  
RH_MODE: RETHLAS_ONLY  
Device: A  
Allowed history: the supplied statement and complete proof, the verification contract, and evidence obtained in this run. No previous author review or verifier verdict is a premise.

Terminal verdict: **CHECKPOINT**, scoped to the still-open original mathematical route.  
Scoped proof-verification verdict: **correct**.  
Critical errors: 0. Gaps: 0.

## Statements and hypotheses

At the original fixed k>0, the first audited theorem says that for every distinct original admissible pair, the distributional kernel of the physical far-field difference is finite-dimensional and injects into the weak k^2 Dirichlet eigenspace of a nonempty bounded open difference set E after a label interchange.

The second audited theorem constructs a finite positive antipodally symmetric atomic probability measure and two nested bounded real-analytic star-shaped obstacles. Their physical distributional difference kernel is exactly the complex span of that measure; its intersection with L2 is zero. Every individual coefficient-one plane wave distinguishes these very same obstacles.

The proof uses bounded smooth one-sided original obstacles with connected individual exteriors. It does not assume connected obstacles, connected obstacle boundaries, a connected common exterior, regularity or finitely many components for E, or spectral simplicity for arbitrary geometries. The far-field normalization and complex-linear distribution convention are retained.

## Dependencies and source audit

The explicitly stated classical dependencies are exterior sound-soft Dirichlet well-posedness, layer-potential mapping and jump relations, Rellich uniqueness, analytic continuation, smooth-domain elliptic regularity, compact Sobolev embedding on a ball, zero extension for H_0^1, Fourier injectivity on compactly supported distributions, and the analytic implicit function theorem. The Sobolev level-set derivative property used in the cutoff argument applies separately to real and imaginary parts.

ArXiv theorem search was performed first for the named Serranho references. Returned results were inspected and were not exact matches. Subsequent built-in web searches and direct primary-PDF inspection located the cited results. The Dirichlet combined-field proof is present at printed pp.24-25; the layer statements are at pp.21-23. The source's connected-boundary setup is disclosed in the supplied proof, and the componentwise Green-identity extension was independently checked. Classical layer results are treated as declared inputs; their onward source citations are not represented as self-contained proofs. [Serranho dissertation](https://d-nb.info/988952734/34).

The archived PDF and excerpt allow direct reinspection. An optional web screenshot request failed with a cache miss; text retrieval and local PDF acquisition succeeded. This did not create a missing mathematical premise.

## Sequential proof audit

### Statement: hypotheses and scope

1. The analytic proof uses k>0, dimension three, bounded smooth one-sided obstacles, and connected individual exteriors G_D=R^3\closure(D). Obstacle components, boundary components, common-exterior components and Dirichlet multiplicity are unrestricted.
2. The distribution action is complex-linear, with L2 embedded using integration without conjugation. Delta_d reproduces exactly the coefficient-one original plane wave and its complete far-field function.
3. The two declared conclusions are finite-dimensional reduction for every admissible pair and an actual analytic-obstacle kernel countertest. Universal exclusion of delta_d is expressly outside the achieved conclusion.

### Definitions and standard dependencies

1. Finite order on compact S2 bounds angular derivatives uniformly on compact subsets of C3, proving holomorphic dependence of v_g, commuting spatial derivatives, (Delta+k^2)v_g=0, and polynomial growth on real x.
2. The combined-field trace identities give interior v=-phi and normal derivative -i eta phi; Green's identity has imaginary part eta integral |phi|^2=0. Summation over finitely many obstacle components preserves the argument. Connected exterior is used for exterior uniqueness; connected obstacle/boundary is not used.
3. Rellich is applied outside a containing ball and unique continuation only on connected open interiors. Entire outgoing uniqueness follows from the flux identity plus Rellich; it does not require regularity of a common boundary.
4. Zero extension and Rellich compactness are used only with H_0^1(E) and a smooth containing ball; smooth boundary regularity is invoked only for original domains and the constructed smooth annulus.
5. The sphere embedding at k>0 has injective pushforward on distributions: any sphere test extends smoothly to a tubular neighborhood. Fourier uniqueness therefore implies g=0 from v_g=0.
6. Analytic implicit function theorem is a local theorem on sphere charts; uniqueness is needed to glue roots.

### Lemma 1. The physical scattering map extends to angular distributions

1. v_g has a smooth complete-boundary trace, so the stated exterior Dirichlet theorem gives a unique outgoing scattered solution with datum -v_g.
2. The smooth parameter family of boundary data may be differentiated to any finite angular order through the fixed continuous linear inverse; applying a finite-order distribution commutes with the solution and far-field maps. Layer-potential far-field expansion gives precisely g_omega(f_D(theta,omega)), not its conjugate or an adjoint action.
3. Total-field vanishing on a nonempty exterior open subset propagates across connected G_D. Then the entire v_g is the negative of an outgoing field outside a ball, hence zero by the entire outgoing uniqueness fact. Injective Fourier pushforward yields g=0.

### Lemma 2. Geometry and boundary vanishing

1. Regular openness converts two mutual closure inclusions into equality. For distinct obstacles one label choice gives the nonempty open D1\closure(D2). It is contained in G2 and is disjoint from closure(G_inf), hence is contained in E.
2. E is open by definition and bounded because the exterior of a large ball is connected and lies in G_inf. Only the unbounded component is used.
3. Equality of full far fields gives equality of scattered and then total fields on G_inf by Rellich and continuation.
4. For a in boundary(E), membership in boundary(D2) gives the original zero trace. Otherwise a is in G2 and boundary(G_inf). A small connected ball rules out a in G1; closure(G_inf) rules out a in interior(D1). Thus a is in boundary(D1), and approaching through G_inf gives U2(a)=0.
5. This boundary classification does not identify fields on hidden components of G1 intersect G2, and assumes no boundary regularity for E.

### Lemma 2. Zero extension and H_0^1(E)

1. Smooth original-boundary regularity gives a uniform bound on grad U2 on the relevant compact subset of closure(G2). Zero boundary limits imply continuity of Psi, including across arbitrary boundary(E).
2. On a segment that exits E, the initial and terminal subsegments end at zero boundary values and have summed length at most the whole segment. This proves a global Lipschitz bound regardless of infinitely many crossings or components.
3. For each epsilon>0, support of eta(|Psi|/epsilon)Psi lies in the bounded closed level set {|Psi|>=epsilon}, contained in E. It is therefore compactly contained in E and admits mollification by C_c^infty(E).
4. The nonlinear cutoff is Lipschitz for the complex-valued Psi viewed as an R2-valued map. Its gradient error is bounded by C|grad Psi| on 0<|Psi|<2epsilon. A Sobolev function has zero derivative almost everywhere on a fixed level set; applied to real and imaginary parts this covers {Psi=0}. Dominated convergence gives H1 convergence.
5. The limit belongs to H_0^1(E). The classical Helmholtz equation on open E passes from compactly supported tests to all H_0^1(E) tests by continuity.

### Lemma 3. Finite-dimensionality in the full distribution space

1. If U_D2^g|E is zero in the weak eigenspace, smoothness makes it pointwise zero on nonempty open E. Lemma 1 then gives g=0, so the restriction is injective.
2. An infinite-dimensional weak eigenspace would admit infinitely many L2-orthonormal elements. Testing the complex weak equation against the eigenfunction gives integral |grad v|^2=k^2 integral |v|^2.
3. Their zero extensions into a ball have squared H1 norm 1+k^2. Compact embedding gives an L2-convergent subsequence, contradicting the fixed sqrt(2) pairwise L2 distances.
4. Only finite dimension is concluded; no regularity of kernel distributions or delta_d exclusion follows.

### Lemma 4. Finite measure, polar cells and whole-ball bounds

1. There are 2N^2 positive summands each of mass 1/(2N^2); duplicate atoms simply add masses. Antipodal symmetry and the complex-linear exponential action give exactly W=N^-2 sum cos(k x dot omega_jl).
2. The area formula d sigma=dz d phi gives equal weights 1/N^2. Triangle inequality splits the chord displacement into radial-cylinder, vertical and azimuthal changes, bounded respectively by sqrt(2/N), 1/N and pi/N. The poles obey the bound and have area zero.
3. The explicit N=10^8 makes 2/sqrt(N)+5/N<1/4000. Integrating with polar axis x gives the exact normalized sphere average J(k|x|)=sin(k|x|)/(k|x|), with its removable value at zero.
4. The angular Lipschitz constants k|x| and k(1+k|x|) bound the scalar cosine and its spatial gradient. Taking positive cell averages proves both estimates uniformly on the whole ball |x|<=(2pi+1)/k, with kR<9; no term enumeration or limiting identification of W is used.

### Lemma 4. Roots, complete analytic boundaries and whole-annulus sign

1. For t=m pi+s and |s|<=1/4, the identity for J' has sign (-1)^m because t cos(s)-sin(s)>0. Using t>11/4 and t<17/4 for m=1 gives numerator>309/128 and denominator<289/16, hence |J'|>309/2312. For m=2, t>23/4 and t<33/4 yield 681/8712.
2. Each derivative bound exceeds 1/20. Integration from m pi to the two collar endpoints gives magnitudes>1/80 and opposite signs. The field error<1/160 preserves endpoint signs; the derivative error<1/40 preserves the radial derivative sign and a lower magnitude>1/40.
3. Intermediate value and monotonicity prove one and only one root in each collar for every theta. The finite analytic W and nonzero radial derivative permit analytic implicit functions on sphere charts; uniqueness glues them globally.
4. Positive analytic radii give embedded analytic sphere boundaries. The collar separation gives strictly nested bounded radial domains including an open neighborhood of the origin. Radial escape proves connected exteriors. The annulus is connected via radial interpolation between the two graphs.
5. The first collar has descending W and the second ascending W, giving negativity after the first root and before the second. On the intervening full interval, |J|>=sin(1/4)/(2pi)>1/40 exceeds the uniform field error. These three regions cover the whole open annulus.

### Lemma 5. Complex Dirichlet eigenspace simplicity

1. w=-W is a strictly positive smooth Helmholtz solution in the connected smooth annulus, zero on both complete boundary components. The radial derivative lower bound implies grad w is nonzero at every boundary point.
2. Smooth elliptic Dirichlet regularity applies to any weak complex eigenfunction by its real and imaginary parts. Such phi vanishes pointwise on the boundary. In a boundary chart with t=w, the displayed integral division formula gives a smooth extension of h=phi/w.
3. Expanding L(wh)-hLw gives w Delta h+2 grad w dot grad h=0. Multiplying by w gives div(w^2 grad h)=0. Integration against conjugate h has zero boundary term since w=0 and h is smooth; its real part is minus integral w^2|grad h|^2.
4. Positivity and connectedness imply a constant complex quotient. W is itself nonzero in H_0^1 of the smooth annulus, so the eigenspace is exactly its complex span; simplicity was proved, not assumed.

### Theorem. Actual geometric kernels can be singular and one-dimensional

1. The entire incident W has exactly zero trace on both whole boundaries. The identically zero scattered field satisfies the outgoing direct problems, and uniqueness proves this is the physical response. Thus F_O1 g=F_O2 g=0.
2. For the nested pair choose D1=O2 (outer) and D2=O1 (inner). G_inf=G_O2 and the difference E is exactly O2\closure(O1), so the injection uses the inner-obstacle total field as stated.
3. Lemma 3 and the independently proved Lemma 5 bound the distributional kernel dimension by one. The nonzero probability measure g is in the kernel, giving equality with span_C{g}.
4. Any nonzero multiple of g has a nonzero atom. Bounded smooth cutoffs shrinking to an isolated atom keep its pairing nonzero, while pairing with an L2 density tends to zero by Cauchy-Schwarz. Thus the L2 kernel is {0}.
5. Antipodal symmetry gives at least two distinct support points to g and every nonzero multiple. No delta_d can equal such a multiple. Hence every coefficient-one single plane wave has a nonzero far-field difference for this same pair at this same k.

### Original-target scope and reproducibility; appended Fraction script

1. The construction disproves the proposed regularity implication for actual physical operators. It supplies neither a single-plane equal-data pair nor universal single-atom exclusion for arbitrary pairs.
2. The first open original arrow is exactly: distinct original admissible D1,D2 imply delta_d not in K(D1,D2). Arbitrary geometry and multiplicity remain inside this unresolved quantifier.
3. The supplied Python code uses only exact Fraction comparisons for rational constants. It does not test PDE facts, evaluate the finite wave, certify scattering numerically, establish a formal proof, or replace mathematical reasoning.
4. PUBLIC_SOURCES.md, PHYSICAL_RESPONSE.md, operator_countertest, blueprint.md and earlier reviews are mentioned as context/reproducibility records, not premises used in either complete supplied proof.

## Scope and first open implication

There is no first unsupported or false line within the two supplied scoped proofs. Their conclusions are established using the declared standard dependencies.

The original mathematical problem is unresolved. Its one first open implication remains:

```text
distinct original admissible D1,D2
=> delta_d not in K(D1,D2).
```

The atomic superposition is used as a physical-operator countertest to distributional-kernel regularity. It is not a single-plane equal-data example. The finite-dimensional reduction does not exclude an arbitrary prescribed single atom. No original target, canonical ledger, workflow, Git branch or Goal status was changed. No Lean build, formal axiom audit, wave-sum computation or numerical scattering certificate is claimed.

## Reproducibility and evidence

The complete item and reference records are in audit_records.json and in the current run's memory channels. Raw arXiv search responses are in reference_search_raw.json. The source PDF is Serranho_2007.pdf.

Execute the verbatim supplied script with the already installed authorized interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T052534Z_f52194a13078/check_exact_bounds.py'
```

It exited successfully and all eight Fraction checks returned true. The raw standard output is check_exact_bounds.stdout.json. This checks rational bounds only; the mathematical audit, rather than those arithmetic tests, checks the PDE and geometric conclusions.

The two bounded independent review tasks explicitly requested gpt-6-astra with ultra reasoning; the local verifier configuration matches. Effective backend identity beyond configuration and request metadata is not independently attested. The root verifier reconstructed the proof steps; agreement between helpers was not used as proof evidence.

CHECKSUMS.sha256 covers the immutable current-run artifacts and supplied prompt. The controller-owned live log.md and the checksum file itself are excluded from the manifest.
