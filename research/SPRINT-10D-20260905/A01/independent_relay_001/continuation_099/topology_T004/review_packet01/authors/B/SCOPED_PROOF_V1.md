# Self-contained proof of the scoped source-annihilator mechanism — V1

AUTHOR_CANDIDATE, not nonauthor-reviewed or verified. This file proves SCOPED_STATEMENT_V1.md only. It preserves the full original coefficient-one source and all walls and modes. It does not claim the original CB/SC alternative.

# Foundation lemma: fixed full exterior solutions and reciprocity

## statement

For a bounded smooth material with connected exterior and fixed real k>0, the outgoing Dirichlet problem is uniquely solvable for smooth boundary data, with its L² boundary-solution extension. The conjugate problem is incoming. Let E^+,E^− be these solvers and Λ^+,Λ^− their material-outward normal derivatives. For smooth f,g,

    ∫Γ f Λ^+g = ∫Γ g Λ^+f,
    Λ^−=(Λ^+)*,
    Im∫Γ conj(f)Λ^+f=γ||(E^+f)^infinity||²,
    γ=k/(16π²),                                         (F1)

under the stipulated exp(ikr)/(4πr) far-field normalization. The last quantity is positive for nonzero f. The boundary-to-far-field map is bounded L²(Γ)→L²(S²). On a fixed smooth one-parameter family of material embeddings, the pulled-back DtN maps depend C¹, with a finite local O(parameter) difference bound from H^s to H^(s−1), for each sufficiently high fixed s.

## proof and exact dependency boundary

The fixed exterior facts can be reconstructed by the complete combined potential D^+μ−iηS^+μ, η real nonzero. Its smooth-boundary trace operator is identity/2 plus operators of order minus one, hence Fredholm index zero on L² and each Sobolev scale. A zero-density-output solution has zero outer Dirichlet trace. Integrating its imaginary Green identity over the fluid up to a large sphere shows zero outgoing far field; the complete outgoing harmonic expansion and continuation make the solution zero throughout the connected exterior. The jump relations give an interior homogeneous impedance condition with nonzero imaginary coefficient; its interior imaginary identity gives zero Cauchy data, hence zero density. The Fredholm inverse gives existence and bounds. These arguments include all surface components, not a single-layer solve with an interior-eigenvalue exception. Smooth regularity follows from the local elliptic boundary equation. Conjugation gives the incoming problem.

For two outgoing solutions, the bilinear second Green identity has vanishing large-sphere limit, since each is exp(ikr) times its full amplitude/r plus lower-order terms. The inner normal of the truncated exterior is minus the material normal, giving the first equality in (F1). Pairing an outgoing field with the conjugate of an incoming one gives the adjoint equality. The first imaginary identity for an outgoing solution gives inner-boundary flux equal to its positive far flux. With amplitude divided by 4π, this flux is k||f^infinity||²/(16π²). Its vanishing implies zero field by the full outgoing expansion, and then zero boundary datum. The full potential representation has a smooth far-field kernel, proving the L² bound.

For the local parameter estimate, extend the material embedding to a smooth ambient diffeomorphism equal to identity near a fixed large sphere. Pull the exterior equation back to the fixed bounded fluid region, using the ENTIRE outgoing spherical DtN on that sphere. The coefficients det(DΨ)(DΨ)^−1(DΨ)^−T and det(DΨ) differ by O(parameter) in their fixed smooth norms. The base weak operator is Fredholm and injective by the preceding uniqueness, so is invertible. A norm-small perturbation has its inverse given by a convergent Neumann series and an O(parameter) difference bound. Local boundary regularity upgrades the solution and normal trace to the asserted fixed Sobolev scales. Conjugation supplies the incoming estimate. This establishes a local family bound, not a uniform resolvent over arbitrary changing geometry.

