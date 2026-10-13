# A1: full-shell Green elimination (working candidate; no native submission)

First formula saved at the first derivation point, 2026-10-13 UTC.
Fix k>0 and the original p(x)=exp(ik d·x), |d|=1. Let D_- compactly contained in D_+ be a hypothetical strictly nested smooth original pair, and Ω=D_+\overline{D_-}. Write ν_Ω for the outward normal of Ω, so ν_Ω=ν_+ on Γ_+ and ν_Ω=-ν_- on Γ_-. Let E=ker(-Δ_D,Ω-k²), retaining its entire finite multiplicity.

For every φ∈E, Green's identity with the original p gives the exact formula

    ∫_{Γ_+} p ∂_{ν_+} conjugate(φ) dS
      − ∫_{Γ_-} p ∂_{ν_-} conjugate(φ) dS = 0.                 (1)

For the physical total field U on the shell, if U vanishes on both original walls, q_+=∂_{ν_+}U and q_-=∂_{ν_-}U therefore satisfy

    ∫_{Γ_+} conjugate(p) q_+ dS
      − ∫_{Γ_-} conjugate(p) q_- dS = 0.                      (2)

These are automatic Green orthogonalities; neither is source exclusion. The task is to eliminate the complete compatible response while retaining an independently controlled nonzero original-p term. The full multiplicity and complementary conormal have not been dropped.

Read status: exact role TASK and sole formal stage TASK read; PROBLEM read. Native fact_search/get attempts returned tool errors. Direct accepted-graph bodies and Stage07 round32 statement/proof are being read next. This file is exploratory mathematical advice, not a verified fact.

## Concrete full-multiplicity test and its exact first residual

Use the inner product ⟨v,w⟩=∫Ω conjugate(v)w. Let φ_1,…,φ_m be any real L²-orthonormal basis of the ENTIRE E, and write

    a_l=⟨φ_l,p⟩, Πp=Σ_(l=1)^m a_l φ_l,
    T=Qp=p−Σ_(l=1)^m a_l φ_l, Q=I−Π.                    (3)

The actual volume test v↦⟨T,v⟩ eliminates every e∈E and hence every compatible physical shell field U, while

    ⟨T,p⟩=||T||²=|Ω|−Σ_(l=1)^m |a_l|²=:C_p>0.          (4)

Strict positivity follows without a simplicity hypothesis: C_p=0 would make p belong to H_0¹(Ω), contrary to its nonzero complete trace. This is the complete Dirichlet eigenspace projection, not a newly defined distance to a physical source range.

Let A=−Δ_D,Ω and R=(k²−A)^(−1)Q on its complete orthogonal complement. Put

    z=RT,  z∈H²(Ω)∩H_0¹(Ω),  Πz=0,  Lz=T.             (5)

Both signs of k²−λ and every nonresonant eigenvalue are retained. For the whole outward conormal functional

    N_z(ψ)=∫Ω [Tψ+∇z·∇ψ−k²zψ]
           =∫Γ+ ψ ∂ν+z−∫Γ− ψ ∂ν−z,                   (6)

the original plane gives the exact equality

    N_z(conjugate(p))=C_p>0.                            (7)

Indeed the last two volume terms in (6) vanish at ψ=conjugate(p), since Lp=0 and z has zero trace. Thus no zero-Dirichlet correction is free of Neumann cost.

For the ACTUAL scattered field s=U−p in the entire shell, the eliminated identity is

    ⟨T,s⟩=−C_p,
    ∫Γ+ conjugate(p)∂ν+z−∫Γ− conjugate(p)∂ν−z=C_p.      (8)

The first equality follows from U∈E. The second is also exactly the full Green boundary contribution from s|Γ±=−p; terms involving the actual q_± multiply z|Γ±=0. Dropping either wall or the complementary conormal would manufacture the false contradiction 0=C_p.

First unpaid arrow: prove a further restriction, independent of these identities, on the ACTUAL outgoing response which is incompatible with ⟨T,s⟩=−C_p (equivalently with its full two-wall conormal realization). No such restriction has yet been derived. N uniqueness is not proved.
