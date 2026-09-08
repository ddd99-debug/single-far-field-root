Run_id: 20260908T122809Z_49e6a399d660. Statement: # Quantitative finite ambiguity under pairwise exterior connectivity

Fix the original k>0, d in S², and the coefficient-one incident plane wave p(x)=exp(ik x·d). Every obstacle below is a bounded open subset of R³ with C∞ one-sided boundary and connected exterior. Neither the obstacle nor its boundary need be connected. All scattered fields satisfy the outgoing Sommerfeld condition, and far fields use u^s(rθ)=e^{ikr}A(θ)/r+O(r^-2).

For a bounded open set C, let N_C(k²) be the number of real Dirichlet eigenvalues of -Δ on H¹₀(C) not exceeding k², counted with multiplicity.

1. **Uniform localization from one reference field.** Fix one admissible reference D_* and its physical total field U_*. Choose R such that closure(D_*)⊂B_R and |u_*^s(x)|<1 for every |x|≥R. Such an R exists. Every admissible obstacle having the same full complex far field as D_* has closure(D)⊂B_R. No common-exterior connectivity between D and D_* is required for this assertion.

2. **Finite ambiguity for connected pairwise common exteriors.** Let F be any family of distinct admissible obstacles with one common full complex far field. Suppose G_D∩G_E is connected for every D,E in F, and closure(D)⊂B_R for all D in F. Then

   |F| ≤ 2^{floor(N_{B_R}(k²)/2)}.

   In particular F is finite. The family need not be nested, finitely parameterized, or bounded in any derivative norm. The ball restriction can always be supplied by part 1 after choosing a member as reference, but pairwise common-exterior connectivity remains an additional hypothesis.

3. **Sharper entire-collar bound, independent of graph oscillation.** Let D_ref be a nonempty admissible smooth reference obstacle, Γ=∂D_ref, and ν its exterior normal. Choose ρ>0 so Φ(q,t)=q+tν(q) is a smooth tubular diffeomorphism for |t|<3ρ. For any h∈C∞(Γ;R) with ||h||_∞<ρ, let D_h agree with D_ref outside this collar and, inside it, have interior t<h(q). Set C=Φ(Γ×(-2ρ,2ρ)). Any family of distinct such graph obstacles with the same full complex far field has cardinality at most

   2^{floor(N_C(k²)/2)}.

   No bound on ∇h or higher derivatives is assumed. In particular each fixed-data fiber in this chart is finite, and every continuous family of such graphs parameterized by a connected topological space and with constant data is constant. A locally continuous normal-graph family parameterized by an interval is likewise constant.

The spectral count is an exact variational quantity, not a numerical estimate. If C⊂Q for an open cube Q of side L, it can be replaced by the explicit upper bound

   N_Q(k²)=#{(n₁,n₂,n₃)∈N³: π²(n₁²+n₂²+n₃²)/L²≤k²}.

This is a complete scoped theorem. It does not prove global uniqueness, exclude two isolated members of a finite fiber when the bound exceeds one, or handle an arbitrary family with disconnected pairwise common exteriors. It constructs no counterexample for the original coefficient-one plane wave. The original alternatives A/B remain unresolved.

. Proof:
# Quantitative finite ambiguity: complete scoped proof

RH_MODE=RETHLAS_ONLY. Visibility: original problem and the explicitly staged A/B statements; full A/original L1–L5 proof and report and N17 proof/report were inspected before choosing this route. The proof below is self-contained at the standard PDE/variational level. It does not import N17, N18, or an unverified external paper theorem. This is a scoped candidate, not the original global proof.

## Definitions and precise standard inputs

The incident field is p(x)=exp(ik x·d), with the original k>0, d∈S² and coefficient one. An admissible D is bounded, open, has smooth one-sided boundary, and G_D=R³\closure(D) is connected. U_D=p+u_D^s is the physical Dirichlet total field. Define its zero extension

    W_D(x)=U_D(x) for x∈G_D; W_D(x)=0 for x∈closure(D).

Smooth Dirichlet regularity implies U_D is smooth up to each compact boundary patch. Its zero trace therefore makes W_D continuous and H¹_loc on R³, with weak gradient equal to ∇U_D in G_D and zero in D. This follows directly by integration by parts across smooth charts: the possible first-derivative interface term is the trace of U_D, which is zero. On bounded sets these extensions have bounded piecewise gradients and are locally Lipschitz.

