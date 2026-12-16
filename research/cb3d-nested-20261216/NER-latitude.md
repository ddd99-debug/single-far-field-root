# NER-3. Quantitative cost of pinning a latitude independently of the angular target

In the $\lambda=0$ R970 family keep $M>0$ fixed and the continuous reference family $g_f$ built by the finite partition of unity from smooth densities. In particular its zonal functions of $\mu=\theta\cdot d$ have uniform $C^m[-1,1]$ bounds for each fixed $m$. Select a fixed $-1<\mu_0<1$. Suppose
\[
 \|h-g_f\|_{L^2(S^2)}\le\epsilon,\qquad |h(\mu_0)-g_f(\mu_0)|\ge\eta>0 .
\]
The independent latitude value $\zeta_0$ in R970 may be chosen this way by taking its modulus greater than the compact range of target values plus one and avoiding the finitely many forbidden lines. Then for small $\epsilon$, with constants uniform in the reference parameter,
\[
 \int_{\Omega} (|\nabla U|^2-k^2 |U|^2)
       \ \ge\ \exp\!\big(c\epsilon^{-2}\log(1/\epsilon)\big),          \tag{3}
\]
where $\Omega$ is the actual shell between the regular quadrature walls. No assumption is made on the cardinality of the separate latitude observations. This lower bound concerns the full near field even if the interior source representation is replaced.

Indeed, by the compact family and the uniform clearances, take a finite collection of intermediate surfaces as in NER-2, choosing one for each parameter with a fixed-size neighborhood in the shell. On it the outgoing Cauchy data are bounded by $C(1+\|U\|_{H^1(\Omega)})$ by interior estimates. In the surface representation of $F=iM h$ truncate the exponential through degree $L-1$. The normal derivative adds at most one power of $\theta$. Averaging the polynomial over axial rotations gives a polynomial $P$ in $\mu$ of degree at most $L$, since transverse even powers reduce to powers of $1-\mu^2$ and odd averages vanish. Taylor's bound on a fixed spatial compact gives
\[
 \|h-P\|_\infty\le C(1+\|U\|_{H^1}) (C/L)^L=:T.
\]
There is also a degree-$L$ polynomial $Q$ with $\|Q-g_f\|_\infty\le C L^{-3}$. For example expand the smooth even function $g_f(\cos v)$ on the circle by Fourier series, integrate four times by parts, and use $\cos(jv)$ as a polynomial of $\cos v$.

For every polynomial $R$ of degree at most $L$ one has
\[
 |R(\mu_0)|\le C_{\mu_0}\sqrt{L+1}\,\|R\|_{L^2[-1,1]} .
\]
In fact the ordinary Legendre polynomial of degree $j\ge1$ at $\mu_0$ has size at most $C_{\mu_0} j^{-1/2}$. Use its integral as the average over $0\le v\le\pi$ of $(\mu_0+i\sqrt{1-\mu_0^2}\cos v)^j$. This formula follows by summing the geometric series under the integral for small parameter $t$ and integrating the reciprocal of a linear function of $\cos v$ by the half-angle substitution, giving $(1-2\mu_0t+t^2)^{-1/2}$. The absolute value of the integrand is at most $\exp[-j(1-\mu_0^2)\sin^2 v/2]$, proving the bound. Thus the orthonormal Legendre functions are uniformly bounded at this point, and Cauchy–Schwarz gives the polynomial estimate.

Apply it to $P-Q$. Absorbing the fixed angular measure conversion,
\[
 \eta\le C\sqrt{L+1}(\epsilon+L^{-3}+T).
\]
Take $L=\lfloor c_0\epsilon^{-2}\rfloor$ with fixed $c_0>0$ sufficiently small. Then $T\ge c_1 L^{-1/2}$, and the Taylor estimate gives $\log(1+\|U\|_{H^1})\ge c_2\epsilon^{-2}\log(1/\epsilon)$. The uniform estimate in NER-2, with bounded $F$, yields (3) after shrinking the constant.

For a fixed endpoint discrepancy at $\mu_0=1$ or $-1$, the elementary Legendre evaluation gives $L+1$ in place of $\sqrt{L+1}$. The same proof yields exponent $c\epsilon^{-1}\log(1/\epsilon)$. In particular this applies to the proper-band pin with optical normalization in NER-2. Neither argument applies when the prescribed latitude values converge compatibly to the angular target. Neither precludes a pure match on an unrelated geometry.
