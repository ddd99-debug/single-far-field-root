# C088 R2: the coupled trace annihilator and its geometric defects

RH_MODE=RETHLAS_ONLY. New history-aware author context. Requested gpt-6-astra / ultra; effective backend UNVERIFIED. No independent verification is claimed. Original target UNRESOLVED.

## 1. Exact objects, hypotheses and dependencies

Fix the original k>0. D1,D2 are the original smooth bounded sound-soft obstacles with connected exteriors Gj. Their boundaries may have several components. The normal νj points from material into fluid. The incident testing field is Hh(x)=∫S² exp(ikx·ω)h(ω)dω. U1^h=Hh+s1^h is the actual solution for the complete D1, q1^h=∂ν1U1^h, and W1^h is U1^h in G1 and zero in its own solid. No independent choice of its two traces is assumed.

All angular inner products are linear in the first entry. The normalization is s(rθ)=exp(ikr)f(θ)/(4πr)+O(r^-2), S1=I+ikF1/(8π²). Define

    Y=H^{-1/2}(Γ1) × H^{1/2}(Γ2),
    T h=(q1^h, γ2 W1^h),
    B(f,g;h)=⟨f,q1^h⟩Γ1 − ⟨g,γ2 W1^h⟩Γ2,

where (f,g)∈H^{1/2}(Γ1)×H^{-1/2}(Γ2), and these sesquilinear dualities reduce to f conjugate(q) and g conjugate(W) for smooth functions. This is a signed dual pairing, not the Hilbert-space Riesz identification of the two trace factors.

For smooth h, W1^h is globally H1 on each bounded ball. The usual trace map onto the original smooth Γ2 therefore defines its H^{1/2} trace even at nontransverse contact, coincident patches or infinitely many intersections. This avoids restriction of a rough density to an exposed wall subset. The response kernels are smooth in h, so T extends boundedly from angular L2 into Y.

The complete staged C087 REQ3 statement and proof, including Appendix A, were read. The carrying classical facts are: outgoing exterior Dirichlet well-posedness for every real positive k, Rellich's lemma, unique continuation, whole-space zero-extension identity (Δ+k²)W1=q1δΓ1, surface single-layer mapping H^{-1/2}→H1_loc, and physical unitarity of S1. These facts and their exact smooth-domain hypotheses are reproduced or explained below as used. REQ3's accepted status is not a premise. No searched paper theorem is imported without its proof.

## 2. An explicit outgoing realization of every dual pair

Let Φk(x,y)=exp(ik|x-y|)/(4π|x-y|), so (Δ+k²)Φk=-δy. Write

    L2 g(x)=∫Γ2 Φk(x,y)g(y)ds_y.

L2g belongs globally to H1_loc, is outgoing, and satisfies (Δ+k²)L2g=-gδΓ2. For rough g the formula is the surface-distribution convolution. Its global H1_loc property follows from the local Fourier symbol of a single-layer potential (order -1 in the tangential variables); away from Γ2 its kernel is smooth. This is the same trace regularity used in the layer construction in REQ3 Appendix A3.

Let P1a be the unique outgoing solution in G1 with Dirichlet trace a∈H^{1/2}(Γ1). It exists at every k>0: a combined layer (Dk-iLk)ψ leads to (I/2+Kk-iLk)ψ=a, an index-zero Fredholm operator on H^{1/2}. A kernel vector produces an interior field satisfying ∂νu=iu; imaginary Green identity gives zero interior Cauchy data, while exterior Dirichlet uniqueness gives zero exterior field. The jump relations force ψ=0. Thus the inverse and P1 are bounded. This does not exclude any interior Dirichlet eigenvalue.

Set

    V(f,g)=−L2g + P1(f+γ1L2g) in G1.                 (2.1)

Then V is outgoing, has trace f on Γ1, and satisfies

    (Δ+k²)V=gδΓ2 in G1.                            (2.2)

Here the source equation is a distributional equation on the true G1. Parts of Γ2 in the first material are not falsely treated as physical source sheets in G1. Formula (2.1) automatically cancels their exterior action, and sources on coincident patches also cause no ambiguity. Uniqueness follows by subtracting two such fields: the difference is a homogeneous outgoing solution in all of G1 with zero complete Dirichlet trace.

### The exact duality calculation

Let Flux_R(v,U)=∫∂BR(∂rv conjugate(U)−v∂r conjugate(U)). First take smooth f,g,h; passage to the stated Sobolev spaces follows from their bounded maps and dualities. Whole-space distributional Green identity for L2g and W1^h gives

    Flux_R(L2g,U1^h)
      =−⟨g,γ2W1^h⟩−⟨γ1L2g,q1^h⟩.              (2.3)

