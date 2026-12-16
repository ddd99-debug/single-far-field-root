# N175. The selected windows shrink, and the logarithmic available radius is sublinear

In the unbounded-slope physical alternative of N119, the widths $w$ in N173 chosen from meshes tending to zero necessarily tend to zero. Indeed if $w\ge c>0$ on a subsequence, the compact range $|\Im u|\le 2\pi/c$ covers all angles of $b(u)$ on each of the vertical lines $\Re u=0,1$. The full upper bound on the latter is $s e^{1+o(1)}$ and there is a start of modulus $s(1+o(1))$ on the former. Thus the convex function $G_*$ of N119 has a secant of length at least $c$ and slope bounded above at arguments tending to infinity. This contradicts its unbounded increasing slope. In fact this argument already works on the unshifted half-plane of N173 §5.

For the same scale $\lambda$ of N173 and the union used to define $v$, this implies
\[
                                v(t)=o(t).
\]
Otherwise there is a sequence with $v(t)\ge c_0 t$ for some $c_0>0$. On any fixed sufficiently fine mesh $d$ the same lower bound with $c_0/2$ holds along unboundedly many mesh indices $N$, by rounding up. Of the total increment up to such an $N$, all widths below $c_0 d/8$ cost at most a quarter of the total, up to a bounded initial part. By (5) and (11) of N173 the selection there can therefore be made with $p_i/d\ge c_0/8$ along a sequence of finer meshes, a contradiction.

One may also choose the unshifted windows with $\log^+(1/w)=o(t_i)$. On each fixed mesh discard all steps $p_i< d\exp(-\sqrt{t_i})$, summable for that mesh. The choice of the indices and the final slow recentering preserve the assertion. Thus both $\log(1/|b_*|)$ and $\log^+(1/w)$ are $o(\log s)$ in this selection.

This strengthens the available starting scales for the actual coupled equations. It does not imply $L(1/|b_*|)=O(s)$ for the *entire circle*, nor does it identify the heights of other curves on that circle.
