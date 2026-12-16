# NOP54-5. The ordinary complex response recovers the actual signed radii of both walls

Work with the same one-sheet normalization as NOP54-4, using $x=z+i\rho$, $y=z-i\rho$ and $\psi$ of N287. Let
\[
            \rho_L=\max_{x\in L}|\Im x|,
            \qquad \rho_i=\max_{\text{rim }i}|\rho|,\quad i=A,B .
\]
We have $\rho_L<\rho_A<\rho_B$ since the entire omitted continuum is strictly inside the signed inner body by N301 and the two complete bodies are strictly nested. Select any of the regular points of NOP54-4 on either real oval with $\rho_0=|\Im\psi(X_0)|>\rho_L$. In particular these recover radii arbitrarily close to either maximum. Use $H$ of NOP54-3, with the canonical power $H^\epsilon$, and write $\psi^*(\xi)$ for the a.e. finite angular value of the physical chart. Put $N=j^4$, $j$ positive integral, and use $L_N,q$ of NOP54-4. Define
\[
\begin{split}
 B_{j,\epsilon}
   =\int_M &(H^*(\xi)H(b(\xi)))^\epsilon\,L_{j^4}(\xi,b(\xi))\\
       &\cdot\cos\!\left(\frac{jk}{2}
                         [\psi^*(\xi)-\psi(b(\xi))]\right)\,d\ell(\xi),
                                                        \quad \epsilon>0.
\end{split}                                                        \tag{1}
\]
The powers of the two $H$ factors are taken separately. These integrals are absolutely convergent. Then
\[
    \lim_{j\to\infty} j^2 e^{-jk\rho_0} B_{j,\epsilon}
        =\frac{|H(X_0)|^{2\epsilon}}{2\sqrt{\pi q}} .               \tag{2}
\]
The equality is uniform in $0<\epsilon\le1$ in the sense of a common $o(1)$ error on the right. There is also a canonical limit of the **whole complex integral** as $\epsilon\downarrow0$ at fixed $j$, independent of the particular weight of NOP54-3. It satisfies (2) with the numerator on the right replaced by one. This is not a claim of absolute convergence at $\epsilon=0$.

On the true ordinary marks the test cosine in (1) equals the following expression in the actual two profile values:
\[
 \frac12\sum_{\sigma=\pm1} e^{-\sigma i j k x}
       \big(\epsilon_\sigma W_\sigma(x,y)-S_\sigma(x,y)\big)^j,
        \qquad x=\psi^*(\xi),\quad y=\psi(b(\xi)).                  \tag{3}
\]
Here $W_\sigma$ is the physical unweighted cosine with its actual local determination, and the sign $\epsilon_\sigma$ is chosen so that on that lift $\epsilon_\sigma W_\sigma=e^{\sigma i k(x+y)/2}+S_\sigma$ as in NNT42 after the coordinate change. $S_\sigma$ is the corresponding entire sine contribution. The terminal evaluation is through the actual ordinary graph. No interpretation of an unweighted cosine beyond the angular end is used. In particular this tests the fixed unit plane. A mixture with additional growing incident terms would not give (3) with the same $S_\sigma$ and pure exponential.

## Proof

Apply NOP54-4 (2) with the symmetric holomorphic test on each compact cut
\[
 K(X,Y)=H(X)^\epsilon H(Y)^\epsilon L_{j^4}(X,Y)
                  \cos\!\left(\frac{jk}{2}[\psi(X)-\psi(Y)]\right).
\]
There is no pole at a point of the truncated normalization. For each fixed $j,\epsilon>0$ the angular limit on the left is bounded and attained in every finite $L^p$. Indeed $|\psi(X)|$ is bounded on the collar. If $Y$ is small, the pole bound (7) in NOP54-3 controls the frequency exponential and the Laurent powers by the first weight factor alone. The same Laurent estimate used there for $|\xi|=1$ applies with a fixed additional constant depending on $j$ on a thin input collar. The values $H(Y)$ are bounded. For interior outputs one has radial convergence to (1) by the actual list and ordinary limits, or NOP54-3 (9) with compact localization followed by exhaustion.

For a joint output $\eta$, one must still justify the boundary value in the second slot. Use NLT43-5 for bounded Poisson tests of $Y$. For clarity, one can instead take the actual input Brownian motion through the collar, stopped at either boundary, with the finite active list. Every label is a Brownian motion on its own clock, so on a circle arrival the limit of the bounded $H(Y)^\epsilon$ is its a.e. prescribed value. The physical $\psi(Y)$ on this terminal portion has the same property by boundedness near the outer circle, completing the earlier segment from an ordinary restart. A circle arrival has no contribution from any prescribed length-zero set of angles, by ordinary marginal completion. The finite symmetric sum of the test on the active collar is bounded holomorphic there by the pole control. Thus it has its angular limits a.e., and those limits agree with the ordinary Brownian values by bounded harmonic representation. The terminal lists in NLT43-1,5 count all such outputs with multiplicity. This proves the angular evaluation, even without any common arc across the ideal endpoints. In particular the joint integral in the resulting identity is bounded by
\[
                                  C d\,e^{jk\rho_L}                \tag{4}
\]
uniformly in $0<\epsilon\le1$. Both physical positions there lie in $L$, the filter is bounded on the whole torus, and the weight has modulus at most one. Formula (3) follows by (1) of NNT42 on the continued graph and NLT43-4's ordinary profile limit; the integer power eliminates no unspecified arrivals.

On the compact ties the cosine is at most $\exp(C'j)$ in modulus. The uniform exponentially small filter error at $N=j^4$ therefore contributes $o(1)$ even before rescaling. On the selected arcs $Y=\bar X$ and we have the real nonnegative integrand
\[
                 |H(X)|^{2\epsilon}
                       \cosh(jk\Im\psi(X))\,\cos^{2q j^4}(\theta/2),
              \qquad \theta=\arg(\tau/\tau_0)
\]
on the first arc and the exchanged expression on the second. Here $d\nu$ is $d\theta$ on the first. In the scaled variable $v=j^2\theta$, the bump tends to $\exp(-qv^2/4)$. The absolute ordinate varies by $O(|\theta|)$, since the chosen projection to the ratio is regular. After multiplying by $e^{-jk\rho_0}$ the product of the bump and the hyperbolic cosine is dominated by $C\exp(-c v^2+C|v|/j)$ on this arc and tends to $\frac12\exp(-qv^2/4)$. These estimates are uniform in the weight exponent since $H$ is nonvanishing and smooth near the two compact arcs. The two arc contributions with factor $1/(4\pi)$ in the contour formula give (2), and (4) is negligible because $\rho_0>\rho_L$.

At fixed $j$ the contour integral over ties converges to its value without the weight as $\epsilon\downarrow0$. So does the whole joint integral by (4) and the ordinary angular limits, as $H^*$ has a finite logarithm a.e. (use the analytic log with $L^2$ boundary data). The difference is exactly (1). This proves the unweighted limit with the specified interpretation.

## Scope

This extends the real two-rim calibration to a local one on either physical oval, regardless of the number of extra ties. It gives a prescribed rate and leading coefficient for a genuine complex ordinary response. It cannot be made into an upper bound by using (4) also on $M$: there $|b|<1$ and the filter has powers of order $j^4$. The compact-source growth of an individual uncontinued exterior entry is not a uniform bound on its value at the unknown singular input. Formula (3) by itself is no exclusion.
