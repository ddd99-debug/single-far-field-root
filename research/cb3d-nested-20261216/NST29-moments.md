# NST29. Critical conditional phase moments, Poisson law and replacement

Use N213's same-label experiment with $m=Ln$ for fixed $L>1$ and the same full signed marked incidence. Put $a=2/k$, $S=\{|\Im W|<a\}$ and $B(W)=\tanh(\pi W/(4a))$. Write $v=\log m$ and
\[
 E_m=\{x\text{ on the contact}: \#\{|y|>1\text{ above }x\}>0\}.
\]
Use the angular representatives on the exterior disk, so $H_m=1-u_m$ is the bounded harmonic function with boundary values $\mathbf1_{E_m^c}$, where $u_m$ is harmonic measure of $E_m$. Take $h_m=H_m+iT_m$ holomorphic on the exterior sphere domain of $K_m$, with $T_m(\infty)=0$, by uniformization. The boundary values of $T_m$ exist almost everywhere in the angular sense and also along Brownian exit, since boundedness of the real part gives a bounded second moment of the conjugate by equality of their clocks. We use the same letter $X_j$ for $X_{\tau_j}$ and take the initial marked law and past $\mathcal F$ of N213.

Set
\[
          \rho=vH_m(X_n),\quad
          \Theta=v(T_m(X_m)-T_m(X_n)),\quad
          I=\mathbf1_{\{|Y_m|>1\}},\qquad b_0=B(Y_n/m).
\]
For clarity when the argument of $B$ is outside a fixed enlargement of the closed strip, use the bounded cutoff described below. This does not change the statements on bank-support subsequences. For each fixed positive integer $p$ and every fixed real $r\le p$,
\[
 \mathbb E_*[ I\,e^{i r\Theta} B(Y_m/m)^p\mid\mathcal F]
           = e^{r\rho} b_0^p+o_{L^1(\mathbb P_*)}(1).               \tag{1}
\]
For these cutoff moments the error tends to zero at all sufficiently large levels, with the $p=r$ critical loss controlled by the same-label loss probability. The conditional characteristic function of $\Theta$ alone differs from $e^{-|r|\rho}$ by $o_{L^1}(1)$.

On the levels of N213, set $z_*=e^\rho b_0$ and $\widehat z_*=z_*/\max(1,|z_*|)$. With angular phases measured relative to the earlier $T_m$, the variable
\[
                          W_*=e^{i\Theta} B(Y_m/m)
\]
has conditional law asymptotically equal to disk harmonic measure at $\widehat z_*$. On the event that the argument lies off the controlled banks use a bounded extension for continuous tests. More precisely for a continuous function on the unit circle, using any bounded continuous extension to the larger closed disk containing $W_*$,
\[
     \mathbb E_*[\varphi(W_*)\mid\mathcal F]
                 -\int\varphi\,d\omega^{\mathbb D}_{\widehat z_*}
                          \longrightarrow0\quad\text{in }L^1 .
                                                                    \tag{2}
\]
Use point mass at a boundary center. The survival indicator can be inserted without affecting the limit.

There is an interpretation of the concentration in (2). Put
\[
 R_*=v\,\mathbb P_*(\{|Y_m|\le1\}\cap E_m\mid\mathcal F),
 \qquad G=G_S(Y_n/m,0)
\]
with the safe substrip and lower cutoff of N213 in $G$. Then
\[
         R_*=G-\rho+o_{L^1}(1),\qquad
         |\widehat z_*|=\exp(-R_*)+o_{L^1}(1).                      \tag{3}
\]
In particular the conditional mean squared dispersion of $W_*$ differs by $o_{L^1}(1)$ from $1-e^{-2R_*}$. If and only if the expected replacement probability is $o(1/v)$, the following locking holds in probability:
\[
     e^{i\Theta} B(Y_m/m)=
            \frac{B(Y_n/m)}{|B(Y_n/m)|}+o_{\Pr}(1).                \tag{4}
\]
The right side need only be evaluated on the high-probability safe substrips. Neither (2) nor (4) assumes the existence of a new mark when the old one is lost.

## 1. Compact holomorphic testing with exponentially small drift

We give the cutoff details since multiplying by $\exp(pv)$ requires more than qualitatively small errors. Fix $0<\epsilon<a/8$. As in NST29-green (2), for $|W|\le c_*m$ and $|\Im W|\ge a+\epsilon/4$,
\[
                             F_m(mW)\le C e^{-cm}.                 \tag{5}
\]
Here $F_m$ denotes the reciprocal sum of NMA26 and $c_*>0$ is small depending on the fixed enlargement. The proof is unchanged even when $|\Im W|$ is large: the growing plane still dominates $e^{m+C\sqrt{|m W|}}$ by the choice of $c_*$. Uniform radial bounds and Jensen are those of NST29-green. The same estimate holds on
\[
                c_*m/3\le|\Re W|\le 2c_*m/3,\quad
                                      |\Im W|\le a+2\epsilon .
\]
Indeed on the right rectangle $c_*m/4<\Re W<3c_*m/4$, $|\Im W|<a+\epsilon/2$ the two horizontal bounds are (5). The vertical bounds are $O(\log m)$ by the Poisson estimate for $F_m$ in $1/y$. Compare by subharmonicity with the sum of $C e^{-cm}$ and the harmonic function
\[
 C\log m\,\cosh(\kappa(\Re W-c_*m/2))\cos(\kappa\Im W)/
                                        \cosh(\kappa c_*m/4)
\]
for $\kappa>0$ small enough that the cosine is bounded below by $1/2$ up to those horizontal sides. One may first use all continuous truncated Green sums. The left rectangle is identical after reflection. The remaining portion of the displayed band is covered by (5).

Take a smooth cutoff for $B$ equal to one in $|\Im W|\le a+\epsilon,\ |\Re W|\le c_*m/3$, zero for $|\Im W|\ge a+2\epsilon$ or $|\Re W|\ge2c_*m/3$. Its first two derivatives are bounded uniformly; $B$ itself and its derivatives are bounded within the entire enlarged horizontal strip, since its first poles have imaginary part $\pm2a$. Write $q=B^p$ with this cutoff included. Its nonholomorphic derivatives are supported where (5) or its rectangle extension applies. The argument of N213 §3, the projection area change and occupation up to $\tau_m$ show that the expected sum over the old labels of the absolute Laplacian drift for $q(Y/m)$ and of the bracket from $\partial_{\bar W}q$ is $O(e^{-cm})$. Polynomial factors in $m$ are absorbed in a smaller exponential. All estimates here initially use the unnormalized counting law. The coordinate ranges tested by these error terms are physical large heights, where the occupation comparison is valid.

On the common path the multiplier $A(X)=\exp(rv h_m(X))$ is holomorphic and bounded by $m^{r_+}$. The summed expectation of its bracket from $\tau_n$ to $\tau_m$, with one copy for each old label, is at most $C\alpha_n m^{2r_+}$ by the conditional martingale isometry for this bounded analytic multiplier. In the product with $q$ the cross drift only involves the antiholomorphic derivative of $q$. Cauchy–Schwarz bounds its total expected variation by $O(e^{-c'm})$ by the preceding estimate. No antiholomorphic factor from $H_m$ alone can be substituted here. The product is bounded for each fixed $m$; localization and conditional expectation give
\[
 \mathbb E_*\left|
   \mathbb E_*[e^{rv h_m(X_m)}q(Y_m/m)\mid\mathcal F]
                         -e^{rv h_m(X_n)}q(Y_n/m)\right|
                                  \le C_{p,r} e^{-c''m}.            \tag{6}
\]
The normalization by $\alpha_n$ is harmless by NFA28-gap. The boundary values of all multipliers may equivalently be taken in the Brownian clock of the exterior disk. There is no choice of an analytic continuation past $\partial K_m$.

## 2. Conditional laws

At the later contact on the survival event $I=1$ necessarily $H_m(X_m)=0$. When $I=0$ the true small argument gives $|q(Y_m/m)|\le C_p m^{-p}$. Thus its contribution to (6) is at most $C_p m^{r_+-p}\mathbb P_*(I=0)$ in $L^1$. At any sequence with fixed ratio $m/n=L$ this tends to zero. Indeed apply NST29-green with any fixed wider strip. For $|Y_n|\ge n^{1-\gamma}$ its Green bound is at most $\gamma\log n+O_{L,\gamma}(1)$; the other initial labels cost $o(\alpha_n)$ in mean by NFA28-gap at each fixed $\gamma>0$. Send $\gamma$ to zero. Removing the unimodular initial phase proves (1).

For $r\ge0$ the analytic bounded martingale $\exp(-rv h_m)$ gives the characteristic estimate for $e^{-ir\Theta}$ with an error at most the conditional no-high probability $H_m(X_n)\le\mathbb P_*(I=0\mid\mathcal F)$. Conjugation handles $r<0$. This step needs only the harmonic boundary values of $h_m$.

On the levels of N213 both initial and surviving terminal variables are tight and asymptotically on the respective scaled banks. In particular $|W_*|\to1$ in probability. The moments in (1) for $r=p$ are those of harmonic measure in (2) with the unprojected center $z_*$. By (1) at $p=1$ and convergence of the bounded modulus to 1, the excess $(|z_*|-1)_+$ tends to zero in $L^1$. For higher powers use (1) at $r=p$ and the same bound for $(|z_*|^p-1)_+$. Real and imaginary trigonometric polynomials, followed by uniform approximation on the circle, prove (2).

The first formula of (3) follows from N213 (1), since absence of any high marker implies loss of the tracked label, and $s_m=o(v)$. The Green function with N213's safe cutoffs is uniformly bounded. On the safe event $|b_0|=e^{-G}$, so the second claim follows by taking the minimum with 1, using boundedness and the vanishing probability of unsafe points. The conditional variance assertion follows from (2) and $|W_*|\to1$ with bounded modulus. If $\mathbb E_* R_*\to0$ then this variance tends to zero and the conditional mean is close to the phase in (4). Conversely, (4) implies vanishing expected conditional variance and $R_*\to0$ in probability. Uniform integrability follows from $0\le R_*\le v\mathbb P_*(I=0\mid\mathcal F)$ and N213 (1). This proves the equivalence.

## 3. A conditional countertest for the moments

The moments in (1) allow a continuum of replacement prices. For a fixed earlier complex coordinate in the inner strip let $b_0\ne0$ be its disk image and choose $0\le\rho\le-\log |b_0|$. Take $T$ real centered Cauchy of scale $\rho$ (zero if $\rho=0$) and independently $Q$ distributed by disk harmonic measure at $e^\rho b_0$. Set $B_{\rm out}=e^{-iT}Q$. Then for $p\ge1$, $r\le p$,
\[
 \mathbb E[e^{irT}B_{\rm out}^p]
        =e^{-|r-p|\rho}(e^\rho b_0)^p=e^{r\rho}b_0^p .
\]
Its bank law is the correct one, since its angular moments are $b_0^p$ at $r=0$. The scaled phase has exactly the characteristic function derived above. This includes the endpoint $\rho=-\log |b_0|$, where the critical moment is rigid and no replacement price remains. This probability model is only a countertest for deducing positive replacement from these moments. It does not provide the analytic incidence, the physical functions, or the full inter-level filtration.
