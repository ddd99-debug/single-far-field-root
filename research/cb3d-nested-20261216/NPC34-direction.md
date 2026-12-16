# NPC34-04. A single parabolic derivative selects the actual incident mode from an arbitrary all-time silent state

Let $H=-\Delta_{\rm Dir}$ on $G_A$, $\Gamma$ the trace at the full internal $\partial B$ and $S(t)=\sin(t\sqrt H)/\sqrt H$. Fix a center $o$ in the actual interior of $A$, not necessarily on the symmetry axis. Use $r=|X-o|,\ \omega=(X-o)/r,\ c=d\cdot\omega$ and put
\[
           J_o u=(d+\omega)\cdot(\nabla-ik d)u .
\]
In parabolic coordinates based there, $J_o u=2(1+c)p\partial_x(\bar p u)$, with $x=r+d\cdot(X-o)$ as in NPC34-01. This smooth directional operator has no singularity on the negative axis. It does not impose azimuthal symmetry around the focus.

**Claim.** Suppose $u\in L^2_{\rm loc}(\overline{G_A})$ and
\[
       \Gamma S(t)u=0\quad\text{for all } t,\qquad
       J_o u\in L^2(r>R)                                               \tag{1}
\]
for some $R$ enclosing the bodies. The wave is understood locally by finite propagation, using initial displacement zero and velocity $u$. Then $u$ is zero, or a constant multiple of the actual total $U_A^+(p)$ for the prescribed plane, and the latter total vanishes on $\partial B$. Conversely every such multiple of a matched total satisfies (1).

There is no assumption of polynomial growth, Helmholtz stationarity, incoming distributional structure, a controlled transverse derivative, or a priori symmetry of $u$. The result even holds with $o$ in a toroidal material off the axis. The key is that the observation is for all times, not just for one harmonic mode.

## 1. Frequency and angular bookkeeping without a growth hypothesis

By the first condition in (1), $S(t)u$ restricted to $\Omega$ is the Dirichlet solution there at both walls with its own initial velocity. This follows on every bounded interval by finite-energy uniqueness and the local trace theorem. Denote by $\lambda$ the distinct positive shell eigenfrequencies and by $\phi_\lambda$ the projections of $u|_\Omega$ on the **full** eigenspaces. Then $V(t)=\partial_t S(t)u$ is
$\sum_\lambda\cos(\lambda t)\phi_\lambda$ on $\Omega$ in local time with spatial $L^2$ values.

Choose a smooth $\zeta$ as in NWC33-05, zero near $\bar A$, one outside a compact subset of $B$, with derivatives supported in $\Omega$. Extend $\zeta V$ by zero across $A$. It solves the free forced wave equation
\[
        (\partial_t^2-\Delta)(\zeta V)=
           \sum_\lambda \cos(\lambda t)F_\lambda,\qquad
           F_\lambda=[-\Delta,\zeta]\phi_\lambda.
\]
We use all spherical harmonics $Y_{\ell m}$ centered at $o$, with polar direction $d$. For each harmonic let
\[
 (\partial_r^2+\lambda^2-\ell(\ell+1)r^{-2})Z_{\ell m,\lambda}
                         =-r(F_\lambda)_{\ell m},\qquad
               Z_{\ell m,\lambda}=0\quad\text{near }r_0                 \tag{2}
\]
where the small sphere $r_0>0$ lies in an interior ball around $o$ in $A$. Extend the formal coefficients by zero towards the origin. For every fixed harmonic, in distributions on compact space-time sets off the center,
\[
            r(\zeta V)_{\ell m}(t,r)
                       =\sum_\lambda \cos(\lambda t) Z_{\ell m,\lambda}(r).
                                                                         \tag{3}
\]
Indeed the shell count through $\lambda\le L$ is $O(1+L^3)$ by comparison with a cube. The sources have at most polynomial bounds in $\lambda$ in every fixed spatial norm by interior elliptic estimates and bounded $\|\phi_\lambda\|$. The same is true for the radial solutions and derivatives on each compact radial interval at fixed $\ell,m$: use the Volterra formula for $\partial_r^2+\lambda^2$ with kernel $\sin(\lambda(r-s))/\lambda$ for the source and the centrifugal coefficient. The latter is integrable off $r_0$ and the lowest $\lambda$ is positive. This proves the claimed polynomial bounds by Gronwall. Hence after arbitrary smooth compact time convolution the sum is locally smooth, solves the required one-dimensional radial wave equation and has zero Cauchy data at $r_0$. The smoothed actual wave has the same properties. Smoothness follows by time convolution and spatial elliptic regularity on compact sets. Uniqueness for radial evolution on finite cones follows from the same d'Alembert argument as NWC33-05. This proves (3) after removing the convolution. No Fourier transform of the untruncated exterior data in time was assumed.

