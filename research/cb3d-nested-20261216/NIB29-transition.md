# NIB29. Same-label conditional exit on the radial double cover and its unsquared physical phase

Take the common levels $m=Ln$ and the normalized experiment $(\mathbb P_*,\mathcal F)$ of N213. Use the same one-puncture hypothesis, $S=\{|\Im Y|<a_0\}$, $a_0=2/k$, and $\lambda=\pi/(4a_0)$. Denote by $X$ the Brownian coordinate, by $y(t)$ the chosen true joint label, by $s(t)$ its radial mark with $s(t)^2=X(t)y(t)$, and use $y_j=y(\tau_j)$, $x_j=X(\tau_j)$. Put
\[
 D=\{v:v^2\in S\},\quad Q(Y)=\sqrt{\tanh(\lambda Y)/Y},\quad
 R(v)=v Q(v^2).
\]
The value of $Q$ at 0 is $+\sqrt\lambda$. It is holomorphic in every slightly enlarged strip of half-width below $2a_0$. The map $R$ is a conformal isomorphism of $D$ onto the unit disk. Indeed it is odd, and the square relation gives both surjectivity and injectivity by the corresponding strip map.

On $[\tau_n,\tau_m]$ take
\[
 z=\Phi_m^{-1}(X),\qquad
 A_m(z)=1/\sqrt{z\Phi_m(z)},\qquad
 W=s A_m(z)/\sqrt m,\qquad W^2=y/(mz).
\]
The branch of $A_m$ is positive at 0. Let $z_*=z(\tau_n)$, $\zeta=z(\tau_m)$, choose either measurable $\eta_*^2=z_*$ initially, and continue $\eta^2=z$ along the path. Write
$v=\eta W$, so $v^2=y/m$. The initial $v_n=v(\tau_n)$ and terminal $v_m=v(\tau_m)$ use the same later scale $m$. There is no implied identification of the earlier and later conformal maps.

For any bounded continuous test $\phi$ on $\mathbb C$,
\[
  {\bf E}_*\left|
      {\bf E}_*[\phi(v_m)\mid\mathcal F]
            - \int_{\partial D}\phi\,d\omega^D_{v_n}
           \right|\longrightarrow0.                                      \tag{1}
\]
Use zero for the last term outside $|\Im(v_n^2)|\le b_0$ for any $a_0/L<b_0<a_0$. In particular
\[
       {\bf E}_*[R(v_m)\mid\mathcal F]=R(v_n)+o_{L^1}(1),                  \tag{2}
\]
where one cuts off $R(v_m)$ outside a slightly widened bank region. The odd moment on the right does **not** vanish in $L^1$. Whereas the terminal mark signs split equally conditional on fixed limiting angles and heights by NIB29-inverse, the history of an individual earlier high label biases the later sign.

## Proof of (1)

With probability one the lifted coordinates have valid continuations and terminal limits. For $y,s$ this is N213. For $z$ use the disk representation up to exit, with a nonzero radial contact almost surely and $X$ avoiding infinity and 0. In particular $A_m(z)$ continues to the correct value along this path since it is a square root of the reciprocal product of the two nonvanishing limiting factors. The first-level high contact lies outside $K_m$ almost surely, since it has $J=e^n$. Critical values of the incidence have zero hitting probability, as in N213.

Fix $a_0<b_1<b_2<2a_0$ and a smooth cutoff $\chi$ equal to one for $|\Im Y|\le b_1$ and zero at $|\Im Y|\ge b_2$. For integer $q\ge1$ and $\delta>0$ use
\[
           \chi(v^2)\, R(v)^q\,e^{-\delta v^4}.
\]
This is bounded and smooth, and harmonic except in the cutoff bands. On either inverse chart over $Y$ its Laplacian in $Y$ has size at most $C_{\delta,q}e^{-\delta|\Re Y|^2/2}$ in those bands. Near zero the test is holomorphic in $v$, so no artificial drift occurs at the square-root cut. Applying Itô and the absolute occupation bound of N213 §3, the conditional error in $L^1$ is bounded by a fixed constant times
\[
 \alpha_n^{-1}
 \int_{b_1\le|\Im Y|\le b_2}
         e^{-\delta|\Re Y|^2/2} F_m(mY)\,dA_Y=o(1).                     \tag{3}
\]
For fixed compact windows use NHJ27-lines. To see uniformity at infinity, the circular means of $F_m(mY)$ on $|Y|=\rho\ge R_0$ are $\le C\alpha_m$ for fixed large $R_0$ by the reciprocal formula and the cone tail of NHJ27-clocks at $R_0m$. The Gaussian bounds the rest uniformly since $\alpha_m/\alpha_n\to1$. Occupation counts each actual label once, with no assumption of a globally chosen square root on the punctured incidence. A local argument on a lifted path uses exactly the $Y$ clock in the cutoff bands and the estimate is independent of the sign. Localization is legitimate for a bounded test and integrable absolute drift.

