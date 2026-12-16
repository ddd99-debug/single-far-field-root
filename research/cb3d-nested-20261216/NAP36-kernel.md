# NAP36-2. Replacing mutual initial separation in N221 by avoidance of the terminal windows

We work on the very same true two-mark cover as N221, with all its hypotheses on the real-centered outer charts and on the initial log costs. We prove a relaxation useful when the two incoming paths must share a narrow approach. Assume $R>32r>0$, with the notation $D_j$ of N221, and put $a=T_x=-1$, $b=T_y=1$. Use $h=\pm ik/2$ on the two true entries. In place of the mutual separation of the enlarged paths in N221, the following suffices:

* The initial piecewise smooth paths $\Gamma_x:a\to x(R)$ and $\Gamma_y:b\to y(R)$ avoid zero and are **disjoint**, but there is no quantitative lower bound required on their mutual distance. Their lengths are $\le s^{o(1)}$. They have the same log bounds $o(s)$ on the fixed opposite tests as in N221 on both marks. Each stays at distance $\ge s^{-o(1)}$ from the opposite test base point and from the entire **opposite terminal chart**. The two terminal charts are also at that quantitative distance from one another.
* Each initial path apart from a last piece stays at distance $\ge s^{-o(1)}$ also from its **own** terminal chart. For precision in using the kernel, the distances to terminal charts are needed only on closed subdisks through radius $21r$. On the final piece leading into the own chart and on the appended real and vertical parameter segments in that chart, require the following simple size bounds for all terminal points $x=x(u)$, $y=y(v)$ through radius $21r$:
\[
 \left|\frac{(x-\xi)(y-b)}{(x-y)(\xi-b)}\right|\le\tfrac12
       \quad(\xi\text{ on the final }x\text{ piece or appended segments}),
                                                                    \tag{1}
\]
and its exchanged version for the $y$ piece. These last pieces need not themselves lie in a terminal chart. Use the stated quantitative distance from the opposite test base point also here.

In particular **arbitrarily narrow parallel copies of a common path** are permitted away from the terminal charts. Under these assumptions the same exclusion as N221 holds. This modification alone does not produce the actual middle incidence forbidden by that result.

## 1. A kernel on the two initial legs

