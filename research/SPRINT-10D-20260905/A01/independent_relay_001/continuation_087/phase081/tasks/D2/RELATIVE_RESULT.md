# D2 relative-scattering follow-through

Terminal verdict: **CHECKPOINT**. Original target **UNRESOLVED**. RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_NEW_CONTEXT. AUTHOR_RESEARCH pending independent review; no verifier submission or formalization by D2.

The bounded follow-through produced an actual two-obstacle identity, then derived and tested its physical energy return.

For arbitrary complete original geometries, with actual normal traces q_j and zero extensions W_j only into each field's own material,

    <S_1*(F_2-F_1)g,g>
      =∫_(∂D_1)W_2 conjugate(q_1)-∫_(∂D_2)q_2 conjugate(W_1).

The proof retains every wall and every bounded common-fluid component in the polarized volume integral. It requires no smooth union, no transverse intersections and no equality in hidden fluid.

For the explicitly restricted nested case closure(D_1)⊂D_2, the exact all-frequency return is

    -<Cg,g>=∫_Ω(|∇U_1^g|²-k²|U_1^g|²)
              -Re<Λ_(2,k)^ext h,h>,
    C=Re[S_1*(F_2-F_1)], Ω=D_2\closure(D_1), h=U_1^g|∂D_2.

The right side is coercive plus compact on a precisely defined physical solution space. Its finite-dimensional correction is now explicit. In particular the full shell Dirichlet eigenspace E is a radical on true Helmholtz solutions. Writing P_E for the corresponding projection, a hypothetical original same-data pair has

    A_volδ_d≠0, P_E A_volδ_d=A_volδ_d,

so the resonant correction cancels the entire positive volume term. For the actual angular comparison M=-C-αA_vol*A_vol, the finite negative spectral correction must satisfy

    Σ(-μ_j)|z_j(d)|² >= α(1+k²)||U_1^d||²_L²(Ω)>0.

The exact concentric-ball calibration checks every constant: the relative constant-channel real value is -sin(2kt)/c, c=k/(8π²). At separation π/k, actual constant Herglotz illumination produces a nonzero resonant shell mode of squared L² norm 8π³/k³ and exactly matching complete radial far fields. This is expressly **different illumination**, not an original counterpair. It verifies that the retained PDE nullspace is real and cannot be removed as an arbitrary H¹ artifact.

One attacked inference was that negative directions constructed by arbitrary H¹ trace lifts are physical incident channels. Green compatibility shows they leave the true Helmholtz solution space; no such channel count was made. A second attacked inference was to invert the shell Dirichlet problem at resonance. The volume factorization avoids that inverse and preserves the missing eigenmode.

First open arrow: **a joint original-plane constraint excluding a nonzero resonant defect, retaining both complete-wall terms for arbitrary nonnested geometry.** The derived factorization itself annihilates that component, so coercivity plus a finite correction does not supply the exclusion.

Standalone candidate: `RELATIVE_STATEMENT.md` and `RELATIVE_PROOF.md`. Exact scalar calibration: `relative_sphere_algebra_check.py` and its actual JSON output. The initial D2 source and ball-monotonicity packet remains intact. No original problem or canonical file was modified.

Recommended decision: retain the exact identity/factorization as a scoped module if independent review passes; do not pursue generic finite-exception deletion as a terminal argument. Any further return must use a specifically original-plane property beyond this form's resonant nullspace.