The laws of $v_n,v_m$ are tight, with limiting supports the inverse images of the initial and terminal bank pairs, by N213. Consequently one can first pass to the limit and then let $\delta\downarrow0$, controlling the tails by tightness and the uniform bound of the tests for $0<\delta\le1$. This gives (2) and all the nonnegative integer powers with the same error, and by conjugation the conjugate powers. The cutoff at the initial height costs $o(1)$ since $b_0>a_0/L$.

The finite boundary arcs of $D$ are mapped by $R$ to the circle minus two points, corresponding to the ends at infinity. For compactly supported continuous $\phi$ the transported boundary data extend by zero at those points. Approximate them uniformly by trigonometric polynomials and use their Poisson extensions in (2) and its higher powers. At the actual terminals only the limit on the arcs is needed by tightness and subsequences. For general bounded continuous data cut off the tails. For the exit distribution, this truncation has arbitrarily small error uniformly on compact subsets of $D$ by the disk Poisson formula. The initial laws outside such compacts have arbitrarily small probability after the substrip restriction. This proves (1). The modulus of the right side in (2) has strictly positive limiting mean because $|R(v_n)|=|\tanh(\lambda y_n/m)|^{1/2}$ and the scaled initial banks stay away from zero.

## Actual unsquared phase

Write $f_{\sigma,m}$ for the two holomorphic normalized disk tests of NOR26-analytic, $\sigma=\pm1$, and put $Y=y_m/m$. On the good surviving high event $E$ choose $\sigma$ by $-\sigma\Im Y>0$ and the NDT28-phase rule. Use $\chi$ as above. Then
\[
 \begin{split}
 {\bf E}_*\big[
       -\mathbf1_E\,\eta_*\, f_{\sigma,m}(\zeta)
          e^{-i\sigma k\Re y_m/2}\ |Y|^{1/2}\chi(Y)Q(Y)
              \mid\mathcal F\big]=R(v_n)+o_{L^1}(1).                    \tag{4}
 \end{split}
\]
Here $E$ can use the good contacts with growing windows of NDT28-phase. By N213 the loss is $o(1)$ and the discarded terminal events have $\mathbb P_*$-mass $o(1)$ by domination by all high labels. In particular the multiplier in (4) probes the **unscaled**, dephased single-sign physical test and the radial mark.

To prove this, (1) of NIB29-inverse gives $-\log|z_*|=o(1)$ in probability on the chosen labels, using tightness away from zero of $y_n/m$. The bounded martingale $z$ up to $\tau_m$ has conditional mean square displacement $1-|z_*|^2$. Thus by the maximal inequality $z$ stays uniformly close to $z_*$ with probability tending to one, so $\eta(\tau_m)-\eta_*=o_P(1)$. No replacement of the whole excursion by a short physical path in $X$ is used.

On every fixed compact bank window choose a square root $\sqrt{x_m}$ and put $\sqrt{y_m}=s(\tau_m)/\sqrt{x_m}$. Use the compatible $\sqrt{t-x_m}=\sqrt t\sqrt{1-x_m/t}$ in the scattered profile continuation of NDT28-area, with $t$ running from 1 to $y_m$. The radial mark at $t=1$ is $\sqrt{x_m}$ and the root at 1 of $t$ is positive. One can realize either prescribed final root by one extra bounded turn. The even regular scattered part at this anchor is bounded, by NOR26-order. Therefore on the retained contacts
\[
 \begin{split}
 f_{\sigma,m}(\zeta)
  &=e^{-m}A_m(\zeta)\sqrt{x_m}\,
                 G_\sigma(1,x_m)+o(1)\\
  &=-\sqrt m W(\tau_m)\sqrt{1-x_m/y_m}
                    \exp(\sigma ik(y_m+x_m)/2-m)+o(1).
 \end{split}
\]
Indeed the odd part times $\sqrt{x_m}$ is the single-valued numerator of NOR26-analytic and $|A_m(\zeta)\sqrt{x_m}|=1$. The second equality uses the actual joint equation at $y_m$ and the flat-profile estimate for this continued weight. NDT28-phase yields $|y_m|^{1/2}\exp(-\sigma k\Im y_m/2-m)=1+o(1)$. Since $x_m=o(1)$, the product under (4) equals $R(v_m)+o_P(1)$ on these windows. It is bounded globally because $|Y|^{1/2}|Q(Y)|=|\tanh(\lambda Y)|^{1/2}$ where the cutoff is nonzero. Now (2) proves (4).

The nonzero conditional signal does not immediately violate an angular Fourier gap. The correcting phase $e^{-i\sigma k\Re y_m/2}$ in (4) depends on the actual terminal height and cancels the fast physical phase. The result does not bound it by a holomorphic unit disk test of admissible angular order. An arbitrary illumination would alter the displayed unsquared transfer by its own terms at $t=y_m$, so the conclusion has not been inferred from a mixed-wave shell.