We use these standard facts with their full hypotheses:

* A distributional solution of (Δ+k²)v=0 in an open set is real analytic there. On a connected open set, vanishing on a nonempty open subset implies vanishing throughout. One may see analyticity by observing that v(x)e^{ks} is harmonic in the additional real variable s.
* An outgoing Helmholtz solution outside a ball has v(rθ)=e^{ikr}(A(θ)/r+O(r^-2)), uniformly in θ. If A=0 it is zero outside the ball. Expand the solution in spherical harmonics: the radiation condition retains only outgoing spherical Hankel functions, whose nonzero leading coefficients identify every coefficient of A. Analytic continuation then propagates equality on any connected common exterior.
* On a bounded open C, the Dirichlet energy on real H¹₀(C) has compact resolvent and ordered eigenvalues 0<λ₁≤λ₂≤…→∞, counted with multiplicity. The min-max principle implies that if a real subspace E⊂H¹₀(C) satisfies ∫|∇f|²≤k²∫|f|² for every f∈E, then dim E≤N_C(k²). Zero extension into a containing ball proves compactness; the usual variational spectral construction gives the stated principle. No boundary regularity of C is required. In this candidate C is in fact a ball or a smooth collar.
* If f∈H¹ has compact support and zero trace on the boundary of a smooth exterior G, its restriction to G can be used as an H¹₀ test in the weak Helmholtz equation. In the present proof all relevant functions are continuous, locally Lipschitz, and zero pointwise on that boundary. Applying real positive/negative value truncations with threshold ε produces functions supported away from the boundary, which converge in H¹; interior smoothing proves the required density. Thus no unsupported rough-interface test is needed.

These are standard analytic inputs, not quoted paper-specific theorems. No paper_id, theorem_id, or arXiv id is asserted for an imported result. Native arXiv searches were performed and are documented in SOURCE_AUDIT.md; no retrieved paper was needed as a load-bearing premise.

# lemma lem:physical-independence

## statement
For every admissible D, Re U_D and Im U_D are linearly independent over R on every nonempty open subset of G_D. Equal full complex far fields imply equality of physical total fields on the unbounded common-exterior component, and on the entire common exterior if that exterior is connected.

## proof
A relation a Re U_D+b Im U_D=0 on an open set propagates throughout G_D by analyticity. Along x=td as t→∞, it becomes a cos(kt)+b sin(kt)=O(t^-1). Taking t=2πn/k and t=(2πn+π/2)/k gives a=b=0. Rellich's outgoing spherical-harmonic argument in the standard inputs proves the equality assertion, followed by analytic continuation. This is the previously established A/original L1 mechanism; it is explicitly reused, not claimed new. ∎

# lemma lem:uniform-localization

## statement
If closure(D_*)⊂B_R and |u_*^s|<1 on {|x|≥R}, any equal-data admissible D has closure(D)⊂B_R.

## proof
Such an R exists by uniform outgoing decay. If the conclusion fails, choose x₀∈closure(D) maximizing |x| and let r₀=|x₀|≥R. This point belongs to ∂D. Every point t x₀/r₀ with t>r₀ is outside both obstacles and connects to infinity along that ray, so belongs to the unbounded common exterior. The preceding lemma gives equality of the fields on this ray. As t decreases to r₀, smooth boundary continuity for U_D and interior continuity for U_* give U_*(x₀)=0. But |U_*(x₀)|≥1-|u_*^s(x₀)|>0, a contradiction. This uses no assumption on bounded components of the common exterior. ∎

# lemma lem:mutual-zero-traces

## statement
Let D₀,…,D_m have equal full complex far fields and suppose each G_i∩G_j is connected. Then W_j=0 pointwise on ∂D_i for every i,j. At each point of R³, the finite list W₀,…,W_m has at most two distinct values: zero and a single common complex value.

## proof
Fix x∈∂D_i. If x∈closure(D_j), W_j(x)=0 by definition and continuity. Otherwise x∈G_j. Approach x by points of G_i in a small ball contained in G_j. On G_i∩G_j the physical fields are equal by the preceding lemma; continuity and U_i=0 on ∂D_i give U_j(x)=0. This proves the trace assertion.

Away from the union of all boundaries, each point belongs either to the interior of each obstacle under consideration or to its exterior. All nonzero-extension exterior values agree by pairwise connected common-exterior equality. Inside any particular obstacle its extension is zero. At a point on a boundary, the first assertion makes every extension zero. Thus the two-value conclusion holds everywhere. ∎

