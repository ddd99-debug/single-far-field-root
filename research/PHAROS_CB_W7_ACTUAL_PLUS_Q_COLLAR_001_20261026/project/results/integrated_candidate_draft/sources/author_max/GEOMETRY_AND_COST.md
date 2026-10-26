# Whole-path geometry and physical prices

Author derivation, within the retained W4 source-family interface. It is independent of whether any residual target is attained.

The prefix and collar are specified in ACTUAL_FLOW.md. Since Ξ is a global diffeomorphism fixing a neighborhood of B_a, it preserves nonempty connected material, connected embedded one-sided complete wall, connected own exterior, and connected shell B_a minus the material. It transports every channel, rounded junction and fluid region. Nesting is preserved by Ξ(B_a)=B_a. No topological surgery or reconstruction of channels occurs.

Let L_m=||D^m W||_∞ in physical Cartesian coordinates, with the chosen finite norm conventions. Put K1=aL1, M1=e^{K1}, and M2=aL2 e^{3K1}. The flow equation and Gronwall give ||DΞ_±λ||≤M1 and ||D^2Ξ_±λ||≤M2 for 0≤λ≤a. For m>2, differentiate the flow: the term DW(Ξ)D^mΞ is linear, and all other terms are the finite partition sum

    Σ_(partitions π with |π|≥2)
       D^{|π|}W(Ξ)[D^{|Q1|}Ξ,...,D^{|Q|π||}Ξ].

Induction and integration give finite forward bounds at every fixed consumed order; the negative-time flow gives inverse bounds. These bounds retain all derivatives of f, χ and the torus atlas. In particular L_m contains physical factors k and δ^{-j} from normal-coordinate and cutoff differentiation; it is not estimated by ||f||_∞ alone. An explicit finite Leibniz/chain upper bound is obtained by summing derivatives through m of (χ∘r)(f∘π)(N∘π), where π is the nearest-normal base map on the fixed band.

Let r_E>0 be the actual reach of the entire E1 wall, including rounded channels. The W4 interface supplies r_E≥c_geo h^2/k. For two wall points x,y, the reach inequality is

    |N_E(x)·(y-x)|≤|y-x|^2/(2r_E).

Taylor expansion of Ξ(y)-Ξ(x), its transformed unit normal, and ||DΞ^{-1}||≤M1 give

    |ν_new(Ξ x)·(Ξ y-Ξ x)|
       ≤(M1/r_E+M2)|x-y|^2/2.

Here |DΞ^{-T}ν|≥M1^{-1} controls the linear normal term. Also |Ξ y-Ξ x|≥M1^{-1}|y-x|, by the global inverse bound. The normal-chord characterization consequently gives the forward lower reach

    r_corr=r_E M1^{-2}/(M1+r_E M2)>0.

This characterization follows from the nearest-point condition: a normal segment of length less than the displayed radius cannot reach a point equidistant from two different wall points under the chord inequality; the local curvature limit is included by y→x. Compactness then gives unique nearest projection on that tube.

The fixed-B gap is at least M1^{-1} dist(E1,∂B_a)>M1^{-1}255δ/256. For a channel or corridor initially certified by a contained ball/tube and positive separation, the image contains the corresponding inverse-Lipschitz balls and preserves separations by M1^{-1}. A scalar 'radius' here means this interior-ball or transported-corridor lower bound; no claim makes the deformed sections circular.

A finite graph presentation can be chosen using a partition with each time increment d satisfying dL0<r_corr/16 and dL1<1/64. For example

    N=1+ceil max{16aL0/r_corr,64aL1,1}

equal subintervals suffice. The flow over each subinterval is C1 close to identity and smaller than the reach tube; the local normal projection has invertible derivative. The reach separation prevents a second distant sheet from sharing its projection. Higher graph derivatives follow from the inverse differentiation recurrence and the consumed flow orders. This is a finite regraph certificate for this actual family, not an arbitrary safe ambient ball.

For any complete surface map Ψ the physical transformations are

    ν_new∘Ψ=DΨ^{-T}ν/|DΨ^{-T}ν|,
    J_surface=det(DΨ)|DΨ^{-T}ν|,
    q_new∘Ψ=|DΨ^{-T}ν|∂_ν(U_new∘Ψ).

The last line uses the actual pulled total field and its zero material trace. It does not transport q as a prescribed scalar. For a density whose physical measure is transported, ρ_new∘Ψ=ρ_old/J_surface. Positive singular-value bounds give a positive lower J_surface, and its reciprocal derivatives follow by finite product/inverse rules. For the cumulative map Ξ_λΘ_1, the surface factors multiply as (J_Ξ∘Θ_1)J_Θ.

The newly authorized path prices, if traversed to λ, are

    c_src,m≤(2/5)C_src,m,
    c_corr,m[0,λ]=λ||W||_Cm,
    c_total,m≤(2/5)C_src,m+a||W||_Cm.

These are conditional path debits; no new residual-certified physical endpoint has been selected or executed in this research. All historical W1/W2/W4 debits remain recorded. Monotone smoothing of the two parameter pieces with flat junction jets preserves their integrated Eulerian costs.

If compensation is introduced by Ψ_λ=Ξ_λ Y_λ, the exact total velocity is W+(Ξ_λ)_*v_Y. The additional price is ∫||DΞ_λ(v_Y∘Ξ_λ^{-1})||_Cm dλ, bounded using the above finite composition constants through m+1. It cannot be erased by support claims about the original cavity map.

Geometry does not certify the new conormal zero charts, complement inverse, normalized response or endpoint consumer. Those are separate unresolved field obligations.
