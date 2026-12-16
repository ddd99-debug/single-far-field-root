# NEX56-01. Two-sided inversion of one-sided angular pressure at every omitted scaled position

Use the expanding one-sheet case. At a positive-power pressure peak of NHQ46-02 the scale $e^{-s}$ is denoted by $t$. The relevant normalized incoming anchors are holomorphic on $\Re w>0$ and bounded by $(\Re w)^{-\alpha}$ for $\Re w\ge1$, where $\alpha>0$ can be small. Here is an inversion lemma on precisely this class. It does not require $p=14/3$ of N420. All signs below use NAP36-2 (3) and the complex characteristic pair, including its radial weight.

Write $\chi$ for any holomorphic univalent map in the right half-plane onto a plane domain, $c$ any finite point of its complement and $D=\chi-c$. Use the parameter $r=\log w\ge0$ along the positive ray, with $\chi_r=\chi(e^r)$, $D_r=\chi_r-c$. Define
\[
 \begin{split}
 K_D(r,v)&=\partial_v H(1-D_v/D_r),\qquad v\ge r,\\
 H(\theta)&={}_2F_1(\tfrac12,\tfrac12;1;\theta),\\
 T_D F(r)&=F(r)+\int_r^\infty K_D(r,v) F(v)\,dv .
 \end{split}                                                        \tag{1}
\]
Use the continuation of the regular germ from $v=r$ along that ray. On continuous functions with norm $\sup_{r\ge0}e^{\alpha r}|F(r)|$, the inverse of $T_D$ is exactly $T_{1/D}$. Both operators are bounded by a constant $C_\alpha$ independent of $\chi,c$. For $c=\infty$ use the identity in both directions. The same bounds and inversion hold if the ray starts further out.

## 1. Uniform subexponential control

For every $\epsilon>0$ we have
\[
       |K_D(r,v)|+|K_{1/D}(r,v)|\le C_\epsilon e^{\epsilon(v-r)}.      \tag{2}
\]
The same bound holds without differentiating $H$. Here are the details allowing direct use of the scalar part of N357. Since $1/D$ is another univalent map omitting zero, it suffices to prove this for $D$. The function $\theta(w)=1-D(w)/D_r$ is univalent, omits 1 and vanishes at $w=e^r$. Along the ray, $|\theta'_{\!v}|\le2|1-\theta|$ by Koebe covering on the half-plane applied to the omitted value. For $v-r\ge\delta>0$ it is also at most $C_\delta|\theta|$ by applying the same argument to a disk centered at $e^v$ of radius $c_\delta e^v$ which omits the preimage of zero. On a small uniform initial interval the regular series therefore suffices. On the remaining interval the two logarithmic speeds are bounded. For $\theta$ in a fixed compact region away from $0,1,\infty$, the integral of $|\theta'_{\!v}|^2$ over such times is bounded uniformly, by submean on disks of radius $c e^v$, bounded image there by distortion, bounded overlap in $v$ and univalence. Thus the total length in that region is at most $C\sqrt{1+v-r}$. N357's nilpotent frames near the three singularities, including the scalar $|\theta|^{1/2}$ at infinity, now give $\exp(C\eta(v-r)+C_\eta\sqrt{1+v-r})$ for each $\eta>0$, bounding $H$ and its derivative along this path. This proves (2). In particular the linear and ordered double integrals against $F$ converge absolutely with uniform weighted bounds by taking $\epsilon<\alpha$.

## 2. Inverse on a finite interval

First replace $\infty$ by $L<\infty$ in (1) and use smooth data supported off $L$. The curve $x=\chi_r$, $0\le r\le L$, is a compact embedded analytic arc. Choose a finite complex number $M$ very large and a simple arc from $M$ to $c$ disjoint from that curve, possible in the complement of an embedded arc. Solve the characteristic problem for
\[
              Z_{xy}=\frac{1}{4(x-y)^2}Z
\]
on the product of the arcs, with $Z(x,M)=F(r)$ and $Z(\chi_L,y)=0$. There is no assumption of a global extension of any given Helmholtz field. This local homogeneous comparison is the usual integral equation on two intervals with a continuous bounded coefficient, whose iterated integrals have two factorials. It is used only to invert the limiting kernels.

By NAP36-2 (3) with zero constant potential, $Z(\chi_r,c)$ is obtained by $I+K$ on the interval $[r,L]$, with kernel
\[
       \partial_v H\left(\frac{(\chi_r-\chi_v)(c-M)}
                               {(\chi_r-c)(\chi_v-M)}\right).
\]
The plus sign follows by writing the physical integral from $a=\chi_L$ to the terminal point in increasing backward time. To recover $F$, reverse the second arc. The second initial datum remains identically zero, and the new kernel interchanges $c,M$ in this formula. Both compositions therefore give the identity, using arbitrary smooth data off the corner in either orientation. The continued kernels do not depend on which disjoint arc was chosen, since along the first leg they start from the regular zero germ. As $|M|\to\infty$ their arguments tend to $1-D_v/D_r$ and $1-D_r/D_v$, respectively. This convergence holds through one derivative and the continued kernels converge uniformly on the finite triangle. Indeed the compact portion away from the starting diagonal avoids the singular values by univalence and omission, and the near-diagonal portion uses the regular series. This proves the two inverse relations for the finite problem. Passing to all $F$ by smooth approximation on finite intervals with a terminal cutoff and then by absolute convergence in (2) proves the assertion.

In particular the limiting pressure wave produced by one nonzero incident anchor cannot vanish identically in the input variable against a **fixed** omitted scaled target. This remains true when that target is on the boundary of the limiting chart and the radial curve winds. Freezing a varying target inside the inverse formula without a remainder would be invalid.