Outside a fixed enclosing sphere each $Z_{\ell m,\lambda}$ is a two-sign finite Hankel expression
\[
       \sum_{\sigma=\pm1} b_{\ell m,\lambda}^\sigma e^{i\sigma\lambda r}
                       \left(1+\sum_{a=1}^{\ell}
                                  c_{\ell,a,\sigma}(\lambda r)^{-a}\right).
                                                                         \tag{4}
\]
The two factors follow directly by substitution in (2), starting with leading one; the recursion stops at $a=\ell$. Their Wronskian is nonzero of magnitude $2\lambda$ by taking the limit at infinity. Solving for $b_{\ell m,\lambda}^\sigma$ at a fixed radius shows polynomial growth in $\lambda$ for each fixed harmonic. Therefore the right side of (3) on the exterior interval is a smooth function of time **with values in radial distributions**: on a compactly supported smooth radial test, integration by parts against $e^{i\sigma\lambda r}$ gains every inverse power of $\lambda$. We may set $t=0$, since also $V(t)$ is locally continuous in $L^2$ at zero. This gives the exterior radial coefficients of $u$ itself. All fixed harmonic projections of first derivatives are obtained distributionally by differentiation and finite harmonic shifts.

## 2. Spectral isolation using the one physical derivative

At this point $b^\sigma_\lambda$ means a formal angular series, a linear functional on finite spherical harmonic sums. No distributional order in angle has been asserted. For every $\lambda$ one has
\[
            (\sigma\lambda-k)(1+c)b_\lambda^\sigma=0
                 \quad\text{as a formal angular identity}.             \tag{5}
\]
In fact fix a harmonic, a frequency $\lambda_0$ and a sign $\sigma_0$. The limit of
\[
 \frac1L\int \chi(r/L)e^{-i\sigma_0\lambda_0 r}
                   r(J_o u)_{\ell m}(r)\,dr,\qquad
       \chi\in C_c^\infty(1,2),\quad\int\chi=1,
\]
is zero by (1) and Cauchy–Schwarz. On the expansion side each fixed projected coefficient involves only finitely many angular shifts. Its leading factor at frequency $\sigma\lambda$ comes from the radial derivative and the zeroth-order term, namely
$i(\sigma\lambda-k)[(1+c)b^\sigma_\lambda]_{\ell m}$; the angular derivatives carry another $1/r$. At the selected frequency all negative powers vanish in the limit. At the other frequencies integration by parts in $r/L$ suppresses the terms by arbitrary inverse powers of $L|\sigma\lambda-\sigma_0\lambda_0|$. The fixed frequency is isolated and the polynomial bounds just proved give summability over the rest. This proves (5).

