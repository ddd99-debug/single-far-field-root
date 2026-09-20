# Full real-wall correction has a quantitative perpendicular-trace cost

Fix the original k>0,d and coefficient-one incident plane. Use a fixed actual smooth nested A/B and retained common C as in S's geometric setting, but no assumption on E is needed for this result. Put D=A∪C, Σ=∂D and Γ=∂B; they are compact smooth separated surfaces and all stated original exteriors are connected. Let u=p_d+s_D be the actual total field, s_D outgoing. Every old A/C component is included.

Fix 0<α<1. For small smooth REAL normal graphs ρ on Σ and r on Γ, form D_ρ and B_r by ambient diffeomorphisms. Define the complete pulled-back target trace

    ℱ(ρ,r)(x)=U_(D_ρ)(x+r(x)ν_B(x)), x∈Γ,
    Y=C^(2,α)(Σ;R)×C^(2,α)(Γ;R).

The graphs are small enough to preserve all original admissibility, separation and nesting. If J or E is considered at these moved geometries it must be recomputed; no old Q is held fixed here. This theorem concerns ℱ directly.

## A. Full physical derivative and uniform local nonlinear remainder

There is a neighborhood of0 in Y on which ℱ has a C² extension into L²(Γ), with a finite local remainder bound

 ||ℱ(ρ,r)-T-Kρ-rg||_(L² Γ)≤C||(ρ,r)||_Y²,
 T=u|Γ, g=∂ν_Bu,
 Kρ(x)=-∫_Σ ρ(y)∂ν_Du(y) ∂ν_yG_D(y,x)dS_y.

Here G_D is the COMPLETE outgoing D-background Green kernel. This is the actual response of ALL old components; the normal and double-layer responses are retained. The displayed C² extension is used only to obtain estimates; actual perturbations claimed admissible are smooth graphs in the original class. Only the scattered correction is outgoing.

## B. Quantitative full linear correction cost

There exist smooth complex targets e_n on Γ, and bounded real functionals L_n localized in one fixed coordinate patch, such that for all large integers n,

 L_n(e_n)≥c0>0,   ||L_n||≤C0,   ||e_n||_(H^s Γ)≤C_s n^s

for every fixed nonnegative integer s. The targets are in the actual fixed-shell space N(E)⊥, and each is the WHOLE outer trace of a smooth local Helmholtz solution zero on A. They consist of a localized oscillation plus a finite-rank correction that is O(n^(-N)) in every fixed smooth norm for every N. Thus no failure of the old finite shell compatibility coordinates is used. For every N there is C_N such that

 |L_n(Kρ+rg)|≤C_N n^(-N)||ρ||_(C^(2,α) Σ)

for ALL real controls ρ,r. In particular if the complete linear trace approximates e_n to L² error at most c0/(2C0), then

    ||ρ||_(C^(2,α) Σ)≥c_N n^N

for every fixed N, irrespective of the size of target velocity r. When g≠0 on the selected patch the localized leading oscillation is perpendicular to g in the complex plane, and L_n(rg)=0 pointwise. The finite-rank compatibility correction need not be pointwise perpendicular and does not affect the bounds. If g is identically zero, target transport is absent and the same conclusion holds with a fixed complex projection. Zeros of g elsewhere are not divided through.

## C. Full nonlinear amplitude/cost alternative

For all sufficiently small smooth controls in A's neighborhood and any ε>0, if

 ||ℱ(ρ,r)-T-εe_n||_(L² Γ)≤c0 ε/(2C0),

then

 c0 ε/2≤C_N n^(-N)||ρ||_(C^(2,α) Σ)+C1||(ρ,r)||_Y².                 (*)

Consequently either ||ρ||≥c_N' ε n^N or ||(ρ,r)||_Y≥c' sqrt(ε). The constants are for the fixed physical geometry and selected patch. The second alternative includes every quadratic interaction and target-curvature term; it is not an assertion that such a nonlinear correction exists.

For no fixed finite integer s is there a constant C and a neighborhood of zero residual in H^s(Γ)∩N(E)⊥ such that EVERY smooth residual f in that neighborhood has a smooth real correction satisfying simultaneously

    ℱ(ρ,r)=T+f,   ||(ρ,r)||_Y≤C||f||_(H^s Γ).

Thus even allowing all old walls AND the target to move does not give a locally Lipschitz full-complex-residual inverse with any fixed finite Sobolev loss into these regular real controls, even restricted to the stated genuinely shell-compatible inputs. This is a statement about arbitrary small compatible complex residual data, not about the particular physical direction -T alone. N(E) here specifies the base input tests only; no projection is held fixed as a physical invariant under moving A/B.

## Exact scope

The proof supplies a sign- and source-correct actual full-wall map and a quantitative obstruction beyond merely saying that one cross map is compact. It does NOT exclude a data-specific correction, a non-Lipschitz or analytically weighted method, a special finite physical construction, an isolated exact original pair, or full original uniqueness. It does not turn a divergent linear cost into universal nonlinear nonattainment. The original alternative is UNRESOLVED. The result tests a precise proposed uniform control mechanism; it is not original completion.
