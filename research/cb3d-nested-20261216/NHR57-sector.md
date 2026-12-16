# NHR57-5. An exact local obstruction to removing the short-tube price by the mixed equation alone

This is a test of a proposed implication in the finite expanding approach. It is **not** an obstacle pair, an outgoing solution or a continuation of a true wall. The construction preserves the complete local three-dimensional mixed operator, both coefficient-one plane terms and reflection, order one half in the full exterior high argument, and an exact moving zero. It shows why the proved estimates cannot simply discard the price on the cone in NHR57-4. In particular the countertest will have a single-valued weighted exterior nonplane and hence no physical sine. That failure of global outgoing compatibility is explicit.

## 1. Coordinates and true operator

Use the same signed low and high coordinates as N466 and $h=k/2>0$. Take
\[
    x=i r e^{-s},\qquad \Re s>S_0,\quad |\Im s|<\Theta=2\pi/3,
 \qquad v(s)=i\alpha s^2 ,
\]
where $0<r<1/100$ is fixed, $2h\alpha\Theta<1/4$ and $S_0$ is large. This is a single sector in $x$. At $b=2i$ and in the entire upper high half-plane choose the square root that is $e^{i\pi/4}\sqrt{|v-x|}$ for $v,x$ on the positive imaginary axis with $|v|>|x|$, restricting to $|v|>1$. Set
\[
 P_\sigma(x,v)=\sqrt{v-x}\exp(\sigma h(v+x)),\qquad
 V=h^2+\frac{1}{4(x-v)^2},\qquad \sigma=\pm1.
\]
Both plane entries solve $P_{xv}=VP$. We construct two holomorphic functions $G_\sigma$ in the sector times the **full** exterior $|v|>1$ such that
\[
 (G_\sigma)_{xv}=VG_\sigma,\qquad
 G_\sigma(x,v(s))=-P_\sigma(x,v(s)),\qquad
 G_-(-\bar x,-\bar v)=i\,\overline{G_+(x,v)}.                     \tag{1}
\]
In particular the last relation is ordinary reflection after dividing by the chosen weight. There is no change to the coefficient of the inverse-square term.

## 2. An exact exterior response to a free short trace

For a holomorphic function $B$ in this sector with $\sup|x|^{1/2}|B(x)|<\infty$, define
\[
 (\mathcal E B)(x,v)
       = B(x)-\int_0^x \mathcal R_\xi(\xi,b;x,v) B(\xi)\,d\xi,     \tag{2}
\]
with $\mathcal R$ the series (2) of NAP36-2 for the current $h^2$ and with the radial segment for $\xi$. For $|\xi|\le |x|$ and $|v|>1$,
\[
 |\theta|=\left|\frac{(x-\xi)(v-b)}{(x-v)(\xi-b)}\right|<1/3,\qquad
 |\mathcal R_\xi|\le C(1+|v|)
                   \exp(C\sqrt{|x|(1+|v|)}).
\]
Indeed the hypergeometric factors and their first derivatives are uniformly bounded on this smaller disk, $|\theta_\xi|\le C$ and the differentiated two-factorial series is bounded by the stated exponential times $C(1+|v|)$. This proves absolute convergence at zero and holomorphy by local uniform convergence after $\xi=t x$. For differentiation the path near zero may also be fixed by contour deformation, since an arc of radius $\varepsilon$ contributes $O(\sqrt\varepsilon)$ on compact parameter sets.

The function (2) equals $B(x)$ at $v=b$ and solves the mixed equation. Indeed the kernel is symmetric in the pairs of variables, so $\mathcal R_{xv}=V(x,v)\mathcal R$. At $\xi=x$ one has
\[
     \mathcal R_\xi(x,b;x,v)=-h^2(v-b)-\frac{v-b}{4(x-v)(x-b)},
    \qquad
     \mathcal R_{\xi v}(x,b;x,v)=-V(x,v).
\]
These follow from the degree-one terms of the series. Differentiating (2) gives precisely the claimed equation including the contribution at the variable endpoint. In particular no free term was discarded at the singular sector tip. We have
\[
 |\mathcal E B-B|\le C\|B\|\, |x|^{1/2}(1+|v|)
                  \exp(C\sqrt{|x|(1+|v|)}),\quad
 \|B\|=\sup |x|^{1/2}|B|.                                       \tag{3}
\]