There is also a relation between the two signs on every frequency separately. Let $a_\lambda$ be the smooth outgoing coefficient of the compact-source wave $G_\lambda^+*F_\lambda$. Subtract that wave from the formal solution of (2). In each harmonic the difference is regular at zero and solves the homogeneous free equation, hence the two coefficients of its radial part differ by the factor $-(-1)^\ell$ by the ordinary spherical Bessel formula. Therefore
\[
            b_\lambda^+=a_\lambda-\mathscr R b_\lambda^-,
       \qquad (\mathscr R f)(\omega)=f(-\omega).                         \tag{6}
\]
For $\lambda\ne k$, multiply by $1-c^2$ in (6). The left and the reflected formal terms vanish by (5). The remaining smooth function $a_\lambda$ must vanish identically. Then the two opposite factors $1+c$ and $1-c$ annihilate $b_\lambda^+$, hence both signs vanish. The solution of (2) is now the actual field $G_\lambda^+*F_\lambda$ at every harmonic, since the homogeneous difference has both coefficients zero. As in NWC33-06 it vanishes in the small center ball, equals $\zeta\phi_\lambda$ throughout $B$ by uniqueness, and is zero outside the enclosing sphere, hence on $G_B$. Thus $\phi_\lambda=0$ by continuation across the collar where $\zeta=1$. This argument removes every frequency except $k$, even if there are arbitrarily many nonstationary modes in the original wave.

## 3. At the retained frequency, pole jets cannot survive

If $k$ is absent in the shell, (3) and the vanishing shell restriction give $u=0$. Otherwise keep only $\phi=\phi_k$. Equation (5) imposes $(1+c)b_k^-=0$. At each fixed azimuthal index $m$ the spherical harmonics are exactly finite linear combinations of
\[
   (\omega_1+i\,\operatorname{sgn}(m)\omega_2)^{|m|} P(c)
\]
with $P$ a polynomial, taking the factor one at $m=0$. This follows from the associated Legendre polynomials and their nonzero successive leading coefficients. The functional at that index must thus be a constant times $P(-1)$ because all polynomials divisible by $1+c$ are annihilated. This does **not** yet eliminate the nonzero azimuthal indices.

Concretely the homogeneous regular part in (6) at each such index is a constant multiple of the function
\[
                 p(X)(X_1+i\,\operatorname{sgn}(m)X_2)^{|m|} ,
                                                                         \tag{7}
\]
in transverse coordinates centered at $o$ (one may reverse the sign when using conjugated harmonic tests). To check this directly, use the incident direction chart $\theta=(t_1,t_2,\sqrt{1-|t|^2})$ and differentiate the plane by
$(\partial_{t_1}\pm i\partial_{t_2})^{|m|}$ at zero. These derivatives kill the positive-order contributions from $|t|^2$, and give (7) times a nonzero constant. The associated incoming coefficient at each fixed harmonic is the reflected pole derivative times $2\pi i/k$, by the fixed-harmonic spherical integral before differentiation. This functional realizes exactly the one-dimensional quotient just computed, including its nonvanishing on a polynomial of degree $|m|$ in the transverse variables. Equality of incoming coefficients identifies the regular radial solutions one harmonic at a time. No convergence across the unbounded list of azimuthal orders is needed.

Now $J_o$ commutes with axial rotations about the chosen line through $o$, regardless of whether the body has that symmetry. On the complete remote spheres, the projected $m$-th component of the outgoing compact-source wave has $J_o$ in $L^2$ by cancellation of its leading phase. On (7) the same derivative gives precisely $|m|/r$ times (7), as the transverse polynomial is homogeneous. This is not in exterior $L^2$ for any $m\ne0$. Projection of (1) therefore eliminates all those terms. The degree zero term is a single multiple of the prescribed plane.

Finally (2) at $k$ is the harmonic expansion of this plane multiple plus the outgoing compact-source field. It equals $\zeta\phi$ on $B$ by the same center-ball argument. Together with (3) at $t=0$ it identifies the original $u$ in the entire exterior and in the shell as the glued Helmholtz solution with zero true walls. A zero plane coefficient forces zero by outgoing uniqueness, and any nonzero coefficient divides out to give the prescribed pure match. Conversely for a pure match the zero wave trace is immediate from $\sin(kt)U_A^+(p)/k$ and finite propagation. The factor $(d+\omega)\cdot(\omega-d)=0$ gives the $L^2$ bound at infinity. An extra smooth incoming branch has leading derivative proportional to $-2ik(1+c)$, and therefore fails (1) unless it is zero. This includes R998.
