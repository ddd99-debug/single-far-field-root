# NSP49-03. A uniform mean defect budget at nondegenerate limits

Use NSP49-01 on one fixed finite diagram with all chart and term choices fixed. Fix $R_0>0$ and $\eta>0$ and retain only limits satisfying
\[
                 \sup_{d(v,i)\le R_0}|H(v)-H(i)|\ \ge\eta .          \tag{1}
\]
Then there exist $s>0$ and $C<\infty$, independent of the particular retained limit, such that in the disk normalization of NSP49-02
\[
 \sup_{0<r<1}\int_{\partial\mathbb D}
          \left(\frac{1-|f(r\xi)|^2}{1-r^2}\right)^s dm(\xi)
              +\int_{\partial\mathbb D}|f'(\xi)|^s dm(\xi)\le C .    \tag{2}
\]
Here $m$ is normalized length and $f'(\xi)$ is the angular derivative. Moreover for ordinary disk Brownian motion starting at $0$ in hyperbolic time $T$,
\[
          \mathbf E_0\int_0^\infty (1-\rho_f(Z_T)^2)\,dT\le C ,
       \qquad \rho_f=(1-|Z|^2)|f'|/(1-|f|^2).                        \tag{3}
\]
This is a **whole future** estimate for each nondegenerate limit law. It will only be used for fixed horizons before passing to the limit on the original true motion.

## 1. Uniform cutoff estimates

Choose $R=R_0+3$ in NSP49-01 (4). When $|f(z)|\le1/2$ the ball of that radius about $f(z)$ contains the disk about $0$ of hyperbolic radius $R_0$ in the output chart. Thus by (1) and (4),
\[
       1_{\{|f|\le1/2\}}\,|f'(z)|
                    \le C_R\eta^{-1}\sum_i|P_i'(z)|,               \tag{4}
\]
using Schwarz–Pick. The oscillation constant of NSP49-01 is uniform over the retained limits; in particular the displacement comparison uses only fixed $R$ and finitely many slots. Importantly (4) controls the **interior** part where a harmonic logarithm of $f$ would have poles.

Take $M\ge2$ and the cutoff $\chi=\prod\chi_0(P_i/M)$ as in NSP49-02, with $\chi_0=1$ on $|v|\le1$, zero on $|v|\ge2$. By the area estimate there, with scaled derivatives,
\[
              \int|\nabla\chi|^2+\int|\Delta\chi|\le C_1
\]
independent of $M$ and the limit. Let $g=\Gamma(f)$, where $\Gamma$ is a bounded nonnegative smooth function equal to $-\log|v|$ for $|v|\ge1/2$, positive throughout the open disk, chosen so that $\Gamma(v)\ge c(1-|v|^2)$. Now
\[
          \int_{\operatorname{supp}\chi}|\Delta g|\le C_2 M^2
\]
by (4) and the univalence area bound $\int_{\{|P_i|\le2M\}}|P_i'|^2\le4\pi M^2$. Constants here and below may depend on the fixed $\eta,R_0$, the number of slots and the bound in NSP49-01.

For each particular limit, $g\to0$ uniformly on this support toward the circle by NSP49-02 §1. Test with $\chi^2(g-t)_+$ as in that note, now retaining the Laplacian term bounded by $C_2\|\Gamma\|_\infty M^2$. By Cauchy–Schwarz and $t\downarrow0$,
\[
                 \int \chi^2|\nabla g|^2\le C_3 M^2,
             \qquad \int |\Delta(\chi^2g)|\le C_4 M^2 .
\]
Apply the circular mean estimate to the nonnegative function $\chi^2g$ with uniform limit zero at the circle. This proves for $r>1/2$
\[
       \int_{\{\max_i|P_i(r\xi)|\le M\}}
                  \frac{1-|f(r\xi)|^2}{1-r^2}\,dm(\xi)
                           \le C_5 M^2 .                            \tag{5}
\]
The reasoning does not assume that the radius of escape toward $|f|=1$ in NSP49-02 is uniform across limits.

## 2. An angular tail bound

The $P_i$ are univalent with $P_i(0)=0$ and $|P_i'(0)|=2$. The probability on any centered source circle of $|P_i(r\xi)|>M$ is at most $C M^{-\beta}$ for some absolute $\beta>0$. Indeed in planar Brownian time the image path to that circle must reach physical radius $M$ while avoiding the complement of $P_i(\mathbb D)$. That complement in the sphere is connected, contains infinity and meets the closed disk of radius $2$ by Schwarz's lemma applied to the inverse on any contained centered disk. A surrounding Brownian loop in each successive disjoint geometric annulus would meet this continuum. The uniform loop probability and the strong Markov bound prove the power estimate, as in NCC48-05 §1. No uniform angular smoothness is involved.

For $t$ large use $M=t^{1/(2+\beta)}$ in (5) and add the exceptional probability just bounded. The probability of quotient larger than $t$ is at most $C\,t^{-\beta/(2+\beta)}$. For $r\le1/2$ use the trivial bound. Integrate the tail to obtain the first assertion in (2) for any $0<s<\beta/(2+\beta)$, and apply Fatou using NSP49-02 for the second assertion.

## 3. The defect

Put $V(z)=\log((1-|f(z)|^2)/(1-|z|^2))$. By $f(0)=0$ and Schwarz's lemma $V\ge0$, and direct differentiation gives
\[
                 \Delta V=\frac{4(1-\rho_f^2)}{(1-|z|^2)^2}.
\]
The hyperbolic clock is $4\,dt_{\rm Brownian}/(1-|z|^2)^2$, in agreement with the half-plane convention of NPR47-08. Stop at the first reach of $|z|=r$. Itô and $V(0)=0$ give the defect expectation up to this time equal to twice the circular mean of $V$. This is bounded uniformly by (2) and Jensen. Increase $r$ to one and apply monotone convergence, proving (3).

All statements above concern actual nondegenerate scale limits, using the whole-base comparison. The size restriction (1) cannot be discarded in the proof of (4).