Indeed the two volume sources are −gδΓ2 and q1^hδΓ1. This form retains both original walls even when they meet. The identity is justified weakly by smooth regularization on a containing ball and continuity in H1 and the surface dualities; it does not split Γ2 by characteristic functions.

On the true G1, ordinary Green identity for P1a and U1^h gives

    Flux_R(P1a,U1^h)=−⟨a,q1^h⟩,                  (2.4)

because the exterior-domain inner normal is −ν1 and U1^h has zero trace. Substituting a=f+γ1L2g in (2.3)–(2.4) proves

    Flux_R(V(f,g),U1^h)=−B(f,g;h).                 (2.5)

At infinity, let v∞ be the normalized far field of V. The total-field asymptotic, with all constants, is

    U1^h(rθ)=(-2πi/k) exp(ikr)S1h(θ)/r
                  +(2πi/k) exp(-ikr)h(-θ)/r+O(r^-2).

Pairing the outgoing expansion V=exp(ikr)v∞/(4πr)+O(r^-2) with this expansion gives

    lim Flux_R(V,U1^h)=−⟨v∞,S1h⟩.

The outgoing/outgoing contribution has factor 2ik·(1/(4π))·(2πi/k)=−1. The outgoing/incoming mixed term cancels in the Wronskian. Consequently

    B(f,g;h)=⟨S1* v∞,h⟩.                         (2.6)

S1 is unitary: its incoming/outgoing total flux gives equality of angular norms, and I+compact with index zero upgrades the isometry to a surjective isometry. Thus (2.6) yields the exact annihilator

    N := ann(ran T)
      = {(f,g): V(f,g)∞=0}
      = {(f,g): V(f,g)=0 outside a sufficiently large ball in G1}.   (2.7)

The last step is spherical Rellich, followed by continuation in the unbounded component of G1\Γ2. It does NOT continue across Γ2 or through other material. The closed range is exactly N-annihilator in Y, by the Hahn–Banach separation theorem applied to the norm closure of ran T.

Equation (2.7) keeps every bounded component of G1\Γ2. In particular both D2∩G1 and hidden common-fluid components may carry V. Their deletion would change N.

## 3. Separated complete walls: exact finite resonance defect

Add the explicit scoped hypotheses closure(D1)∩closure(D2)=∅ and connected H=R³\(closure(D1)∪closure(D2)). These hypotheses are not imposed on the original unrestricted problem.

Let

    E2={φ∈H1_0(D2):(Δ+k²)φ=0}.

Then

    N={(0,−∂ν2φ): φ∈E2}.                         (3.1)

Proof: if (f,g)∈N, V vanishes in H by Rellich and continuation. All of Γ1 is approached from H, so f=0. On D2 the field φ=V is homogeneous; its value trace on Γ2 is zero by global H1 continuity, hence φ∈E2. Across Γ2 its exterior normal derivative is zero and its interior normal derivative is ∂ν2φ. Therefore its distributional source is −∂ν2φ δΓ2, so g=−∂ν2φ. Conversely the zero extension of any such φ into G1 satisfies (2.2), has zero trace on Γ1, and is compactly supported. Uniqueness in (2.1) proves membership in N.

E2 is finite-dimensional: its energy identity controls H1 by L2, and compact embedding H1_0(D2)→L2 makes its unit sphere compact; an infinite-dimensional normed space cannot have a compact unit sphere. The normal map on E2 is injective by zero-Cauchy-data continuation, so the exact defect dimension is dim E2, with every resonant mode retained.

In particular

    closure ran T
      = H^{-1/2}(Γ1) × {b∈H^{1/2}(Γ2):
                          ⟨∂ν2φ,b⟩=0 for every φ∈E2}.   (3.2)

This is genuinely a product in this geometry, with a precise resonance defect. It is not a theorem of product density for arbitrary two walls.

### Actual original plane: a concrete localized test

The trace b=p_d|Γ2 satisfies all conditions on the second factor in (3.2): Green's second identity on D2 for φ∈E2 and p_d gives ∫Γ2∂ν2φ conjugate(p_d)=0. Thus there is a sequence of smooth angular densities h_n with

    q1^{h_n}→0 in H^{-1/2}(Γ1),
    U1^{h_n}|Γ2→p_d|Γ2 in H^{1/2}(Γ2).             (3.3)

There is no uniform angular norm bound; none is used. The h_n are analysis tests on the unchanged D1, not new measured same-data incidences.

