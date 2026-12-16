# NST29. Sharp small-step hazard on the actual high branch, uniformly in intervening time

Work under the hypotheses of N213 for the true marked incidence and NHF29-depth for its physical pure plane test. Set $a_0=2/k$. Choose $m=n+h$, $h\ge h_0>0$, $h=o(n)$. Assume the NDT28-phase conclusions at $n$ and NHF29-envelope at $m$ with $D_m/\log m=O(\alpha_n)$, where $D_m=1+\log(1/\ell_m)$. For example one may take the simultaneous levels of NHF29-increments for any prescribed fixed $h>0$. This statement is conditional on such levels for a general varying $h$. 

Take a high mark $a$ in a fixed compact bank window over the designated vertex at the initial contact, satisfying the tight physical estimates of $E$ in NHF29-increments. Write $\mathcal F$ for the initial history and chosen mark. We may use a single-coordinate first contact of N213, or the fixed finite graph first contact with the common conformal continuation to the next graph stop. In the graph case we may also run the designated projection alone onward to its own first contact with $K_m$. The following bound holds in probability given $E$, where the initial restriction has probability at least a fixed positive multiple of $\alpha_n$ and chooses one genuine mark from the initial data. For each fixed $0<\gamma\le1$ and $M\ge1$ put
\[
 p_{\gamma,M}=\Pr\left\{
       \inf_{\tau_n\le t\le\tau_m}|a(t)|\le M m^{1-\gamma}
                                                  \ \middle|\ \mathcal F\right\}.
\]
Then
\[
 \boxed{\displaystyle
   \frac{m\log m}{h}\,p_{\gamma,M}
       \ \le\ \frac{\pi}{2\gamma}\operatorname{sech}
                       \left(\frac{\pi\,\Re(a(\tau_n)/n)}{2a_0}\right)
                                      +o_{\Pr}(1).}                  \tag{1}
\]
Here the error refers to the positive excess in probability. For $\gamma=1$ this bounds the loss of the **same** label even transiently to every fixed bounded range. The estimate prices the actual continuation rather than just its Green depth at the earlier stop. In particular the order for a fixed positive increment is $1/(m\log m)$, where a wider-strip comparison alone loses the small factor $1/m$.

### 1. The test through the last annulus

Fix the maximizing sign $\sigma$ and a bounded interval $I$ with the relevant initial horizontal coordinates in a compact subinterval of its interior. Choose $0<\beta<\inf_{u\in I}(4/\pi)\cosh(\pi u/(2a_0))$. Use exactly the quantities $W,L_m,S_m,\chi_m,b$ and $D$ of NHF29-depth §§1–2 with fixed small $\delta>0$ and the sharpening $C_\delta=1+\delta$ in the upper envelope. The threshold at which the Taylor series of $L_m(W^{-1}(w))$ is cut is $\lfloor\beta m\rfloor$. In the upper disk $x=\Phi_m(z)$ let $r_0=C_0\ell_m$ as there. Put $Y=a/m$ and
\[
 T=D(z)^3\,a\,e^{-\delta Y^8}
                      \{L_m(Y)-S_m(W(Y))\}.
\]
We use this on the entire range $r_0\le|z|<1$ but stop $Y$ at first exit of a large rectangle
\[
        |\Im Y|<a_0+\eta,\qquad |\Re Y|<c_\eta m ,
\]
where $0<\eta<b-a_0$ and $c_\eta>0$ is sufficiently small. In particular no lower cutoff in Green depth is imposed. Throughout the rectangle $W$ is holomorphic with $|W|\le1$, and $|\Im Y|\le a_0+\eta$ implies $\Re Y^8\ge |Y|^8/2-C$ for a fixed $C$. The estimate (7) of NHF29-depth therefore gives
\[
                      \log|T|\le C\delta+o(1).                       \tag{2}
\]
Indeed the Taylor polynomial is exponentially small, the region $|a|\le ma_0/2$ has a fixed plane gap, and for larger $|a|$ the true scattered cancellation gives (8) there from the envelope which holds on the full disk annulus. Only the bounded range of $v=a_0+\sigma\Im Y$ in that proof is needed, so estimate (5) of NHF29-depth with its cutoff $r_1<1$ is unnecessary.

