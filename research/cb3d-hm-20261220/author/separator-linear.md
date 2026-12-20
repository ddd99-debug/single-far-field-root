# Linear spectral width and the two hidden parities

HM author strengthening of separator.md. Use the same theorem and hypotheses. In the window and concentration assertion (S1) one can replace $C\min(\tau,\alpha^{2/3})$ by
$$
                         C\min(\tau,\alpha).                       \tag{S8}
$$
There is also concentration with this error **on the whole corresponding hidden region** in the following sense. At least one of $D_A,D_B$ carries a normalized piece $v$, with its zero extension satisfying
$$
      \|(L+1)^{-1}(L-1)v\|_{2}\le C\min(\tau,\alpha)              \tag{S9}
$$
for each of $L=L_{D_j},L_H$, and also on any open subregion of $H$ containing $D_j$. This gives the same spectral-window conclusion there. For the mirror test with a symmetric separation into reflected open halves and with the actual physical aperture in the cut, the full $H$ has a mode of **each** mirror parity in that window. If both bodies preserve $J$ commuting with $M$, the cut and the half-region choices are $J$-invariant, and the incidence is $J$-even, these can be required $J$-even too. In this description a mode means an eigenfunction with eigenvalue in the window, and the two eigenvalues need not coincide.

## Proof

Use the quantities of §§4–5 of separator.md. The cutoff $f$ on $D_j$ vanishes on a whole neighborhood of $S$, and $\partial D_j\cap H\subset S$. Hence the zero extension to $H$ has the same equation with the residual extended by zero. There is no interior boundary layer. The same statement applies to any intervening open set. This verifies (S9) at cost $C\tau$ with $\eta=1$. We now improve the weighted argument.

Let $m_i=\sup_{B(i,4)} |u|$. The local bound (S6) has the refinement
$$
            \|r\|_{L^1(i+[0,1]^3)}\le C A_i m_i.                   \tag{S10}
$$
Indeed in the weighted gradient identity of §4 all squared values of $u$ there are at most $m_i^2$. Also
$$
      m_i\le C\|u\|_{L^2(B(i,5))}
            \le C\|f\|_{L^2(B(i,5))}+ C\alpha,
$$
by the mean estimate through the true wall, (S5), the local $L^2$ cost of $\rho$, and a finite covering. Use $R=1/\alpha$, $X_R$ from §5, and $\eta_i=e^{-|i-X_*|/R}$. We obtain
$$
 \left(\sum_i\eta_i^2 A_i^2 m_i^2\right)^{1/2}
        \le C\alpha X_R+C\alpha B_R
        \le C'\alpha X_R .
$$

Here $B_R\le C\sqrt\alpha$ and $X_R\ge c_4$. The left side controls (S7) by the same convolution proof using (S10). Since $T_R\le C$, the derivative errors are also at most $C\alpha X_R$. Normalize $\eta f$ to give (S9). The same choice works for all listed regions.

In the mirror case reflect this piece into the opposite open half. The two pieces have disjoint supports up to null sets and the estimates on $H$ are identical by covariance. Their normalized sum and difference obey (S9) with an extra factor at most $\sqrt2$. When imposing $J$ average $\rho$ and add the reflected exponential weight as in separator.md. Equivalently use the symmetric cutoff at the beginning of §4 and add the two unnormalized weights applied to the same invariant $f$. The two weighted functions have nonnegative real inner product, so the sum has norm at least the larger norm, and their errors satisfy the same estimate. In the small $\tau$ argument the weight is constant. The Dirichlet operator commutes with the isometries. Projecting to the indicated spectral window in each invariant parity space completes the proof.

For the graph case (S2) already excludes sufficiently small $\alpha$. The two spectral tests here concern large overhangs as well. They are estimates for the physical resonant mass that any hypothetical match would have to carry.
