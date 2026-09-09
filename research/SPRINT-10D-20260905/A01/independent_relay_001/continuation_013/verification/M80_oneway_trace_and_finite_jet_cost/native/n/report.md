# Fresh independent verification: M80_oneway_trace_and_finite_jet_cost

Run_id: 20260909T102555Z_4b1d77a9e8a6

RH_MODE: AUDIT_RH. Model policy: gpt-6-astra / ultra. Allowed history: the current supplied statement, full proof and appended records; local verifier instructions; primary foundational and contextual sources. No prior verdict is a premise.

Candidate mathematical verdict: `correct`. Critical errors: none. Gaps: none in the claimed T1–T4 and method limits.

Terminal research verdict: `CHECKPOINT`.

The first open arrow is (LG): for every compact K inside the transverse disk and every real analytic f with f(0)=0 and ∇f(0)=0, T_fh=0 near 0 implies h=0. The proof establishes the asserted conditional reduction to this arrow and does not establish the arrow itself.

The completed audit covers all 18 sequential items below, 6 foundational-use checks, 3 contextual-reference checks, and a fresh exact rerun of the 16 supplied rational checks. This is an analytic audit, not a Lean proof or a verdict on the complete bounded-wall/scattering problem.

## Frozen scope and hypotheses

k>0; arbitrary complex finite-order distributions on S²; strict cap along an arbitrary real vector normalized only after separating g=0. T1 and T4 include a₀=1. T3 assumes 0<a₀<1, N≥1 and every nonempty relatively open C in {ω₃>a₀}. The measure cost starts at N=9; the distribution cost at N≥max(m,9) for each fixed m and 0<ε<a₀. The bounded-wall reduction assumes the entire C∞ boundary of a nonempty bounded smooth open set and no Dirichlet simplicity.

## Sequential proof checks

### 1. Statement/common setting and §1: normalization, entireness, Helmholtz equation, injectivity

Status: checked.

1. On compact S² a continuous distribution has one finite global order m; complex distributions are handled by complex linearity, without measure assumptions.
2. Angular derivatives of the exponential through order m are locally uniformly bounded for x in C³; the exponential series converges in C^m locally uniformly, permitting distribution pairing and holomorphic parameter differentiation.
3. Each kernel satisfies (Δ+k²)e^{ikx·ω}=k²(1−|ω|²)e^{ikx·ω}=0, so differentiation under g yields the Helmholtz equation.
4. The ambient distribution H(φ)=g(φ(kω)) is compactly supported on kS². Every test function on S² admits a smooth ambient extension followed by a compact cutoff; hence embedding and scaling are injective.
5. W_g is the Fourier transform of H with positive exponent convention. Fourier injectivity for tempered distributions, hence for compactly supported distributions, yields g=0 when W_g=0.
6. A nonzero distribution has nonempty support. At a supported ω, a≤ω·v≤|v|, giving v≠0 and 0<a₀=a/|v|≤1 before rotating e=v/|v| to e₃. The zero distribution is explicitly separate.

Dependencies: compact-manifold finite-order distribution estimate; Fourier transform injectivity; smooth extension from embedded sphere.

### 2. §1, equations (1)–(2): transverse chart and exact multiplier

Status: checked.

1. Projection ω↦k(ω₁,ω₂) is a diffeomorphism on ω₃>0, with inverse (ξ,p(ξ))/k and positive smooth p=sqrt(k²−|ξ|²).
2. The strict margin a₀>0 places supp(g) in a compact subset of this chart, including when a₀=1 and the support is the pole.
3. A cutoff equal to one near supp(g) defines the pushforward independently of its choice. The chart diffeomorphism preserves support and has inverse action on distributions; distribution derivatives and Jacobians are included in this definition.
4. The projected support lies in |ξ|≤k sqrt(1−a₀²)<k. Pairing with the pulled-back plane-wave kernel gives (1) exactly.
5. At each real z, the transverse Fourier transform is e^{izp}h up to fixed transform normalization. Its compact support makes multiplication by any smooth extension of p from a neighborhood of that support well-defined and independent of extension.
6. Differentiating the entire kernel gives ∂zW=i p(D_y)W. This is a compact-frequency nonlocal evolution identity, with no local Cauchy uniqueness inferred.

Dependencies: distribution pushforward under diffeomorphism; compact-frequency Fourier representation.

### 3. §2/T1: positive-normal plane uniqueness and slope range

Status: checked.

