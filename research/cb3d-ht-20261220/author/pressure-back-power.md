# A strict power in the escape from the backward pole

This argument replaces the block iteration in [pressure-back-log.md](pressure-back-log.md) by a local estimate from the **actual room equation**. An earliest bin with appreciable pressure must occupy a definite angular area at its own radius. Yet the true exterior field just before that bin is too small to allow the pressure to cross from zero to the incoming amplitude. This yields a positive power in place of the logarithm.

## 1. Result and inputs

We use the normalized units and precisely the hypotheses of §1 of pressure-back-log.md. In particular this concerns exact full-column equality for the single prescribed unit plane, on positive radial half-turn pairs with smooth own walls and transverse crossing, allowing arbitrary slopes, numbers of rooms and multiplicities. Let $L=kL_{\rm phys}$, $W=kW_{\rm phys}$, $\epsilon=1-\pi^2/W^2>0$, $R=\epsilon^{-1}$ and $\alpha=\sqrt N/R$. With the same $N,\mathcal V$ as in polar.md there exists a numerical $\delta>0$ such that for sufficiently large $R$ every match satisfies
\[
            N>R^{2+\delta},\qquad
                  \mathcal V\ge c R^{2+\delta}.                    \tag{W1}
\]
For instance the conservative choices below give $\delta=10^{-10}$. The point is the strict improvement of exponent, without an optimality assertion. In the original units this implies
\[
 \boxed{\quad
  kW_{\rm phys}>\pi+c'\left(
          \frac{|A_{\rm phys}|}{L_{\rm phys}^3}
                                +(kL_{\rm phys})^{-3/(3+\delta)}
                                    \right).\quad}                 \tag{W2}
\]

