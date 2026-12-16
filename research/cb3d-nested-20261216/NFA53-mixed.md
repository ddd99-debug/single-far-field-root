# NFA53-3. The mixed action pole and its exact cubic deficit

Continue with the same observable $D_D$ of NFA53-1, but as a countertest allow the actual experiment on one body to include a smooth zonal Herglotz correction to the coefficient-one plane. Keep $w=U/p$ so the correction is present in $s=w-1$. Write $x=1-\mu$, $A=|a_+|$ and $B=|a_-|$ for the outgoing and incoming spherical coefficients of $U-p$ in the normalization of N78. In particular the smooth outgoing part of the incident correction is included in $a_+$.

Define for $u\ge0$
\[
 L(u)=\fint_0^{2\pi}\Re\frac{(1+u e^{iv})^2}{|1+u e^{iv}|}\,dv ,
\]
taking the value zero in the integrand at a zero denominator. Uniformly in $\theta$ one has
\[
 \lim_{t\downarrow0}tD_D(1+t e^{i\theta})
   =\frac{2k^2}{3}\int_{\mathbb S^2}
        \{x A^3 L(B/A)+(2-x)B^3 L(A/B)\}\,d\omega .                 \tag{1}
\]
Zero prefactors mean zero. Here $L(0)=1$, and $0<L(u)<1$ for every $u>0$. Consequently the pole has a strictly positive deficit from
\[
       \frac{2k^2}{3}\int_{\mathbb S^2}\{xA^3+(2-x)B^3\}\,d\omega
\]
whenever both smooth spherical coefficients overlap on an open set, including R998.

## 1. Position of the pole

For the tail $R>Y/t$ with $Y$ sufficiently large, lift the argument of $(s-t e^{i\theta})/(-t e^{i\theta})$ near 1. It is $O(1/(Rt))$ there. The exact divergence identity in NCM36-02 without a cut bounds the inner spherical flux at $Y/t$ by $O_Y(1)$ uniformly. In detail the current of $p(s-t e^{i\theta})$ there is $O(t^2+R^{-2})$, and the radial derivative of $|s-t e^{i\theta}|^2$ is $O(t/R+R^{-2})$. The limiting outer flux at fixed $t$ is $O(t)$ by the same spherical integration as in NCM36-02, including the incoming term from the other endpoint. Thus this tail vanishes after multiplication by $t$. Fixed compact regions vanish as well.

In the remaining radial integral use $y=tR$, initially restricting $y$ away from zero; the omitted small-$y$ interval has normalized cost bounded by a constant times its length since $|\nabla w|=O(1/R)$. Write
\[
 P=a_+ e^{ikRx},\qquad Q=a_- e^{-ikR(2-x)} .
\]
The limiting integrand in $dy\,d\omega$ is
\[
 k^2\Re\left[
       (xP^2+(2-x)Q^2)
        \frac{\bar P+\bar Q-y e^{-i\theta}}{P+Q-y e^{i\theta}}
                  \right].                                         \tag{2}
\]
The bilinear cross term of the two gradients vanishes because $(\omega-d)\cdot(-\omega-d)=0$. The omitted amplitude and gradient errors are $O(1/R)$ in the rescaled symbols. To justify using (2) at possible small denominators first cut smoothly to $|P+Q-y e^{i\theta}|>\eta$. On this part the symbol errors vanish uniformly on the prescribed band of $y$. The integrands are bounded everywhere by the full gradient bound. For almost every $x$ the two phase frequencies $kx,-k(2-x)$ have irrational ratio. For a continuous periodic function of these two phases and $y$, its integral on a fixed compact $y$-interval tends to that of its torus average, uniformly in the initial phases. Indeed approximate by a finite trigonometric sum and integrate each nonzero frequency by the Riemann–Lebesgue lemma. The assertion is uniform also in $\theta$ for the smooth cutoff by simultaneous approximation, or by shifting both phases by $-\theta$ in (2). Apply the same bound to a continuous majorant of the excluded set supported where the denominator is $\le2\eta$. Its averaged integral in $y$ is at most $4\eta$ times a fixed constant since every fixed torus pair of phases has that bound. This proves the averaged formula by dominated convergence in the angular variable.

Average (2) first over the common phase of $P,Q$. The phase quotient reduces to the mean of NFA53-2 §2. Thus with $P=A$, $Q=B e^{iv}$, $Z=P+Q$, the result is
\[
     k^2\Re\left[(xP^2+(2-x)Q^2)\bar Z/Z\right]
                         (1-y^2/|Z|^2)_+ .
\]
Integrate in $y$ to obtain the factor $2|Z|/3$ and then average over $v$. This proves (1).

## 2. Strictness and purity

For $0\le u<1$ the binomial series gives
\[
 L(u)=\sum_{m\ge0}
      \binom{3/2}{m}\binom{-1/2}{m}u^{2m}
          =1-\tfrac34u^2+\sum_{m\ge2}b_m u^{2m},
               \qquad b_m>0.
\]
Direct integration gives $L(1)=4/(3\pi)$. Continuity follows from the continuous function $z^2/|z|$ extended by zero. Positivity of the tail and its sum at 1 show $L(u)\ge1-3u^2/4$ and $L(u)\le1-(1-4/(3\pi))u^2$ for $0\le u\le1$. For $u>1$ factor the integrand at infinity, giving the decreasing positive series
\[
                   L(u)=\sum_{m\ge0}
           \binom{3/2}{m+2}\binom{-1/2}{m}u^{-1-2m}
                   \le 4/(3\pi).
\]
This proves strictness.

For R998 the smooth incoming part is nonzero on an open negative polar belt. On that belt $a_+$ is just the analytic nonzero scattered amplitude because the added regular outgoing coefficient is supported on a positive belt. Nonvanishing of the two coefficients thus overlaps. In the general smooth case, absence of overlap implies either zero incoming amplitude or zero outgoing amplitude. To see this let $g$ be the added smooth outgoing coefficient and $f$ the analytic scattered coefficient. Then $a_+=f+g$, $a_-(\mu)=-g(-\mu)$. If $f$ were identically zero, the entire incident combination would vanish on the wall and solve a Dirichlet eigenproblem in the body. Nonvanishing of the incident field alone would not exclude this. We therefore treat $f\equiv0$ separately below.

For $f\not\equiv0$ let $E=\{\mu:g(\mu)\ne0\}$ in the open interval. If $E$ is nonempty and there is no overlap, then $g=-f$ throughout $-E$. Since the analytic zeros of $f$ are isolated, $-E\subset\overline E$, and reflection gives $\overline E=-\overline E$. By continuity $g=-f$ on $\overline E$. If that set were proper, an interior boundary point approached by open intervals of its complement would have every derivative of $g$ zero. The same derivatives equal those of $-f$ by approaching along $-E$, impossible by analyticity. Thus $a_+=0$ throughout. If $f\equiv0$ and there is no overlap, $g$ could instead have disjoint reflected supports. In this last case $\int(A^2-B^2)=0$.

It follows that within these experiments, the zero deficit of (1) together with strictly positive residual flux $\int(A^2-B^2)>0$ is equivalent to true purity. Indeed purity gives both by nontransparency, and the positive flux rules out both $a_+=0$ and $f\equiv0$. This is an absolute test of the actual residual. On subtraction between two matched bodies it disappears because the exterior is common. It does not on its own make an illumination inadmissible for two walls.