1. At z=c the transverse trace is entire in C² and real analytic on R²; vanishing on a nonempty open real patch forces its real restriction to vanish everywhere by connected analytic continuation.
2. Fourier injectivity implies e^{icp}h=0; the smooth nowhere-zero phase has a smooth inverse near compact supp(h), giving h=g=0.
3. For a general qualifying normal n, compact support has strictly positive n-component and fits the corresponding upper-hemisphere chart. Rotation and translation preserve the argument; translation only multiplies the distribution by a smooth nonzero phase.
4. For n=(−b,1)/sqrt(1+|b|²), Cauchy–Schwarz gives ω·n≥(a₀−|b|sqrt(1−a₀²))/sqrt(1+|b|²). The stated strict slope bound gives a positive numerator.
5. At a₀=1 the support is {e₃}; e₃·n>0 for every finite b. Angular derivative distributions at that support are still covered by the chart and invertible multipliers.

Dependencies: §1; analytic identity theorem; Fourier injectivity.

### 4. §2/T1: graph deviation flat to infinite order

Status: checked.

1. After rotation and translation the qualifying tangent plane is z=0 and the smooth graph satisfies f(0)=0 with every derivative vanishing.
2. Repeated chain rule shows that every derivative at 0 of W(y,f(y))−W(y,0) contains a derivative of f and vanishes.
3. The zero graph trace therefore forces the entire planar trace to have identically zero Taylor series, so it vanishes on a plane patch and T1 gives g=0.
4. Only f(0)=0 and ∇f(0)=0 do not suffice for this argument: second and higher graph derivatives enter the composition. No curved-graph conclusion is claimed.

Dependencies: §2 plane argument; smooth chain rule; analytic Taylor uniqueness.

### 5. §3/T2: exact inclined-plane countertest and bounded-boundary exclusion

Status: checked.

1. The two rational directions have norms one and z-components 4/5 and 1. The nonzero atomic distribution is admissible.
2. Factoring the wave gives e^{ikz}(exp(ik(3x−z)/5)−1), whose real zeros are exactly 3x−z=10πn/k. The factor e^{ikz} never vanishes.
3. At the origin ∂zW=ik(4/5−1)=−ik/5≠0. Thus the displayed zero plane is a regular complex zero hypersurface locally.
4. For n=(−3,0,1)/sqrt(10), the two normal components are −1/sqrt(10) and +1/sqrt(10). On z=3x the induced x-frequencies are both 3k and cancel.
5. The cap-based sufficient slope threshold is (4/5)/(3/5)=4/3; slope 3 lies outside it. This refutes only unrestricted graph uniqueness, not the positive-normal or critical-tangent assertion.
6. The wave is independent of y. For each interior point of a bounded open Ω, the component of its y-line in Ω is a bounded open interval with boundary endpoints in ∂Ω. A zero boundary trace forces the wave to vanish at that interior point.
7. Vanishing on all Ω implies global zero by analyticity, contradicting the explicit wave. Smoothness or connectedness of Ω is unnecessary for this particular exclusion.

Dependencies: analytic identity theorem; elementary topology of bounded open line sections.

### 6. §4/T3, equation (6): radial target and entire continuation

Status: checked.

1. Normalized surface measure integrates rotationally invariant real plane waves as (1/2)∫_{−1}^1 exp(ik|x|s)ds=sin(k|x|)/(k|x|).
2. The radial expression has entire continuation Σ_{j≥0}(−1)^j k^{2j}(x₁²+x₂²+x₃²)^j/(2j+1)!, so its real formula agrees with the entire Fourier transform of σ.
3. At R=π/k and x₀=(0,0,R), J=0 and ∂zJ=−k/π; the zero is regular.

Dependencies: normalized spherical integration; entire power series.

### 7. §4/T3: exact finite-jet interpolation and atom bound

Status: checked.

1. The space indexed by |α|≤N has complex dimension binom(N+3,3); j_N(ω) is exactly the spatial derivative jet of the individual plane wave at x₀.
2. Any complex linear functional annihilating all cap columns equals exp(ikx₀·ω)P(ω), where P is a polynomial of degree at most N.
3. The exponential is nonzero, and C is a nonempty relatively open subset of the connected real analytic sphere. Therefore the real analytic restriction P|S² vanishes on all S².
4. Pairing this functional with the σ integral proves that it annihilates the target jet.
5. Finite-dimensional annihilator duality puts the target in the actual linear span of the cap columns; no closure or limiting density argument is required.
6. A basis extracted from these columns contains at most binom(N+3,3) columns. Their finite complex linear combination defines a finite atomic complex measure supported in C with the exact target jet.
7. The target derivative −k/π≠0 for N≥1 ensures both the measure and its wave are nonzero. No positivity or uniform weight bound is claimed.

