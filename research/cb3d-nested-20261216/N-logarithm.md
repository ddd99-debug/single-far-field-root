# N108. A radial logarithm that detects incoming illumination and its exact pressure term

This uses the physical axis and does not move the incidence. Use $t=\rho^2/2$ so the true volume is $2\pi\,dt\,dz$. In this note an axial field indexed by $t$ means the field at $\rho=\sqrt{2t}$. The Fourier transform in $z$ uses $\exp(-i\eta z)$ without constants. For $|\eta|\ne k$ put
\[
 \lambda=\eta^2-k^2-i0,\qquad
 \log\lambda=\log|\eta^2-k^2|-i\pi{\bf1}_{|\eta|<k}.
\]
For scale one in this coordinate define
\[
 L_\lambda f(t)=\int_0^\infty \frac{e^{-r}f(t)-f(t+r)}{r}\,dr
            +\tfrac12(\log(2t)-\log\lambda)f(t),\qquad t>0.             \tag{1}
\]
Changing the length units consistently leaves the combined expression unchanged. In (1) only larger radii enter the integral. The endpoint $t=0$ will be treated by a limit in the quadratic identity.

Let $f_D=U_D^0-p$ be the total extended by zero minus **precisely** the prescribed wave. To check purity, allow an additional smooth axial incident density $h$ in the experiment, with $I=p+\int_{S^2}h(\omega_z)e^{ik\omega\cdot x}\,d\omega$. Use the real material-outward normal and the actual complex conormal $q_D$ for this choice. Write $\ell$ for meridian arclength and define the measure $m_D$ by
\[
  \int b(y)\,m_D(dy,\eta)=\int_{\Gamma_D^{\rm mer}}
         b(\rho^2/2)e^{-i\eta z}\rho q_D\,d\ell .
\]
It need not have a bounded density in $y$.

Set $I_\lambda(t)=I_0(\sqrt{2\lambda t})$, $K_\lambda(t)=K_0(\sqrt{2\lambda t})$ on the stated branch, and put
\[
 D_\lambda(t,y)={\bf1}_{t<y}\,[I_\lambda(t)K_\lambda(y)-K_\lambda(t)I_\lambda(y)],
 \qquad J_\lambda(t,y)=L_\lambda D_\lambda(\cdot,y)(t).
\]
Then for $t>0$
\[
 L_\lambda\widehat f_D(t,\eta)=
   -\int_{y>t}J_\lambda(t,y)\,m_D(dy,\eta)
       + {\bf1}_{|\eta|<k}\frac{2\pi^3i}{k}
        h(\eta/k) H_0^{(2)}\bigl(\sqrt{k^2-\eta^2}\sqrt{2t}\bigr).       \tag{2}
\]
Thus the absence of an incoming correction is detected by the **individual** expression on any exterior cylinder at every interior propagating frequency. The test concerns the specified class of experiments and does not claim to detect a change of the singular incident coefficient by an interior band of frequencies.

### Proof of the operator formula

The cylindrical Fourier equation for the scattered part is
\[
   [-2\partial_t(t\partial_t)+\lambda]\ \widehat{(-S_D^+q_D)}
                   =-m_D(\cdot,\eta).
\]
The Green function regular on the free axis and outgoing at the positive end is $I_\lambda(\min(t,y))K_\lambda(\max(t,y))$. The normalization follows from $I K'-I'K=-1/(2t)$, by the equation and $I(0)=1$, $K(t)=-\tfrac12\log t+O(1)$ at zero. One may first take the decaying kernel at $k+i\epsilon$ with the source frozen, solve the ordinary equation with these endpoint conditions, and take its limit on compact frequency intervals away from the thresholds. In fact the free potentials converge in distributions by domination by the Newton kernel on the fixed compact source. The transformed Green kernels converge locally for $t>0$ by the displayed formula. The source on the meridian has no point mass on the free axis. This derives the real-frequency prescription including the evanescent modes. The outgoing and incoming limits of $K_0$ at negative $\lambda$ are nonzero multiples of the two respective Hankel functions, by their radial asymptotics.

The essential identity is $L_\lambda K_\lambda=0$. For $\lambda>0$ start with the convergent integral
\[
 K_\lambda(t)=\tfrac12\int_0^\infty
         \exp(-t v-\lambda/(2v))\,\frac{dv}{v}.
\]
For the exponential $e^{-tv}$ the integral in (1) multiplies by $\log v$, by differentiation in $v$ or the elementary exponential integral difference. Integration with this weight is absolute, since the inner absolute difference integrates to $|\log v|$. The involution $v\mapsto\lambda/(2tv)$ shows that the average of $\log v$ and its reflected value is $\tfrac12(\log\lambda-\log(2t))$. This proves the identity. Analytic continuation in the cut $\lambda$ plane and the limit to either bank are justified by the asymptotic $K_0(w)=O(|w|^{-1/2}e^{-\Re w})$ in $|\arg w|\le\pi/2$ for large $|w|$, locally away from threshold. The factor $1/r$ at infinity in (1) is sufficient even on the open propagating band. Near $r=0$ use the smooth derivative. The two logarithms have difference $-2\pi i$ at the cut, so on the incoming $H_0^{(2)}$ the prescribed outgoing operator has eigenvalue $i\pi$.

