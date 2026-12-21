# Extra gain for the actual remaining endpoint error

This chapter and the next use the variables $Z=X/r$ of (H20), i.e. physical coordinates $P+\delta r Z$. The scaled wave number is $\kappa=\delta r$. Write $M$ for exchange of $a,u$, $t=(a+u)/\sqrt2$, $x=(u-a)/\sqrt2$. Here $\rho$ without a subscript will denote a large pole distance, not the transverse radius in (H1). Put
$$
 \Phi_l(v)=v^2/\log^l(e+v),\qquad l>1.
$$
Use densities $f=x_0 w_l^2$ where $w_l$ is (H1) with $\gamma=1,\lambda=l$ and $x_0$ is in its projected real Hilbert space (the $x$ of H20). Set
$$
 \|f\|_{[l]}=\|f/w_l\|_2,\qquad
 {\cal V}_f(Z)=\int_{\mathcal A}
 \frac{\cos(\kappa |Z-\xi/R^2|)}{R|Z-\xi/R^2|}\,f(\xi)\,d\xi .           \tag{D1}
$$
The five angular moments of $f$ vanish on almost every measured semicircle, using ordinary angular integration. This condition and the norm characterize the density space. Increasing $l$ gives a contraction inclusion, since the angular factor is unchanged and the radial weight increases. Multiplication by a radial factor commutes with $J$.

Let $E_1$ be an analytic real Helmholtz input at frequency $\kappa$, holomorphic and bounded by one on a fixed complex ball of radius at least two about zero. Assume $\|f\|_{[l]}\le1$ and
$$
      W=(E_1+{\cal V}_f)-(E_1+{\cal V}_f)\circ M
                     \quad\hbox{has zero entire jet at }0.              \tag{D2}
$$
For $0\le\theta\le\pi/12$ put $e_\theta=(\cos\theta/\sqrt2,\cos\theta/\sqrt2,\sin\theta)$. For large $\rho$, uniformly on this arc and for $0\le\kappa\le1$,
$$
 |\partial_x(E_1+{\cal V}_f)(e_\theta/\rho)|
   \le C_l\exp[-c_l\Phi_{l-1}(\rho)/\log\log\rho].                     \tag{D3}
$$
Here and below the displayed formula for $\Phi$ is also used with positive exponents below one. Constants need not be uniform as $l\downarrow1$.

## 1. Remaining error in the complex bisector sector

Let $e_0=(1,1,0)/\sqrt2$. For **real** $|v|\le c_0/\log\rho$ consider the complex line $Z=\tau(e_0+v)$ with
$$
   \psi=\pi/4-1/\log\rho,\quad \alpha=\pi/(2\psi),\quad
   \tau=(B+z^{1/\alpha})^{-1}, \qquad \Re z>0 ,
$$
where $B$ is a sufficiently large fixed constant and the power is principal. Write $\nu=e_a$ or $e_u$. We have
$$
    \nu\cdot\Re Z-|\nu\times\Im Z|\ge cB|\tau|^2.                     \tag{D4}
$$
Indeed $\nu\cdot(e_0+v)-|\nu\times(e_0+v)|\tan\psi\ge0$ for small absolute $c_0$, and $\Re\tau=(B+\Re z^{1/\alpha})|\tau|^2$. This works up to the imaginary boundary. For the source $Y=\xi/R^2$ use $\nu=e_a$, and for $MY$ use $e_u$.

For detail, put $q=\Re Z-Y$, $p=\Im Z$ using either source as appropriate. If $|p|<c_1|\tau|$ for sufficiently small $c_1$, then $|q|\ge c_2|\tau|$ makes $\Re[(Z-Y)^2]\ge c|\tau|^2$, using bilinear squaring. Otherwise the angle of $p$ to the normal has sine bounded below. If $|q\cdot p|\ge c_3 B|\tau|^3$, the imaginary part of the square has absolute value at least $2c_3 B|\tau|^3$. In the other case the projection of $q$ along $p$ has length $\le(c_3/c_1)B|\tau|^2$. By (D4) the orthogonal projection onto $p^\perp$ has length at least $|p|+c' B|\tau|^2$ for small $c_3$. Thus the real part is at least $c''B|\tau|^3$. This proves avoidance of the negative cut and zero, with an inverse polynomial bound. The cosine kernel with its principal denominator is holomorphic here and has magnitude at most $C|\tau|^{-2}$ before integration. The same arguments give continuity up to finite points of the imaginary boundary.

