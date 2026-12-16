# N460. Retaining the exponentially small physical plane at two remote centers

This test is local on the high-variable determination. It avoids a loss from transporting a small estimate around a circle much larger than the observed interval. It uses **both** incident exponentials, including the one decaying in the observed half-plane. The normalization of the two products matters.

Let $h$ be a fixed nonzero real number. Write
\[
   P(v)=p_0\sqrt v\,e^{hv},\qquad Q(w)=q_0\sqrt w\,e^{hw},
\]
with $p_0,q_0,\ell$ in fixed compact subsets of $\mathbb C^*$. All functions and parameters except $h$ can vary in a sequence $n\to\infty$. Let $v_0,w_0$ be complex centers of at most polynomial size, with $\min(|v_0|,|w_0|)/n\to\infty$, and $\Re(hv_0)/n,\Re(hw_0)/n\to b>0$. Suppose on every fixed multiple of the disks of radius $n$ about the respective centers we have holomorphic determinations of $P,Q$, and holomorphic functions $A,C$ in $v$ and $B,D$ in $w$ with log upper bounds $o(n)$ for their moduli. Let a continuous path of pairs from $(v_0,w_0)$ stay within distances $C_0 n$ of the centers and satisfy
\[
 \min(\Re(hv),\Re(hw))\ge c_0 n,\qquad\operatorname{diam}\{v\}\ge c_0 n .
\]
Suppose uniformly on the path the following two expressions are $O(e^{-Mn})$ for **each** fixed $M>0$,
\[
         P(v)+C(v)-Q(w)-D(w),\qquad
         v/P(v)+A(v)-\ell w/Q(w)-B(w).                         \tag{1}
\]
Let $s(v)$ be the near determination $Q(s)=P(v)$ with $s(v_0)=w_0+O(e^{-c n})$ from the first comparison. Then, for some $c>0$,
\[
                        |v_0-\ell s(v_0)|\le e^{-cn}.             \tag{2}
\]
More precisely $v-\ell s(v)$ is exponentially small on each fixed scaled disk, possibly with changed exponent. In using (1) on a diagonal sequence, an error $e^{-M_n n}$ with $M_n\to\infty$ suffices.

## 1. Introducing a separate small variable

Write $p=\log P,q=\log Q$, choosing additive constants at the centers to make their difference there exponentially small. On every fixed scaled disk,
\[
        p'=h+1/(2v),\qquad q'=h+1/(2w).
\]
Solving $q(s)=p(v)$ is a contraction about $w_0+v-v_0$ with a correction $o(1)$ on these disks, since the changes of both square-root logarithms are $o(1)$. The path uses this same logarithm by (1) and continuity. In particular $w-s(v)=O(e^{-c n})$ along it, by the derivative bound on the correction to the linear relation.

Use $x$ temporarily independent of $v$ and solve
\[
 T(v,W)=1+x(C(v)-D(W)),\qquad T(v,W)=Q(W)/P(v),\quad W(v,0)=s(v).
\]
On each fixed scaled disk there is a radius $e^{-o(n)}$ in $x$ on which this solution is holomorphic and $|W-s|$ is less than a small constant. Indeed take logs near 1, using small $|x|$ times the $e^{o(n)}$ bounds for the functions and their first derivatives, to get a strict contraction. Put
\[
       G(v,x)= A(v)-B(W)+x(v-\ell W/T(v,W))=\sum_{j\ge0}G_j(v)x^j .
\]
The upper bounds on $G$ and each fixed $G_j$ have log $o(n)$. For $x=1/P(v)$ the first comparison forces the actual $w$ to differ from $W$ by $O(e^{-Mn})$ for every $M$ by local inversion. The second comparison gives the same estimate for $G(v,1/P(v))$ on the projected continuum. Restrict first to a small disk of radius $c_1 n$ about $v_0$ where $\Re(hv)\ge b n/2$. There is a smaller open disk on the same scale on which this estimate still holds for every $M$. For example interpolate at $N=\lceil K n\rceil$ points of the initial path portion with uniformly spaced distances from $v_0$ between 0 and $c_1 n/8$. In $|v-v_0|\le c_1 n/8$ the sum of absolute Lagrange weights is $\le e^{O(N)}$ by the factorial denominators. The remainder on the outer circle is bounded by $O(1)e^{o(n)}(2/7)^N$ by Cauchy interpolation. Given $M$, first take $K$ large and then use the stronger path estimate.

Every fixed $G_j$ is now $O(e^{-Mn})$ for every $M$ on every fixed scaled disk. To see this pass to a subsequence along which the normalized log suprema $n^{-1}\log\sup|G_j|$ on one such disk converge to $\gamma_j\in[-\infty,0]$ for every $j$. For each $j$ the limit is the same on every other fixed open scaled disk. For concentric disks this follows from three circles with outer scaled radius arbitrarily large and normalized upper bound tending to zero, then letting that radius tend to infinity. For arbitrary disks use inclusion and the same argument centered on the smaller test. In particular it holds when the limit is $-\infty$. Write $\zeta=(v-v_0)/n$. If some limit is finite, on a small subdisk of the preceding interpolation disk exactly one affine function
\[
                         \gamma_j-j(b+\Re(h\zeta))
\]
strictly dominates all the others with a uniform positive gap. Indeed the infinite tail is uniformly decreasing in upper bound because $b+\Re(h\zeta)\ge b/2$; only finitely many indices can compete and their slopes are distinct. Shrink the disk so the variation of the dominant affine function is smaller than a quarter of the gap. The corresponding term has larger supremum by an exponential factor than the sum of all others, using the common sup limits, $n^{-1}\log|P(v)|=b+\Re(h\zeta)+o(1)$ and the Cauchy bound on the whole tail from the $x$ radius. This contradicts the interpolation estimate. The argument applies to every subsequence.