Dependencies: real analytic continuation on connected S²; finite-dimensional separation/annihilator duality; equation (6).

### 8. §4/T3, equations (7)–(8): spherical trace jets and their scope

Status: checked.

1. The top of |x|=R is z=x₃−R=f_*(y)=sqrt(R²−|y|²)−R; f_*(0)=0, ∇f_*(0)=0, and Hessian −I/R.
2. Chain rule for derivatives of order ≤N uses only spatial derivatives of W through order N. The interpolated jet hence makes every trace derivative through that order equal to the zero trace jet of J.
3. Matching each finite jet uses a possibly different measure μ_N. It does not construct one wave satisfying infinitely many equations, nor guarantee a real zero graph for any interpolant.

Dependencies: finite-jet interpolation; chain rule.

### 9. §4/T3: first-ball simplicity, smooth division and weighted energy

Status: checked.

1. w=J is strictly positive for 0≤|x|<R because 0≤k|x|<π, and w has simple boundary zero with outward derivative −k/π.
2. For the relevant entire Helmholtz solution u with zero sphere trace, smooth boundary division gives u=t a and w=t b in a signed normal coordinate t, where b is nonzero. Thus v=u/w is smooth up to the boundary; inside the ball division is harmless since w>0.
3. Directly w²∇v=w∇u−u∇w, so div(w²∇v)=wΔu−uΔw=0 using the common Helmholtz eigenvalue.
4. Green integration against conjugate(v) has zero boundary term since w²=0 there and v,∇v are bounded. The remaining real integral is ∫w²|∇v|²=0, also for complex v.
5. Positivity of w and connectedness of B_R force v constant, so u=cJ on B_R and globally for entire u by analyticity.
6. Fourier injectivity on the sphere then gives g=cσ. Since σ has full support and a₀>0 excludes a nonempty open sphere region, strict-cap support forces c=0.
7. Thus every nonzero jet interpolant fails to vanish on the whole original sphere. The proof is specific to the positive first radial ball eigenfunction and uses no general Dirichlet simplicity assumption.

Dependencies: smooth division by a boundary defining function; Green formula; §1 Fourier injectivity; equation (6).

### 10. §5/T3, equations (9)–(11): measure norm lower bound

Status: checked.

1. Matching z-derivatives through order N yields (9) after cancelling nonzero (ik)^j; the phase at x₀ is exp(iπs).
2. For p_N=((1−s)/2)^N, substitution s=1−2u gives I_N=−∫₀¹ exp(−2πiu)u^N du, including the minus sign from exp(iπ).
3. On [5/6,1], cos(2πu)≥1/2; on [0,5/6], −cos(2πu)≤1. Splitting the integral gives Re I_N≤[−1/2+(3/2)(5/6)^{N+1}]/(N+1).
4. For N≥9, (5/6)^{N+1}≤(5/6)^10<1/6. Exact integers are 6·5^10=58,593,750<60,466,176=6^10.
5. Consequently Re I_N<−1/[4(N+1)], hence |I_N|≥1/[4(N+1)]. This uses a sign-controlled real part, not cancellation-free positivity of a complex integral.
6. On the support cap, |exp(iπs)p_N(s)|≤[(1−a₀)/2]^N. Total variation duality yields the stated bound [2/(1−a₀)]^N/[4(N+1)] for 0<a₀<1.

Dependencies: jet moment identity; exact integer comparison; complex-measure total variation estimate.

### 11. §5/T3, equations (12)–(13): all fixed-order distribution norm quantifiers

Status: checked.

