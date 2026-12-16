# NWC33-09. The precise distributional extension supplied by bounded characteristic moments

Use NWC33-06 notation and let
\[
 E_*=\{\phi\in E_k:D_\infty(\phi):=\sup_M D_M(\phi)<\infty\}.
\]
This is a subspace defined on the actual full shell eigenspace, with no assumption of extendibility. In the formulas below take coordinates at the center of the radial calculation inside $A$ and absorb the known incident phase at the origin by a constant normalization.

A mode belongs to $E_*$ **if and only if** it is the restriction of a total solution on $G_A$ with an entire incident field
\[
      H\mu(x)=\langle\mu(\theta), e^{ik\theta\cdot x}\rangle_{\rm dist},
      \qquad (\theta-d)\mu\in L^2(S^2;\mathbb C^3)                    \tag{1}
\]
and an ordinary outgoing scattered field. Distribution pairing in (1) is bilinear. The incidence and continuation are unique. This statement about an auxiliary distribution is not an assertion that the actual physical problem permits any such additional input.

To prove it, first recall that a formal spherical series defines a functional on finite harmonic sums. For $b^-$ in NWC33-06 each component of $(\omega+d)b^-$ has square summable coefficients. Denote this $L^2$ vector by $G$. Off $-d$ it is parallel to $\omega+d$, as follows by multiplying the formal coefficients and using density of the polynomials in $L^2$. For any polynomial $P$ on the sphere, one has
\[
 b^-(P)= b^-(1)P(-d)
     +\int_{S^2} G(\omega)\cdot(\omega+d)
             \frac{P(\omega)-P(-d)}{|\omega+d|^2}\,d\omega.             \tag{2}
\]
Indeed $P-P(-d)$ is a polynomial combination of the components of $\omega+d$. Pairing with $G$ and using parallelism gives (2). Its right side extends continuously to $C^1$. Thus take $\mu$ to be the reflection of $b^-$ times $k/(2\pi i)$; it satisfies (1). The same argument applies to $b^+$ with the opposite pole. For the mode use the globally defined free field
\[
                         U_*=H\mu+G_k^+*F_\phi ,
\]
where $F_\phi$ is the compact shell source of NWC33-05. At each fixed spherical harmonic the Herglotz part has incoming coefficient $b^-$. This follows by testing the plane expansion on a fixed harmonic before pairing with the distribution; the spherical integral in the direction variable is a scalar radial factor times the same finite harmonic, so the asymptotics are valid under the distribution pairing. As in NWC33-06 the radial difference from the formal solution is regular at the origin, homogeneous and outgoing at each harmonic. It is zero. Hence $U_*=0$ near the center and $U_*=\zeta\phi$ in $B$ by uniqueness on the connected body. Glue $U_*$ on the exterior of $B$ to $\phi$ in the shell across the collar where $\zeta=1$. The resulting solution on $G_A$ has the claimed incidence and radiation. Conversely any continuation of type (1) supplies the same formal coefficients by NWC33-05; its scattered amplitude is smooth, proving the other direction. Uniqueness follows from Cauchy continuation, outgoing uniqueness for the entire difference and injectivity of the distributional Fourier transform.

In particular, for a fixed continuous angular matrix $M$ as in NWC33-08,
\[
 \mathcal L_M(\phi)=k^2\sum_{\sigma=\pm}
       \int [(\sigma\omega-d)b^\sigma]^*
                M(\omega)[(\sigma\omega-d)b^\sigma]\,d\omega            \tag{3}
\]
is positive definite on $E_*$ by NWC33-06. It is $L_M(\eta)$ for an actual amended unit-plane match. It is the limiting gradient energy per radius for $D U_\phi=(\nabla-ikd)U_\phi$, with $U_\phi$ the continuation. More precisely, on $aT<r<bT$ the energy divided by $T$ tends to $(b-a)\mathcal L_M(\phi)$ for fixed $0\le a<b$, extending the total by zero on $A$. Indeed the Herglotz derivative is an ordinary $L^2$ Herglotz wave with density $ik(\theta-d)\mu$, and the scattered derivative is outgoing. For smooth densities the assertion follows by the two-sign expansion and averaging the cross term. For arbitrary such vector densities approximate in $L^2$ and use the ball bound of NWC33-02. All these estimates are uniform on bounded sets of the finite-dimensional space $E_*$.

## Macroscopic mean

Fix a real smooth compactly supported function $\chi$ in the open unit ball with integral one, and define
\[
 c_T(\phi)=\int\chi(y)e^{-ikT d\cdot y}H\mu(Ty)\,dy .
\]
For fixed $\phi\in E_*$,
\[
 c_T(\phi)=o(\sqrt{\log T}),\qquad
 e^{-ikT d\cdot y}U_\phi^0(Ty)-c_T(\phi)\to0
                          \quad\text{in }L^2_{\rm loc}(dy).             \tag{4}
\]
The gradients in (4) are bounded in local $L^2$ and converge weakly to zero. These assertions are uniform on bounded subsets of $E_*$. In particular no assertion that $c_T$ has a finite limit is used. When $\mu=c\delta_d+\eta$ with $\eta\in L^2$, it tends to $c$ by the ball estimate.

For the first bound use (2) at the reflected pole applied to the Fourier transform of $\chi$ at $kT(d-\theta)$. Its difference from its value at $d$ is bounded by $C\min(T|\theta-d|,1)$. The resulting $L^2$ factor in Cauchy–Schwarz is $O(\sqrt{\log T})$. On $|\theta-d|<\varepsilon$ its coefficient can be made arbitrarily small by the $L^2$ norm of $(\theta-d)\mu$, and outside that neighborhood the bound is independent of $T$. The gradient bound follows from (3). The scattered field contributes zero to the limiting local mean difference by ordinary $1/r$ decay; inside the shrinking scaled material the bounded discrepancy does also. The gradients tend weakly to zero: for smooth vector Herglotz amplitudes the scaled derivatives have just the two oscillations $e^{ikT(\pm|y|-d\cdot y)}$ with locally integrable amplitudes off zero, tending weakly to zero by nonstationarity a.e. The same holds for the outgoing part. Approximation in $L^2$ of the vector densities and the bounded gradient norm give the general statement. The local Poincaré inequality using the fixed smooth mean and Rellich compactness now give the strong conclusion on all fixed balls. Finite dimensionality supplies the uniform versions.