For one entry set $Z(\xi,\eta)=\sqrt{\xi-\eta}\,U_\sigma(\xi,\eta)$ on a determination of a rectangular product of paths avoiding the diagonal. Its actual equation is
\[
          Z_{\xi\eta}=V(\xi-\eta) Z,\qquad
                V(d)=h^2+\frac{1}{4d^2}.
\]
For terminal coordinates $x,y$ define
\[
  A=(x-\xi)(y-\eta),\quad D=(x-y)(\xi-\eta),\quad \theta=A/D,
  \qquad
  \mathcal R(\xi,\eta;x,y)=
       \sum_{n\ge0}\frac{(h^2 A)^n}{(n!)^2}F_n(\theta),               \tag{2}
\]
where near zero
\[
 F_n(\theta)=\sum_{m\ge0}\frac{(1/2)_m^2}{(n+1)_m\,m!}\,\theta^m .
\]
The kernel is one on $\xi=x$ and $\eta=y$, and solves $\mathcal R_{\xi\eta}=V(\xi-\eta)\mathcal R$ wherever continued. Here are direct checks. With $d=x-y$, $d'=\xi-\eta$, differentiating $A^n F_n$ gives, after multiplication by $A^{1-n}$,
\[
 n^2 F_n+n\theta F_n'
    +\frac{d}{d'}\big(\theta^2(1-\theta)F_n''
                           +\theta(n+1-2\theta)F_n'\big).
\]
The last bracket is $\theta F_n/4$ by the series equation. This produces $A/(4(d')^2)$ times $F_n$. For $n\ge1$ the remaining part is $n^2 F_{n-1}$ by the series coefficients. At $n=0$ that part is zero. This proves the equation on the initial domain of normal convergence and then by continuation.

For clarity we specify why it is legitimate to use (2) on a product of two complete paths. First take each path to be a simple arc ending at its terminal point and disjoint from the other. In the product parameter rectangle,
\[
                   1-\theta=\frac{(x-\eta)(\xi-y)}{D}
\]
is never zero; $\theta$ is finite, and it is zero only on the two terminal sides. The interior is simply connected and avoids $0,1$. From the germ at the terminal corner we continue on the interior and back up to both terminal sides, where the continuation is the original regular germ at zero by transport along those sides. The regular germ persists in a neighborhood of the sides for each fixed problem. Equivalently one can use the unique backward Volterra solution on the rectangle. In particular on the leg $\eta=b$ the kernel used is obtained by continuation **from $\xi=x$ backwards along that leg alone**, and similarly from $\eta=y$ on $\xi=a$. This is true for each fixed disjoint pair, irrespective of their minimum separation.

If appended terminal segments create returns to the same coordinate on the last own segment or on the added own path, use first the subrectangle consisting of the two final pieces. The kernel identity there follows by continuation from small pieces: on the two initial legs of this subrectangle the regular branch can be used whenever the corresponding ratios are in $|\theta|<1$, and throughout it one can in particular use the series if the whole product is in $|\theta|<1$. More generally one may approximate the paths by arbitrarily close paths not revisiting their **terminal** point except at the end, without requiring either path to be simple. This is possible by perturbing the piecewise smooth arcs in small disks with convergence of lengths and of path integrals, at fixed $s$. The previous rectangle argument only used absence of a revisit to the terminal point, not simplicity elsewhere. Mutual disjointness persists for the individual fixed pair, and the terminal-leg regular branches in (1) persist with any fixed margin below one. Equivalently pass to the limit in the backward Volterra solution, which is continuous in these perturbations for each fixed pair off the diagonal. On the earlier parts the stated quantitative distances from both terminal points provide continuation avoiding $\theta=0$ there. The entire rectangular $Z$ lift uses the actual radial determination; there is no continuation through the puncture.

For these paths integrate the equality of the two mixed equations by parts on their product. In particular
\[
 \begin{split}
 Z(x,y)={}&Z(x,b)+Z(a,y)-\mathcal R(a,b;x,y)Z(a,b)\\
   &-\int_a^x \mathcal R_\xi(\xi,b;x,y) Z(\xi,b)\,d\xi
    -\int_b^y \mathcal R_\eta(a,\eta;x,y) Z(a,\eta)\,d\eta.          \tag{3}
 \end{split}
\]
For example integrate $\partial_\xi(\mathcal R Z_\eta)-\partial_\eta(Z\mathcal R_\xi)=0$, using the two terminal boundary values of $\mathcal R$, and integrate once more on the $\eta$ leg. This verifies the signs.

## 2. Growth controlled by the individual legs

On $\eta=b$ the parameter $\theta$ of (2) travels a curve of length $\le s^{o(1)}$ with $|\theta|\le s^{o(1)}$, $|1-\theta|\ge s^{-o(1)}$. Outside the last portion (1) we also have $|\theta|\ge s^{-o(1)}$. These statements follow immediately by differentiation, the length and endpoint bounds, and the quantitative distance to $b$; the exchanged leg is identical. The $n=0$ equation is
\[
             \theta(1-\theta)F_0''+(1-2\theta)F_0'-F_0/4=0.
\]
On the last portion the regular solution and its derivative stay bounded. Farther backwards on the indicated curve their norm is $\le\exp(s^{o(1)})$ by the ordinary two-dimensional linear system and Gronwall.

A separate estimate exponential in $n$ times the length in this last Gronwall bound would be inadequate when summing (2). Instead use the exact identity for $n\ge1$,
\[
             \theta^n F_n(\theta)
                    = n\int_0^\theta(\theta-t)^{n-1}F_0(t)\,dt.       \tag{4}
\]
The Taylor coefficients agree by integration of monomials. This equality continues along the very curve just used, including all previous turns. It follows either by analytic continuation of primitives or by differentiating the right side successively. Replace $A^n F_n$ by $D^n$ times the right side of (4). The factor remaining after removal of $\exp(s^{o(1)})$ is bounded by $n(s^{o(1)})^{n+1}$ with the underlying subpower bound independent of $n$. The same is true after a derivative on the measured leg with a further polynomial in $n$ and a fixed power of the same subpower bound. For $n=1$ differentiation of the integral also uses the endpoint value of $F_0$. These bounds give normal convergence on local continuations and
\[
      |\mathcal R|+|\mathcal R_\xi|\le\exp(s^{o(1)})
                                \quad\text{on }\eta=b,                \tag{5}
\]
and similarly on $\xi=a$. We used $\sum t^n/(n!)^2\le e^{2\sqrt t}$ for $t\ge0$, which follows from the binomial expansion of the square of the exponential series. Thus neither the number of close approaches of the two initial paths nor a lower bound for their mutual distance enters (5).

On the last own piece and appended segments of (1) the physical positions are bounded for the appended chart segments, with denominators $\ge s^{-o(1)}$. On those chart segments $A$ is bounded and the regular series on $|\theta|\le1/2$ gives a bound $s^{o(1)}$ for each fixed number of $\xi$ derivatives of the kernel on the measured leg. Indeed the $F_n$ and their derivatives at these arguments have absolute majorants from $F_0$ on a slightly larger disk. At the endpoint in particular,
\[
             -\mathcal R_\xi(x,b;x,y)
                = h^2(y-b)+\frac{y-b}{4(x-y)(x-b)}
                = \int_b^y V(t-x)\,dt .                              \tag{6}
\]
Here the integral is of the elementary rational primitive. The same formula holds at the other endpoint.

## 3. Return to the actual trace exclusion

In N221 §2 use (3) in place of the nested rectangular integration. Its initial path terms and corner have log cost $o(s)$ by (5). The two one-variable inputs retain exactly their own growth bounds from the high anchors. At a fixed positive growing exponent the final vertical segment contributes the same first correction $r_{xy}/(hs)$ by (6); indeed integrate the exponential $\exp(hs(w-u))$ on that last segment with the coefficient $-\mathcal R_\xi(x(w),b;x,y)x'(w)$ and the remaining prefactor of the high expansion. The coefficient and its first derivative in $w$ cost $s^{o(1)}$ by the regular series estimate and Cauchy on the slightly larger charts. The prefactor after removing the exponential has bounded logarithmic derivative by N203 as used in N221, so replacing the integrand coefficient at the endpoint costs $O(s^{-2+o(1)})$ relative to the growing anchor. Portions before a fixed growth margin are exponentially negligible using (5). This proves the original (3)–(5) of N221 under the present assumptions. All sign choices and the $\pm i$ relative factor use the same actual lifts and product rectangle as there. The rest of its holomorphic trace argument is unchanged.

No statement is made about a middle incidence in the product of the two charts. The derivative estimate and actual incidence hypothesis of N221 outside this path relaxation remain necessary.