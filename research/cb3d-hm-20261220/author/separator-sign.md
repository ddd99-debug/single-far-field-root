# Two signs beyond a compact cut in a general CB pair

HM author theorem. We extend the mechanism of throat-sign.md to a fixed finite number of arbitrary small regions that together permit stitching the **actual**, possibly different, hidden branches. There is no diameter or separation hypothesis. Singular amplitudes are allowed to be arbitrarily large, and the estimates count both signs separately. This gives a two-direction obstruction on the hidden fluid, including a doubled count for a symmetric mirror cut.

## 1. The theorem

Use the unit normalization, actual fields, closed overlap $K$, hidden fluid $H$, compact cut $S$, labeling, omitted regions $D_A,D_B$ and stitched total $W$ of separator.md §§1–2. The choice of labels must exist as specified there. Let $b=\operatorname{cap}_N S$. The normalization in the capacity is the Dirichlet integral in $\mathbb R^3$. Given an integer $m\ge1$, there are positive constants $C_m,\epsilon_m$ as follows. Suppose $S$ can be covered by $m$ balls of radius $\epsilon<\epsilon_m$. The balls can be centered anywhere, and can overlap. For a matching pair of distinct materials we necessarily have
$$
 \lambda_2(D_A\sqcup D_B)\le 1+C_m b,\qquad
 |D_A|+|D_B|\ge 2 |B_\pi|(1+C_m b)^{-3/2}.
 \tag{B1}
$$
The symbol $\sqcup$ uses the direct sum of the two Dirichlet forms. In particular the same second-level upper bound holds on $H$. In a mirror experiment with $S$ invariant and labels exchanged by the reflection, we obtain the stronger
$$
 \lambda_2(D_A)=\lambda_2(D_B)\le1+C_m b,\qquad
 |H|\ge 4 |B_\pi|(1+C_m b)^{-3/2}.
 \tag{B2}
$$
Here each mirror parity on $H$ has at least two Dirichlet levels counting multiplicity below or equal to $1+C_m b$. If the geometry and labels also preserve $J$ in the question, these levels can all be required $J$ even. All statements are about actual open sets, with no geometry control apart from legality and the cut. In particular $H$ may have arbitrarily many components and the parts beyond the cut need not be graphs. One has $b\le 4\pi m\epsilon$ by subadditivity.

The energies in (B1) are realized by the two signs of a **single** actual real projection, localized on the omitted regions. These conclusions give upper bounds for low levels. They do not say that all these levels lie close to one. The independently derived concentration at one in separator-linear.md applies as well. The cubic error in throat-sign.md can be better when the cut occupies one small ball and the genuine half-space assumptions there hold.

## 2. Clustering and all-order amplification

Work along any sequence of alleged matches with $\epsilon\to0$. A sequential contradiction using this analysis suffices for uniform constants in (B1)–(B2). Pass to a subsequence with all pair distances converging in $[0,\infty]$. Cluster the centers whose distances tend to zero. Then for representatives $a_i$ the set $S$ is contained in $\bigcup_i B_\delta(a_i)$ with $\delta\to0$, and the representatives have pairwise distances at least $20\rho$ with a **fixed** $0<\rho<1/20$. The centers, $\delta$ and the fields are sequence dependent. The lower bound $\rho$ is only auxiliary, and can be very small.

Put $s=2\delta$ and
$$
      M=1+\max_i\sup_{\rho\le|X-a_i|\le 3\rho}|W(X)|.
$$
Then for every fixed $P>0$
$$
   \max_i \int_{S^2}|W(a_i+s\omega)|\,d\omega\gg M\delta^{-P}
 \tag{B3}
$$
with ratio tending to infinity. Suppose to the contrary that for some $P$ there is a subsequence with the reverse upper bound up to a constant.

Decompose $W=p+\sum_i v_i$ outside the small balls. To construct $v_i$, use the exterior Green formula on spheres of radius $2\rho$ for the scattered field and keep the layer integral over the single sphere about $a_i$. Each term is outgoing, with Cauchy densities bounded by $C_\rho M$ by interior estimates. In the annulus around $a_i$ inside that sphere take instead
$$
                   v_i=W-p-\sum_{j\ne i}v_j .