The same fixed foundation is supplied, with the complete large-sphere radial operator and weak formulation, in inputs/c099/continuation_069/phase063/SUBMITTED_PROOF_REQ2.md, exact appendices 'Full fixed outgoing form' and 'Complete physical exterior and rough-data argument', both read in full. Their proofs, not their verification labels, are the supporting local dependency. The present theorem does not use C069's separate arbitrary-residual inverse-cost theorem. No new external paper theorem is imported as a black box.

# Lemma: full current and outgoing residual identities

## statement

Use the definitions in SCOPED_STATEMENT_V1.md. Then

    q−q_plus=ΛF,
    Im∫Γ conj(F)q=0,
    ℓ(F):=Im∫Γ conj(q_plus)F
         =Im∫Γ conj(F)ΛF=γ||TF||²=M.                    (1)

For arbitrary smooth exterior data f,g, define Q(g)=γ||Tg||². Then

    2γ Re<Tf,Tg>
      =Im∫Γ [conj(f)Λg+conj(g)Λf].                     (2)

## proof

U_--U_+ is outgoing in G_+, with boundary value F, because the incident planes have exactly the same coefficient and direction. Exterior uniqueness therefore identifies it with EF and gives the derivative identity in (1). The vector current Im(conj(U_-)∇U_-) has zero divergence. On every inner wall U_-=0, so integrating over the true bounded shell gives zero outer current. No total field is declared outgoing. Substituting q=q_plus+ΛF gives ℓ(F)=Im∫conj(F)ΛF, with precisely the sign displayed. Apply (F1) to obtain M and its strict positivity for F≠0. Expanding (F1) for f+g and subtracting the two diagonal identities gives (2). Q and T refer only to outgoing residual fields.

# Lemma: explicit source-annihilator by pure Green identity

## statement

For ψ_F=i(q−Λ*F), every smooth real inner normal velocity h satisfies

    (ψ_F,Kh)_R=0,
    (ψ_F,F)_R=−M.                                      (3)

For any real h,t,

    L*ψ_F=(0,−b_F),   b_F=Im(conj(Λ*F)q).               (4)

## proof

Let v=P_-[-a h], g=Kh. It is outgoing; outside Γ its derivative is Λg. Apply the complex second Green identity to conj(U_-) and v on the true shell. The shell's inner normal is -ν_-. Since U_- is zero there and v=-a h, the identity is

    ∫Γ [conj(F)Λg−conj(q)g] − ∫Σ h|a|²=0.             (5)

The inner integral is real because h is real. Taking imaginary parts of (5), and using the adjoint definition, gives

    (ψ_F,g)_R
      =Im∫Γ conj(q)g−Im∫Γ conj(F)Λg=0.

This is a pure fixed-domain Green argument. It does not differentiate a shape path or assume an inverse. The field P_-[-a h] is a physical shape derivative if interpreted through the standard full-boundary differentiation, but that interpretation is not needed to prove (5).

For g=F, the current identity and adjoint relation give

    (ψ_F,F)_R
      =Im∫conj(q)F−Im∫conj(F)ΛF=−M.

Finally the complete real adjoint follows directly from K=-CM_a:

    L*ψ=(-Re(conj(a)C*ψ),Re(conj(q)ψ)).                 (6)

Its first component vanishes for ψ_F by (5); its second is

    Re[conj(q)i(q−Λ*F)]=−Im(conj(Λ*F)q)=−b_F.

This proves (3)–(4), retaining both real components and all zeros of q.

# Lemma: the explicit annihilator is radiating off root

## statement

The incoming inner-background single layer with density ψ_F equals iU_- on Ω and iE_inF on G_+. If F≠0, its incoming far field is nonzero.

## proof

Define z by these two formulas on the two actual fluid pieces. Their traces on Γ both equal iF, so z is continuous. Its derivative jump in the direction ν_+ is

    iΛ_inF−iq=−ψ_F.

