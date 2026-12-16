# NML53-8. No low-degree common algebraic model of the terminal-sign phases throughout the preceding band

Fix the hypotheses of NML53-1 through 7 and put
\[
 R_i(t)=
    \exp\{\kappa(V_i(t)-V_M(t)+2a_i-2a_M)
                     +\log V_i(t)-\log V_M(t)-i\pi(m_i-m_M)\},
 \qquad i<M.
\]
At $T$ every $R_i$ equals $1$ to exponential precision. On the **earlier weak band** the $R_i$ stay in a fixed compact subset of $\mathbb C^*$ for each fixed $M$, and
\[
              R_i(t)=\frac{U_i(t)^2}{U_M(t)^2}+O(e^{-cn}) ,
                   \qquad S_0\le t\le S,                           \tag{1}
\]
by multiplication of the weak and strong expressions. Here $U_i$ are the Lambert branches in NML53-2. For each fixed degree $d$, on the retained histories,
\[
 \inf_{\deg Q\le d,\ \|Q\|_\infty=1}\
          \sup_{S_0\le t\le S}|Q(R_1(t),\ldots,R_{M-1}(t))|
                                         \ \ge e^{-o(n)} .         \tag{2}
\]
The norm in the infimum is coefficient sup norm. The coefficients in (2) can be chosen **even after observing the whole band**. Small separation losses have the same normalized interpretation as in NML53-2.

Indeed, substitute (1) and multiply by $U_M^{2d}$. The principal part is a homogeneous polynomial of degree $2d$ in $U_1,\ldots,U_M$, with the original coefficients on distinct even monomials. Its coefficient norm remains one. The error is bounded by $e^{-c'n}$ on the whole observed band for some $c'>0$, since the low and high modulus buffers and the fixed degree cost only polynomial factors. By NML53-6 the jets of this polynomial on the fixed enlarged $z$-rectangle are bounded from below at the center by $e^{-o(n)}$, uniformly over its coefficients. If its entire value on the band were bounded by $e^{-\epsilon n}$ for any small fixed $\epsilon$, the same continuum and Cauchy argument as in NML53-7 §1 would contradict that bound. These are pathwise deterministic estimates once the common retained bounds are imposed, proving (2). A Laurent relation with bounded exponents is covered by clearing monomials, since all $R_i$ are bounded away from zero here.

For example, let $H_i$ be any continuous log of $R_i$ on this band. An exact N412 reduction with two distinct nontrivial tags would require
\[
        c_l^2\,\sinh^2(H_i/2)-c_i^2\,\sinh^2(H_l/2)=0 .
\]
This is a nonzero Laurent polynomial in $R_i,R_l$, using $4\sinh^2(H/2)=e^H+e^{-H}-2$. Even after normalizing the two coefficients and allowing an exponentially small error, it contradicts (2). The same exclusion applies to any bounded-degree fixed algebraic dependence on a common parameter whose elimination yields a nonzero bounded-degree polynomial to this precision with normalized coefficients.

This is a restriction on the full earlier band. It does not say that the $R_i$ cannot enter a common algebraic locus later. In particular a claim that a transient reduction begins **only after** the release of the weak lock is not ruled out by (2). To use NML53-5 there one would still need a common tested parameter and the controlled local derivative estimates. Neither follows from (1) in the intervening region.