$$
The latter formula works through the sphere on an overlap by the Green identity. All other terms there are smooth, bounded by $C_{m,\rho} M$ uniformly down to the center. This defines $v_i$ as a single outgoing solution on $|X-a_i|>\delta$. In particular its $L^1(d\omega)$ norm at $s$ is at most $C M\delta^{-P}$.

Apply §2 of throat-sign.md through the tail estimate to each $v_i$ in its centered coordinates. At each fixed $r_0>0$ the sum of the terms of angular degrees $l>L$, for a fixed integer $L>P+1$, is $o(M)/|X-a_i|$ on $|X-a_i|\ge r_0$. Their full far fields have sup norm $o(M)$, since translating a real center costs a phase of modulus one. The remaining far field is a linear combination of
$$
          e^{-i\omega\cdot a_i} Y_{lj}(\omega),\qquad l\le L ,
$$
in an orthonormal spherical harmonic basis. The Gram matrix of this finite system is bounded below on the chosen subsequence. Indeed take further subsequences with each bounded difference vector converging. Groups at mutual distances tending to infinity have limiting off-block entries zero by decay of the Fourier transform of a polynomial times sphere measure (differentiate $4\pi\sin|X|/|X|$). Within each bounded-distance group the resulting distinct-center system is independent. A relation would give a finite sum of point multipoles with zero far field. Rellich and continuation off the points would give zero identically, impossible at each singularity by the distinct harmonic components of its own finite Hankel expansion and the regularity of all other terms.

Thus the absolute low coefficients are bounded by $C(\|F\|_2+o(M))$ and in particular
$$
 M\le C(1+\|F\|_2)+o(M),\quad
 \|F\|_2^2=16\pi^2\Im F(e_3)\le C\|F\|_2+o(M).
$$
The true optical equation gives bounded $M$. At all points a fixed positive distance from every representative the outgoing part is now uniformly bounded, and it tends to zero uniformly as the distance to the nearest representative tends to infinity.

The filled set $\mathbb R^3\setminus E$ is contained in a union of fixed-radius balls about the representatives. Indeed every boundary point away from $S$ is a zero of $W$ by its agreement with the exterior limit and vanishing at a true wall. Take the union of large balls about the bounded-distance groups, one per group, pairwise disjoint for large sequence index. Their exterior is connected to infinity and free of boundary points. Also the filled volume is at least $|B_\pi|$ by the bounded Dirichlet piece in separator.md §3. Translate a group containing a fixed fraction of this volume so its representative is fixed. Extract convergent low coefficients and translated centers within that group, and a convergent phase of the translated plane. Other groups contribute zero in the limit on compact sets by the tail estimate and the distance decay of their fixed-order terms. Thus we have local uniform convergence off the limiting centers to a unit plane up to a constant phase plus a finite sum of real-center point multipoles.

From the fixed representative, the directions seeing the filled portion at distance at least some small fixed number have uniformly positive area by polar integration. Use the last exits **within the fixed group ball**, whose boundary can be taken with a free collar. Exclude the finitely many limiting directions through other centers of this group. A positive-area set in the limsup still gives limit zeros at positive radii away from all centers. This step does not demand radial regularity of the walls, since one can use directions meeting the occupied interior and take subsequences of the exit radii separately.

For a nonzero real analytic complex function in three real variables, such directions force a smooth zero patch. Indeed at any zero select a real component of finite positive order $j$ there and a derivative of order $j-1$ having nonzero gradient there. The regular level surfaces at value zero of this countable family have countable analytic charts covering all zeros. On each chart the simultaneous zero set of both components has area zero unless it has relative interior, by the analytic identity theorem for positive measure. Radial projection off the center on a countable collection of compact subcharts preserves area-null sets. A patch contradicts R132, whose real-center argument with a direct differential proof is supplied in separator-ax.md. This proves (B3).