For the actual dual pair f=U2^d|Γ1 and g=q2^d,

    B(f,g;h_n)→−∫Γ2 q2^d conjugate(p_d)=f2(d).     (3.4)

The equality uses the exact physical representation s2=−L2q2 and hence f2(θ)=−∫Γ2q2(y)exp(-ikθ·y)ds_y. The optical theorem in this normalization gives

    Im f2(d)=k/(16π²)||f2||²_{L2(S²)}>0.            (3.5)

To check the constant, S2*=I−icF2* and S2*S2=I give Im F2=(c/2)F2*F2, c=k/(8π²). Both sides have smooth kernels; their diagonal at d is (3.5), without an L2 norm of δd. The far field f2 cannot vanish: Rellich would give s2=0, contradicting the coefficient-one plane's nonzero value on the nonempty whole wall Γ2.

Therefore the actual pair is not in N. This excludes original same-data equality for separated obstacles under the stated connected-common-exterior hypothesis, including all interior resonances. It is a classical scoped consequence now expressed by an exact trace-localization test, not an asserted new unrestricted uniqueness theorem.

## 4. Strictly nested walls: an infinite-dimensional graph

Instead assume closure(D1)⊂D2 and set Ω=D2\closure(D1). Define

    Z={w∈H1(Ω):(Δ+k²)w=0, γ2w=0}.

Then the exact annihilator is

    N={(γ1w,−∂ν2w):w∈Z}.                         (4.1)

Every complete inner and outer component is retained. The normal ∂ν2 is the outward normal of Ω at its outer wall; at the inner wall the outward normal of Ω is −ν1.

Proof: an annihilating V is zero in G2, so its restriction w to Ω has zero outer trace. Its Γ1 trace is f, and its derivative jump at Γ2 gives g=−∂ν2w. Conversely extend any w∈Z by zero into G2. Because γ2w=0, this is H1 in G1, its source is −∂ν2w δΓ2, and it has boundary γ1w. It is compactly supported, so (2.7) applies.

The normal trace is understood weakly in H^{-1/2}. Near Γ2, w has zero Dirichlet data and homogeneous PDE, so it is smooth there away from possible rough Γ1 boundary data; positive separation supplies such a collar.

Z is infinite-dimensional. For boundary values f on Γ1 and zero on Γ2, the bounded-domain Dirichlet problem is solvable subject to only finitely many compatibility functionals against the full Dirichlet eigenspace E of Ω. One direct proof is to choose any H1 lifting F with these traces, seek z∈H1_0(Ω) solving (−Δ−k²)z=(Δ+k²)F, and expand the compact Dirichlet resolvent eigenbasis. Solvability is equivalent to vanishing against the finite k² eigenspace. The space of smooth f satisfying finitely many such linear conditions is infinite-dimensional. The map in (4.1) is injective: zero γ1w and zero outer normal plus zero outer value force w=0 on each component by Cauchy continuation. Each shell component has an outer boundary; otherwise its ambient connected G1 component could not reach infinity. Thus N is an infinite-dimensional closed subspace, rather than a finite exceptional correction to product density.

The actual first dual trace is f=W2^d|Γ1=0. Taking that slice in (4.1) yields exactly

    N∩({0}×H^{-1/2}(Γ2))
       ={(0,−∂ν2φ):φ∈E},
    E={φ∈H1_0(Ω):(Δ+k²)φ=0}.                      (4.2)

This is an equality for this trace-annihilator slice. It makes NO assertion that E equals the radical of REQ3's volume form. A different operator is being characterized. All of E survives.

## 5. The actual substitution and why the general step is only equivalent

For arbitrary original geometry, let f=γ1W2^d and g=q2^d. The global sound-soft representation is

    W2^d=p_d−L2q2^d.

It follows from the distributional zero-extension equation and exterior representation; inside its own solid the same layer equals p_d. Therefore f+γ1L2q2^d=γ1p_d. Since P1(γ1p_d)=−s1^d,

    V(f,g)=−L2q2^d−s1^d=W2^d−U1^d in G1.         (5.1)

Its far field is f2−f1. Consequently the general compact-support condition (2.7), specialized to actual data, is exactly original far-field equality. It adds no unexplained coercivity or independent normal-trace freedom.

At a hypothetical nested matching pair, (5.1) gives w=−U1^d|Ω∈E. This field is nonzero by unique continuation and the impossibility of a coefficient-one plane being outgoing. Formula (4.2) returns precisely q2^d=−∂ν2w. It gives no contradiction. The first unproved original arrow is exclusion of this actual compactly supported adjoint configuration with every original wall source and hidden common-fluid component retained.

