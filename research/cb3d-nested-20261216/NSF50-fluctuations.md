# NSF50-4. Nonvanishing real conductivity fluctuations on every scaled interval

Use NSF50-1 to NSF50-3 with the same physical walls. Let $X(\lambda)=F_\lambda-F_B$ be an $L^2(S^2)$-valued function and $X_0=F_0-F_B$. Its real values are given by the actual outgoing transmission tests except at the two discarded individual points $0,-1$. The limits for any fixed finite $a<b$ are
\[
 \begin{split}
 \fint_{a\varepsilon}^{b\varepsilon} X(t)\,dt&\longrightarrow X_0
                    &&\text{in angular }L^2,\\
 \fint_{a\varepsilon}^{b\varepsilon}\|X(t)\|^2\,dt
                &\longrightarrow \|X_0\|^2+\mathcal A/c_0,\\
 \fint_{a\varepsilon}^{b\varepsilon}\|F_t-F_0\|^2\,dt
                &\longrightarrow \mathcal A/c_0>0.                  \tag{1}
 \end{split}
\]
In particular (1) includes intervals lying strictly on the positive real side. A strong real-frequency-parameter limit at the zero-conductivity end is impossible on either side. The parameter is the shell conductivity with the physical frequency held fixed.

For $\Im z<0$ let $\mathcal P_z(t)=|\Im z|/(\pi|t-z|^2)$. Formulae (4),(5) of NSF50-1 give
\[
 \int\mathcal P_z(t)\|X(t)\|^2\,dt
   = \Im m(z)/c_0
   =\|X(z)\|^2+|\Im z|\,\|W_z\|_V^2/c_0.                             \tag{2}
\]
Also $\int\mathcal P_z(t)X(t)\,dt=X(z)$. Indeed (2) gives a harmonic majorant of $\|X\|^2$. Pull back to the unit disk with center mapping to $z$. The analytic vector power series has square-summable coefficients by Parseval. Its radial values converge in $L^2$ on the circle and the boundary function there is the ordinary real-line continuation off the exceptional points. Taking its mean gives the stated identity. Thus the variance formula implicit in (2) uses the complete response, not a cutoff of narrow resonances.

For a scaled parameter $\varepsilon z$ the limits
\[
 X(\varepsilon z)\to X_0,\qquad
 \Im m(\varepsilon z)\to c_0\|X_0\|^2+\mathcal A
\]
hold at every $z$ in the lower half-plane. First use (1),(3) of NSF50-3 on the negative imaginary axis, where $m$ itself has limit $\langle h,g_0\rangle$. Harnack's inequality and (2) give local uniform bounds on the scaled analytic vectors, and the analytic scalar $m$ is locally bounded as well by its half-plane mapping and its value at $-i\varepsilon$. Analytic continuation of the limits in norm follows by the scalar normal family principle. For the vector assertion, if a subsequence failed to converge at a fixed $z$, apply unit norm linear functionals, allowed to vary on that subsequence, detecting the error there. The resulting bounded analytic scalar differences tend to zero on the negative imaginary axis, a contradiction.

For completeness change variables in (2) and its first-moment counterpart. On the compactified real line with probability measure $\mathcal P_{-i}(t)dt$, the continuous functions $\mathcal P_z/\mathcal P_{-i}$ span a dense subspace of continuous functions. These are Poisson kernels on the unit circle after the Cayley map, and integrating their angular translates at a fixed radius in $(0,1)$ against the individual Fourier modes recovers nonzero multiples of all trigonometric polynomials. The two scaled means thus converge against every continuous function to the corresponding constants above by the bounded masses and Cauchy-Schwarz. For squared norms this is convergence of finite positive measures with diffuse limit, so it also holds on every finite interval, and for the vector means one can approximate the indicator in $L^2(\mathcal P_{-i}dt)$ by continuity. On the finite interval remove the smooth positive base weight, giving (1).

If a pure match exists, write $\Pi$ for the orthogonal projection onto $\mathbb C F_B$. It is well defined by the nonzero unit incident trace. In the exact slope formula (6) of NSF50-1 the projection loses a strictly positive part. More quantitatively, on every scaled interval the unprojected contribution minus the projected one has lower limit after division by its length at least
\[
              \frac{c_0}{\pi}\|(I-\Pi)X_0\|^2>0 .
\]
This follows from Jensen's inequality, the uniform convergence of $(1-t)^{-2}$ to one there and the noncollinearity in NSF50-3. The slope has a nonzero contribution from these intervals but the unscaled contribution tends to zero. This loss is compatible with a positive total slope.