# lemma lem:joint-energy-space

## statement
Under the preceding hypotheses, fix v_i=W_i-W₀. Suppose all these differences have compact support in a bounded open set C. Let V=span_R{v₁,…,v_m}, a real vector space of continuous complex-valued functions, and n=dim_R V. Then 2n≤N_C(k²).

## proof
The differences are H¹_loc and compactly supported in C, hence belong to H¹₀(C;C). Every v_j and its real and imaginary parts vanish on every ∂D_i by mutual zero traces.

For any real test ψ equal to Re v_j or Im v_j, restrict ψ to G_i. It has compact support and zero boundary trace, so it is an allowed weak test. The real and imaginary parts of U_i satisfy

    ∫_{G_i} ∇(Re U_i)·∇ψ = k²∫_{G_i}(Re U_i)ψ,
    ∫_{G_i} ∇(Im U_i)·∇ψ = k²∫_{G_i}(Im U_i)ψ.

Replace these exterior integrals by integrals of the zero extensions over R³ and subtract the corresponding identities for i=0. Thus the bilinear form

    q(f,g)=∫_C ∇f·∇g-k²∫_C fg

vanishes on every pair of functions in the real span E of all Re v_i and Im v_i. In particular every f∈E has Rayleigh quotient exactly k² when nonzero. This is a form identity on E; it does NOT assert that the zero-extension differences satisfy the Helmholtz equation distributionally across each obstacle boundary. Their second derivatives generally contain interface measures. The zero-trace tests are what remove those measures from this pairing.

It remains to prove dim_R E=2n. Choose v_{i₁},…,v_{i_n} as a real basis of V. Suppose

    ∑_{a=1}^n α_a Re v_{i_a}+∑_{a=1}^n β_a Im v_{i_a}=0

with real α_a,β_a. The finite union of smooth boundaries is closed with empty interior. On each sufficiently small connected open ball avoiding it, every obstacle-membership indicator is constant. If all extensions vanish there, all v_i vanish there. Otherwise choose one obstacle exterior containing that ball, with its physical field U. Pairwise field equality gives

    v_i=c_i U,   c_i∈{-1,0,1}

on the ball, with real constants c_i. The relation becomes

    (∑α_a c_{i_a}) Re U+(∑β_a c_{i_a}) Im U=0.

Physical independence forces both coefficients to vanish. Consequently ∑α_a v_{i_a} and ∑β_a v_{i_a} are zero off the finite union of boundaries, and by continuity are zero everywhere. Real basis independence gives α_a=β_a=0 for all a. Therefore dim E=2n. The min-max principle applied to E gives 2n≤N_C(k²). ∎

# lemma lem:binary-evaluation-count

## statement
Under the preceding hypotheses, the number of distinct obstacles among D₀,…,D_m is at most 2^n, hence at most 2^{floor(N_C(k²)/2)}.

## proof
There exist at most n point evaluations which jointly separate V. To see this, start with the real vector space V. If the current common evaluation kernel is nonzero, choose a nonzero continuous function f in it and a point where f≠0. Evaluation at that point reduces the real dimension of the kernel by at least one. After at most n steps the common kernel is zero.

At each selected point the values of W_i have at most two possibilities. Subtracting the fixed W₀ leaves at most two possibilities for v_i. Consequently the selected evaluation vectors have at most 2^n possibilities. Joint injectivity on V makes at most 2^n of the differences distinct.

Distinct obstacles give distinct differences. Indeed smooth one-sided domains are regular open; distinct D_i,D_j therefore have a nonempty open difference D_i\closure(D_j) or the reversed one. In such a set, one extension is zero and the other is its physical total field. The latter cannot vanish on an open set by physical independence. Thus W_i≠W_j. This proves the count. The n=0 case is included: there is only v₀=0. ∎

# proposition prop:ball-family-bound

## statement
Any equal-data family with pairwise connected common exteriors and closure(D)⊂B_R for every member has at most 2^{floor(N_{B_R}(k²)/2)} distinct obstacles.

## proof
For any finite subfamily choose a member D₀. Outside the finite union of the closed obstacles all physical fields agree; inside every obstacle simultaneously all extensions are zero. Thus each v_i is supported in that finite union, a compact subset of B_R. The preceding lemmas with C=B_R give the same numerical bound for every finite subfamily. If the full family had more elements than that finite bound, selecting one more than the bound would contradict the finite-subfamily assertion. Hence the full family obeys it. Uniform localization supplies an R from any reference member without additional shape assumptions. ∎

