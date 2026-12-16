# N466. A high record test with a moving physical argument

Work in the one-sheet finite expanding setting of NNT42-1, NLS45-09, NHQ46-01, N454. Use signed coordinates $x=\rho+iz$, $v=-\rho+iz$ and $h\in\{k/2,-k/2\}$ in the scaled units. The actual weighted nonplane $G$ satisfies
\[
 G_{xv}=V(x,v)G,\qquad V=h^2+\frac1{4(x-v)^2},\qquad
 G(x,v)=-P(x,v),\quad P(x,v)=\sqrt{v-x}\,e^{h(v+x)}
\]
at the chosen total zero, with the equation holding on the product. Continue the nonplane determination and the weight as in N454, retaining the signed cosine and the physical sine.

Let $n\to\infty$ and follow a rectifiable zero path $(x_s,v_s)$, $0\le s\le1$, in the small low disk of N454 with a chosen high label satisfying
\[
      r n^2\le |v_s|\le R n^2,\qquad 0<r<R<\infty.
\]
Suppose

* the high endpoint is a record, $M=|P(x_1,v_1)|=\max_s |P(x_s,v_s)|$, with $\log M\ge c n$ for fixed $c>0$;
* on a fixed anchor $b$ of modulus one the chosen short trace has supremum $o(M)$, and on a high access path from $b$ to $v_0$ of length $O(n^2)$ in $1\le|v|\le Rn^2$ one has $\sup|G(x_s,v)|=o(M)$ over all $s$, including both determinations if necessary;
* on the disk of radius $\epsilon n^2$ about $v_1$, with fixed $0<\epsilon<r/2$, the high profile at $x_1$ has log upper bound $C n$. This disk uses the final determination.

Then, writing $L_x,L_v$ for the physical arclengths of the paths,
\[
                      \liminf L_x(n^2+L_v)>0 .                  \tag{1}
\]
Small relative errors suffice in this test. Neither a monotone high direction nor a monotone real part along the observed path is required.

## 1. The entire preceding path is a test set

Suppose the product tends to zero. Work on the two parameter intervals, taking the high path to include its access and using coherent branches on their product. This is possible from the product continuations and the separation $|x-v|\gtrsim1$, even with high turns. The zero identity is used on the simultaneous segment only. If $H$ is the supremum of $|G|$ on the rectangle, for all $s,t$ the mixed equation gives
\[
 |G(x_s,v_t)-G(x_t,v_t)|
   \le 2\sup_u|G(x_u,b)|+ C L_x(n^2+L_v) H .
\]
At high access points use the assumed bound instead. Thus $H\le (1+o(1))M$ and
\[
               G(x_1,v_t)=-P(x_t,v_t)+o(M)                    \tag{2}
\]
uniformly on the whole path. Also $|v_0-v_1|\to\infty$ by the small initial price and the bounded weights relative to $n$.

To get a crossing on a disk of radius proportional to $n^2$, either use the last portion of $v_t$ in that disk or continue backwards on the high access from $v_0$ until reaching its boundary. In both cases a path from the center to the disk boundary carries $|G(x_1,v)|\le 2M$ on the same determination as at $v_1$. The access need not consist of zero positions.

## 2. The local profile at the true record has order at most one half

Set
\[
      F_n(z)=-G(x_1,v_1+z)/P(x_1,v_1),\qquad D=\epsilon n^2 .
\]
It is holomorphic on the $D$ disk, $\log^+ |F_n|\le C n$, and it has modulus at most two on the crossing in §1. Consequently
\[
             \log^+ (|F_n(z)|/2)\le C'\sqrt{|z|},\qquad
                                             |z|<D/4.           \tag{3}
\]
Here is a proof of the sharp slit estimate being used. Let $u$ be the positive part on the left and $t=\log|z|$. Put $m(t)^2=\int_0^{2\pi} u^2\,d\theta$. It suffices first to replace the positive part by a smooth nonnegative convex truncation that vanishes on nonpositive numbers and is bounded above by the positive part. At zeros of $F_n$ the truncation is identically zero locally. The resulting $u$ is subharmonic and nonnegative. Also $u$ vanishes at some angle on each circle by the crossing. On each interval with $m>0$,
\[
 m m''+(m')^2 \ge\int (u_t^2+u_\theta^2)\,d\theta
                            \ge (m')^2+\tfrac14 m^2
\]
by integration by parts, Cauchy and the length $2\pi$ Dirichlet inequality cut at a zero. Comparison with $C_1 n\exp((t-\log D)/2)$ gives the same bound on $m$, using $F_n(0)=1$ and the outer bound (or taking inner limits at the outer radius). Pass to the positive part. Submean on a disk of radius $|z|/2$ gives (3) by circular integration and $n/\sqrt D$ fixed.

Thus a subsequence converges locally to an entire function of growth bounded by $2\exp(C'\sqrt{|z|})$. Along the final high path in the unit disk about $v_1$, after its last entrance, (2) implies
\[
                 F_n(v_t-v_1)=e^{h(v_t-v_1)}+o(1)
\]
uniformly, because $L_x=o(1)$ and the square-root ratio tends to one on the same local determination. For every $j\ge1$ take points of modulus $1/j$ on these translated paths and extract limits simultaneously. The entire limit agrees with $e^{hz}$ on this set accumulating at zero, a contradiction to (3). This proves (1).

The prescribed pure field enters at the last equality and in the large disk bound N454. An additional incident response of positive linear type need not have either property. The crossing estimate is for a true analytic determination and would be invalid on an arbitrary collection of terminal samples.
