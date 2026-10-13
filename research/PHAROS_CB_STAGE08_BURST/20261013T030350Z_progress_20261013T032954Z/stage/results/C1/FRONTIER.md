# C1 frontier — explicit legal connection and its axial fee

AUTHOR CANDIDATE, no fact_submit; 2026-10-13 03:14:18 UTC. Exact conditional collar scope of f8b part 6 / 8648267; no general-CB entrance claimed.

Let V(y)=J grad psi be the fixed transverse solenoidal cylinder. Set C=eta(V_loc-d-V), a=eta a_loc with eta=1 near the entire chosen closed collar, compactly supported in its smooth tube. The actual legal pair is

    X_T=d+chi(t/T)V+C,   alpha_T=a.
    M_T=2chi S+(chi'/T)(d tensor V+V tensor d)
                    +2sym DC+(a-div C)Id,
    W_T=k^2(div C-a)-(1/2)Delta a.

It agrees with the original local pair and with (d,0) outside a ball. Its complete wall term is int_Gamma_j (-(d+V+C).nu_j)_+|q_j|^2.

On distant axial ends, write A_T=[[2chi S,chi' V/T],[chi' V^T/T,0]]. The actual incident contribution obeys

    d.(A_T)_-.d <= |chi'| |V|/(2T),
    lim int_ends grad bar U_j (A_T)_- grad U_j
       =(k^2/2)TV(chi) int_{S=0}|V| dy.

The error from the actual response is o(1) by its original compact-source far expansion. The end fee is zero for explicit nonzero V=f(rho)Jy with f=exp(-1/(1-rho^2/R^2)) inside rho<R, zero outside. Thus a fixed finite cylinder CAN be joined axially to translation at asymptotically zero extra cost for a concrete strain-nondegenerate cylinder. This does not remove its compact collar connection cost.

The complete limit retains (2S+2sym DC+(a-div C)Id)_- on the compact connection, W_-, both full q_j wall measures, and the original finite cylinder quadratic. First unpaid arrow: a joint actual-source upper bound for that complete compact-plus-cylinder cost by E_s/2+E_D/k. Relative subtraction still cancels the common collar and the already cancelled compressible linear source. No coercive gain from either cancellation is claimed.

Principal derivation: PROOF.md C1.1--C1.6. Further exact compact connection formula and joint-source analysis in progress until the unchanged hard stop.

Update 03:22 UTC: complete coherent statement and proof now in PROOF.md §§1--5. Entire cost is C1.9: Fwd/2+E_V+Y_V,j+A_d+V,j/2+K_j, with K_j explicitly given by C1.8. For an explicit radial stream field the legal budget equals this cost plus K_end/T+o(T^-1). Moreover every fixed cylinder can be approximated, simultaneously for both original sources, by small transverse perturbations and legal axial cutoffs with exactly its complete limiting budget C1.15. The actual sufficient target is C1.10 <= E_s/2+E_D/k; still unproved. Full signed L_j remains extension-invariant.