Thus (Δ+k²)z=−ψ_Fδ_Γ distributionally on G_-. Its trace on every inner wall is zero; outside Γ it is incoming. The incoming Dirichlet Green layer with this source has the same properties. Their difference is a globally homogeneous incoming field on G_- with zero whole inner trace, so uniqueness identifies them. If its incoming far field were zero, incoming Rellich would give E_inF=0 and hence F=0. Therefore the explicit off-root annihilator is radiating. At F=0 it instead becomes the familiar nonradiating shell field iU_-. This distinction prevents silently replacing the full adjoint by a finite shell eigenspace.

# Lemma: finite actual inner changes lie on a curved constraint

## statement

For two actual inner materials D_0,D_1 with the same fixed outer D_+, let F_j and g=F_1−F_0 be as in the statement. Then

    (ψ_0,g)_R=Q(g).                                     (7)

Real scalar chords and the nonlinear error bound in part B follow.

## proof

The outer field U_+, and hence ℓ and T, are fixed. Both actual residuals satisfy ℓ(F_j)=Q(F_j). Subtracting gives

    ℓ(g)=2γ Re<TF_0,Tg>+Q(g).                           (8)

By q_0=q_plus+ΛF_0 and (2),

    (ψ_0,g)_R=ℓ(g)−2γ Re<TF_0,Tg>,                     (9)

so (7) follows. This proof needs no path between the two inner materials and no shape differentiability. In particular it does not assume that their solids may overlap as fluid; each residual is evaluated only on the enclosing outer wall, where both actual fields exist.

If F_1=λF_0 with λ real, ℓ(F_1)=λM_0 and Q(F_1)=λ²M_0. For M_0>0, λ(1−λ)=0. Both λ=0 and λ=1 remain allowed at this stage.

If F_1=λF_0+e, exact expansion yields

    λ(1−λ)M_0
      =2λγ Re<TF_0,Te>+Q(e)−ℓ(e).                     (10)

Taking absolute values and the stated X operator norms gives A_λ≤C_λ||e||+D_X||e||². Solving this nonnegative quadratic inequality and rationalizing the positive root yields precisely the error floor in B. For L² traces, ℓ is bounded by ||q_plus|| and T is bounded by (F1), so this is an actual nonzero bound at each fixed unmatched pair when λ∉{0,1}. Constants need not remain bounded under a changing construction.

# Lemma: outer real motion can compensate the explicit source moment

## statement

A full radial linear step L(h,t)=cF requires ∫t b_F=cM. If b_F≠0, the least L²-norm real solution of this ONE moment is t=cM b_F/||b_F||².

## proof

Pair the full equation with ψ_F and use (3)–(4): its two sides are -∫t b_F and -cM. Cauchy–Schwarz gives ||t||≥|c|M/||b_F||, with equality at the displayed smooth real t. If b_F=0 and cM≠0, no moment solution exists. For c=-1, adjointness also writes this condition as M+Im∫conj(F)Λ(qt)=0. No outer-DtN shape derivative enters.

This is only one necessary moment. All the other equations remain: where q=0, Kh=cF as a full complex value; globally cF−Kh=q t with a smooth REAL t. No finite-dimensional-cokernel assumption, real divisibility, infinite-mode range estimate or positive-gap nonlinear control is obtained from this scalar compensation.

# Lemma: actual parallel triaxial geometry has a nonzero compensation direction

## statement

The actual finite geometries in part D satisfy, for sufficiently small positive δ,

    ∫Γδ b_δ=δJ+O(δ²)>0,
    M_δ=δ²J+O(δ³)>0,
    J=γ||(P_0a)^infinity||²>0.                          (11)

Thus their exact constant outer moment solution is t_δ=cδ+O(δ²).

## proof

All three ellipsoid semiaxes are positive and distinct. It is a bounded analytic strictly convex embedded ball with connected exterior. For δ>0 smaller than a fixed tubular radius, x↦x+δν_-(x) is the complete embedded outward parallel surface, bounding its parallel body. Strict convexity also follows from the principal-curvature transformation κ_j↦κ_j/(1+δκ_j). The positive normal separation is exactly δ by uniqueness of closest points to a convex body. The outer domain remains a ball with connected boundary and exterior. It remains nonspherical for small δ, since the distinct axial support lengths all increase by δ and their differences remain nonzero. This supplies both topology and finite dimensions without a shared wall.