The proof uses estimates (L5)–(L14) and the one-bin transition proof of (L18). We verify their parameter ranges below. Their inputs consist of the weighted polar estimates, the true signed conormal calculation, the chart estimate (A11), and the planar maximal bound (E18) derived from [Du–Guth–Li, Theorem 1.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v186-n2-p05-p.pdf#page=2). Neither a rate in (A1) nor (L1) itself is used. As in §1 of pressure-back-log.md, $T$ is fixed large enough that the backward region (P2) contributing a fixed fraction of $N$ lies at $t<T/2$.

## 2. The physical estimates with new parameters

Suppose there are matches with $R\to\infty$ and
\[
             c_1\le\alpha,\qquad
             \alpha^2\le K^{1/10^6},\qquad K=R^{1/10000}.           \tag{W3}
\]
The first bound is (E5); the second would follow from the negation of the first inequality of (W1) at the displayed exponent. In place of (L4) take
\[
       a_*=K^{-1/10^5},\qquad h=K^{-1/20},\qquad w_*=K^{-1},
                      \quad Q_*=K^{1/1000},\quad
                           \eta=K^{-1/10}.                         \tag{W4}
\]
All notation through (L14) is unchanged. In particular $q=\sqrt R\,|\omega_\perp|$ on the backward hemisphere, $dQ=R\,d\omega$ is angular measure in the scaled metric, $s=r/R=1/t$, $Y=\chi w^\#/\alpha$, and $\chi$ is one on $\omega_3\le-1/2$, zero on $\omega_3\ge-1/4$. A bin carries
\[
  P_i=-\frac1\pi\int_{\{t_{i-1}<R/r\le t_i\}}s e^{ir}Y(r,\omega)\,dr,
 \quad D_i=\{P_i\ne0\},\quad B_i=1/(\alpha t_i),\quad
                         g_i=\|P_i\|_{H^1_Q}/B_i .
\]
Write $E_i=\|X_i\|^2$ for the states of §3.1 there. These states are computed from the actual incoming projection $J$ on the first averaging window and the propagated pressure profiles in the preceding bins. They do not represent auxiliary incident waves.

The consequences needed here, with constants uniform under (W3), are
\[
 \begin{gathered}
  E_0\le C a_*,\qquad
  E_n\le E_0+C\sum_{i\le n} B_i\int_{q\le 2Q_*}|P_i|\,dQ
                                        + C K^{-1/2000},            \tag{W5}\\
  B_i^2 |\{q\le4Q_*,\ |P_i|>\eta B_i\}|
              \le C(1+g_i^2)E_{i-1}+ C K^{-1/2000}.                \tag{W6}
 \end{gathered}
\]
Angular caps in these formulas are backward. Here is the full check of the changed exponents.

* Equations (L5)–(L10) use only (E3), the weighted energies, and the indicated powers of $a_*,h,w_*,K$. In (L7) the angular and signed test errors $O(R^{-1/8}K^{13})$ and $O(a_*^{-4}K^{26}R^{-1/4})$ are still $O(R^{-1/20})$. The shift and averaging in (L9) use $w_*\ll h\ll a_*$. There is no logarithmic restriction in (L8) or (L10).
* In (L11) the largest errors are bounded by
\[
    C\big(R^{-1/20}+(a_*^{-1}w_*/h)^{1/2}
                    +(h^{1/12}+K^{-1/6})a_*^{-1/2}\big)
                                      \le C' K^{-1/400}.
\]
Thus (L12) holds with $K^{-1/400}\|g\|_2$ in place of $K^{-1/100}\|g\|_2$. Its other error remains $O(K^{-1/4}\|g\|_{H^1_Q})$ since $h^{-1/2}K^{-1}+\sqrt{w_*/h}\le C K^{-1/4}$. The phase error in (L13) is still $o(1)$.
* The summed test and angular integration errors of (L14) are at most
\[
     C\big(K^{-1/400}\alpha+K^{-1/4}(h a_*)^{-1/2}
                                         +a_*^{-1/2}/Q_*\big)
                                   \le C' K^{-1/2000}.
\]
This proves (W5).
* For a single bin use the $u_0$ test of §4.1 there. Its $L^2$ norm is $O(\alpha)$ and its $H^1_Q$ norm is $O(\alpha(1+\eta^{-1}+Q_*/a_*))$ as in (L16). After multiplication by $B_i$ the new error is at most
\[
       C a_*^{-1}\big(K^{-1/400}+K^{-1/4}(1+\eta^{-1}+Q_*/a_*)\big)
                                              \le C' K^{-1/500}.
\]
Thus (L19) holds with the last exponent replaced by $1/500$. In the planar transition-area bound, the additional error is $O((1+g_i^2)K^{-1/500}+\alpha^2/Q_*^2)$, bounded by $C K^{-1/2000}$ by (L10), (W3)–(W4). This proves (W6). No block iteration of §5 of pressure-back-log.md is invoked.

## 3. A first bin with significant pressure

Take a smooth real $0\le\sigma\le1$ supported in $\omega_3<-2/3$ such that
\[
 \begin{split}
 &\sigma=1\quad(q\le2Q_*\text{ on the backward hemisphere}),\\
 &\sigma\le C e^{-Q_*}\quad(q\ge4Q_*),\\
 &|\nabla_Q\sigma|\le C\sigma+C e^{-c\sqrt R}.
 \end{split}                                                        \tag{W7}
\]
For example use $\exp[-b(q-2Q_*)]$ with $b=0$ on $(-\infty,0]$, $b(x)=x$ for $x\ge1$, smooth, nonnegative and with bounded derivative. Multiply by a fixed smooth backward cutoff equal to one for $\omega_3\le-3/4$ and supported in $\omega_3<-2/3$. The derivative of that cutoff occurs at $q\asymp\sqrt R$. In particular $\chi=1$ on the support of $\sigma$.

Some bin has
\[
                         \|\sigma P_i\|_2^2\ge K^{-1/10}.            \tag{W8}
\]
Indeed (P2) and (E4) retain a fixed fraction of $N$ in the backward region with $q\le C_0$, $t<T/2$, $s\le C_1(1+\alpha^2)$ after choosing $C_1$ large and fixed. These times are above $t_0$ by (W3)–(W4). Use the same lower-bound step after (L23), as follows. This fraction yields a fixed lower bound for the integral of $s^3|Y|^2dr\,dQ$ on the stated region. Discard the averaging windows at cost $O(a_*^{-1}w_*/h)$ by (L9), so each remaining contributing ray has its entire room interval in one bin. The modulus of $P_i$ differs there from $(b_*/R)\|Y\|_{L^2(dr)}/\sqrt{2\pi}$ with total squared error $O((1+\alpha^2)^2/R)$ by the first-sine comparison in (E8). Here $b_*=\max(a,b)$ is the upper radius. Since $\sigma=1$ there,
\[
                       \sum_i\|\sigma P_i\|_2^2
                                  \ge \frac c{1+\alpha^2}.
\]
The number of bins is at most $C/h=C K^{1/20}$. This proves (W8).

Let $i$ be the **first** bin satisfying (W8). For the previous bins, (L10) and Cauchy–Schwarz give
\[
   \sum_{j<i} B_j\int_{q\le2Q_*}|P_j|\,dQ
       \le \left(\sum_j B_j^2|D_j|\right)^{1/2}
                         \left(\sum_{j<i}\|\sigma P_j\|_2^2\right)^{1/2}
       \le C K^{-1/40}.
\]
Consequently
\[
                   E_{i-1}\le C K^{-1/10^5}                         \tag{W9}
\]
by (W5), also if $i=1$. Unlike an iteration over many small blocks, this bound uses no prior assumption on the distribution of the transverse gradient costs $g_j$.


## 4. The room equation forces the first bin to have area

The only input specific to this strengthening is a local estimate on the full field before projection. Set $s_i=1/t_i$ and choose a smooth cutoff $0\le\theta_i(t)\le1$ supported in $(t_{i-1},t_i)$ and equal to one at distance at least $w_*$ from the endpoints. Take $|\theta_i'|\le C/w_*$. Put
\[
       \phi_i(r)=s\theta_i(R/r),\qquad Y^0=w^\#/\alpha,\qquad
       m_i(\omega)=\frac1{\sqrt{2\pi}}
           \left(\int |\sigma(\omega)\phi_i(r)Y^0(r,\omega)|^2dr\right)^{1/2}.
\]
This is a nonnegative $H^1_Q$ function. We will use
\[
 \begin{split}
       \|m_i-\sigma |P_i|\|_2&\le C K^{-2/5},                       \tag{W10}\\
       \|\nabla_Q m_i\|_2^2&\le C s_i^2\|m_i\|_2^2
                                                +C K^2/(R a_*^2).  \tag{W11}
 \end{split}
\]

To prove (W10), first insert $\theta_i$ into the integral defining $\sigma P_i$. The error in $L^2(dQ)$ is at most $C(a_*^{-1}w_*/h)^{1/2}$ by radial Cauchy–Schwarz on occupied intervals of length at most four and (L9). On the support of $\sigma$ the field $Y$ is $Y^0$. Over any contributing ray the smooth multiplier $\phi_i$ is bounded by $C/a_*$ and its variation over the **whole** room interval is $O(K/R)$, since
$\partial_r(s\theta_i(t))=(\theta_i-t\theta_i')/R$.
Freeze this factor at any point of that interval. This replacement in both the Fourier moment and the norm costs $O(K/R)$ in angular $L^2$ by the uniform $a_0$ bound in §2. The comparison
\[
  \left|\ \frac1\pi\left|\int e^{ir}Y^0\,dr\right|
                  -\frac1{\sqrt{2\pi}}\|Y^0\|_{L^2(dr)}\right|
                 \le C(e_0+R^{-1}a_0)
\]
holds on every contributing ray by (E8)'s first-sine argument, including short intervals. Thus its angular cost after freezing is $O(a_*^{-1}R^{-1/2})$. Adding these three errors gives (W10).

For (W11), set $u=rY^0$. It solves $u_{rr}+r^{-2}\Delta_\omega u+u=0$ on the two rooms and vanishes on all faces. Test on the rooms by $\sigma^2\phi_i^2\bar u$ and take real parts. Completing the derivative squares gives the identity
\[
 \begin{split}
 \int\left(|\partial_r(\sigma\phi_i u)|^2+
                    r^{-2}|\nabla_\omega(\sigma\phi_i u)|^2\right)\,dr\,dQ
    =\int\left(\sigma^2\phi_i^2+\sigma^2|\phi_i'|^2+
                   r^{-2}\phi_i^2|\nabla_\omega\sigma|^2\right)|u|^2\,dr\,dQ .
 \end{split}
\]
The prime on $\phi_i$ here means the physical radial derivative. There is no endpoint term, and no graph derivative was used. Apply radial Dirichlet Poincaré to the first term on the left with constant $1-1/R$. Subtract and divide by $R$, using $u=rY^0$ and $|\nabla_\omega|^2=R|\nabla_Q|^2$ for squared norms. The norm derivative inequality yields
\[
       2\pi\|\nabla_Q m_i\|_2^2
    \le\int\left(
            s^2\sigma^2\phi_i^2+R s^2\sigma^2|\phi_i'|^2+
                         \phi_i^2|\nabla_Q\sigma|^2
                  \right)|Y^0|^2\,dr\,dQ .
\]
On the support of $\phi_i,\phi_i'$ one has $s_i\le s\le2s_i$, $s_i\ge1/(2T)$. The first term is bounded by $C s_i^2\|m_i\|_2^2$. For the third term use (W7) and the uniform norm bound for $Y^0$ in the testing window, absorbing the exponentially small error into the stated remainder. For the second term use $|\phi_i'|\le C K/R$ and $s\le C/a_*$. This proves (W11).

By (W8) and (W10), $\|m_i\|_2\ge \tfrac12 K^{-1/20}$ for large $R$. By (W11) the remainder is negligible, giving
\[
                       \|\nabla_Q m_i\|_2\le C s_i\|m_i\|_2 .
\]
Moreover $|\{m_i>0\}|\le C\alpha^2$ by (L5): directions with $m_i>0$ have $b_*/R\ge s_i\ge1/(2T)$ and are in the backward cap. Thus
\[
  \|m_i-(m_i-2\eta B_i)_+\|_2\le C\eta B_i\alpha
               \le C\eta/a_*=o(K^{-1/20}).
\]
Apply the planar support inequality (B9) on the uniformly comparable backward chart to $(m_i-2\eta B_i)_+$. It follows that
\[
                       |\{m_i>2\eta B_i\}|\ge c/s_i^2 .             \tag{W12}
\]
Here the estimate is independent of the amplitude of the first bin.

The part of this set with $\sigma |P_i|\le\eta B_i$ has area at most
$C K^{-4/5}/(\eta^2 B_i^2)=o(s_i^{-2})$
by (W10), (W3) and $B_i=s_i/\alpha$. The part with $\sigma |P_i|>\eta B_i$ outside $q\le4Q_*$ has area bounded by
$C e^{-2Q_*}\|P_i\|_2^2/(\eta^2 B_i^2)=o(s_i^{-2})$
by (W7) and (L10). Consequently
\[
            B_i^2 |\{q\le4Q_*,\ |P_i|>\eta B_i\}|
                                      \ge c'/\alpha^2 .             \tag{W13}
\]

## 5. Contradiction

Use (W6) and (W9) on this same bin. Since $g_i^2\le C\alpha^2$,
\[
  \frac{c'}{\alpha^2}
      \le C(1+\alpha^2)K^{-1/10^5}+ C K^{-1/2000}.
\]
Multiplication by $\alpha^2$ contradicts (W3), since $2/10^6<1/10^5$. This proves (W1) using $N\asymp\mathcal V$.

Finally $\mathcal V\le6|A|\le C\epsilon L^3$ by (P1), so $L^3\ge c R^{3+\delta}$. Combine the resulting lower bound for $\epsilon$ with the volume fraction estimate of (P1) and $W-\pi\ge(\pi/2)\epsilon$. For the remaining regime with $\epsilon$ bounded below use $L>\pi$ and $|A|/L^3\le4\pi/3$. After decreasing the numerical constant this gives (W2) with the strict sign.

This proof concerns the true pressure and uses the exact real room equation even after the pressure estimates have been obtained. It permits widths outside (W2) and does not exclude escape with sufficiently large weighted volume. It is an author derivation with no formal verdict.
