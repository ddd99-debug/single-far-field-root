# NRA52-7. Every moving bounded-depth step has an oriented Julia secant

Use the finite genuine expanding collar of NNT42. Take any sequence of active pairs $(X_j,Y_j)$ with
\[
 r_j=t_{X_j}\downarrow0,\qquad t_{Y_j}/r_j\to l<\infty,\qquad
   X_j/|X_j|\to\alpha,\quad Y_j/|Y_j|\to\beta .
\]
Write $X_j=\alpha e^{-r_j+i\delta_j}$ and $Y_j=\beta e^{-t_{Y_j}+i\eta_j}$ with $\delta_j,\eta_j\to0$ real. Even if the inputs are tangential, there is a **fixed** angular edge $\alpha\to\beta$ of NEE51-9. If $|\delta_j|/r_j\to\infty$, after a subsequence
\[
       \frac{\eta_j}{\delta_j}\longrightarrow c,\qquad
       \lambda\le c\le d l,                                         \tag{1}
\]
where $c$ is an actual Julia slope of that edge. More precisely, among the slots from $\alpha$ to $\beta$ having slope $c$ the sum of the reciprocal slopes is at least $1/l$. In particular the two angular offsets are eventually on the same side of their limiting centers. This conclusion does not assert differentiable boundary values of a chosen branch near $\alpha$.

## 1. Concentration at the moving input

For each target angle $\gamma$ put
\[
 H_\gamma(X)=\sum_Y\Re\frac{\gamma+Y}{\gamma-Y}.
\]
This positive harmonic function sums all active slots with multiplicity. In a fixed narrower outer collar it is the disk Poisson integral of a finite measure $\nu_\gamma$ plus a correction $O(t_X)$, uniformly in $\gamma$. Indeed the inner-circle values are uniformly bounded by the strict depth gap there. The annular positive harmonic decomposition at a fixed interior point gives a uniform outer mass bound since the outer Poisson kernel there has a positive minimum. Subtract the disk Poisson integral of this outer measure. On the inner circle its values are bounded by the mass bound, and the difference has zero outer data, hence is $O(t_X)$ by the annular representation or comparison with $t_X$. Normalize disk Poisson kernels to have maximum $(1+|X|)/(1-|X|)$.

Set $\gamma_j=Y_j/|Y_j|$ and $\nu_j=\nu_{\gamma_j}$. Then
\[
               r_j H_{\gamma_j}(X_j)\ge 2/l-o(1).
\]
For any $D_j\to\infty$ the mass of $\nu_j$ in the angular arc of radius $D_jr_j$ about $\alpha e^{i\delta_j}$ is at least $1/l-o(1)$. The reason is that the disk kernel times $r_j$ is bounded by $2+o(1)$ everywhere and by $O(D_j^{-2})$ off this arc. When $|\delta_j|/r_j$ stays bounded, the assertion of a finite-slope edge follows directly from NEE51-9. Otherwise take a tangential subsequence as in (1), set $s_j=|\delta_j|$ and choose $D_j$ with $D_jr_j=o(s_j)$. Let $\sigma=\delta_j/s_j=\pm1$ be fixed along that subsequence. At every fixed right half-plane argument $z$ we obtain
\[
 \liminf_j s_j H_{\gamma_j}(\alpha e^{-s_j z})
                \ \ge\ \frac{2}{l}\Re\frac1{z+i\sigma}.              \tag{2}
\]
This uses the ordinary scaled disk kernels on the indicated small arc.

## 2. Comparing at the coarser true dilation scale

Use NEE51-9 at the fixed angle $\alpha$ and scale $s_j$. Its slots with depths divided by $s_j$ divergent contribute $o(1)$ to the left side of (2), by the maximum of the kernel at a point of given radius. Slots tending to a different angle from $\beta$ contribute $o(1)$ as well. If $|\eta_j|/s_j$ were unbounded on a subsequence, every other contribution would tend to zero along a further subsequence by the bounded scaled coordinates of those slots. This contradicts (2). Thus extract $\eta_j/s_j\to v$. If the slopes to $\beta$ are $c_i$ then
\[
               \sum_i \Re\frac1{c_i z+i v}
                        \ge\frac1l\Re\frac1{z+i\sigma}.
\]
Take $z=t-i\sigma$ and multiply by $t\downarrow0$. Only terms with $v=\sigma c_i$ survive and their sum is at least $1/l$. This proves all claims.

## 3. Consequences for disjoint access

In NRA52-6 pass to convergent centers of all the countably many windows. If the first center approaches its limiting angle tangentially, then so does every successor. With $\delta_j$ the **first** angular displacement, the displacement at every fixed vertex $v$ is
\[
                         a_v\delta_j+o(|\delta_j|),\qquad a_v>0.
\]
The origin has $a=1$. Along each step, $a_{\rm out}/a_{\rm in}$ is a fixed Julia slope $\ge\lambda$ of the corresponding limiting angular pair. Indeed take any bounded scaled pair of the step and apply (1). Its angular offsets differ from the center offsets by $O(r_j)$ in the common record scale. The relevant depth ratio is finite for that test. The multiplier is at most $dL_e$ by applying the same reasoning to any fixed pair in the group and then taking the infimum. The center offsets are independent of this last choice. These conclusions hold after diagonal extraction on finite words. Thus a tangential graph has a common increasing positive angular multiplier along all its paths, even when its **fine** scale edges are ramified or nonlinear. If the same window can be reached by two paths their multiplier products agree. No path can return.

Another consequence, for fixed angular edges, is a restriction from planar separation. Suppose infinitely many distinct pairs of fixed angular edges $(\alpha_j,\beta_j)$ have slopes bounded above. Suppose the physical radial limits at both ends of each pair exist and agree, and the limiting angles $\alpha,\beta$ of the sequence are different. Then on a subsequence **infinitely many such pairs land at one and the same physical point**. To prove this, bounded outdegree and the atom bound of §1 (each incoming slope bounded by $C$ supplies mass at least $1/C$) allow restriction to distinct inputs and distinct targets, all different from their respective limits. Apply (1) to actual pairs nontangential at each $\alpha_j$ at radii so small that their perturbations from the prescribed angles are $o(|\arg(\alpha_j/\alpha)|)$ and their depth ratios remain bounded. The approximations are possible separately by NEE51-9. On a subsequence the two angular displacements approach zero from matching sides and strictly decrease in absolute value. Thus the endpoint pairs interlace on the circle. Two such pairs with different physical landing points are impossible. Indeed the two radial rays of one pair with common landing point and the center $\psi(0)=\infty$ form a Jordan curve on the sphere. The two rays of the other pair leave the center on opposite sides and cannot meet this curve except at the center or the first landing point, by injectivity in the disk and the boundary location of the two landing points. Their common distinct landing point would join the two sides off the curve. This proves the assertion.

If $\alpha=\beta$, (1) still forces approach from the same side. Thus under a continuous boundary extension with local injectivity on each of the two **separate** one-sided boundary intervals at every angle, and finite fibers, only finitely many equal-landing edges of bounded slope exist. The diagonal limit is excluded by the one-sided injectivity and the separated limit by the preceding interlacing argument. This last geometric regularity is not assumed for general N. The secant estimate itself is unconditional within the expanding case and concerns the actual finite projection.