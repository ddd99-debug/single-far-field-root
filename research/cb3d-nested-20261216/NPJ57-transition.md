# NPJ57-3. The two sides of the angular transition of the optimal nonlocal test

Use NPJ57-1 and NPJ57-2. In this note it suffices to have a functional on the outgoing fields of $D$ of the form
\[
             \mathcal L(z)=a\,z(d)+b\,z(-d)+\langle r,z\rangle ,
         \qquad |a|^2+|b|^2=1,\quad \|r\|_{L^2(\mathbb S^2)}\le C_0.   \tag{1}
\]
Such a functional is continuous in the Dirichlet trace norm by the smooth exterior far kernel. Use $H_D^\lambda,Z_D^\lambda,G_D^\lambda$ for its maximizing data as in NPJ57-1. Formula (1) includes the normalized span of the real pair of physical pressures under an actual match. Take an arbitrary $Y\in A$, including a positive-radius point for a torus, and use the same $Y$ for both walls. Define
\[
   \widetilde Z=e^{ik\omega\cdot Y} Z_D^\lambda,\qquad
   \widetilde{\mathcal L}(g)=\mathcal L(e^{-ik\omega\cdot Y}g).
\]
In these coordinates $a,b$ acquire unit phase factors and the remainder still has norm at most $C_0$. Let $\Pi_j$ be the orthogonal angular projection through degree $j$. For $C$ sufficiently large put $j_\pm=\lfloor n\pm C n/\log n\rfloor$. Then for some $c>0$ uniformly in (1),
\[
\begin{split}
 G_D^\lambda &= n^2/(4\pi)+O(n^2/\log n),\\
 |\langle\widetilde Z,g\rangle-\widetilde{\mathcal L}(g)|
       &\le e^{-cn}\|g\|,\qquad g=\Pi_{j_-}g,\\
 \|(1-\Pi_{j_+})\widetilde Z\|_\infty &\le e^{-cn}.                  \tag{2}
\end{split}
\]
The assertion includes the actual optimal field. Knowing only the leading rate of a minimized norm would not suffice for the next angular comparison.

Here are direct bounds. For trace $h$ with far coefficient $z$ one has
\[
 \|(1-\Pi_l)e^{ik\omega\cdot Y}z\|_\infty
     \le \exp(-l\log(l+1)+C_1(l+1))\|h\|.
\]
Indeed use the bounded field on a fixed enclosing sphere centered at $Y$, the radial lower bound from NPJ57-2 and the addition theorem. Conversely any degree-at-most-$l$ $g$ is the centered far amplitude of a finite outgoing multipole sum with its sole allowed singularity at $Y$. Its trace satisfies
\[
                 \|h_g\|\le \exp(l\log(l+1)+C_2(l+1))\|g\|,
\]
by the radial upper bound on the whole compact range of radii of the wall about $Y$. Thus the angular tail of a test with cost norm one above $j_+$ and the cost $\sqrt\lambda\|h_g\|$ for $\|g\|=1$ through $j_-$ are exponentially small on choosing $C$ large.

The squared dual norm of the two evaluation terms restricted through degree $l$ is $(l+1)^2/(4\pi)+O(l+1)$ by the addition formula, since the off-diagonal kernel at opposite poles is $(-1)^l(l+1)/(4\pi)$. Adding the bounded remainder changes the squared norm by $O(l+1)$. Apply the tail bound to arbitrary unit tests for the upper estimate of $G_D^\lambda$, and use the multipole realization of a unit extremizer through degree $j_-$ for the lower one. This gives the first line of (2). The last line then follows by applying the tail bound to the actual maximizing field, whose cost norm is $O(n)$. Finally its Euler equation gives
\[
 \langle\widetilde Z,g\rangle+\lambda\langle H_D^\lambda,h_g\rangle
                  =\widetilde{\mathcal L}(g).
\]
The second term is bounded by $O(n)\sqrt\lambda\|h_g\|$, proving the remaining estimate. No expansion around an axis point inside a toroidal material has been used.