# NSF50-6. The entire shell pressure space has strict transverse loss in the actual exterior response

Use the undeformed drift $d$ of NSF50-1. Assume a genuine axial match, so the positive-radius meridian of $B$ is real analytic by the local argument in NSF50-5. That proof only needs a common nonzero physical total with $A$ strictly inside $B$. There is no analyticity assumption on $A$.

Let $E$ be the full Dirichlet eigenspace in $\Omega$ at $k^2$, or just the full axial part. For $\phi\in E$ set
\[
 h_\phi=p^{-1}\partial_{\nu_B}\phi,\qquad
 X_\lambda^\phi=D\gamma(\lambda I+K)^{-1}\gamma^*h_\phi,\qquad
 X_0^\phi=D(Y_0-\Lambda)^{-1}h_\phi .
\]
The emitted pattern $X_0^\phi$ is a notation for the limit, not an assigned boundary value in a first-order shell equation. Let $M$ be the space of all ordinary shell-mode far coefficients
\[
 \theta\longmapsto -\int_{\Gamma}e^{-ik\theta\cdot x}
                              \partial_{\nu_B}\phi(x)\,dS_x,\qquad \phi\in E.
\]
It is finite dimensional. Every element is the far coefficient of an outgoing field extending analytically across $\Gamma$ to $G_A$. Indeed Green's formula for the zero extension of $\phi$ identifies its outer single layer in the exterior with the inner single layer of $\partial_{\nu_A}\phi$.

Then the following strict conclusions hold for $\phi\ne0$.
* $X_0^\phi$ is not the far coefficient of any outgoing field extending analytically across the whole positive-radius outer wall.
* For the orthogonal projection $\Pi_M$ there is a constant $\eta>0$ for this fixed pair such that
\[
   \frac{c_0}{\pi}\int_{\mathbb R}
                  \frac{\|\Pi_M X_t^\phi\|^2}{(t-1)^2}\,dt
              \le (1-\eta)\, 2k^2\|\phi\|^2_{L^2(\Omega)}.            \tag{1}
\]
The same assertion holds on adjoining any prescribed finite-dimensional collection of patterns with the same analytic extension property to $M$, with a possibly different $\eta$. The actual physical case includes the entire measured pattern $F_B\in M$.

## Analytic outer pressure despite unknown inner regularity

At positive radius the conormal of every shell mode is analytic along the outer meridian. Here are details of the local elliptic estimate. For one azimuthal order $l$ multiply the radial coefficient by $\sqrt\rho$ to obtain a planar equation with potential $k^2+(1/4-l^2)/\rho^2$. A local analytic conformal chart straightens the regular analytic wall. In a half disk the equation becomes
$\Delta v+Vv=0$, where $V$ is analytic and $v$ has zero Dirichlet data on the straight edge. Interior-to-boundary smoothness follows from the ordinary smooth Dirichlet estimates. The reduction to finitely many orders on $E$ is justified by rotation invariance and finite dimension: the order projections preserve $E$ and distinct nonzero projections yield orthogonal subspaces.

On nested half disks of radii $r<R\le1$ in the chart let $A_n(r)=\|\partial_x^n v\|_{H^1(D_r^+)}$ in the tangential coordinate. There is a constant $C$ independent of $n,r$ with
\[
 A_n(r)\le C\left(\delta^{-1}A_{n-1}(r+\delta)
          +\sum_{j=1}^n\binom nj C^j j! A_{n-j}(r+\delta)\right)
\]
for $0<\delta<R-r$, $n\ge1$. Indeed differentiate the equation, use a cutoff and test against the differentiated solution with the cutoff squared. The zero straight-edge trace eliminates the boundary term, and the undifferentiated $V$ term is absorbed in the first term on the right using $\|\partial_x^n v\|_2\le A_{n-1}$. The differentiated potential has analytic derivative bounds. Taking $\delta=(R-r)/(n+1)$ and inducting gives
$A_n(r)\le A_0(R)L^n n!(R-r)^{-n}$ for $L$ sufficiently large: after normalization the first term costs at most $2Ce/L$ and the sum at most $Ce\sum_{j\ge1}(C/L)^j$. The equation bounds $\partial_y^2\partial_x^n v$ in $L^2$ on a smaller disk using $A_{n+1}$ and the same potential series. The trace inequality applied to $\partial_y\partial_x^n v$ and one more tangential derivative gives factorial bounds in the supremum norm for the normal trace on a still smaller edge. Hence the conormal is analytic in the chart. This applies away from the axis only, which suffices for the argument.

## Separation at zero

Let $g=(Y_0-\Lambda)^{-1}h_\phi$. If $X_0^\phi$ extended as stated, Rellich identification would give analytic traces $g$ and $\Lambda g$ along the positive-radius wall. Thus $Y_0g=h_\phi+\Lambda g$ also has an analytic representative there. On the open lower patches of NSF50-3 the transfer gives $Y_0g=ik\nu_z g$. This identity propagates over the entire positive-radius meridian, which is connected for either allowed topology. The open upper patch in $\Sigma$ has $Y_0g=-ik\nu_z g$ and $\nu_z>0$, so $g=0$ there and then throughout by analyticity. Consequently $h_\phi=0$, impossible by the two zero Cauchy data of $\phi$ at the outer wall. The argument applies with angular orders by invariance of the operators and their rotation projections. It does not require any bound on the number of chord branches.

## Completeness of the loss

For this source the exact solution at $\lambda=1$ is $p^{-1}\phi$ on the shell with zero exterior trace, by (3) of NSF50-1. Thus formula (6) there holds with $X_t^\phi$ and $\phi$ in place of the measured difference and actual mode. Equations (4),(5) there and the Poisson averaging proof of NSF50-4 apply to every such load. In particular
\[
 \lim_{\epsilon\downarrow0}\fint_{\epsilon}^{2\epsilon}
                    X_t^\phi\,dt=X_0^\phi
\]
strongly in angular $L^2$. Its projection off $M$ is nonzero by the nonextension just proved. Hence the corresponding transverse energy in the exact slope integral is strictly positive. It is a bounded quadratic form on the finite-dimensional space $E$, by the full norm identity. Its minimum on the unit sphere is positive, proving (1). No pole in any shell Dirichlet mode was omitted.

The loss here is valid for the genuine mixed R998 pair as well. In particular it does not imply that the original frequency-one state itself must lose a component relative to $M$. Its boundary value $X_1^\phi=0$ holds for every shell input used in this argument. A contradiction would require an additional implication from the prescribed-plane calibration to saturation of (1), or a different physical comparison.