## 3. Passing both signs to the omitted regions

Choose a maximizing center and a real component, real or imaginary, carrying at least half the integral in (B3). Use this same projection throughout the pair. The signed mean on its small sphere is $O_\rho(M/s)$ by the order-zero equation in the annulus and control on the fixed ring defining $M$. Thus each sign separately has superpolynomial amplification relative to $M$ there.

For either sign write $u_j$ for its nonnegative part on body $j$'s fluid, extended by zero through the body. Set
$$
 T=\max_{j=A,B}\sup_{\bigcup_i B_{12}(a_i)} u_j,\qquad
 N^2=\sum_{j=A,B}\|u_j\|_{L^2(D_j)}^2.
$$
We have $M=o(T)$ since $W$ on the small spheres takes actual physical values. We claim
$$
                             T\le C N                           \tag{B4}
$$
eventually with an absolute constant. To prove this compare the sign of $W$ on $2\delta<r<\rho$ at each center with
$$
                        C M\sin r/r+C T\delta\cos r/r .
$$
The same subsolution and supersolution as in throat-sign.md §3 apply to this whole annulus. Outside the $\rho$-balls one has $|W|\le C_{m,\rho} M$ by the exterior Green representation on spheres in the fixed annuli and by the definition of $M$ (use spheres of radius $3\rho/2$ for points at distance at least $2\rho$). This uses no assumption on amplification. Away from $D_j$ the nonzero values of $u_j$ outside $S$ belong to this single continuation. Inside the $2\delta$-balls use $T$. Consequently on any unit ball centered in the set defining $T$, the $L^2$ norm of $u_j$ is at most
$$
                 N+C_{m,\rho}(M+\delta T)=N+o(T).
$$
The mean-value inequality through the true zero wall for $e^{2t}u_j^2$ in four dimensions gives (B4). Its absolute constant is independent of the auxiliary $\rho$.

Choose a cutoff $0\le\chi\le1$, one near $S$, supported in the union of the balls of radius 10 about the representatives, with
$$
              \|\nabla\chi\|_2^2+\|\chi\|_2^2\le C_m b .
$$
Indeed multiply a near-minimal capacitary trial by a smooth cutoff on these balls, using Sobolev and their bounded total volume. Then smoothly truncate with a fixed Lipschitz constant. If $b=0$ use arbitrarily small positive errors. Symmetrize when required, including by $J$. The supports of reflected cutoffs remain within the balls defining $T$ for small $\delta$ if each chosen representative is within $O(\delta)$ of $S$ (delete empty covering balls at the start and choose the preliminary support radius 8).

On $D_j$ take $f_j=(1-\chi)u_j$. It belongs to $H^1_0(D_j)$ by the zero condition on the boundary off $S$, or by approximation at positive levels as in separator.md. Direct testing of the true equation with $(1-\chi)^2u_j$ on the corresponding sign gives
$$
 \sum_j\int_{D_j}(|\nabla f_j|^2-|f_j|^2)
             =\sum_j\int_{D_j}u_j^2|\nabla\chi|^2\le C_m b\,N^2,
 \qquad
 \|(f_A,f_B)\|_2\ge (1-C_m\sqrt b)N.
$$
The two signs are nonzero and orthogonal for both the mass and energy forms. Thus min-max and Faber–Krahn give (B1). For a mirror cut both copies are equivalent, so the same test works on either $D_j$ separately. Their sums and differences on $H$ give both parities, proving (B2). Zero capacity also follows by taking the positive errors to zero in the estimates (and is excluded separately by separator.md).

To spell out uniformity, if constants with the stated dependence failed we could choose a violating sequence with radii tending to zero, then cluster as above. Only the little-oh terms and preliminary contradiction in §2 use subsequence-dependent constants. The surviving constants from (B4), the cutoff and the min-max bounds are absolute or depend only on $m$, a contradiction. We did not pass a regularity assumption to a limiting material or infer a solution from the limiting pressure. A hypothetical match with a large hidden chamber and both signs sustained by higher resonances requires further analysis.