1. Fix m≥0, 0<ε<a₀, and a conventional global C^m norm. A fixed smooth cutoff equals one near {s≥a₀} and has support inside {s>a₀−ε}, because the closed cap and lower threshold are separated.
2. q_ε=(1−a₀+ε)/2 lies strictly between zero and one. The cutoff ensures ((1−s)/2)≤q_ε wherever any nonzero product-rule term is supported.
3. For j≤m≤N, the ordinary jth derivative of p_N is bounded by N^j2^{−j}((1−s)/2)^{N−j}. Chain rule on S² only contributes bounded derivatives of s and the fixed cutoff/phase.
4. Using N^j≤N^m and q_ε^{N−j}≤q_ε^{N−m} yields a constant C_{m,ε} independent of N in (12). Dependence on the fixed a₀ and chosen norm/cutoff is harmless.
5. An order-at-most-m distribution on compact S² has finite global C^m dual norm. Multiplication by the cutoff leaves its pairing unchanged because the cutoff is one on a neighborhood of support, also for derivative distributions.
6. Matching z-jets gives the same moment I_N for g_N. For N≥max(m,9), dividing its lower bound by (12) gives exactly q_ε^m q_ε^{−N}/[4C_{m,ε}(N+1)N^m].
7. The lower bound diverges exponentially for every fixed m, ε, and cap. Therefore no sequence with N→∞ can have both uniformly bounded order and uniformly bounded corresponding C^m dual norm.
8. These estimates apply to interpolation of this fixed radial target only. No statement about all possible nodal walls or unconstrained-order sequences follows.

Dependencies: smooth cutoff construction; finite-order distribution continuity; equations (9)–(12).

### 12. §6/T4: height maximum and density of nonzero normal derivatives

Status: checked.

1. Since Ω is nonempty and bounded, its closure is compact. A maximum of the nonconstant linear height x·e cannot occur at an interior point and occurs at p₀∈∂Ω.
2. At a smooth boundary height maximum the tangent plane is orthogonal to e. The local interior lies below the supporting plane, so the outward normal is e rather than −e.
3. The complex normal derivative is continuous on ∂Ω. If it vanished on an open boundary patch, both it and the Dirichlet trace would vanish there.
4. Choose a small ball in a smooth one-sided boundary chart, with no other boundary sheets. Extending W from the Ω side by zero defines a locally integrable distribution.
5. Applying Green's identity to compactly supported test functions produces only W and ∂νW surface terms; both vanish. The zero extension therefore solves (Δ+k²)u=0 distributionally in the ball.
6. Constant-coefficient elliptic analytic regularity makes u real analytic, with no analyticity requirement on the interface. It vanishes on the nonempty exterior side, hence throughout the ball.
7. W then vanishes on an interior open set, forcing global zero by analyticity, a contradiction. Thus {∂νW=0} is relatively closed with empty interior and its complement is dense.
8. This works for complex W and arbitrary Dirichlet multiplicity; it requires no sign or real-valued eigenfunction.

Dependencies: smooth-boundary local graph; Green formula for zero extension; analytic regularity for Δ+k²; analytic continuation.

### 13. §6/T4, equation (14): selection of the regular positive-normal point

Status: checked.

1. Continuity of ν provides an open patch around p₀ with |ν−e|<a₀/2; density supplies q in that patch with ∂νW(q)≠0.
2. For every supported unit ω, ω·ν(q)≥ω·e−|ν(q)−e|>a₀/2, uniformly on support. This proves the claimed weak ≥ margin as well.
3. Real translation and rotation put q at 0 and ν(q) along z; the local smooth boundary graph satisfies f(0)=0 and ∇f(0)=0, and ∂zW(0)≠0.
4. The selected q need not maximize height. Only proximity of its normal to e is needed, so choosing a regular point does not lose the support condition.

Dependencies: previous density result; normal continuity; unit sphere support.

### 14. §6/T4, equation (15): complex implicit graph and common local factor

Status: checked.

1. At 0 the entire complex-valued W has W(0)=0 and nonzero complex derivative ∂zW(0). The holomorphic implicit function theorem gives a unique local holomorphic root graph z=F(y).
2. The existing real smooth graph consists of nearby roots for real y. Uniqueness forces F(y)=f(y) there, so f is real analytic and F is real on real y.
3. Integrating ∂zW along the segment from F(y) to z gives W=(z−F(y))A with A holomorphic and A(0)=∂zW(0)≠0. Shrinking the coordinate neighborhood makes A nonvanishing.
4. On a conjugation-invariant smaller neighborhood, F# is holomorphic and equals F on an open real y set, hence equals F by analytic uniqueness.
5. Conjugating the factorization gives W#=A#(z−F). Translation and rotation are real, so coefficient conjugation has its stated meaning in these coordinates.
6. All factors and identities are local. No entire continuation, exponential-type bound, Fourier support convolution, or global factorization is used.

Dependencies: holomorphic implicit function theorem; holomorphic identity from a real open set; elementary integral factorization.

### 15. §7, equations (16)–(18): analytic trace and exact infinite moments

Status: checked.

