# NEX56-02. Remote tests, nontriviality of every normal two-entry field and the small opposite-scale obstruction

Assume NHQ46-02, allowing **any** $0<\alpha<\beta$, $\beta$ the positive limsup there. Take the actual power peaks at $X_j(1)=\xi_j e^{-t_j}$, $X_j(w)=\xi_j e^{-t_jw}$, $x_j(w)=\psi(X_j(w))$, $U_j$ the remote peak. Fix a winning signed entry at these peaks and choose determinations on compact exhaustions, passing to subsequences. Write
\[
  a_j=x_j'(1),\qquad
  \frac{x_j(w)-x_j(1)}{a_j}\longrightarrow \chi(w),\qquad
  F(r)= f(e^r)\quad(r\ge0)
\]
with $f$ the normalized incoming remote-anchor limit in that entry. Then $\chi$ is univalent in the right half-plane, $\chi(1)=0,\chi'(1)=1$, $|a_j|\asymp d_x=\operatorname{dist}(x_j(1),L)$, $|F(0)|=1$ and $|F(r)|\le e^{-\alpha r}$. The arguments are unchanged at shifted peaks as in NHQ46-04, with an arbitrary nonzero incoming $f$ obeying the same decay. Choose a ray point with nonzero incoming value then, changing its starting radius if needed. The functions and square roots below refer to the weighted true cosine.

## 1. A remote-opposite test

Let $Y_j$ be disk points with $t'_j=-\log|Y_j|\to0$, $t'_j/t_j\to\infty$, $y_j=\psi(Y_j)$ and
\[
            (y_j-x_j(1))/a_j\longrightarrow c\in\widehat{\mathbb C}.
\]
The limit $c$ is outside $\chi(\Re w>0)$, since otherwise univalence and local uniform convergence at its regular preimage put $Y_j$ in the initial angular window at a bounded depth ratio. In particular, on each fixed ray point $w=e^r$, $r\ge0$,
\[
       \lim_j \frac{|Z(x_j(e^r),y_j)|}{U_j}
          = |T_{\chi-c} F(r)|.                                    \tag{1}
\]
For $c=\infty$ this denotes $|F(r)|$. The same formula holds if $Y_j$ depends on $r$ but the displayed hypotheses hold pointwise with the **same** $c$. The formula applies also when the short price at $Y_j$ and along its backward leg is negligible in the following variant. Assume the two disk angles are separated by much more than the larger depth, the ratio $t'_j/t_j$ is bounded above and below, and the normalized incoming limit at $Y_j$ vanishes identically on its angular half-plane. On replacing $Y_j$ by points within bounded hyperbolic distance of these centers, the conclusion is still valid with the corresponding scaled position $c$.