# lemma lem:normal-graph-connectivity

## statement
For the collar and graph obstacles in part 3 of the scoped statement, every D_h is admissible, every pair G_h∩G_g is connected, and every equal-data zero-extension difference is compactly supported in C=Φ(Γ×(-2ρ,2ρ)).

## proof
For any continuous b:Γ→(-ρ,ρ), define a collar homeomorphism T_b which is the identity outside |t|<2ρ and maps each normal fiber by the strictly increasing piecewise affine function

    τ_b(q,t) = -2ρ+(b(q)+2ρ)(t+2ρ)/(2ρ),  -2ρ≤t≤0,
    τ_b(q,t) = b(q)+(2ρ-b(q))t/(2ρ),        0≤t≤2ρ.

It fixes ±2ρ, sends 0 to b(q), and has positive slopes. The inverse is given by the corresponding two affine inverses and is continuous in q, so T_b is a homeomorphism of R³. It sends D_ref to the graph domain D_b. If b is smooth, the boundary itself is a smooth embedded one-sided graph even though this convenient auxiliary homeomorphism is only piecewise smooth. Boundedness and connectedness of its exterior follow from the homeomorphism.

For two smooth h,g, their union has graph height max(h,g), a continuous function in the same range. Hence its exterior is G_h∩G_g and is connected by T_{max(h,g)}. This argument imposes no slope bound.

For equal-data h,g, the extensions agree wherever both points are exterior, and vanish wherever both are interior. Every difference is therefore supported in Φ(Γ×[-ρ,ρ]), a compact subset of C. The compactness follows from compact Γ and the tubular diffeomorphism. ∎

# proposition prop:entire-chart-bound-and-continuity

## statement
The entire fixed collar chart has the finite-fiber bound of part 3, independently of derivatives of the graph. A continuous family in this chart with constant data is constant. The same holds for an interval family locally representable as continuous normal graphs.

## proof
Apply joint-energy-space and binary-evaluation-count to every finite subfamily, using normal-graph-connectivity and C equal to the collar. The same finite-subfamily argument as for the ball proves the cardinality bound.

A continuous image of a connected parameter space in a finite subset of the Hausdorff space C(Γ) is a singleton. For an interval family admitting local continuous normal-graph representations, this proves local constancy at every parameter. A locally constant map on a connected interval is constant. This argument requires continuity of the actual graph family, not merely a formal infinitesimal velocity.

Finally, C⊂Q gives λ_j(C)≥λ_j(Q) by zero extension and min-max. Separation of variables on a cube of side L gives exactly π²(n₁²+n₂²+n₃²)/L², n_i≥1. Thus the stated explicit lattice count bounds N_C. No approximate eigenvalue computation enters. ∎

# Exact hostile test: finite ambiguity does not imply uniqueness

Replace only for this auxiliary test the incident plane wave by the entire standing spherical field v(x)=j₀(k|x|)=sin(k|x|)/(k|x|), extended analytically at the origin. For a sound-soft ball B_a, a>0, the unique outgoing scattered field is

    u_a^s(r)=-[j₀(ka)/h₀^(1)(ka)] h₀^(1)(kr),
    h₀^(1)(t)=-i e^{it}/t.

Direct substitution checks the Helmholtz equation, boundary value, and radiation condition. Its full far field is independent of angle and equals

    A_a = i[1-exp(-2ika)]/(2k).

Indeed j₀(ka)/h₀^(1)(ka)=(1-exp(-2ika))/2. Therefore A_{a+π/k}=A_a while dA_a/da=-exp(-2ika) is never zero. Every ball is smooth with connected exterior, and every pair is nested, so pairwise common exteriors are connected. On a bounded radius interval the equal-data fiber is finite and has no nonconstant continuous path, but it may have several members. This is an exact auxiliary demonstration that local injectivity, infinitesimal injectivity, and finite fibers do not imply global injectivity.

This does not refute the plane-wave theorem: the incident field has been changed. In fact the total field here is exp(-ika)sin(k(r-a))/(kr), which has constant phase in every region where the real radial factor is nonzero. Thus the physical independence used to obtain the factor 1/2 in the spectral exponent fails. The older A examples already use standing spherical fields; this calculation is retained specifically to test the new finite-fiber-to-uniqueness arrow, with exact nonzero derivative and periodicity.