1. Real analytic f has a local holomorphic extension. The phase kernel is holomorphic in y with test-function derivatives in ξ uniformly bounded on compact y sets near compact K.
2. Finite order of h therefore makes T_fh holomorphic. Its vanishing near zero is equivalent to every Taylor derivative h(q_α)=0, with derivatives passed through the distribution.
3. With A_i=ξ_i, A_ij=p f_ij and A_ijk=p f_ijk at 0, derivatives of exp(iA) give q₀=1, q_i=iξ_i, q_ij=−ξ_iξ_j+ip f_ij.
4. The third derivative is −iξ_iξ_jξ_k−p(f_ijξ_k+f_ikξ_j+f_jkξ_i)+ip f_ijk. These terms retain the right multiplicities for repeated indices.
5. For f=0, all polynomial moments vanish. They are the Taylor coefficients of the entire transverse Fourier transform, whose identity theorem and injectivity force h=0.
6. For curved f, the additional p-dependent terms do not vanish when only ∇f(0)=0. The flat polynomial-moment induction does not apply.
7. For the spherical f_*, multiplication of each interpolant by the translation phase exp(iπs) gives its nonzero normal-coordinate distribution h. The spatial jet match through N makes every trace equation through order N vanish and retains nonzero normal derivative.
8. Existence for each finite prefix does not produce an annihilator of the full infinite system.

Dependencies: holomorphic dependence under finite-order distributions; chain rule; §1 Fourier injectivity; T3.

### 16. §7, equations (19)–(20): exact nonlinear flattening and chirp test

Status: checked.

