# NTC31. Strict angular monotonicity on every sufficiently large physical semicircle

Use $L_t=(1-t)T+tV-kt(1-t)H$ of N223 and the true single wave. Let $R$ be spherical radius, $\rho=R\sin\theta,\ z=R\cos\theta$. For each compact $I\subset(0,1)$ there are constants $R_I,c_I>0$ for this physical experiment such that
\[
  \frac{\partial_\theta L_t}{kR\rho}
         \ \ge\ c_I (|Y|^2+|v|^2)>0
        \quad(R\ge R_I,\ 0<\theta<\pi,\ t\in I).                    \tag{1}
\]
This includes all angular zeros of the far amplitude and all polar layers. In the display the quotient extends by ordinary limits at the axis, with the same bound there. In the reflected signed meridian the vector $Z_t=(DL_t)/\rho$ extends smoothly to the free axis. Its degree on every sufficiently large positively oriented full circle is $+1$ simultaneously over $I$. Here $D=\partial_\rho+i\partial_z$. The statement concerns gradients and does not assert that a primitive on the whole exterior is single-valued.

## 1. A relative radiation estimate through zeros

Write $s=u-p=e^{ikR}a(R,\theta)/R$ and denote its leading analytic angular coefficient by $a_0(\theta)$. Use (6) of NTC31-projective with $c=\cos\theta$. Let $s_\theta^{\,0}=\sin\theta$ in this proof only, and abbreviate it by $b$ below. Then the vector
\[
 \mathcal U= R e^{-ikR}(Y,v)
     =ik a\,(b,c-1)+(a_R-a/R)(b,c)
                                      +(a_\theta/R)(c,-b).          \tag{2}
\]
We claim, uniformly on the entire semicircle,
\[
                  |\mathcal U|>0,\qquad
                  |\partial_R\mathcal U|=o(|\mathcal U|).           \tag{3}
\]
Radial derivatives are at fixed angle. All expansions below use the differentiable analytic series in NTC31-projective. Uniformity can equivalently be checked on arbitrary convergent sequences of angles. In the open interval away from zeros, (3) follows at once from the nonzero first term. There are finitely many angular zeros by real analyticity on the compact $c$ interval.

At the forward pole $a_0(0)\ne0$ by the flux proof in NTC31-projective. For $\theta\to0$ the first component in (2) has magnitude at least $c_0\sin\theta$ if $\sin\theta>0$, since $a_\theta=O(\sin\theta)$. For $\sin\theta\le 1/R$ the second has leading term $-a_0(0)/R$. Thus $|\mathcal U|\ge c_1(\sin\theta+1/R)$ and the derivative is $O(R^{-2})$. This verifies (3).

