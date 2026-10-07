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

