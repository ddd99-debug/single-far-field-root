# Scoped source-annihilator and joint-control escape theorem — V1

Evidence level: AUTHOR_CANDIDATE. This object has not received nonauthor review or verification. It is not CB/SC uniqueness or an exact same-data pair. Earlier author files are preserved unchanged. The theorem is source-dependent and elementary in its Green/optical foundation; no worldwide novelty claim is made.

## Hypotheses and definitions

Fix the original k>0, d∈S² and p(x)=exp(ik d·x) with coefficient exactly one. Let D_- and D_+ be nonempty bounded one-sided C∞ materials with connected exteriors, closure(D_-) compactly contained in D_+, and connected shell Ω=D_+\closure(D_-). All walls are retained, with normals pointing from material to its exterior. Let U_-=p+s_- and U_+=p+s_+ be their actual sound-soft fields; only the scattered parts are outgoing. On Σ=∂D_- and Γ=∂D_+ define

    a=∂ν_-U_-,  F=U_-|Γ,  q=∂ν_+U_-,  q_plus=∂ν_+U_+.

Let P_- be the complete outgoing inner Dirichlet solver. For smooth REAL h on Σ and t on Γ put

    Kh=Tr_Γ P_-[-a h],  L(h,t)=Kh+qt.

Let E and Λ be the full outgoing exterior Dirichlet solver and DtN for D_+, and let Λ_in=Λ* be the incoming adjoint under the complex L² pairing. Let T map outer Dirichlet values to the complete far field normalized by exp(ikr)/(4πr); set γ=k/(16π²) and

    Δf=T F=f_--f_+,  M=γ||Δf||²,
    ψ_F=i(q−Λ_in F),  b_F=Im(conj(Λ_in F)q).

Complex outputs are paired as real vectors: (ψ,g)_R=Re∫Γ conj(ψ)g. No shell eigenvalue, q-nonvanishing or analytic inverse is assumed.

## A. Explicit actual-source annihilator and exact inner-only nonmembership

For every real h,

    (ψ_F,Kh)_R=0,       (ψ_F,F)_R=−M.

If F≠0 then M>0, ψ_F≠0, and cF is not in the real range of K for every nonzero REAL c. Quantitatively

    ||Kh−cF||_(L²Γ) ≥ |c|M/||ψ_F||_(L²Γ).

These statements apply to analytic or weighted classes of real controls as subsets of the same physical controls. No smoothing argument or derivative of the scattering map is needed for the proof. The incoming background layer associated with ψ_F equals iU_- in Ω and iE_in F in G_+. It radiates whenever F≠0. Thus it is an explicit radiating inner-control annihilator, not a shell eigenmode mistakenly assumed to be nonradiating.

## B. Exact finite-change identity, real chords and nonlinear error floor

Keep D_+ fixed and let D_0,D_1 be any two admissible actual inner materials strictly inside it, each with the same fixed coefficient-one p. Put F_j=U_(D_j)|Γ, g=F_1−F_0, M_0=γ||T F_0||² and ψ_0 from A for D_0. Then

    (ψ_0,g)_R=γ||Tg||².

If F_0≠0 and F_1=λF_0 with λ REAL, then λ∈{0,1}. The λ=0 alternative is an exact match with the fixed outer material; it is NOT excluded. The λ=1 alternative means identical residuals/data, not necessarily identical inner materials.

More generally write F_1=λF_0+e. In any real normed trace space X on which ℓ(g)=Im∫conj(q_plus)g and T are bounded, let

    A_λ=|λ(1−λ)|M_0,
    C_λ=||ℓ||_(X*)+2|λ|γ||T F_0|| ||T||_(X→L²),
    D_X=γ||T||²_(X→L²).

Then A_λ≤C_λ||e||_X+D_X||e||_X². If A_λ>0, this gives the positive lower bound

    ||e||_X ≥ 2A_λ/(C_λ+sqrt(C_λ²+4D_XA_λ)).

For example X=L²(Γ) is valid here. This is a fixed-pair, source-dependent nonlinear error floor, not a uniform lower bound over changing geometries or a barrier to curved actual paths.

## C. What outer motion must supply, including q zeros

The complete real adjoint of L is

    L*ψ=(-Re(conj(a)C*ψ), Re(conj(q)ψ)),
    C=Tr_ΓP_-.

For the explicit ψ_F, L*ψ_F=(0,−b_F). Therefore every full radial linear step L(h,t)=cF, c REAL, necessarily satisfies

    ∫Γ t b_F=cM.

If b_F≡0 and F≠0, no such step exists for c≠0. If b_F≠0, the smooth real t=cM b_F/||b_F||² satisfies this ONE moment with minimum L² cost |c|M/||b_F||. It need not satisfy the rest of the equation or the other adjoint and exact-range conditions. For Newton c=−1, the moment is M+Im∫conj(F)Λ(qt)=0.

No division by q occurs. At each q=0 point the entire complex equation Kh=cF still must hold; globally cF−Kh must belong to q C∞(Γ;R). No hidden shell modes, radiating dual modes, geometric symmetries or smoothness/weighted-range restrictions are removed by satisfying this one moment.

## D. Actual finite nonspherical geometry where the joint moment is available

Choose coordinates with e3=d. Let D_- be the triaxial ellipsoid with positive semiaxes (1/k,6/(5k),7/(5k)). For sufficiently small δ>0 let D_+(δ) be its complete outward parallel body, with boundary x+δν_-(x). Both materials are real analytic, strictly convex, ball-like, nonspherical, have connected whole boundaries and exteriors, and have strictly positive separation δ. These are actual finite geometries, not a matched seed.

Let a be the actual fixed-plane inner normal density, Λ_0 and P_0 its full outgoing DtN and solver, and

    J=Im∫Σ conj(a)Λ_0a=γ||(P_0a)^infinity||²>0.

For their actual F_δ,q_δ,b_δ,M_δ,

    ∫Γδ b_δ=δJ+O(δ²)>0,
    M_δ=δ²J+O(δ³)>0.

Thus b_δ is not identically zero. The exact constant real outer speed

    t_δ=cM_δ/∫Γδ b_δ=cδ+O(δ²)

satisfies the moment in C. For Newton its leading motion is −δ, toward collision. This verifies an actual joint escape from the inner-only scalar obstruction, while supplying no full second-phase solution, no near-root and no distinct positive-gap endpoint.

## Dependency and scope boundary

The proof uses fixed outgoing/incoming Dirichlet theory, full Green identities, fixed smooth dependence for the parallel-family expansion and elementary real Hilbert algebra. All needed mechanisms are set out in SCOPED_PROOF_V1.md; the exact frozen C069 exterior foundation is cited as a supporting derivation, not a verdict. PRE-N2's density distinction and the lead's flux identity are antecedents independently checked. The result does not import C069's sphere/spectral design, C095's auxiliary source or inverse, or a hidden topological reduction.

First unproved arrow: after the explicit source moment is compensated, solve the complete actual second-phase range problem with controlled real geometry and a distinct positive-gap nonlinear endpoint. CB and SC remain unresolved.

## Append-only contribution/status correction after C089 staging

Current grade is AUTHOR_RESEARCH, not accepted or selected for fresh submission. Read CONTRIBUTION_CORRECTION_01.md: exact C089 USER_ATTACHMENT Appendix A2–A3 already covers the optical curved-image and one-sided chord antecedent. The boundary-coordinate source mode and actual scalar joint escape are preserved as research organization and a scoped test, not a new terminal bridge. UNIT_STEP_GEOMETRY_CHECK.md contains a separately labeled conditional finite-step geometry diagnostic; it is outside this frozen A–D statement.