To prove this use the two disjoint bent disk legs of N353 in the Riemann identity NAP36-2 (3). A fixed gap of radial depths or, in the variant, the larger angular separation supplies the clearance of the chart legs. Uniformity of N357 gives the tail on each leg bounded by $C\int_A^\infty e^{-(\alpha-\epsilon)v}dv$ beyond backward time $A$, after normalization by $U_j$, for fixed $\epsilon<\alpha$. Indeed the normalized anchor is bounded by $C e^{-\alpha v}$ by NHQ46-02, and by an additional $(t_j/t'_j)^\alpha$ on the second leg in the unbounded-ratio case. The fixed initial pieces and kernel corner are $o(1)$ by the same estimate, since $\log U_j\ge\alpha\log(1/t_j)+c_0 T_j$. The second endpoint and integral tend to zero. In the bounded-ratio variant use compact convergence to zero first on each bounded interval and then the tail. Absolute square-root signs at a remote endpoint are harmless. The first endpoint and its integral have the same coherent sign since they use a single transported remote anchor along the first leg. Different remote anchors on fixed turns give the same limit up to that sign, by NHQ46-02.

Here are details for the first leg. The limiting path on each finite backward interval in the $w$ coordinate has real part $e^r e^v$ and imaginary part $\pm \kappa e^r(e^v-1)$, for one of the fixed bends $\kappa$ of N353, by their disk formula. On this interval
\[
  \theta=\frac{(x_j(e^r)-\xi)(y_j-b)}
                {(x_j(e^r)-y_j)(\xi-b)}
       \longrightarrow 1-\frac{\chi(w)-c}{\chi(e^r)-c}
\]
for finite $c$, where $\xi=x_j(w)$ is the running physical first variable and $b$ the opposite remote start. The factor $(y_j-b)/(\xi-b)$ tends to one. For $c=\infty$, the limit of $\theta$ is zero by boundedness of that factor. The product $A=(x_j(e^r)-\xi)(y_j-b)$ tends to zero. This convergence holds through one derivative on the fixed intervals. Thus only the continued zeroth kernel $H$ in NEX56-01 remains, by the regular series and continued primitive formula in N357. For the resulting integral the bent ray may be replaced by the real ray. Indeed $H(1-(\chi(w)-c)/(\chi(e^r)-c))$ has a single-valued holomorphic continuation on the half-plane: the argument omits $1,\infty$, and the starting value zero has just one preimage, with trivial monodromy of its regular germ. The connectors at real part $e^{r+A}$ have bounded hyperbolic length. There the continued $H$ and its hyperbolic derivative cost at most $C_\epsilon e^{\epsilon A}$, by the argument of NEX56-01 §1 on the bent ray and the uniformly bounded logarithmic speeds on the connectors. The anchor costs $e^{-\alpha(r+A)}$. The connectors therefore vanish. This gives exactly (1), with the sign of $T$ there.

## 2. A normal two-entry field is never identically zero

The regular-axis normal limit in NHQ46-04 §1 is nonzero for **every** limiting chart $\chi$. No axial or unbounded-ray assumption is needed. Otherwise take a sequence $V_m\to+\infty$ along which $\chi(V_m)$ has a spherical limit. On fixed windows at $X_j(V_m)$ and $X_j(e^r)$ the limit field is zero off the diagonal by hypothesis. Choose $j=j(m)$ increasing sufficiently fast that $t_j V_m\to0$, the scaled positions at $V_m$ tend spherically to the given limit, and the weighted values divided by $U_j$ tend to zero for every nonnegative rational $r$, by a countable diagonal choice. Apply (1) to this sequence. Then $T_{\chi-c}F$ vanishes identically on the ray by continuity. NEX56-01 contradicts $|F(0)|=1$.

In particular the conclusion against the slowly turning metric in NHQ46-04 (1) now holds on arbitrary rays under its dilation-tangent hypothesis. Also its energy proof with the bound in N426 excludes every such bounded angular separation whenever $\alpha>3/4$: the same strip has $|E'|\le(3/2)E$ and $E=O(e^{-2\alpha t})$. This last use requires the regularity and limiting equation proved there, including the diagonal, and no forward envelope beyond NHQ46-02.

## 3. Actual opposite positions of negligible angular price

For a genuine low active child $Y_j$ of the peak, suppose either

* $t'_j/t_j\to\infty$, or
* the depths are comparable but the angular windows are disjoint as in §1 and the winning incoming entry at the child vanishes in the normalized limit.

Then the physical depths satisfy
\[
                   d_y\asymp d_x,\qquad
              |x_j(1)-y_j|\asymp d_x.                              \tag{2}
\]
Moreover the child motion cannot have a constant scaled physical target over the source window, even as one choice among several sheets in the child's angular cluster for each fixed ray point.

For clarity, group all child disk positions at the center by bounded hyperbolic distance after subselection. Every central position has a continuation, as an unordered choice, within bounded hyperbolic distance for each fixed $w$ by the finite-product Schwarz estimate of NHQ46-02, interchanging the parameter points. Such labels are low and obey the hypotheses for the opposite angular price in §1. If $d_y=o(d_x)$ or $|x_j(1)-y_j|/d_x\to\infty$ with $d_y=O(d_x)$, the scaled positions have one common spherical limit for all those selected labels, by Koebe on bounded hyperbolic disks, passing to another subsequence at the center. If $d_y/d_x\to\infty$, that limit is infinity because every selected position has distance to $L$ comparable to $d_y$, while $d_x=o(d_y)$. All these cases are impossible: at each fixed ray point the modulus of the normalized true cosine tends to zero at the chosen label, by the actual root identity with bounded plane and entire sine. Thus (1) would vanish everywhere for the same $c$, contradicting inversion. This proves comparability of the depths and the upper bound in (2). For the lower bound use the fixed disk separation from hyperbolic coalescence followed by the ordinary Koebe lower distortion estimate at $X_j(1)$. The same proof gives the constant-target assertion directly.

In particular if $t'_j/t_j\to\infty$ the remote angular cluster supplies a nonconstant physical map on a second chart of comparable size, with the normalized incoming pressure **zero** there. One cannot treat its angle as delivering a new pressure peak. Nor is it permissible to erase a changing target from (1) by linear inversion. All statements use actual low projections, not a formal zero locus for auxiliary mode solutions.