Each kernel has Taylor coefficients at zero bounded by $C(CR)^n$ by the disk $|\tau|\le c/R$ and Cauchy's formula. After subtracting the first $n$ terms, its remainder along the sector is bounded by
$$
                  C|\tau|^{-2}(C R|\tau|)^n .
$$
For $R|\tau|$ small use the geometric tail, otherwise bound the $n$ subtracted terms and the original kernel separately. By Cauchy–Schwarz,
$$
  \int R^n |f|\,d\xi
        \le C_l^{n+1} [n!\log^{ln}(e+n)]^{1/2}.                   \tag{D5}
$$
For example, remove half the radial decay for integrability and scale $R$ by $v_n=\sqrt n\log^{l/2}(e+n)$, $n\ge1$. At $R=v_n y,\ y\ge1$, one has $\Phi_l(R)\ge c_l n y$, since $\log^l(e+R)\le C_l\log^l(e+n)y$. The bounded supremum of $y^n e^{-c_l n y/2}$ to the power $1/n$ proves (D5), with $n!\ge(n/e)^n$.

The coefficients integrate to the real jet by (H21), and the analytic input has the same remainder bound after enlarging constants. By (D2) the Taylor terms cancel. Choose $n$ as the integer part of $c_l'\Phi_l(1/|\tau|)$ with $c_l'$ sufficiently small. Then $C|\tau|\sqrt{n}\log^{l/2}(e+n)\le1/2$ and
$$
      |W(\tau(e_0+v))|\le C_l\exp[-c_l\Phi_l(1/|\tau|)].           \tag{D6}
$$
Constants cover also bounded $1/|\tau|$. We have used a single analytic continuation coming from separated real sources.

## 2. Boundary integral and propagation

Use the subharmonic inequality on the half-plane for the logarithm after division by the bound $C_l$. For instance apply the center inequality on concentric disks after mapping the evaluation point to zero, then Fatou on the nonnegative negative logarithm; zeros only improve the bound. Evaluate at $z_0=(\rho-B)^\alpha\asymp \rho^2$. The part of the boundary $z=iy,\ \rho^2\le y\le\rho^4$ has $1/|\tau|\asymp y^{1/2}$ with uniform constants because $1/\alpha=1/2-O(1/\log\rho)$. Thus
$$
 \log\frac{C_l}{|W((e_0+v)/\rho)|}
   \ \ge\ c_l\int_{\rho^2}^{\rho^4}
            \frac{\rho^2}{y^2}\frac{y}{\log^l\rho}\,dy
   \ \ge\ c_l'\Phi_{l-1}(\rho).
$$
This is the extra logarithm over the unrestricted Taylor estimate.

For propagation take the real harmonic lift
$W(Z'/\rho)\exp(\kappa h/\rho)$, with $Z'\in\mathbb R^3$, $h\in\mathbb R$. On an absolute tubular neighborhood of the compact arc $(e_\theta,0)$ this is uniformly bounded by (D1), (H21) and the analytic bound. In the ball of radius $c_0/\log\rho$ at $(e_0,0)$ it has the improved bound just proved, times an absolute constant. Harmonic ball mean-square averages are log convex in the radius on the logarithmic scale: expand into homogeneous harmonics, integrate the squared orthogonal sum over the ball, and apply Hölder to the resulting positive sum of powers. Interpolate to one fixed intermediate radius with an outer radius twice as large inside the tube. The exponent on the small-ball bound is at least $c/\log\log\rho$. Using the interior mean estimate on a smaller ball gives the same type of bound in supremum norm. A finite chain of overlapping balls, taking the next center within half the previous smaller radius and using the same interpolation with fixed radii now, carries this estimate to all centers of the arc. Interior differentiation and the factor $\rho$ for the original variable do not affect (D3) after a change of constants, since $\partial_x W=2\partial_x(E_1+{\cal V}_f)$ there. This proves (D3).

In using this lemma a bound on the analytic **antisymmetric part** suffices, by subtracting the symmetric part before applying the estimate. The remaining error in (D3) is the actual one after **any** old endpoint calibrations within the density norm bound. No smallness arising solely from zeros of an old scalar factor has been counted.
