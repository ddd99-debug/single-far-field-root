# NFE32-02. Full optimization over multiple foci in the actual fluid

Use NFE32-01. Write $\delta_D$ for the intrinsic length metric on $\overline{G_D}$ and define
\[
 \mu_\pm=(\mp\nu_d)_+ |q|^2dS,\qquad
 b_D(x,\omega)=\lim_{R\to\infty}[\delta_D(x,R\omega)-R].
\]
Here $\mu_+$ is the source measure, $\mu_-$ is the wall sink, and $\eta$ is the remote sink. The total masses balance by NFE32-01. For $x$ on the wall this limit is uniform and continuous in both variables. Indeed take a sphere of radius $R_0$ strictly enclosing the body. A shortest admissible path can be replaced after its last contact $\xi$ with that sphere by its straight segment to $R\omega$, with $\xi\cdot\omega\ge R_0^2/R$. For a short proof, start with an arbitrary path. The path length from the last contact is at least the intrinsic distance in the exterior of the sphere. There a minimizing path consists of an arc on the sphere followed by an outgoing straight segment, as follows also by taking the last contact of a minimizer in that exterior. A minimizer exists by compactness on bounded length sublevels. Its last open part off the sphere is straight by local shortening. Thus the infimum in the full problem is the minimum of $\delta_D(x,\xi)+|R\omega-\xi|$ over the indicated cap. Equivalently use the last contact of a minimizer in the full problem directly. The visible caps converge uniformly in Hausdorff distance to hemispheres. The resulting formula is
\[
 b_D(x,\omega)=\min_{|\xi|=R_0,\ \xi\cdot\omega\ge0}
                        [\delta_D(x,\xi)-\omega\cdot\xi].
\]
Intrinsic distance is continuous here by the smooth local charts and connectedness.

Let $T_D$ be the least cost of a positive transport plan from $\mu_+$ to $\mu_-+\eta$ on the disjoint union of the wall and sphere, using respectively the costs $\delta_D(x,y)$ and $b_D(x,\omega)$. Define
\[
   \mathcal B_D=\int_{\partial D}x\cdot\nu\,|q|^2dS + T_D .
\]
Then
\[
 C(a)-\mathcal B_D=\inf_\Phi L_D(\Phi)
             \ \ge \int_{G_D}(e-|P|)>0 .                              \tag{1}
\]
Here the infimum ranges over exactly the admissible phases of NFE32-01. For a fixed intrinsic 1-Lipschitz trace $h$ the maximal extension is
\[
 \Phi_h(X)=\min_{y\in\partial D}[h(y)+\delta_D(y,X)] .
\]
This attains all wall values, with remote offset
$\min_y(h(y)+b_D(y,\omega))$. The expression after subtraction of the static wall moment to maximize in (1) is
\[
       \int h\,d(\mu_- -\mu_+)
       +\int \min_y(h(y)+b_D(y,\omega))\,d\eta .
\]
Its maximum equals $T_D$. Indeed in the ordinary cost dual take source values $-h$ and maximal sink values. An arbitrary continuous source potential $-g$ can be improved by setting $h(x)=\min_y(g(y)+\delta_D(y,x))$. This only increases the source contribution and preserves both sink envelopes by the triangle inequality, including for $b_D$. For completeness the continuous cost dual follows by finite linear programming on partitions with mesh tending to zero. The optimum costs converge by uniform continuity, pushing any plan to representatives and lifting finite plans by products of normalized restricted marginals. For finite optimum potentials $f_i,g_j$ satisfying $f_i+g_j\le c_{ij}$, extend the source by $f(x)=\min_j[c(x,y_j)-g_j]$ and the sinks by $g(y)=\min_x[c(x,y)-f(x)]$. These improve the representative values, satisfy the common modulus bounds from the cost, and lose at most the modulus times total mass in passing to the original integrals. Compactness gives the maximum after normalizing $h$ by a constant.

## Intrinsic strict improvement

Replacing the costs by $|x-y|$ and $-\omega\cdot x$ amounts to ambient multiple foci. Their optimal cost is strictly smaller than $T_D$ for every true smooth body here. To see it, take a far point $-td$ and a point $y_*$ of the wall farthest from it. Its outward normal points along $y_*+td$, hence $\nu_d>0$ for large $t$. For all other $x$ of the wall,
\[
 \nu(y_*)\cdot(x-y_*)\le -|x-y_*|^2/(2|y_*+td|).
\]
Thus every segment from the compact set $\{\nu_d\le0\}$ to $y_*$ enters the material. Equality of intrinsic and ambient distance would give a straight minimizing segment, impossible. The gap stays uniformly positive on a small wall neighborhood of $y_*$ for every such source, by compactness. This neighborhood has positive $\mu_-$ mass by boundary unique continuation. The sphere cost can only increase because $\delta_D\ge|\cdot|$ in the defining limit. This proves the strict gain even if the body has an axial hole.

## The real limitation for two matched walls

At a match $e,P$ agree on the outer fluid and are defined in the shell by the true field of $A$. For $\Omega=B\setminus\bar A$ put
$L_\Omega^*=\inf\int_\Omega(e-P\cdot\nabla\psi)$ using intrinsic 1-Lipschitz functions on the shell. Then
\[
 \mathcal B_B-\mathcal B_A\ \ge L_\Omega^*
       \ \ge\int_\Omega(e-|P|)>0 .                                     \tag{2}
\]
Every phase on the fluid of $A$ restricts to admissible phases on both pieces. Apply (1) to each outer fluid and use the common constant. No gluing of independently optimized traces along the intermediate wall is assumed.

The ordering in (2) by itself cannot exclude a second wall. In fact the shell Pohozaev identity gives
\[
 \int_\Omega e
   =2k^2\int_\Omega |u|^2
   =\int_{\partial B}x\cdot\nu_B|q_B|^2-\int_{\partial A}x\cdot\nu_A|q_A|^2 .
\]
The first equality uses $\int_\Omega\Im(\bar u \nabla u)=0$ by the coordinate tests. The second follows by the multiplier $x\cdot\nabla u+u$ with zero traces. For any common positive remote measure balancing the two wall fluxes, even a fictitious one, take any admissible $\Phi$ of $A$ and restrict it to $G_B$. The two remote offsets cancel. The difference of the two corresponding boundary objectives (outer minus inner) is exactly $\int_\Omega(e-P\cdot\nabla\Phi)$ by the divergence theorem and the displayed identity. Taking maxima recovers the first inequality in (2). Consequently the actual pure content is the absolute upper endpoint $C(a)$ in (1) together with its positive physical remainder. Shell transport alone cannot force the endpoint to be exceeded.