## 3. Solving for the prescribed exact moving zero

Let $\mathcal L B$ be the integral subtracted in (2) at $v=v(s)$. On the Banach space with the displayed norm, (3) gives
\[
 \|\mathcal L\|\le C\sup_{\Re s>S_0}|x|(1+|s|^2)
                         \exp(C\sqrt{|x|(1+|s|^2)})<1/2
\]
for sufficiently large $S_0$. Also
\[
 |P_\sigma(x,v(s))|\le C(1+|s|)\exp(2h\alpha\Theta\Re s)
\]
belongs to the allowed growth class. Thus the Neumann series gives the exact $B_\sigma$ satisfying
\[
           B_\sigma=-P_\sigma(x,v(s))+\mathcal L B_\sigma .
\]
Set $G_\sigma=\mathcal E B_\sigma$. Formula (1) follows. To check reflection, $s$ goes to $\bar s$ under $x\mapsto-\bar x$, $b$ is fixed, and $v(\bar s)=-\overline{v(s)}$. The kernel is invariant up to conjugation since both differences in each product reverse sign, and the sign in its derivative cancels that in $d\xi$. The plane entries have exactly the indicated reflection factor, so uniqueness gives it for the solutions too. Equation (3) shows order at most one half in the full exterior high variable, with the sector price retained. It also shows
\[
        B_\sigma(x)=-P_\sigma(x,v(s))
                  +O((1+|s|^2)e^{-\Re s/2}).                     \tag{4}
\]

## 4. What the short cone costs

Embed the low sector locally in $x=\psi(X)=i r(X^{-1}-1)$, $X$ in the disk near $1$. Indeed $w=X^{-1}-1$ satisfies $\Re w>-|w|^2/2$ there, so $s=-\log w$ lies in the chosen strip near infinity. Along the real radius $X=\exp(-e^{-T})$, $s=T+O(e^{-T})$ and $|v(s)|\sim\alpha T^2$. The actual short value in this model has magnitude comparable to $T$ by (4). Its phase is the negative plane phase up to the overall sign of (4) and a negligible error. In particular on $T/2\le\Re s\le T$ along this real path there are order $T^2$ disjoint short variations of size comparable to $T$, by using successive half-periods of $h\alpha s^2+hr e^{-s}$. The low map has bounded derivative near $1$.

For any fixed sufficiently small $0<c_1<c_2$, take $X=e^{i\theta}\exp(-e^{-T})$ with $c_1e^{-T}\le\theta\le c_2e^{-T}$. Then
\[
 s=T-\log(1-i e^T\theta)+O(e^{-T}),\qquad
 |\Re v(s)|=2\alpha T\arctan(e^T\theta)+O(1).
\]
The larger short entry now has modulus $\ge e^{cT}$, though still $\le e^{CT}$, and the high modulus is $\sim\alpha T^2$ on the entire angular interval. These directions enter a fixed small cone of the real radius by making $c_2$ small. Their angular length is $(c_2-c_1)e^{-T}$; thus one cannot infer a linear exponential tail in the high radius from the local equation, reflection, high order, a real-ray polynomial price and simple low geometry. The short values even admit small positive angular Hardy powers locally by $\|B_\sigma\|<\infty$, since $|X^{-1}-1|^{-p/2}$ has uniformly integrable angular means for $0<p<2$ near the disk boundary.

The distinction from a physical counterexample is essential. The constructed weighted $G_\sigma$ is single-valued on the whole high exterior, so the corresponding unweighted nonplane changes sign on one circuit. Its sine part vanishes. For a genuine outgoing compact-source profile of NHC56-1, a vanishing sine would imply vanishing far amplitude by the plane-wave integral for the sine kernel, followed by exterior vanishing by Rellich. More explicitly the entire sine is the Herglotz integral with density a nonzero constant times $V_\infty$ by (3) of NHC56-1 and spherical integration; uniqueness follows from the spherical harmonic expansion. The constructed nonplane is nonzero by (1). Nor has the model produced a complete continuation correspondence, wall conditions on real closed obstacles or the global transfer under interchanging the two variables. Its role is to isolate which local data cannot prove the desired global implication.