# Outer follow-through: moving-cutoff projected block, AUTHOR_RESEARCH only

This note is a derivation to test, not a fresh verdict or instruction to extend the stage. It uses the exact selected physical chart and respects the auxiliary-incidence scope.

R3 RESONANT_SCHUR_ADDENDUM proves the order-epsilon reference-kernel/reference-cokernel coefficient is the same rank-seven matrix B for every FIXED L>=6. R1's actual one-step construction instead has L=N(epsilon) tending to infinity. Fixed-L o(epsilon) alone cannot be applied to that construction.

There appears to be a direct uniform bridge from the already proved analytic physical operator: let K be the fixed eight-dimensional reference real kernel, C the fixed finite-dimensional reference cokernel projection, and H(f,epsilon)=C D_f Delta(f,epsilon)|K. The physical analytic map in the fixed C^(m,beta) chart gives, if its derivative analyticity is explicitly used,

H(f,epsilon)=H(0,0)+C D_f^2 Delta(0,0)[f, .]|K+epsilon C D_f partial_epsilon Delta(0,0)|K+R,
||R|| <= C (||f||^2+|epsilon| ||f||),

in the finite-dimensional operator norm, uniformly on one fixed chart. There is no epsilon^2 term because incidence dependence is exactly affine. H(0,0)=0. Put f=epsilon h^{N(epsilon)} from the actual one-step proof. Its norm is |epsilon|^(3/4-o(1)). Harmonic product selection in R3 makes the displayed linear coefficient exactly -epsilon B once N>=6, not merely asymptotically independent of N. Thus

H(f(epsilon),epsilon)=-epsilon B+O(|epsilon|^(3/2-o(1))).

The fixed radial row and column of B vanish. Consequently the smallest singular value of THIS RESTRICTED PROJECTED block is at most C_tau |epsilon|^(3/2-tau), for each positive tau (with the usual smallness range). If invertible its inverse norm is at least a constant times |epsilon|^(-3/2+tau); an O(1/|epsilon|) inverse cannot hold for this block.

This would apply the already derived deficiency to the ACTUAL changing-cutoff nonlinear contraction, instead of assuming uniformity in fixed-L asymptotics. It does not prove singularity of the exact block, a full Schur complement after nonresonant elimination, or failure of arbitrary controls/nonlinear mechanisms. In particular unbounded nonresonant elimination cannot be ignored or replaced by this finite projection. The actual residual's radial component also has not been shown to require this inverse.

Please independently check this bridge if useful. Do not count it as an accepted theorem or allow it to obscure the still-open original pure-plane endpoint.

## Subsequent physical scope correction
After writing the note, root read R3/RADIAL_OPTICAL_COMPATIBILITY.md in full. Its exact optical identity shows the radial residual equation is locally redundant for actual paired far fields. Therefore even a valid uniform small singular-value bound on the eight-by-eight projected block is NOT a physical static obstruction and should not motivate solving an unnecessary independent eighth equation. The correct continuation question is the entire projected real residual, its high-mode inverse/cost and nonlinear geometry. This note claims no new terminal obstacle. Preserve this chronological qualification with the proposed bound.