1. For U(y,s)=W(y,s+f(y)), physical derivatives are D_i=∂yi−f_i∂s and D_z=∂s.
2. Expanding D_i² gives U_ii−2f_iU_is−f_iiU_s+f_i²U_ss. Summing with U_ss+k²U gives exactly (19).
3. Since U(y,0)=0, all purely tangential derivatives of its trace vanish. At ∇f(0)=0 and U(0,0)=0, (19) reduces to U_ss=(Δf)U_s at the origin, without forcing U_s=0.
4. The graph trace of a single wave has phase y·ξ₀+f(y)p(ξ₀); nonlinear f need not preserve compact transverse spectrum.
5. For f=c y₁² and ξ₀=0, p(0)=k and the trace is exp(ikc y₁²). On a suitable line y₁=t±it its modulus is exp(2|kc|t²).
6. A Fourier transform of a compactly supported distribution has a polynomial times exp(C|Im y|) bound, directly from its finite-order estimate and a compact support cutoff. Along this line that is polynomial times exp(C'|t|), incompatible with the chirp.
7. Thus the old multiplier on the original compact-frequency space cannot simply be reused after flattening. An inverse-defined trace operator would require resolving the kernel issue first.
8. No fixed-frequency injectivity is inferred from local phase nondegeneracy or high-frequency ellipticity.

Dependencies: chain rule; finite-order compact-distribution Fourier growth bound.

### 17. §8 and Statement/exact remaining implication: logical scope

Status: checked.

1. LG is explicitly posed, not proved: for every compact K⊂{|ξ|<k} and every real analytic critical graph f, does T_fh=0 imply h=0?
2. If LG holds, T4 gives such a graph from a hypothesized complete zero wall. Rotation and translation preserve nonzero finite-order angular distributions and the positive normal support margin; §1 then supplies a nonzero compactly supported h in the open disk.
3. Applying LG would force h=0, contradicting W≠0. This conditional implication is valid without multiplicity assumptions.
4. The slanted counterexample does not meet the positive-normal tangent geometry. Finite jets do not meet the full infinite moment constraints.
5. A counterexample to LG would only establish a local graph; completing it to a bounded wall is another requirement. A global bounded-domain argument could also bypass universal LG.
6. Local shared divisibility does not supply global entire factors or growth/support control; no such step is used.
7. The exterior physical scattering field is not identified with an entire strict-cap wave. The physical bridge and original problem remain explicitly unresolved.
8. The first open arrow for this route is general curved-critical-graph trace vanishing ⇒ h=0 (LG). This is an excluded research claim, not a gap in the asserted T1–T4 candidate.

Dependencies: T1–T4; trace operator.

### 18. Appended source/provenance, next-input, arithmetic, integrity and preparation records

Status: checked_with_explicit_provenance_limits.

1. SOURCES_AND_PROVENANCE.md explicitly excludes prior author packets and verdicts from the premises of T1–T4; the proof dependency reconstruction confirms this.
2. The three contextual source descriptions match the inspected primary sources within their declared scope. Their historical reading times and author access history are not inferred from hashes.
3. NEXT_NATIVE_INPUT.md and PREPARATION_SCOPE.md consistently retain LG, complete bounded zero walls, global common-factor growth/support control and the physical scattering bridge as unresolved.
4. The 16-check auxiliary code was freshly run using the authorized installed Python. Every supplied JSON field and check record reproduced exactly, and the executed source reproduces its declared SHA256.
5. An initial copied-code preflight omitted one trailing LF and therefore failed its byte-hash guard before execution. Both attempts are preserved. Restoring the documented source representation (two trailing LFs) exactly resolves the mismatch; there is no arithmetic or proof defect.
6. The original manifest lists 22 files; excluding the three third-party source files leaves the declared 19 text/code files. The stated eight snapshot and three primary-source entries are consistent across the supplied read/source and integrity manifests.
7. The native packet supplies historical manifests and claims of byte copying, not all original third-party/snapshot byte sequences or the historical freeze program. This audit does not authenticate those unprovided historical files, publication export bindings, prior reading acts, or Git state. They are not mathematical premises.
8. The fresh verification boundary supersedes the packet's historical status 'no fresh native verification' for this run only; the author-side status statement describes the preparation snapshot.
9. No previous PASS, scalar obstruction, local Cauchy example, finite scan, numerical residual, or agent agreement was used as evidence for T1–T4.

## Foundational and contextual source checks

The arXiv theorem searches were performed first. Partial or unrelated theorem hits were not treated as matches. The cited papers supply context; the proof's actual foundational uses were checked at their stated hypotheses. Source and query details are preserved in FOUNDATIONAL_AND_REFERENCE_CHECKS.json and retrieval/.

### F1. §1 entireness/injectivity; §2 plane uniqueness; §4 sphere conclusion; §7 flat moments/chirp

Fourier transform is invertible on tempered distributions; compactly supported distributions have entire Fourier transforms bounded by a polynomial times an exponential in |Im z|.

Definition and hypothesis comparison: Compactly supported distributions embed in S′; inverse Fourier transform therefore gives injectivity. The growth estimate applies to distributions, not only measures. Changing the transform sign reverses Im z and does not change the ball bound.

Application check: The ambient sphere distribution, transverse h and translated/modulated distributions are compactly supported. Their kernels use the opposite sign from Dyatlov, handled by reflection. The proof independently derives holomorphic dependence and needs only the easy polynomial/exponential growth direction for the chirp.

Sources inspected: [Dyatlov, Lecture notes for 18.155](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf) (§11.2 Fourier inversion on S′; Theorem 11.31, printed pp. 128 and 132); [Webber and Miller, Compton scattering tomography in translational geometries](https://arxiv.org/pdf/1907.00418) (Theorem 2.3).

Status: matched_and_applicable. No critical errors or gaps.

### F2. §1 compact finite-order distributions/chart; §5 C^m dual norm and cutoff

Compactly supported distributions have finite-order test-function estimates; cutoff multiplication leaves a supported distribution unchanged when the cutoff equals one on a neighborhood of its support.

Definition and hypothesis comparison: The estimate controls finitely many derivatives on a compact neighborhood. Equality of a cutoff only on the support is insufficient for derivative distributions; neighborhood equality is necessary and explicitly present here. A finite atlas transfers the estimate to compact S².

Application check: The proof defines g as acting on smooth scalar test functions and pushes forward by composition. Dyatlov also uses a dual-density manifold convention; its pointwise scalar chart formula is not substituted. In the proof's convention pushforward is directly invertible by the inverse chart and contains the appropriate density Jacobian if a density is introduced.

Sources inspected: [Royer, M1 Distributions–Fourier](https://www.math.univ-toulouse.fr/~jroyer/TD/2021-22-M1/M1-Ch4-en.pdf) (Definition 4.9, Remark 4.10, Lemma 4.48 and Proposition 4.49); [Dyatlov, Lecture notes for 18.155](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf) (§§10.1,13.2 on coordinate changes and manifold distributions).

Status: matched_and_applicable. No critical errors or gaps.

### F3. §§2–4 analytic continuation; §6 F#=F; §7 trace Taylor equivalence

A real analytic function on a connected real analytic manifold that vanishes on an open set vanishes everywhere; holomorphic functions agreeing on an open real slice agree near that slice; real analytic functions admit local holomorphic extensions.

Definition and hypothesis comparison: An open subset of R^n in its standard totally real embedding is a uniqueness set for holomorphic functions; an arbitrary lower-dimensional real set is not. Connected analytic charts propagate real analytic identity.

Application check: Plane variables range over an open R² set; S² is connected real analytic; F and F# agree on a real open y-set. Taylor convergence follows from analyticity, not merely smoothness. The proof distinguishes an infinitely flat smooth deviation from a merely critical curved graph.

Sources inspected: [Lebl, Tasty Bits of Several Complex Variables](https://www.jirka.org/scv/scv.pdf) (§3.1, Lemma 3.1.2 and Exercise 3.1.1; real analytic power-series definition and complexification).

Status: matched_and_applicable. No critical errors or gaps.

### F4. §4 first-ball energy; §6 zero extension across a smooth boundary

Green's first and second identities apply to smooth functions on smooth bounded domains, with boundary terms involving Dirichlet and outward normal traces.

Definition and hypothesis comparison: The identities follow from divergence of u∇v and u∇v−v∇u. They extend componentwise to complex functions. For a local boundary patch, a compactly supported test function removes artificial outer-boundary terms.

Application check: In §4 smooth division is justified by u=t∫₀¹∂t u(y,st)ds and w=t b with b≠0, so the weighted boundary term truly vanishes. In §6 both original traces vanish and cancel the interface terms; no analytic regularity of the boundary is needed.

Sources inspected: [Hunter, Notes on Partial Differential Equations, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf) (§2.5, Theorem 2.23).

Status: matched_and_applicable. No critical errors or gaps.

### F5. §6/T4 zero-extension analytic regularity

Every distributional solution u of (Delta + k^2)u=0 on an open subset of R^n is real analytic (analytic elliptic regularity for the constant coefficient Helmholtz operator).

Definition and hypothesis comparison: The primary source explicitly extends analytic elliptic regularity to distributional solutions. Ellipticity concerns the principal symbol, so the characteristic sphere of the full Helmholtz polynomial does not invalidate interior ellipticity.

Application check: Δ+k² has constant analytic coefficients and principal symbol −|ξ|²≠0 for ξ≠0. Real and imaginary parts separately meet the theorem. As an independent check, e^{kt}u(x) is distributionally harmonic in one more variable because Δ_xu=−k²u; Weyl regularity and analyticity of harmonic functions imply the required local analyticity.

Sources inspected: [Etingof, Representations of Lie groups](https://arxiv.org/html/2401.01446v2) (Theorem 6.6, Corollary 6.7, Remark 6.8(1)); [Hunter, Notes on Partial Differential Equations, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf) (Weyl lemma discussion after Theorem 2.2; Theorem 2.10).

Status: matched_and_applicable. No critical errors or gaps.

### F6. §6/T4 holomorphic graph and nonvanishing local factor

If a holomorphic function W(y,z) satisfies W(0,0)=0 and partial_z W(0,0) is nonzero, then its zero set near the origin is uniquely a holomorphic graph z=F(y).

Definition and hypothesis comparison: For a holomorphic map of (y,z) in C^n×C^m to C^m, vanishing at a point and invertibility of the z-Jacobian give a unique holomorphic root graph in a product neighborhood.

Application check: Here n=2,m=1,W(0)=0 and ∂zW(0)≠0. The pre-existing real graph, kept inside that product neighborhood, is forced to equal the unique holomorphic graph for real y. Nonvanishing of A follows by continuity from A(0)=∂zW(0), and not from a global division theorem.

Sources inspected: [Lebl, Tasty Bits of Several Complex Variables](https://www.jirka.org/scv/scv.pdf) (Theorem 1.3.8 (holomorphic implicit function theorem)).

Status: matched_and_applicable. No critical errors or gaps.

### C1. SOURCES_AND_PROVENANCE.md item 1; no proof dependency

The Cramer-Wold theorem on quadratic surfaces and Heisenberg uniqueness pairs, Grochenig and Jaming arXiv 1608.06738: finite measures supported on quadratic surfaces, uniqueness from hyperplane restrictions.

Definition and hypothesis comparison: The source works with bounded Borel measures and Fourier traces on hyperplanes; the quadratic-surface assertions require their stated direction and exceptional-set hypotheses. Its affine-plane projection test depends on injectivity of the projection on the support.

Application check: It is correctly listed as context. No result is promoted to arbitrary angular distributions or curved-graph injectivity. T1 instead proves its distributional projection argument directly.

Sources inspected: [Gröchenig and Jaming, The Cramér–Wold theorem on quadratic surfaces and Heisenberg uniqueness pairs](https://arxiv.org/pdf/1608.06738v1) (Definition of measure Fourier transform; Theorems 1.2 and 1.4; §2 projection discussion and Corollary 2.3(i)).

Status: context_verified_not_imported. No critical errors or gaps.

### C2. SOURCES_AND_PROVENANCE.md item 2; no proof dependency

Non-harmonic cones are Heisenberg uniqueness pairs for the Fourier transform on R^n, Srivastava arXiv 1507.02624: paraboloid Heisenberg uniqueness pair theorem with symmetry restrictions on finite measures.

Definition and hypothesis comparison: Here the initial HUP definition uses finite Borel measures absolutely continuous with respect to surface measure. The paraboloid theorem further restricts to densities in L¹_sym(S²), defined by equalities among spherical harmonic coefficients across degrees for fixed azimuthal index.

Application check: These hypotheses are not arbitrary finite-order distributions, and the source concerns its full paraboloid trace set. The candidate explicitly declines to apply it to LG. Search mismatch was resolved by opening the correct primary paper; failure of theorem retrieval is not a false-reference finding.

Sources inspected: [Srivastava, Non-harmonic cones are Heisenberg uniqueness pairs for the Fourier transform on R^n](https://arxiv.org/pdf/1507.02624) (Introduction; §4 definition of L¹_sym(S²); Theorem 4.2).

Status: context_verified_not_imported. No critical errors or gaps.

### C3. SOURCES_AND_PROVENANCE.md item 3; no proof dependency

Remarks on Quantum Probability Backflow, Bracken and McGuire arXiv 1608.07644: probability backflow of a free one-dimensional nonrelativistic quantum particle with momentum on a half-line.

Definition and hypothesis comparison: The abstract studies a free nonrelativistic particle on the line and numerical eigenvalue behavior with p₀<p<∞.

Application check: The candidate's one-dimensional momentum-half-line description matches the abstract. No theorem is used to settle a fixed-frequency sphere-supported Helmholtz zero boundary.

Sources inspected: [Bracken and McGuire, Remarks on Quantum Probability Backflow](https://arxiv.org/abs/1608.07644) (Author abstract).

Status: context_verified_not_imported. No critical errors or gaps.

## Independent reconstruction and exact arithmetic

Two additional gpt-6-astra/ultra reviewers reconstructed §§4–5 and §§6–8 independently from the supplied packet. Each returned no errors or gaps. The root also checked those sections sequentially; agreement was not substituted for derivations.

The supplied auxiliary Python code was extracted only from its explicitly named code fence in the current prompt. The mathematical proof was read in its written order and was not split by utility code. Running the source with the authorized installed interpreter reproduced every field of the supplied EXACT_ALGEBRA.json, all 16 check records and the supplied stdout JSON.

The executed code has SHA256 0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47. The first preflight omitted one final LF; the original representation has two. That failed preflight and code are preserved under arithmetic_rerun/, and the successful run is under arithmetic_rerun_v2/. No candidate mathematical content was changed.

## Reproducibility

From the verification workspace, run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T102555Z_4b1d77a9e8a6/rerun_supplied_arithmetic_v2.py'
```

Read SEQUENTIAL_CHECKS.json in order alongside the current prompt.md. Recheck each source using the exact locators in FOUNDATIONAL_AND_REFERENCE_CHECKS.json; the raw retrieval records preserve which theorem-search excerpts were accepted or rejected. The dependency graph marks LG and the global/physical bridges as open.

CHECKSUMS.sha256 seals the newly generated audit artifacts and prompt.md. It excludes itself and the runner-owned log.md, which can continue to change after this worker returns. FINALIZATION.json records successful output persistence and schema validation.

## Scope limitations

Historical file hashes, copy operations and author reading acts for unprovided raw sources/snapshots are not independently authenticated. The supplied manifests are internally consistent, and the reproduced auxiliary code hash is verified, but neither those facts nor historical verification descriptions prove a theorem. No original author files, other workspaces, control state, Git branches, device B, Goal state or runtime environment were modified.

No general curved critical-graph uniqueness, complete bounded strict-cap zero-wall theorem/counterexample, global entire common-factor theorem or original physical inverse-scattering completion is asserted. Those explicit nonclaims are not proof gaps in the present T1–T4 candidate.