## 2. A finite mixed derivative obstruction

If (2) fails along a subsequence, take $|v_0-\ell s(v_0)|\ge e^{-o(n)}$. Differentiating $G$ at $x=0$ gives
\[
      G_1=v-\ell s-B'(s)W_x(v,0),\qquad
      W_x(v,0)=\frac{C(v)-D(s)}{q'(s)}.
\]
Consequently $|W_x(v_0,0)|\ge e^{-o(n)}$. We will transfer smallness of products $H(v) W_x(v,0)^j$ to $H$. If $H$ is holomorphic with log upper bound $o(n)$ on every fixed scaled disk, and this product has log upper bound $-Mn+O_M(1)$ there for every fixed $M$, so does $H$. On a circle about $v_0$ the mean of $\log |W_x|$ is bounded below by its center value in logs and the positive part is $o(n)$. The Poisson upper bound on $\log|H|$ inside half that disk gives the assertion. Radii meeting zeros can be adjusted or the integrable logarithms used directly.

Eliminate $x$ after multiplication by $C-D$, giving
\[
 \begin{split}
 L(v,w)&=(A(v)-B(w))(C(v)-D(w))
             -v-\ell w+\frac{v}{P(v)}Q(w)+\ell P(v)\frac{w}{Q(w)},\\
 L(v,W(v,x))&=(C(v)-D(W(v,x)))G(v,x).
 \end{split}
\]
Thus $L(v,s)$ is smaller than all exponentials. All fixed partial jets of $L$ along $w=s(v)$ have log upper bound $o(n)$ since $Q(s)=P(v)$. Equate consecutive $x$ coefficients. By induction $\partial_w^j L(v,s)$ is smaller than all exponentials for each fixed $j$, using the preceding product rule on the leading term with multiplier $W_x^j/j!$. Differentiating in $v$ along the graph, applying Cauchy on slightly larger disks and using the bounds on $s'$, proves the same for every fixed mixed partial derivative.

For $i=1,2,3$ and $j=1,2$ these mixed derivatives imply
\[
 A^{(i)}D^{(j)}+C^{(i)}B^{(j)}
       =(v/P)^{(i)}Q^{(j)}+\ell P^{(i)}(w/Q)^{(j)}
                       +O_M(e^{-Mn})                                \tag{3}
\]
at $w=s(v)$. Here the derivatives of functions of $w$ are taken **before** making the substitution. The top two rows on the right have determinant of modulus $\ge c |v s|$. In fact for each of the two bases $(v/P,P)$ and $(Q,w/Q)$ the determinant of the first and second derivative rows, after factoring the two columns, tends to $\pm2h^3\ne0$. Their column factors multiply to $v$ and $w$, respectively. All products in (3) have log upper bound $o(n)$. Thus the matrix of the first and second derivatives of $(D,B)$ at $s$ is invertible with inverse of log upper cost $o(n)$ on every fixed scaled disk.

At each point the third derivative row for $(v/P,P)$ is a bounded linear combination $r_1$ times its first and $r_2$ times its second, by the same column factorization. Subtract this combination in (3) and use the inverse matrix. For $y=A'$ and $y=C'$ this gives
\[
               y''=r_1 y+r_2 y'+O_M(e^{-Mn})
\]
for every $M$, where the homogeneous equation has exact basis $(v/P)',P'$. On the horizontal segment $[v_0-n,v_0+n]$ the solution differs from the homogeneous one with its center data by $O_M(e^{-Mn})$ for every $M$, by the bounded first-order system and Gronwall. Normalize each basis function by its nonzero value at $v_0$. The normalized endpoint values are $e^{\mp hn}(1+o(1))$ for the first and $e^{\pm hn}(1+o(1))$ for the second at $v_0\pm n$, since $|v_0|/n\to\infty$. Both endpoint values of $y$ have log upper bound $o(n)$. The two center coefficients are therefore $\le e^{-|h|n+o(n)}$ in modulus. This makes $A',A'',C',C''$ at the center exponentially small, contradicting (3).

The same proof gives the asserted bound throughout any fixed scaled disk. If a sequence of points there has $|v-\ell s|\ge e^{-o(n)}$, apply the product transfer with circles centered at those points, covering the original disks. All other arguments use the same $G_j$. This concludes the test.

## 3. What the test excludes

For $\ell=1$, (2) implies $|(p_0/q_0)^2-1|\le e^{-c' n}$ by the squared growing relation. For any fixed $\ell\ne1$, (2) throughout one scaled disk is impossible because $s'=1+o(1)$ there. The same reasoning applies to a fixed finite set of $\ell$. Thus it suffices to have $|(p_0/q_0)^2-1|\ge e^{-o(n)}$. These are precisely the displaced physical planes with a quantitative nonlattice separation when the relative signs are constant roots of unity. A single growing comparison would merely have selected $s$. The term $v/P$ and the corresponding $w/Q$ are essential for the nonzero two by two determinant.

To use this local test at actual contacts one still needs additive, not relative, errors in **both** entries, log-small holomorphic remainders on all the indicated disks, and two centers much larger than $n$. A general incident density adds terms of positive exponential type which do not have the required bounds. The test does not prove that every physical configuration supplies the contacts.
