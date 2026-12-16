# NHQ46-08. Decay across opposite prime ends, using the second wall supplied by exchange and axial reflection

The analytic labels of NHQ46-07 do **not** model the actual power peaks once the true mixed equation is required. Here is a two-end exclusion complementary to NHQ46-04. Use the chart normalization with $\psi(\bar X)=-\overline{\psi(X)}$. Suppose at the peaks of NHQ46-02 a fixed rotation $\xi'=\bar\xi/\xi$ gives the situation of NHQ46-03, with central angles within $O(t)$ of the fixed nonreal direction $\xi$ and a label approaching $\bar\xi$ with finite dilation $\ell>1$. Put
\[
          x_t(w)=\psi(\xi e^{-tw}),\qquad
          y_t(v)=\psi(\bar\xi e^{-tv}) .
\]
Assume along this subsequence that for some $a_t\ne0$ tending to zero and centers $m_t$,
\[
       \frac{x_t(w)-m_t}{a_t}\to B(w),\qquad
       \frac{y_t(v)-m_t}{a_t}\to-B(v),                              \tag{1}
\]
locally uniformly in the half-plane $\Re w,\Re v>0$, where $B$ is univalent, real positive increasing on the positive ray and unbounded there. No affine asymptotics of the original domain are needed once (1) holds. Set
\[
    T_0=\tfrac12\log\ell,\qquad
    \gamma(\tau)=\frac{d}{d\tau}\log B(e^\tau),\qquad
    M=\sup_{\mathbb R}\gamma\le2.
\]
Such a pressure-peak subsequence is impossible if either
\[
 \gamma'(\tau)\to0\quad(\tau\to+\infty)
 \qquad\text{or}\qquad
      \alpha>\frac{M^2}
                 {16\sqrt{\pi^2/(4T_0^2)+M^2/8}} .                  \tag{2}
\]
In particular this excludes **every** positive exponent in the straight opposite power case $B(w)=w^\gamma$ with $0<\gamma\le2$. The two equal boundary coordinates in the physical plane need not be nearby in the disk. In NHQ46-07 the formula is (1) with $m_t=0$, $a_t=t$, $B(w)=w$ at $\xi=i$. The opposite dilation is supplied there by the analytic low label.

## Proof

A positive real value curve for $B$ implies $B(\bar w)=\overline{B(w)}$. Univalence excludes any nonpositive real value off that curve, since it would have two preimages. Consequently $\sqrt B$ maps the right half-plane holomorphically to itself and Schwarz–Pick on the positive axis gives $0<\gamma\le2$.

On the two disjoint angular charts take the actual weighted cosine $Z(x_t(w),y_t(v))/U$ with coherent local determinations. On each compact parameter exhaustion it is holomorphic for sufficiently small $t$, since the two directions are distinct. The normalized estimates of NHQ46-04 §1 apply on **all** compact products, with no need to remove $w=v$. Indeed the terminal arguments have fixed angular separation and the disjoint bent legs have uniform chart separation. Both remote-anchor prices are bounded by (1),(4) of NHQ46-02. The resulting normal limit $Z_*$ satisfies
\[
 |Z_*(w,v)|\le C_J R^{-\alpha}\quad(w/R,v/R\in J,\ R\ge R_0(J))
\]
for each compact $J$ as before. It is nontrivial: take an incoming $w_0>0$ at which the shifted anchor $f$ does not vanish and let $v\to+\infty$. By (1) and univalence the physical depth at $x_t(w_0)$ is $O(|a_t|)$, whereas the gap divided by $|a_t|$ tends to $B(w_0)+B(v)$. The first-leg integral therefore vanishes in the successive limits as in §2 of NHQ46-04, and the second-leg and opposite endpoint terms are $O(v^{-\alpha})$. The limiting modulus in the first endpoint term is nonzero.

The mixed equation on the real quadrant becomes
\[
 (Z_*)_{wv}=-\frac{B'(w)B'(v)}
                       {4(B(w)+B(v))^2}\,Z_* .
\]
The minus sign comes from the second chart in (1); the singular axis potential is absent between the opposite charts. NHQ46-03 gives a genuine zero with $v\to\ell w$ for every fixed positive $w$, so $Z_*(w,\ell w)=0$ by the bounded entire terms of NNT42 and $U\to\infty$. The reflected label at $\bar X$ has image $\bar Y$, using invariance of the retained components. Exchanging its arguments gives a zero in the same ordered product with $w\to\ell v$. It need not be an **active** root in this orientation. Exchange preserves the cosine up to its common sign, so also $Z_*(\ell v,v)=0$. Both conclusions are insensitive to the half-sum sign. This second wall is required in the energy argument.

Write $w=e^{\tau-\eta},v=e^{\tau+\eta}$, $P(\tau,\eta)=Z_*(w,v)$ and $b=\log B(e^\cdot)$. On $-T_0\le\eta\le T_0$ the equations are
\[
 \begin{split}
       P_{\tau\tau}-P_{\eta\eta}+C(\tau,\eta)P&=0,\quad
                       P(\tau,\pm T_0)=0,\\
       C(\tau,\eta)&=
        \frac{\gamma(\tau-\eta)\gamma(\tau+\eta)}
        {4\cosh^2((b(\tau+\eta)-b(\tau-\eta))/2)} .
 \end{split}
\]
In particular $0\le C\le M^2/4$. All of $P,P_\tau,P_\eta$ are $O(e^{-\alpha\tau})$ at $+\infty$ by Cauchy estimates in the compact parameter windows. In the first case of (2), $\partial_\tau C\to0$ uniformly on the closed interval: the derivative of the argument of $\cosh$ also tends to zero by the mean-value bound. The usual energy with potential $C$ therefore obeys $|E'|\le o(1)E$ by the Dirichlet Poincaré inequality, contradicting exponential decay for a nonzero solution.

In the second case take the constant potential $m=M^2/8$ in
\[
 E=\tfrac12\int_{-T_0}^{T_0}
                 (|P_\tau|^2+|P_\eta|^2+m|P|^2)d\eta .
\]
Then
\[
 |E'|\le m\|P_\tau\|_2\|P\|_2
                  \le \frac{m}{\sqrt{\pi^2/(4T_0^2)+m}} E .
\]
By (2) the last rate is strictly smaller than $2\alpha$, again impossible. The argument is componentwise and vanishing on the strip implies identical vanishing by analyticity.

This use of the actual conjugation and exchange is limited to the matching pair of opposite angular directions and scales. It does not establish (1) for every approach with the physical inequality of N359, and it cannot be applied to two unrelated access components by simply identifying their heights.