The actual inner field is smooth in its one-sided collar. On the normal graph, Taylor's formula gives

    F_δ=δa+O(δ²),   q_δ=a+O(δ)

in every fixed pulled-back smooth norm. By the foundation lemma, the pulled-back incoming and outgoing outer DtN maps are Λ_0*+O(δ) and Λ_0+O(δ) in fixed sufficiently high Sobolev operator norms. Therefore

    Λ_in,δF_δ=δΛ_0*a+O(δ²),
    Λ_δF_δ=δΛ_0a+O(δ²).

The area Jacobian is 1+O(δ). Substitution into the definitions of b_δ and M_δ gives

    ∫Γδ b_δ
      =δ Im∫Σ conj(Λ_0*a)a+O(δ²)
      =δ Im∫Σ conj(a)Λ_0a+O(δ²),
    M_δ=δ² Im∫Σ conj(a)Λ_0a+O(δ³).

The adjoint placement and signs have been kept explicit. The common coefficient is J by (F1). It is strictly positive: a≡0 together with U_-=0 on Σ would force U_-=0 by Cauchy continuation, contradicting its original plane at infinity. Thus a is nonzero, and the outgoing solution P_0a has nonzero far field. Every angular mode of this actual nonzero field is retained in its norm; no finite-mode nonvanishing surrogate is used.

The fixed remainder constants are finite. Shrink δ below the tubular radius and below J divided by twice the relevant fixed O(δ²) coefficient, and similarly for M_δ. This proves both strict signs in (11), with no numerical threshold asserted. Division of the two exact nonzero quantities gives t_δ=cM_δ/∫b_δ=cδ+O(δ²), which satisfies the scalar moment exactly. For c=-1 this is an inward displacement of the leading separation size. No claim that it solves the full pointwise Newton equation is made.

# Theorem: scoped source obstruction, finite-chord rigidity and actual joint escape

## statement

Under precisely the hypotheses and definitions of SCOPED_STATEMENT_V1.md, all assertions A–D of that file hold. In particular the exact actual residual direction is absent from the real inner-only range at every unmatched nested pair, while actual finite nonspherical parallel walls possess an outer real direction that compensates the explicit obstruction's moment. This does not solve the remaining complete joint-control range or positive-gap nonlinear endpoint problem.

## proof

The pure Green lemma gives the annihilator and pairing in A. Cauchy–Schwarz gives its approximation floor, and M>0 excludes all nonzero real multiples. The radiating-layer lemma gives the claimed hidden-mode interpretation. The finite-change lemma proves B including the real chord alternatives and the nonlinear error bound. The full real-adjoint and outer-moment lemmas prove C without dividing by q. The actual parallel-geometry lemma proves D and its precise finite, analytic SC geometry. These implications require none of the unproved joint range, nonlinear admissibility or terminal CB/SC claims. The first remaining arrow is the one stated in the scoped statement.

## Reproducibility and limitations

Reproduce the normal signs by integrating on the shell with inner normal -ν_-, and the flux normalization by the complete exp(ikr)/(4πr) asymptotic. Check (5), (9) and (10) directly before applying any shape interpretation. For (11), use only fixed-neighborhood pullback bounds and the full positive radiation form on the actual inner density a. No code, numerical certificate, finite angular truncation, auxiliary incidence, verifier result or hidden formal axiom is used. This proof is an author candidate; its correctness and contribution still require the lead's chosen independent review process.

## Append-only final evidence annotation

After exact C089 optical dedup, the status of this entire object is AUTHOR_RESEARCH / NOT_SUBMITTED, with no acceptance. See CONTRIBUTION_CORRECTION_01.md for A2–A3 antecedent coverage. Earlier mathematical text is preserved. No result here is selected by B as a new carrying CB/SC contribution.
