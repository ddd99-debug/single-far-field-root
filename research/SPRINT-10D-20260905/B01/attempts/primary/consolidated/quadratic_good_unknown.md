# Exact removal of the leading radial derivative from the quadratic phase source

This is a fresh author-derived calculation for the physical spherical linearization. It uses the full outgoing Dirichlet-to-Neumann operator, not a truncated symbolic model. The calculation improves the second-order source after a real change of the second displacement variable. It is not an all-order estimate or an existence theorem.

# lemma lem:spherical-phase-commutator

## statement

Fix r>0 and let T_r be the exact outgoing Dirichlet-to-Neumann operator on that sphere, diagonal with entries $\tau_\ell=h_\ell'(r)/h_\ell(r)$. Let g be a fixed complex polynomial in $\mu=\omega\cdot d$, nonzero on the real sphere. For real axisymmetric h, the real operator

\[
 C_g h=\operatorname{Im}\left(\frac{T_r(gh)}g\right)
\tag{51}
\]

extends boundedly from real $L^2(S^2)$ to itself. In particular its leading order-one radial derivative cancels exactly. It obeys corresponding fixed Sobolev bounds, with no positive derivative loss.

## proof

Write $T_r=T_r^{\rm R}+iT_r^{\rm I}$, with real diagonal entries. The Hankel asymptotics already proved give

\[
 \operatorname{Re}\tau_\ell=-(\ell+1)/r+o(1),
 \qquad \operatorname{Im}\tau_\ell=1/(r^2|h_\ell(r)|^2).
\]

The latter coefficients decrease faster than any inverse polynomial, so $T_r^{\rm I}$ is smoothing. Since h is real, $T_r^{\rm R}h$ is real. Commuting multiplication by g gives the exact identity

\[
 |g|^2 C_g h
 =\operatorname{Im}\{\overline g[T_r^{\rm R},M_g]h\}
  +\operatorname{Re}\{\overline g T_r^{\rm I}(gh)\}.
\tag{52}
\]

If g has degree m, multiplication by g has bandwidth m in the Legendre basis. The commutator entry with row l and column j is $(\operatorname{Re}\tau_l-\operatorname{Re}\tau_j)(M_g)_{lj}$ and vanishes for |l-j|>m. Within those bands the eigenvalue difference is uniformly bounded, by the displayed asymptotic and finitely many low values. Matrix entries of $M_g$ are uniformly bounded by its L2 operator norm. Finite bandwidth therefore makes the commutator bounded on L2, by the row and column sum bound. The same argument with weights $(1+l)^s$, whose ratios are bounded on the fixed bands, gives every fixed Sobolev bound. The smoothing term has these bounds as well. Finally multiplication by the smooth real-sphere functions $\overline g$ and $|g|^{-2}$ is bounded on all fixed Sobolev spaces. This proves(51)--(52).

# proposition prop:quadratic-good-displacement

## statement

Use the exact degree0/3 seed and either of its boundary radii $r_j$. Let $g_j=\partial_r U_0|_{r_j}$ and let a first total perturbation $V_1=p+w_1$ satisfy the real displacement condition $V_1|_{r_j}=-g_j h_j$, with w_1 outgoing. Write

\[
 Q_j p=\partial_r p|_{r_j}-T_{r_j}(p|_{r_j}),\qquad
 B_j h=\operatorname{Re}\left(\frac{T_{r_j}(g_jh)}{g_j}\right),
\]
\[
 \widetilde H_j=H_j-2h_j B_jh_j-2h_j^2/r_j.
\tag{53}
\]

Then the exact second-order trace equation

\[
 V_2|_{r_j}+g_jH_j+2h_j\partial_rV_1|_{r_j}
              -2g_jh_j^2/r_j=0
\]

is equivalent to

\[
 V_2|_{r_j}+g_j\widetilde H_j
       +2h_j Q_jp-2i g_jh_j C_{g_j}h_j=0.
\tag{54}
\]

The last two source terms contain no positive derivative loss in h_j in the standard product estimate with one L-infinity factor and one L2 factor; on a fixed Sobolev algebra they are bounded quadratic expressions and a bounded linear expression. The transformed second displacement is real. Both transformed boundary equations still have the same linearized two-sphere operator after elimination of the outgoing second field.

## proof

The outgoing part obeys $\partial_r w_1=T_{r_j}w_1$ at either sphere. Since $w_1=-g_jh_j-p$ there,

\[
 \partial_rV_1=Q_jp-T_{r_j}(g_jh_j).
\]

Substitute this into the original second-order equation and decompose $T_{r_j}(g_jh_j)/g_j=B_jh_j+iC_{g_j}h_j$. The real multiple of g_j is absorbed exactly by(53), leaving(54). All changes are real changes of H_j, hence reversible for a fixed first displacement. In the seed, g_j is a nonvanishing complex polynomial of degree3 on the real sphere, so the preceding lemma applies. For example

\[
 \|h_j C_{g_j}h_j\|_2\leq\|h_j\|_\infty\|C_{g_j}h_j\|_2
 \leq C\|h_j\|_\infty\|h_j\|_2.
\]

The fixed function Q_jp is smooth. On a Sobolev space $H^s(S^2)$ with s>1, multiplication is bounded, and the order-zero estimate gives the stated algebra bound. The same linear trace eliminations apply to the transformed real displacements, since only the inhomogeneous source has changed.

For the homotopy used in C9, $V_1$ also includes a multiple of the seed and possible seed-parameter derivatives. Those finite-mode Helmholtz terms simply contribute their corresponding known $Q_j$ mismatch when one splits $V_1$ into its regular incident part and outgoing part. Formula(54) applies verbatim with p replaced by that exact first incident perturbation. No incident term is silently discarded.

# What this does and does not repair

The derivative-product divergence toy lacks the precise cancellation(52). Thus it cannot refute a convergence theorem that actually exploits this phase structure. However the real change(53) itself contains the order-one operator B_j, and its repeated higher-order versions have not been controlled. The calculation has not produced a uniformly invertible nonlinear map on a fixed space, handled moving singularities, or removed the flat C10 error.

The next concrete subgoal is to organize the higher-order real displacement changes as a controlled geometric coordinate transformation and prove estimates for the remaining phase equation on finite complex angular neighborhoods. A failure of that transformation or a physical high-degree counterexample would be equally informative. Global removal of the auxiliary incidence remains separate.