At an interior zero $\theta_0$ of order $m\ge1$, put $w=\theta-\theta_0$ and $a_0(\theta)=a_*w^m+O(w^{m+1})$, $a_*\ne0$. For $2j\le m$ the recurrence (6) in the angular Laplacian $\partial_{\theta\theta}+\cot\theta\,\partial_\theta$ gives
\[
 a_j(\theta)=a_*\frac{m!}{(2ik)^j j!(m-2j)!}
                         w^{m-2j}+O(w^{m-2j+1}).
\]
For $|w|\sqrt R\to\infty$ with $w\to0$ the leading term dominates $a$, while $a_R-a/R=O(|w|^m/R)$ and $a_\theta/R=O(|w|^{m-1}/R)=o(|w|^m)$. The derivatives of the reduced vector are $o(|w|^m)$ by the same series, retaining any fixed number of terms greater than $m+2$ to bound the remainders. For $X=w\sqrt R$ bounded one has
\[
 a=R^{-m/2}\{a_* P_m(X)+O(R^{-1/2})\},\quad
 a_\theta/R=R^{-(m+1)/2}\{a_* P_m'(X)+O(R^{-1/2})\},
\]
\[
     P_m(X)=\sum_{2j\le m}\frac{m! X^{m-2j}}
                                      {(2ik)^j j!(m-2j)!}.
\]
There is no common zero of $P_m,P_m'$. Indeed $P_m'=mP_{m-1}$ and
$P_m=X P_{m-1}+(m-1)P_{m-2}/(ik)$, with $P_0=1$. The two real vectors multiplying $a$ and $a_\theta/R$ in (2) have nonzero determinant $c-1$ up to the nonzero scalar $ik$. Hence they control the sum of their moduli. The middle term and $\partial_R\mathcal U$ are each $O(R^{-m/2-1})$, whereas the moduli sum is at least a constant times $R^{-(m+1)/2}$ on every compact $X$ interval. This proves (3) without any requirement of simple angular zeros.

At the backward pole write $q=1+c$ and first suppose $a_0=a_*q^m+O(q^{m+1})$, $m\ge1$. Formula (6) gives for $j\le m$
\[
 a_j=a_*\frac{(m!/(m-j)!)^2}{(ik)^j j!} q^{m-j}
                                             +O(q^{m-j+1}).
\]
For $qR\to\infty$ the leading term dominates, $a_\theta/R=O(q^{m-1/2}/R)=o(q^m)$ and all remaining terms and differentiated errors are smaller by (6). For $X=qR$ bounded,
\[
    a=a_* R^{-m}\frac{m!}{(ik)^m} L_m(-ikX)+O(R^{-m-1}),
 \qquad L_m(w)=\sum_{p=0}^m \binom mp\frac{(-w)^p}{p!}.
\]
All zeros of $L_m$ are positive real. For completeness the product-rule formula $L_m(w)=e^w(d/dw)^m(w^m e^{-w})/m!$ implies orthogonality on $(0,\infty)$ to every polynomial of lower degree against $e^{-w}dw$, by $m$ integrations by parts. If there were fewer than $m$ positive sign changes, multiplying by the product of the corresponding linear factors would give a fixed nonzero sign almost everywhere and contradict orthogonality. Hence $|a|\ge c_*R^{-m}$ on compact $X\ge0$. The term $a_\theta/R$ is $O(R^{-m-1/2})$, by $\sin\theta=O(R^{-1/2})$ and the polynomial expansions, and $a_R-a/R,\partial_R\mathcal U$ are $O(R^{-m-1})$. Thus the second component of the first term of (2) gives (3). For $m=0$ the same conclusion follows directly by the nonzero backward coefficient. This completes the uniform proof.

It follows in particular that
\[
     |(\partial_R-ik)(Y,v)|=o(|(Y,v)|)
\]
in norm even through the angular zeros, with no assertion about the relative error for one component separately.

## 2. Positivity for the projective interval

Use $l=1-t,\gamma=tl$. The exact formulas $\partial_\theta T_f=R\rho[f,\partial_R f]$ and
$\partial_\theta H=R\rho\{c(|Y|^2-|v|^2)-2b\Re(\bar Yv)\}$ give
\[
 \frac{\partial_\theta L_t}{kR\rho}
       =(l-\gamma c)|Y|^2+(t+\gamma c)|v|^2+
                   2\gamma b\Re(\bar Yv)+o(|Y|^2+|v|^2).             \tag{4}
\]
The matrix has positive first diagonal entry and determinant
\[
               \gamma(1+(l-t)c-\gamma)>0,
\]
since $1-|l-t|-\gamma=2\min(t,l)-tl>0$. The uniform bound on compact subintervals proves (1). In a signed meridian $Y$ is odd in $\rho$, $v$ even. The two meridian components of $Z_t$ are respectively even and odd and are smooth across the free axis by the original weighted formulas. On the right half-circle its dot product with $(\cos\theta,-\sin\theta)$ is positive, and reflection gives the same on the other half. Thus the vector field there is homotopic through nonzero vectors to $(z,-\rho)/R$, a rotation of the outward radial unit vector. This proves the degree assertion.

As a check on scope, a smooth incoming tail contributes another term with radial multiplier $-ik$ in (4). Formula (3) uses the single outgoing branch of the **actual two fields** $Y,v$, not just cancellation of the original plane on formal Fourier coefficients. Indeed wherever the incoming coefficient is nonzero at an interior angle, the leading vector of that branch is $ik(-\sin\theta,-\cos\theta-1)a_-$, and the relative outgoing estimate fails there. Strict monotonicity as an inequality could still occur for mixed waves, so the inequality by itself is not a complete test of purity.
