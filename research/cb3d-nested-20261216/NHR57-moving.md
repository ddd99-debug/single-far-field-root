# NHR57-1. Propagating the true high derivative with moving trace and no inverse projection

Use the coordinates and genuine determinations of N466. Put $P(x,v)=\sqrt{v-x}\exp(h(v+x))$, $h=\pm k/2$, $G$ the corresponding weighted nonplane and $K(x,v)=h^2+1/(4(x-v)^2)$. Consider a rectifiable path $(x_s,v_s)$ of true paired zeros with $x_s$ in the bounded low region and $v_s$ in a convex compact high set $D$ separated from that region. The high set can be a tubular convex neighborhood of a nearly vertical macroscopic segment in one of the two open high half-planes. Work on the product of the low parameter interval and $D$, with coherent determinations. The argument below needs no derivative bound on a projected inverse or on $G_x$.

Let $F=G_v$, $L=\int|dx|$, $J=\int|dv|$, $d_D=\operatorname{diam}D$ and $K_0=\sup |K|$. With $M=\sup_s |P(x_s,v_s)|$ and $H=\sup_{v\in D}|F(x_0,v)|$ we have
\[
   \sup_{s,v\in D}|F(x_s,v)|
              \le (H+K_0 L M)\exp(2\sqrt{K_0 L(d_D+J)}),            \tag{1}
\]
\[
   \sup_{s,v\in D}|G(x_s,v)|\le M+d_D\sup_{s,v\in D}|F(x_s,v)|.
                                                                    \tag{2}
\]
In these suprema $s$ ranges over the actual parameter interval. The same bounds work backwards from its other endpoint. In particular if $L(d_D+J)=o(n^2)$ and all the elementary prefactors are at most polynomial, the entire joint high rectangle costs only a subexponential factor in $n$ relative to the incoming high derivative and the moving true plane. This works even for a bounded nonshrinking low length when the high variation and the tested diameter are $o(n^2)$.

## 1. Proof

For fixed $v$ the equation and the trace give
\[
 F(x_s,v)=F(x_0,v)
     +\int_0^s K(x_u,v)
         \left(-P(x_u,v_u)+\int_{v_u}^v F(x_u,w)\,dw\right)dx_u .    \tag{3}
\]
In particular the free low derivative has been removed, with the value of the pure plane imposed on the genuine moving path only. Estimate the inhomogeneous part by $H+K_0LM$. Iterate (3) with ordered low parameters $s\ge u_1\ge\cdots\ge u_q$. For fixed low parameters the absolute iterated high integral, after bounding the multipliers by $K_0$, has the estimate
\[
           \frac1{q!}\left(|v-v_{u_1}|
                  +\sum_{j=1}^{q-1}|v_{u_j}-v_{u_{j+1}}|\right)^q .
\]
Indeed integrate on the segment from $v_{u_1}$ to $v$. At its running point $w$, $|w-v_{u_2}|\le |w-v_{u_1}|+|v_{u_1}-v_{u_2}|$. Apply the prior estimate and integrate the resulting power. Convexity keeps every argument in $D$. The displayed sum is at most $d_D+J$, using total variation along the **ordered** path, with no monotonicity requirement. The low ordered integral contributes $L^q/q!$ independently. Thus the remainder goes to zero by boundedness of the true profiles on the compact product, and the sum is bounded by $\sum (K_0L(d_D+J))^q/(q!)^2\le e^{2\sqrt{K_0L(d_D+J)}}$. This proves (1) and integration from the genuine trace proves (2).

## 2. A necessary excessive initial derivative for a fast excursion

Suppose $D$ includes the high trajectories of a sequence of these blocks and the high derivative on its initial position has logarithmic upper bound $a_n$. Let $L(d_D+J)=o(n^2)$, and all lengths at most polynomial. If somewhere on the same product the high log exceeds $\max(a_n,\log(1+M))$ by $\eta n$, $\eta>0$, then (1),(2) are violated for large $n$. In particular if the product log is already known to exceed the largest simultaneous plane log by $\eta n$, then **both ends of the block** must carry a high derivative maximum at least that large up to $o(n)$ loss. There is no provision here that the initial high rectangle was reached cheaply from a short anchor. An arbitrary compact bound on that anchor is not a bound for $H$.

## 3. The exact pressure ladder

For clarity, if $U=P+G$, write $T_j=\partial_v^j U(x_s,v_s)$ on a smooth part of the path. Then $T_0=0$ and for $j\ge1$
\[
 dT_j=T_{j+1}\,dv_s+
     \sum_{\ell=0}^{j-1}\binom{j-1}{\ell}
      (\partial_v^{j-1-\ell}K)(x_s,v_s)T_\ell\,dx_s .
\]
This follows by differentiating the actual mixed equation. In particular $dT_1=T_2\,dv_s$. The ladder retains every derivative of the inverse-square correction. It shows where a naive substitution fails: the first derivative of the zero value itself would still require $U_x$, and an estimate that truncates this ladder without bounding its tail does not prove a relation of the high profile functions of NHC56.