Subtract $I_\lambda(y)K_\lambda(t)$ from the Green kernel for every $t$. The remainder is exactly $D_\lambda$. It is continuous at $t=y$ with a bounded one-sided derivative on positive compact $t$ intervals, uniformly for bounded source radii there or above. Below $t$ it makes no contribution. Formula (1) therefore passes through the measure integral, and $J_\lambda=0$ for $t\ge y$. Finally azimuthal integration of the extra incident term and Fourier transformation in $z$ give $4\pi^2 h(\eta/k)J_0(\sqrt{k^2-\eta^2}\sqrt{2t})/k$ on the open band and zero outside it. The decomposition $2J_0=H_0^{(1)}+H_0^{(2)}$ proves (2). A nonzero smooth belt such as R998 is detected because $H_0^{(2)}$ is nonvanishing on the positive real ray by the real Bessel Wronskian.

### An exact positive test on every outer part of the shell

Let $W=U_A^0-U_B^0$ at an actual match, including in the mixed countertest, and let $T_A=\max_{\bar A}\rho^2/2$ and $T_B=\max_{\bar B}\rho^2/2$. For $0\le T<T_B$ and $|\eta|<k$ define $g(t)={\bf1}_{t>T}\widehat W(t,\eta)$ extended by zero to the full $t$ line. Write $\mathcal F g(\xi)=\int e^{-i\xi t}g(t)\,dt$. Then
\[
 \Im\int_T^\infty \overline{\widehat W(t,\eta)}
       \int_{y>t}J_\lambda(t,y)(m_B-m_A)(dy,\eta)\,dt
     =\pi\int_{\xi<0}|\mathcal F g(\xi)|^2\,\frac{d\xi}{2\pi}.            \tag{3}
\]
If $T\ge T_A$ the inner pressure is entirely absent on the left. The right side is strictly positive for every $\eta$ in the open band apart from a locally finite set (depending on $T$). Moreover, every nonzero fixed linear combination in a genuine shell eigenspace has strict positivity at almost every frequency, replacing $m_D$ by its own conormals. There is a uniform positive lower bound after integration over any fixed nonempty open subinterval on the unit sphere of that fixed finite-dimensional eigenspace.

To prove this, the inner integral is $L_\lambda\widehat W$ by subtraction in (2). For a bare axial shell eigenfunction the same follows by applying the Green formula to its compact zero extension, with no separate physical experiments needed. For $t>T$ the integral in (1) is unchanged by taking $g$. The first term as a whole-line operator has multiplier $\log(-i\xi+0)=\log|\xi|-i\pi\operatorname{sgn}(\xi)/2$. This can be seen by inserting $e^{-\epsilon r}$ on the translate and letting $\epsilon$ decrease to zero. The cutoff function $g$ is bounded, compactly supported and of bounded variation. In fact each original field extended by zero is Lipschitz on compact sets, and the worst radial derivative in the $t$ variable is $O(t^{-1/2})$. Thus $|\mathcal F g|\le C/(1+|\xi|)$ and the logarithm is integrable in the squared pairing, uniformly for the regularization. On the physical line one may pass in the pairing by dominated convergence, using the $O(\sqrt r)$ transverse modulus for positive $t>T$ and compact support in the integral involving a translate. The term $\log(2t)$ is locally integrable up to the axis and real. The imaginary part in the open band is consequently the multiplier $\pi(1-\operatorname{sgn}\xi)/2$. This proves (3). In the evanescent region the corresponding multiplier is $-\pi\operatorname{sgn}\xi/2$, with no single sign.

If the right side is zero, the entire Fourier transform of the compact function $g$ vanishes, so $g=0$. The open region with $t>T$ intersects the shell in an open set. The nonzero eigenfunction is nonzero somewhere there by unique continuation in the connected shell. Evaluate at a fixed such radius, where its entire vertical transform cannot vanish identically. The exceptional set lies among the isolated zeros of that entire function, since the transform is continuous in $t$. The fixed-band lower bound follows by continuity and finite-dimensional compactness.

### Limit of the test

The same incoming term occurs on the two banks of (2), so it cancels exactly in (3). Even on an open interval of radii above $T_A$ where only the outer charge occurs, (3) is consistent with every shell mode. The quantity in (2) for just the outer body retains the incoming correction and may not be replaced by its compact restriction. In particular the logarithmic integral uses all larger radii on a horizontal ray. Setting the exterior part equal to zero while keeping only a pressure on the cut is not valid. The unresolved issue is whether the individual pure choice in (2) is compatible with the two actual zero traces.