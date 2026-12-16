# NSF50-3. The physical pressure fixes the zero-conductivity end, with strict loss

Use NSF50-1 and NSF50-2. The operators $Y_\varepsilon$ and $Y_0$ there have nonpositive imaginary part. $Y_0-\Lambda$ is bijective from $H^{1/2}(\Gamma)$ to $H^{-1/2}(\Gamma)$. Indeed $Y_0$ is compact between those spaces through $L^2$, and $-\Lambda$ is an elliptic Fredholm operator of index zero as follows by comparison with the harmonic lift map in NSF50-1. The strict exterior flux (1) of that note gives injectivity. Norm convergence and (3) of that note give
\[
  g_{-i\varepsilon}\to g_0=(Y_0-\Lambda)^{-1}h,\qquad
  W_{-i\varepsilon}\to Pg_0\text{ in }L^2(\Omega),\quad
  F_{-i\varepsilon}\to F_0=F_B+Dg_0,                                    \tag{1}
\]
with trace convergence in $H^{1/2}$ and far convergence in $L^2(S^2)$.

Let $\Sigma$ be the upper endpoints on $\Gamma$ whose lower endpoint on the same shell component belongs to $\partial A$, up to projection-null fibers. Write $\nu_z=d\cdot\nu_B$. For the unit plane the exact relation is
\[
                 (Y_0-\Lambda)(g_0-1)
                         =2ik(\nu_z)_+{\bf1}_{\Sigma}.                \tag{2}
\]
Indeed on a lower endpoint on $\Gamma$ the limiting flux $Y_0g$ is $ik\nu_z g$. At an upper endpoint on $\Gamma$ it is $-ik\nu_z g+2ik\nu_z g_-$, with the zero value at a starting point on $A$. This is the chord pairing of NSF50-2 with the projection Jacobian restored. Use $h=ik\nu_z-\Lambda1$ to obtain (2). In particular the right side has positive imaginary mass. To check this fact with general topology take a regular transverse position through the open projection of $A$ on the transverse plane. There is a highest point of $A$ on this line, immediately followed by a shell segment ending on $B$. Transversality and the gap retain it over an open neighborhood of positions. There is also an open patch on $\Gamma$ of lower endpoints, disjoint from $\Sigma$.

Two strict conclusions follow:
\[
 \begin{split}
       F_0&\notin\mathbb C F_B,\\
       \mathcal A&:=\lim_{\varepsilon\downarrow0}
                   \varepsilon\|W_{-i\varepsilon}\|_V^2
          =k\int\sum_I|(g_0)_+-(g_0)_-|^2\,da>0.                     \tag{3}
 \end{split}
\]
If $F_0$ were a multiple of $F_B$, exterior uniqueness and the nonvanishing plane would force $g_0$ constant. Substitution into (2) first on the lower patch gives $g_0=1$ since $h$ is not identically zero on any such open patch by boundary Cauchy uniqueness. The shadow term then gives a contradiction. The second identity is (2) of NSF50-2. If its right side vanished, $g_0=0$ on the open patch in $\Sigma$. There $Y_0g_0=0$ as well. But $g_0$ and $Y_0g_0$ are precisely the demodulated Cauchy data of $U_B+E(p g_0)$ on the exterior. Cauchy uniqueness would contradict its unit incident plane. This argument uses weak Cauchy data on an open patch, for which extension by zero and distributional uniqueness suffice.

For a single atom plus a nonzero smooth added Herglotz density let $I$ denote the true entire incident wave and $J=I/p$. Now $h=p^{-1}\partial_\nu I-\Lambda J$, and the right side of (2), with $g_0-J$ on the left, is
\[
 \partial_\nu J+2ik(\nu_z)_+\big(J-J_-\big)
\]
where the segment lower datum $J_-$ is zero on $A$. Thus an arbitrary smooth correction cannot simply be retained while using (2). The strict energy conclusion still follows from the same Cauchy argument because the entire incident wave is nonzero. None of (1)–(3) presumes an equal far field at $\lambda=1$.