## Scope, first open arrow, and reproducibility

The global target remains unresolved. The single first open arrow is: **the finite ambiguity and compatibility conditions above ⇒ absence of a second admissible coefficient-one-plane-wave equal-data obstacle, including configurations with hidden common-exterior components.** The proof does not establish that arrow. The auxiliary example falsifies its incidence-independent version.

For reproduction read statement.md and this proof in order. Check the boundary traces before the energy identity, the real/imaginary dimension doubling before min-max, and the binary evaluation argument before counting. No code execution, floating-point result, numerical eigenvalue, or external paper theorem is required. The author-side native verifier must receive the exact complete statement and this complete proof; its real output and run identity are separate evidence and are not fabricated here.


# theorem thm:quantitative-finite-ambiguity

## statement
# Quantitative finite ambiguity under pairwise exterior connectivity

Fix the original k>0, d in S², and the coefficient-one incident plane wave p(x)=exp(ik x·d). Every obstacle below is a bounded open subset of R³ with C∞ one-sided boundary and connected exterior. Neither the obstacle nor its boundary need be connected. All scattered fields satisfy the outgoing Sommerfeld condition, and far fields use u^s(rθ)=e^{ikr}A(θ)/r+O(r^-2).

For a bounded open set C, let N_C(k²) be the number of real Dirichlet eigenvalues of -Δ on H¹₀(C) not exceeding k², counted with multiplicity.

1. **Uniform localization from one reference field.** Fix one admissible reference D_* and its physical total field U_*. Choose R such that closure(D_*)⊂B_R and |u_*^s(x)|<1 for every |x|≥R. Such an R exists. Every admissible obstacle having the same full complex far field as D_* has closure(D)⊂B_R. No common-exterior connectivity between D and D_* is required for this assertion.

2. **Finite ambiguity for connected pairwise common exteriors.** Let F be any family of distinct admissible obstacles with one common full complex far field. Suppose G_D∩G_E is connected for every D,E in F, and closure(D)⊂B_R for all D in F. Then

   |F| ≤ 2^{floor(N_{B_R}(k²)/2)}.

   In particular F is finite. The family need not be nested, finitely parameterized, or bounded in any derivative norm. The ball restriction can always be supplied by part 1 after choosing a member as reference, but pairwise common-exterior connectivity remains an additional hypothesis.

3. **Sharper entire-collar bound, independent of graph oscillation.** Let D_ref be a nonempty admissible smooth reference obstacle, Γ=∂D_ref, and ν its exterior normal. Choose ρ>0 so Φ(q,t)=q+tν(q) is a smooth tubular diffeomorphism for |t|<3ρ. For any h∈C∞(Γ;R) with ||h||_∞<ρ, let D_h agree with D_ref outside this collar and, inside it, have interior t<h(q). Set C=Φ(Γ×(-2ρ,2ρ)). Any family of distinct such graph obstacles with the same full complex far field has cardinality at most

   2^{floor(N_C(k²)/2)}.

   No bound on ∇h or higher derivatives is assumed. In particular each fixed-data fiber in this chart is finite, and every continuous family of such graphs parameterized by a connected topological space and with constant data is constant. A locally continuous normal-graph family parameterized by an interval is likewise constant.

The spectral count is an exact variational quantity, not a numerical estimate. If C⊂Q for an open cube Q of side L, it can be replaced by the explicit upper bound

   N_Q(k²)=#{(n₁,n₂,n₃)∈N³: π²(n₁²+n₂²+n₃²)/L²≤k²}.

This is a complete scoped theorem. It does not prove global uniqueness, exclude two isolated members of a finite fiber when the bound exceeds one, or handle an arbitrary family with disconnected pairwise common exteriors. It constructs no counterexample for the original coefficient-one plane wave. The original alternatives A/B remain unresolved.

## proof
Uniform-localization proves part 1 without pairwise connectivity. Ball-family-bound proves part 2 using mutual zero traces, the joint energy-space lemma, and binary evaluation. Normal-graph-connectivity and entire-chart-bound-and-continuity prove part 3 and its quantitative cube bound. Every physical step preserves the prescribed k,d and coefficient-one incident plane wave. All additional assumptions and exclusions are explicit. ∎




Use AGENTS.md to verify the above proof for the statement.