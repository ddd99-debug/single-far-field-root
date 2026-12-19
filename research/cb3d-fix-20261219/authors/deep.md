# From the resonant energy norm to ordinary wall velocities

## Proposition. The all-orders physical budget

### Statement

Make the fixed-array choices of the finite data construction with the channels in the collar argument, on its tuning set before any final regularizing change. Take the web motions of (P4) in a fixed finite space as in (AJ), vanishing near the outlet sites. For any constants $C_0,M\ge0$ fixed before the common scale, the estimate (A4) holds also for the following alternative to (A3):
\[
 X_b=X_{\rm int}+\sum_j X_j,\qquad
 \|X_{\rm int}\|_{W^{1,\infty}}+\sum_j\|X_j\|_{W^{1,\infty}}
             \le C_0 r^{-M}(1+|\mathbf v|).                       \tag{D1}
\]
Here $X_{\rm int}$ is a real smooth field supported inside $K$ away from its wall and each real smooth $X_j$ is supported within distance $3r_j$ of its site. Equivalently one can allow a polynomial bound on the whole such field localized near the wall inside balls of radii $2r_j$, by cutting off between $2r_j$ and $3r_j$ and increasing the exponent by one. In this latter convention suppress any exterior part away from the wall as it has zero normal velocity on the physical body. The estimate is for actual ordinary velocities, without an energy weight. No upper bound on their product with the resonant interior energy is required. It is not uniform over the choice of exponents, layout or web spaces.

### Proof

Use the velocity equation of (P4) with the **same fixed** coupled rooms. In this proof $\psi_i=\widetilde\phi_i$ denotes the new real positive mode, $t_i=\widetilde m_i$ its mouth mass, $\lambda_i^c=\widetilde\lambda_i$. Use $\int_{W_i}\psi_i^2=1$. Split both the physical field and its material derivative in this fixed basis on each room:
\[
 U=\alpha_i\psi_i/t_i+u_i,\qquad
 \dot U=b_i\psi_i/t_i+w_i,\qquad
             u_i,w_i\perp_{L^2(W_i)}\psi_i.
\]
By (C1) and (P1), $|\alpha_i|\le C$ and $\|u_i\|_{H^1(W_i)}\le Cr$. In fact, projecting $\phi_i/m_i$ off $\psi_i$ costs only $O(r^{3/2})$ in $H^1$. We never differentiate the choice of eigenvectors, the calibration, or the artificial joining interface.

**One deep load on the diagonal complement.** Suppress $i$. Let $T_X$ be the negative differentiated volume form of (P4) in $W$. In the complement with room mass orthogonality the following estimate holds:
\[
  \|\gamma (\widetilde a-1)_\perp^{-1}T_X(\psi,\cdot)\|_1
       \le C t(1+|\log t|)\|DX\|_\infty.                        \tag{D2}
\]
Here and below $1$ or an eigenvalue subtracted from a form multiplies the room mass. To prove this, first use $\lambda^c$ in place of $1$. On the joined Dirichlet domain $D$ use $L=-\Delta-\lambda^c 1_W-1_C$, with room-normalized ground state $P$. Its total norm is between one and a fixed constant by the collar estimate. There is a uniform gap. Indeed on the space orthogonal in room mass, minimization in the collar gives the coercive reduced form on the room, plus the coercive energy of the difference from the collar lift. The lift itself has bounded norm from $H^1(K)$ by the fixed trace and extension estimates. This proves coercivity there. Subtracting a multiple of $P$ to pass from global orthogonality to room orthogonality leaves the form unchanged and increases or preserves total $L^2$ norm. Thus (H1) applies with $m\asymp t$.

For a dual test $|g|\le1$ on the mouth, real, put $F=\gamma^*g$. We want the solution against this trace load on the room-orthogonal subspace. The global solution $h_0$ perpendicular to $P$ in total mass for
\[
              L h_0=F-F(P)1_W P
\]
differs from the solution in (H1) for the same $F$ by $O(t)$ in $H^1$, since the change is a compatible $O(t)$ volume load and the gap is uniform. Consequently
\[
 \int_D P|h_0|+\int_D|\nabla P||\nabla h_0|
                   \le C t(1+|\log t|).
\]
Subtract $(\int_W h_0P)P$ from $h_0$. This preserves this bound up to a constant. The result is room-orthogonal, and its restriction $h$ to the room solves the complementary test equation for $\widetilde a-\lambda^c$ by elimination of the collar. The absolute value of $T_X(\psi,h)$ is at most $C\|DX\|_\infty t(1+|\log t|)$. Symmetry and trace duality prove the desired bound at $\lambda^c$. The resolvent identity and the uniform gap change the complementary solution by at most $C|1-\lambda^c|\|DX\|_\infty=O(t^2)\|DX\|_\infty$ in $H^1$ by (C1) and the tuned eigenvalue identity. This proves (D2). The estimates extend to complex multiples by linearity.

**Smoothing feedback.** Put $D_0=1+|\mathbf v|$ and $L_0'=\sum_i\|\gamma w_i\|_1$. After changing to $\widetilde a_i-1$ the remaining coupled terms all have bounded kernels on the relevant mouth products. These are the real self corrections $+S$, the separated cross kernels and the full imaginary radiation kernel. In the complementary equation their norm as a load on $H^1$ is at most $C r^{3/2}(|b|+L_0')$ by the $L^4$ trace bound. The terms from the principal coefficients in the diagonal real collar forms vanish by orthogonality. The norm of the deep load applied to $u_i$ is at most $Cr\|DX_{\rm int}\|_\infty$. The lip and exterior loads, including the exterior zero-trace solution and lift, cost at most $C r^{-M-3/2}D_0$ in the dual energy norm by (P3), the width comparison, and (P4). For the deep principal load use (D2) directly on the trace after complementary inversion. It costs at most $C r^{-M-1}D_0$ there since $|\log t_i|\le C/r$. For all other terms use uniform complementary inversion in energy followed by the trace factor $Cr^{3/2}$. Thus
\[
 L_0'\le C r^{-M-1}D_0+C r^3(|b|+L_0').
\]
This estimates the trace even when $\sum\|w_i\|_{H^1}$ has no useful polynomial bound.

The three propagated principal traces are the Poisson fields of positive unit measures in separated groups, each within $O(r)$ of its weighted point sum on the tube. In particular their projected coefficient map has smallest singular value bounded below by (AJ) with $a=0$ at the point model, followed by the $O(r)$ change in the evaluation and projection. The weights sum to one per group, so this also follows for any distribution of their shares. If the left side of (A4) is at most $D_0$, this lower bound and the tube estimate for the exterior particular solution give
\[
          |b|\le C(D_0+r^{-M-3/2}D_0+L_0').
\]
Absorb $Cr^3$ in these two inequalities. The full material trace variation is therefore at most $C r^{-M-2}D_0$. The exterior particular load on the lip balls still has polynomial size, and the web contribution is exactly the one used after (A3). Apply the same Taylor argument there with an integer $L>M+4$, then (AJ) and absorption. This yields (A4) under (D1). The same proof permits the sum of an (A3) and a (D1) field with the respective bounds, by adding the separate polynomial estimates on the complementary loads and keeping one vector of principal coefficients. This proves the assertion.
