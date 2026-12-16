# NHR57-3. Linearly many separated short-trace oscillations during one remote passage

Use NHR57-2. Fix $C_0>0$ and choose $K$ sufficiently large depending on $C_0$ and the physical constants, with the resulting early cutoff and $\eta(K)$ in (1) there. Suppose the early test holds, $|v_T|=R\to\infty$ as in §2 there, and
\[
  1+\sup_{s_0\le s\le T,\sigma,\text{ determination}}
                    |G_\sigma(x_s,b)|\le\exp(C_0\sqrt R).          \tag{1}
\]
The extra condition here is on the real ray only. Then on the radial interval $I$ of NHR57-2 there are at least $cR$ disjoint subintervals $[u_j,t_j]$, each with a genuine short determination and a physical sign $\sigma_j$, such that
\[
 \max_{s\in[u_j,t_j]}
       |G_{\sigma_j}(x_s,b)-G_{\sigma_j}(x_{u_j},b)|
     \ge c |P_{\sigma_j}(x_{u_j},v_{u_j})|
     \ge c'\sqrt R .                                              \tag{2}
\]
In fact the same sign and determination apply on at least a fixed fraction of these intervals. The constants in (2) do not depend on $T$ or the winding, ramification and speed of the high argument.

## 1. A common product disk

N454 gives $\log^+|G_\sigma|\le C\sqrt R$ on all fixed enlargements up to $8R$ in the exterior high region, including the coherent determinations on the interval. Thus the true two planes give $|\Re v_s|\le C\sqrt R$ on $I$. Here the axis with large imaginary part is in the rotated coordinates of N466. The endpoints in modulus are $R/4$ or $4R$, and $R$. Since $|v_s|\ge R/4$, their imaginary parts have the same sign and differ by at least $R/2$ in modulus for large $R$. Choose $a=i y_0$ with $y_0$ their mean and put $D=R/256$. Take a subpath crossing between the levels $y_0-D$ and $y_0+D$, entirely within this horizontal slab, using a last and a first hit. All its positions satisfy $|v-a|\le 2D$. The disk $|v-a|\le 16D$ is separated from the low region.

Freeze at one low value $x_*$ on that subpath, coherently fixing both signs and their true determinations throughout the disk. Write $F_\sigma(v)=G_\sigma(x_*,v)$ and $B_\sigma(s)=G_\sigma(x_s,b)$. Use the fixed access to $a$ with the required bounded turn and then segments in the disk exactly as in (3) of NHR57-2. By (1) and $K/2>C_1+C_0+6$ there,
\[
              F_\sigma(v_s)=-P_\sigma(x_s,v_s)
                      +G_\sigma(x_*,b)-B_\sigma(s)
                      +O(e^{-c\sqrt R}) .                         \tag{3}
\]
This holds along the entire subpath. No differentiation of the graph is used.

## 2. The derivative of a frozen profile at most levels

Take imaginary levels $y_j$ spaced two units apart in $[y_0-D/2,y_0+D/2]$, in crossing order. For either sign, at all but $O(\sqrt R(\log R)^2)$ levels the following alternatives apply uniformly for $|\Im v-y_j|\le1$, $|\Re v|\le C\sqrt R+1$:
\[
 \text{either }|F_\sigma'(v)|\le e^{-\sqrt R},
 \qquad
 \text{or }F_\sigma'\ne0,\quad
                    |F_\sigma''(v)/F_\sigma'(v)|=o(1).           \tag{4}
\]
The choice is uniform throughout each indicated rectangle.

Here are details. Write $f=F_\sigma'$. Cauchy's inequality gives $\log^+|f|\le C'\sqrt R$ on the disk of radius $15D$. If $|f|\le e^{-\sqrt R}$ on $|v-a|\le 2D$ we are done. Otherwise choose $v_*$ in that disk with $|f(v_*)|\ge e^{-\sqrt R}$. Jensen on radius $12D$ about $v_*$ bounds the number of zeros in radius $9D$ by $C''\sqrt R$ with multiplicity. Take a radius $d\in(8D,9D)$ avoiding zeros on the boundary, divide by the finite Blaschke product for this disk and call the quotient $g$. It is nonvanishing, with $\log|g|\le C'\sqrt R$ by the boundary maximum and $\log |g(v_*)|\ge-\sqrt R$. Harnack and the interior harmonic gradient estimate on the smaller radius $4D$ give $|g'/g|\le C\sqrt R/D$. The logarithmic derivative of each Blaschke factor is bounded there by $1/|v-z_i|+C/D$ for its zero $z_i$.

Remove indices with $|y_j-\Im z_i|\le 3$ for any zero. Each zero costs $O(1)$ such indices. Sum the remaining reciprocal vertical distances over the levels and zeros. The level spacing gives at most $C\sqrt R\log R$, so at most $C\sqrt R(\log R)^2$ more indices have the sum over zeros larger than $1/\log R$. The remaining rectangles are inside the smaller disk and give (4), since a unit vertical deviation changes each remaining denominator by a bounded factor at worst. Take the good indices common to the two signs.

## 3. Testing successive actual passages

Use the first hits $u_j$ of these levels along the chosen crossing. Starting at $v_{u_j}=v_j$, continue to the first exit $t_j$ at distance $d_0=1/4$ from it. These exits occur before the next selected level, so all intervals are disjoint. Choose the larger of the plane moduli at $u_j$ with sign $\sigma_j$, and denote the corresponding actual value by $P_j$. Then $|P_j|\ge c\sqrt R$.

If the first inequality in (2) fails uniformly, take a sequence of such good indices with the maximum on the left $o(|P_j|)$. Pass to a common sign. Subtraction in (3), the negligible low displacement and the square-root comparison on a unit disk give along these segments, with $z=v_s-v_j$,
\[
       \frac{F_{\sigma_j}(v_j+z)-F_{\sigma_j}(v_j)}{P_j}
                       =1-e^{h_{\sigma_j}z}+o(1).                 \tag{5}
\]
By (4) the numerator is either uniformly $o(1)$ or $F_{\sigma_j}'(v_j)(z+o(1))$, uniformly for $|z|\le d_0$, by integration of the logarithmic derivative and then the derivative on segments. Evaluating (5) at the first exit bounds $|F_{\sigma_j}'(v_j)/P_j|$ in the latter case. Pass to a further subsequence. The left side thus has a linear limit on this disk. Taking points on the actual path of radii $d_0/m$ for every positive integer $m$ and extracting limits forces this linear function to equal $1-e^{h_{\sigma_j}z}$ identically, impossible since $k>0$. This proves the uniform lower bound at all good levels for sufficiently large $R$ and proves (2).

One immediate deterministic consequence is
\[
                   (T-s_*) A(T)\ge c R^{3/2}.                   \tag{6}
\]
Indeed the real $s$ derivative of each short determination is bounded by $C A(T)$ by Cauchy in the short tube. This does not give a contradiction when the last depth can be arbitrarily large. Statements (2) and (6) are requirements on actual approaches. No continuum of zero positions for one fixed low argument, or upper bound for the inverse of the high projection, was assumed. The use of the genuine two exponential planes and the square-root growth of the actual nonplane profile is essential. A linear-type additional incident field need not obey (4) with only $o(R)$ exceptional levels.