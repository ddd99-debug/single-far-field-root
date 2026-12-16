# N359. Necessary real physical coalescence at power-growth maxima

Use N353. One may equally assume its polynomial price and lesser-root bound in any finite degree with the uniform active inequality. Suppose
\[
                \beta=\limsup_{T\to\infty}P(T)/T>0 .
\]
For every $0<\alpha<\beta$ there is a sequence of actual ordinary input positions $x$ of depth $s\to\infty$ with $\log(2+\sup_b|Z(x,b)|)\ge c_\alpha s$ and the following property. At least one true active opposite $y$ lies in the bounded low region. For **every** active opposite $y$ with $|y|\le C_1\sqrt{s}$ (any fixed $C_1$ chosen in advance large enough for N353),
\[
   |\phi(y)|\ge 2r_*,\qquad
        |x-y|\le C_2\big[d_x+
             d_y\,1_{\{g(y)\le C_2 g(x)\}}\big],                     \tag{1}
\]
where $d_v=\operatorname{dist}(v,L)$. In particular all such outputs approach the same physical point after subselection. This does not identify their prime ends. The word physical refers to the Euclidean position in the signed meridian, not to membership of a complex zero on the real wall.

## Proof

Use $T$ realizing the upper limit, and maximize
\[
      \log(2+|Z(x,b)|)-\alpha s-KQ\int_{s_0}^s L(v)\,dv
\]
on the same set as N353, with $Q=C_1\sqrt T$ and fixed large $K$. The notation $L(v)$ for the maximum distance on level $v$ is from N353. By square integrability, $\int_{s_0}^T L=o(\sqrt T)$ (split at a fixed late lower limit). Thus at a maximizing triple the amplitude $U=2+|Z(x,b_*)|$ has logarithm at least $c T$. The upper bound in N353 forces $s$ comparable to $T$. One may move to regular inputs for the finite projection with an $o(1)$ loss by continuity, keeping the upper cutoff. For all previous levels $u\ge s_0$, the full circle amplitude is bounded by
\[
              (1+o(1))U e^{-\alpha(s-u)-KQ\int_u^s L}.
\]
The change at the final input from one test to any other on the anchor circle is $o(U)$ on a common transported determination. In fact integrate $Z_{xb}=VZ$ along a radial input path and on the circle: after division by $U$ the derivative there costs $O(1/U)+C\int_{s_0}^s L(v)e^{-\alpha(s-v)}dv=o(1)$, since $L(v)\to0$. A change of sign does not affect norms.

If $|\phi(y)|<2r_*$ the exterior rectangle estimate of N353 §2 contradicts the true plane bound. Here $C\sqrt Q+C Q\int L=o(T)$ in the first exponential and the relative error in the second term is at most $(1+o(1))C/(K-C)$, with $C$ independent of $K$. The plane log is $O(1+Q)$. Thus all selected roots use the bounded legs. At least one is selected by (1) of N353.

Suppose the second assertion in (1) fails along a subsequence, taking $C_2\to\infty$. Then $d_x/|x-y|\to0$ and, after taking a further subsequence, either $g(y)/g(x)\to\infty$ or $d_y/|x-y|\to0$. Apply NAP36-kernel (3) to $Z(x,y)$ using the disjoint legs. The endpoint at $x$ costs $(1+o(1))U$ in norm. The endpoint at $y$ costs at most $(\lambda^{-\alpha}+o(1))U$ by exchange and the level estimate, or only $O(1)$ if its level is below $s_0$. The starting corner and compact parts contribute $o(U)$ by (1) of N357 at exponent $<\alpha$, using $\log U\ge\alpha s+cT$ for some $c>0$. In each leg integral on the remaining range the normalized integrand is bounded by $C e^{-(\alpha-\epsilon)\tau}$, since $s-u\ge\tau$ on the first leg and $s-u\ge\tau+\log(g(y)/g(x))$ on the second. For each fixed $\tau$ on the first leg it tends to zero by N357. On the second it tends to zero either by the additional level gap or by the same terminal derivative estimate. Extend the integrands by zero outside their ranges. Dominated convergence gives a total $o(U)$. Thus $|Z(x,y)|/U\ge1-\lambda^{-\alpha}-o(1)$, impossible since (1) of NNT42 prescribes a bounded value. This proves (1).

In particular a uniform separation of a selected lesser root from the input by much more than **both** local physical depths would force $P(T)=o(T)$. No such geometric separation is presumed. The actual surviving configurations include two close accesses at comparable Green heights and a position at much smaller physical depth than its opposite. A label exceeding the stated cutoff has not been tested.