## 6. Hostile tests, including unchanged common material

### Diagonal equality

If D1=D2, then γ2W1^h=0, so T h=(q1^h,0). The normal traces q1^h are dense in H^{-1/2}(Γ1), as follows directly from (2.6) with g=0 and exterior uniqueness. Thus N={0}×H^{-1/2}(Γ1). The actual pair (0,q1^d) lies in N and V=0. Formula (2.1) gives the same result because L1g is homogeneous in G1 and is exactly the outgoing Dirichlet lift of its own trace. No diagonal contradiction occurs.

### Exact nested radial resonance

For a<r<b, put t=b−a and w(r)=sin(k(b−r))/r. Then

    f=w(a)=sin(kt)/a,   g=−w'(b)=k/b.

These data belong to (4.1) for every t. The actual constant-angular total test field outside B_a is U_a(r)=A sin(k(r−a))/r, A=√(4π)exp(−ika)/k, with q_a=A k/a. Direct substitution gives

    ∫Γa f conjugate(q_a)−∫Γb g conjugate(U_a)=0.

At t=π/k, f=0, w≠0, and g is in the exact E normal-trace component. The actual auxiliary constant Herglotz response q_b is a nonzero scalar multiple of g, so it is correctly permitted. This remains auxiliary illumination, not the original plane.

For the ORIGINAL plane, the ℓ=1 partial wave cannot vanish at the outer wall when kb=ka+π. If A0=ka, B0=kb, elementary spherical Bessel formulas yield

    j1(B0)y1(A0)−j1(A0)y1(B0)
       =(A0−B0)/(A0²B0²)=−π/(A0²B0²)≠0.

The plane has a nonzero ℓ=1 zonal coefficient in its own direction. Thus this exact radial resonance does not produce a plane-wave counterpair. The supplied exact algebra script checks the determinant and the radial annihilation without numerical approximations.

### Actual reflected separated balls

For the unchanged C087 diagnostic D1=B_{2/k}(−4e/k), D2=B_{2/k}(4e/k), e⊥d, the relative real scalar vanishes, while the full far-field difference is nonzero. These are separated balls with connected common exterior, so (3.3)–(3.5) supplies an annihilator test that cannot vanish. It is compatible with the exact translation law f2(θ)=exp(−8iθ·e)f1(θ) and with the strictly positive imaginary relative scalar. The method never equates a zero real scalar to B=0 for all tests.

### Common background is not removable

Let D1=C∪A and D2=C∪B, where the three complete smooth material closures are pairwise separated, each relevant exterior is connected, and their joint exterior is connected. This is only a diagnostic geometry. On the common wall ΓC, W1=0 and the second dual component is invisible. Applying the same argument in G1 gives

    N={(f=0, g):g|ΓC arbitrary,
                    g|ΓB=−∂νφ for φ∈E(B)}.       (6.1)

If the actual pair lies in this N, the layer carried by q2 on ΓB is zero outside B. The surviving actual field is the response U_C to the whole common background C, and equality requires U_C=0 on both extra full walls ΓA and ΓB. Thus component cancellation need not force the COMPLETE scattered field to vanish. In particular −∫ΓB q2 conjugate(p_d) is only the component's forward amplitude, not f2(d); it can vanish while scattering from C remains nonzero. Applying (3.5) to this component would silently delete unchanged common material. This attempted extension is rejected.

## 7. Evidence grade, terminal effect and next executable action

This is an author-side complete scoped derivation, with exact symbolic hostile tests. It has not been submitted to an independent verifier, and no formal proof is claimed. The separated exclusion and nested trace graph do not resolve either original endpoint. General geometry still reduces, after exact physical substitution, to the original compactly supported difference condition.

The executable alternative furnished by this packet is the exact separated localization target (0,p_d|Γ2), plus the ℓ=1 determinant test that rules out mistaking the exact radial auxiliary shell resonance for a plane pair. A next global attempt must address the actual compactly supported V with hidden pockets and all remaining wall sources; another abstract annihilator reformulation alone will not close that arrow.

## 8. Reproduction

Read equations (2.1)–(2.6), check the two signs from (Δ+k²)Φ=−δ and exterior inner normal −ν1, then prove the two geometry statements by continuation and derivative jumps. Run `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_082/tasks/R2/exact_tests.py` from the workspace. The script uses standard-library rational polynomial algebra only. Its output is an exact identity check, not numerical certification of obstacle equality.

Terminal verdict for this lane: CHECKPOINT.
