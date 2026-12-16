# NUP52-01. The inverse angular area budget and an exponential size estimate for the exceptional boxes

Use the finite expanding collar of NNT42 with the one-sheet nondegenerate missing continuum $L\Subset K^\circ$. At first take a genuine joint edge in forward order, with a genuine mark at the input. Write $x,y$ for its log-angle coordinates centered at the observed terminal angles, $a=\psi(\xi e^{ix})$, $c=\psi(\eta e^{iy})$. Thus $\Im y\ge\lambda\Im x$, $\lambda>1$, throughout the ordered collar. All actual and projected endpoint null comparisons are as in N361. In §1 the inverse area estimate needs no marks. These are statements at a.e. observed terminal pair.

## 1. An upper density for all reverse variations

Fix constants $K,K'>1$. Write $r\downarrow0$, $H=r^4$, and retain $|\Re y|<K r$, $0<\Im y<4H$. At every ordinary $y$ take all inverse elements of actual active edges with $|\Re x|<K'r$ and $0<\Im x<4H/\lambda$. For the nonnegative measurable function
\[
 \rho_r(y)^2=|\partial_y c|^2+
        \sum_{x\mapsto y}\left(|\partial_y a|^2+
                                  r^{-2}|\partial_y x|^2\right)
\]
one has
\[
                    \int \rho_r^2\,d\mathrm{area}(y)=o(r).          \tag{1}
\]
The sum counts the normalization sheets, with the angular projection singular values ignored on a null set. It may be evaluated by countably many ordinary local charts, splitting their union into disjoint measurable pieces. In particular no inverse degree bound is assumed.

Indeed on the collar physical area is finite by univalence and boundedness of the physical positions. At a.e. angular center $t$,
\[
       \int_{|x-t|<C r,\ \Im x>0}
                 |\partial_x\psi(\xi e^{ix})|^2 d\mathrm{area}(x)=o(r)
\]
in absolute coordinates, for any fixed $C$. To see this, restrict the area to heights less than any fixed $\delta$, project to the angle, and differentiate the resulting $L^1$ density simultaneously at a sequence $\delta\downarrow0$. These densities tend to zero almost everywhere. The same holds at both of the chosen angles by N361. Now change variables in the sum to $x$ on the normalization. The number of outputs there is bounded by the finite forward degree $d$. Thus the physical term is at most $d$ times the displayed area, and the log-angle term at most $C d r^{-2} r H=O(r^3)$. This proves (1). The small height $H$ is essential for the latter estimate at this normalization.

There is also a suffix variant. Along an ordered word $(x_0,\dots,x_m=y)$ one can add the analogous density for each earlier slot $x_j$ separately by summing over the actual **suffixes** from $x_j$ to $y$, using the given angular buffers and the strict order. Each such sum changes variables with multiplicity at most $d^{m-j}$. The resulting finite sum still has cost $o(r)$ and dominates the corresponding derivatives on any ordinary lifted word in these buffers. It is not necessary to count every extension of a suffix to an earlier full history in this estimate. The variant alone does not give holomorphic inverse charts for longer words.

## 2. A tree on the angle

In a fixed interval about the endpoint, of length comparable to $r$, take adjacent top intervals of length $H$ covering it with a fixed small enlargement; keep a margin in $K r$. Subdivide each into dyadic descendants. For $I$ of length $l$ use a box
\[
                Q_I=\{y:\Re y\in I,\ l/2\le\Im y\le l\}.
\]
Use also enlarged boxes $\widehat Q_I$ with horizontal margin $l/2$ on both sides and vertical limits $l/8,3l$. Their overlap on the whole tree is bounded. Put
\[
       e_I=\int_{\widehat Q_I}\rho_r^2,\qquad
       E_r=\sum_I e_I=o(r),\qquad
       L_I=\sum_{J\supset I}\sqrt{e_J}
\]
where all ancestors in the tree and $I$ are included. Delete each first interval with $L_I>b_r$, and the boxes below it. Choose $b_r\downarrow0$ so $b_r^2/E_r\gg1/r$, for example $(E_r/r)^{1/4}$ when $E_r>0$. With zero energy use any positive vanishing $b_r$ and delete nothing. For every fixed $B>0$, for all sufficiently small $r$,
\[
        \sum_{\text{first deleted }I}|I|\le e^{-B/r}.                \tag{2}
\]
In particular the boxes with depth at least $e^{-B/r}$ are all retained after increasing $B$ first.

Here is the length estimate. For positive total deleted length $l_*$ take the probability $\mu$ given by normalized length of the union of the first deleted intervals. Average the cost to first deletion against it. Cauchy–Schwarz gives
\[
 b_r\le \sum_I\mu(I)\sqrt{e_I}\le
             \sqrt{E_r}\left(\sum_I\mu(I)^2\right)^{1/2}.
\]
At generation $n$, the intervals are disjoint and $\mu(I)\le H2^{-n}/l_*$. Hence the square sum at that generation is at most $\min(1,H2^{-n}/l_*)$. Summing yields $b_r^2\le C E_r(1+\log^+(H/l_*))$. This proves (2), also for arbitrarily many interleaved exceptional intervals. A pointwise estimate using only the length of one exceptional interval would not do this.

## 3. Paths and circles in retained boxes

For each $z\in Q_I$ with $L_I\le b_r$, write $h=\Im z$. From some point in the starting strip $H\le\Im y\le 3H/2$ within a fixed top-box enlargement, a piecewise smooth path in enlarged ancestral boxes reaches a small circle about $z$ and follows it completely, with
\[
        \int_{\rm path} \rho_r(y)|dy|\le C L_I,\qquad
        \int_{\rm circle}\rho_r(y)^2|dy|\le C e_I/h .               \tag{3}
\]
The radius can lie in $[h/16,h/8]$. The path may avoid any fixed countable subset of points. To check (3), join independent uniform points in small disks of radius a fixed small multiple of the local box size centered at the successive vertical levels over $\Re z$, from the starting strip down to the box containing $z$, and finish at a random point in $B(z,h/64)$. Use levels $l,\,l/2$ and disks of radius at most the corresponding level divided by $128$, with a slightly raised first center. The segments joining adjacent samples stay in the corresponding enlarged boxes. At each interpolation parameter the random point has density at most $C/l^2$ there: one of the two independent endpoints has interpolation weight at least $1/2$. Expected weighted length of that segment is at most $C\sqrt{e_J}$ by Cauchy–Schwarz. The final segment in the box can instead be joined from a point just outside $B(z,h/8)$, for instance by placing the last preliminary center $h/4$ above $z$ inside the same enlarged box. Thus the final segment meets every candidate circle. Choose a circle by polar integration with the indicated square bound and therefore length cost $C\sqrt{e_I}$. Retain the path to its first meeting and follow the circle. Markov's inequality and the null probability of hitting a prescribed countable set give the assertions. These paths estimate variations only when actual continuation along them is justified. That step for a single doubly marked edge is done in NUP52-02.