At every point where $|a|\le M m^{1-\gamma}$, $|W(Y)|\le C_{M}m^{-\gamma}$ for large $m$. By the Taylor remainder bound on the fixed circle used in (3) of NHF29-depth, and $|D|\le1$,
\[
               \log|T|\le -\beta\gamma m\log m+O_{M,\gamma}(m).
                                                                         \tag{3}
\]
This also holds at $r_0$ since all heights there are uniformly bounded by R2243, enlarging the fixed constant in (3) if necessary. At the initial contact NDT28-phase gives
\[
       |a|\,e^{-km(a_0+\sigma\Im Y)}=(1+o(1)) e^{-2h}.
\]
The imaginary displacement from the selected bank is $O((\log m+h)/m)=o(1)$. The full horizontal Gaussian integral is 1, and the discarded tails cost $O(e^{-cm})$ by the fixed horizontal margin and this vanishing vertical displacement. The Taylor polynomial's exponentially small absolute error is also negligible compared with $e^{-2h}$ because $h=o(m)$. As in NHF29-depth §3, $D(z)$ at the earlier stop tends to one in probability conditional on $E$. This only uses the disk Poisson upper bound from the fixed initial point or annulus and $o(D_m/\log m)=o(\alpha_n)$ for its mean squared error at the upper level. Therefore
\[
             \log|T_{\rm start}|\ge-2h-C_I\delta-o_{\Pr}(1).          \tag{4}
\]

### 2. Escape before the later contact

The chance conditionally on $E$ of leaving the rectangle before the stated stop is $O(e^{-cm})$. For details take the cutoff of the confinement argument in NST29-unwrapped, vanishing on a smaller rectangle containing the fixed initial window at all large $m$ and equal to one on the boundary. The horizontal transitions have $|\Im Y|\ge a_0+\eta/2$ and the vertical transitions can be placed inside the vertical band of NST29-moments §1 by the choice of $c_\eta$. The reciprocal Green sum $F_m(mY)$ is exponentially small on both bands by (5) there and its subharmonic rectangle comparison. The expected sum of the absolute Laplacian drift on the initial labels is thus exponentially small by the projection area formula of N213. For the graph version, the designated projection is time changed Brownian motion up to an earlier stop than the first $K_m$ hit. Its occupation in the small physical $x$ disk is bounded by a fixed multiple of $g_m(x)$, by the disk Green kernel from the fixed initial chart as in NHJ27-clocks. The projection area argument applies just to the chosen mark, bounding the contribution by the whole fiber over the visited $x$ after this stop at the earlier level. Equivalently, dominate the post-contact integrand by the nonnegative sum over that fiber before taking occupation. No probability of favorable conditioning at the later stop is assumed. The cutoff starts identically at zero, so the stopped bounded-test expectation and division by $\Pr(E)\gtrsim\alpha_n\gg1/\log n$ give the claim. In particular the $\mathcal F$-conditional escape probability times $m\log m$ tends to zero in probability given $E$.

### 3. Logarithmic stopping

Stop at first loss to the indicated small range, at $r_0$, at rectangle exit or at the later contact, whichever occurs first. The radius $r_0$ is initially below the starting disk radius since the initial height is large. On the marked continuation $\max(\log|T|,-\beta\gamma m\log m)$ is subharmonic in conformal time and bounded at each fixed $m$ by (2) and the truncation. Optional sampling from the initial data, (2) and (3) show that the probability $P$ given $\mathcal F$ of hitting the small range or $r_0$ by this stop satisfies
\[
   \{\beta\gamma m\log m-O_{M,\gamma}(m)\}P
        \le 2h+C_I'\delta+o_{\Pr}(1).
\]
For a contact on the unit circle one may pass from interior stopping times by the boundedness of the truncated test, continuity of the chosen mark to the contact and almost sure limits of the bounded analytic $D$ along disk exit. The latter limits are taken along Brownian paths and do not require regular boundary arcs. Counting a prior $r_0$ hit already suffices for any later loss. Thus $p_{\gamma,M}\le P+\Pr(\text{rectangle escape}\mid\mathcal F)$. By §2 this proves (1) upon sending $\delta$ to zero and using finite covers by small intervals $I$ with $\beta$ approaching the pointwise coefficient from below, for each fixed tolerance. The estimate does not assert uniform integrability of its scaled left side.

The coefficient for $\gamma=1$ is the first variation of $G_S(w/(1+c),0)$ at $c=0$ with $w$ on a bank. Indeed the inward normal derivative on a bank has size $\pi/(2a_0)\operatorname{sech}(\pi\Re w/(2a_0))$ by direct differentiation of $\tanh$, and the inward speed is $a_0$. This agrees to first order with N213. A collection of exceptional histories whose relative probabilities tend to zero may still matter when summing (1) over an increasing number of small steps.