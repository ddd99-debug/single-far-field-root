# NCL25. The first three face terms and an exact radial transfer on their lattice

Use the coordinates and primitive of N178. Let $L=\pi/k$, take $t$ real, $z_j=t+jL$, $u=U_A$, $Y=u_\rho$, and write $p(z)=e^{ikz}$. The paired exterior and shell traces below are the actual ones of this single field in the event of a match. For the end test we also permit $p+Hh$ with $h$ a smooth zonal density.

## Face transmission

Put $\sigma=\sin k(z-t)$ and $h_0=z-z_j$. On any ordinary open fluid face
\[
 P_t(\rho,z_j+h_0)=W_j(\rho)
 +\rho p(z_j)^{-1}\left(\frac{Y_j}2 h_0^2+
                      \frac{\partial_zY_j}3 h_0^3\right)+O(h_0^4),
 \qquad \partial_\rho W_j=\rho p(z_j)^{-1}u_j .               \tag{1}
\]
This follows directly from $(P_t)_z=\rho e^{-ikt}\sigma Y/k$. Thus the cubic terms are opposite for adjacent inward distances. The period of $P_t$ translates only the value in (1).

For two solutions in adjacent strips, suppose that they are smooth up to a common open horizontal fluid interval, the two $W_j$ agree modulo a constant there, and their cubic terms agree in the same vertical coordinate. Then the fields agree and their $z$-derivatives differ by a constant on this interval. For an interval with a transverse endpoint on a common Dirichlet wall, the constant is zero. Indeed write the wall as $\rho=R(z)$, use $u_z=-R' u_\rho$ at the endpoint, and take limits from the two sides. For an interval extending to transverse infinity with the same atomic plane and smooth spherical ends, the difference of the vertical derivatives there tends to zero. These arguments cover all ordinary maximal intervals in the shell and the exterior separately. An interval meeting the axis has its other end on a true wall or at transverse infinity. Gluing then gives a weak homogeneous solution through the open interval by integration by parts, hence interior real analyticity. At a regular free axis use the three-dimensional smooth extension, which has $Y=O(\rho)$. This does not assert analytic continuation through the wall of $A$.

In the meridian the exact local energy calculation, before taking the singular limit, is
\[
 \frac{k^2|\nabla P_t|^2}{\rho\sigma^2}
 =\rho\left(|\nabla u|^2-k^2|u|^2
        -\partial_z\big(k\cot k(z-t)|u|^2\big)\right).           \tag{2}
\]
In a compact shell subtract the two-sided divergences
$2\epsilon^{-1}\sum_j\int_{\Omega_{z_j}}\rho |u_j|^2\,d\rho$
after omitting $\epsilon$-neighborhoods of the planes. Here $\Omega_z$ is the radial section. The result tends to zero for an actual eigenfield. In fact the wall terms of the last derivative vanish, the integrated values on $z_j\pm\epsilon$ have opposite first-order corrections by differentiability (also by zero extension of $|u|^2$), and the remaining integrated term is the compact Helmholtz form. The weight kills an artificial regular-axis cut. No strip positivity survives this subtraction automatically.

## All aliases, including the two physical radial directions

Put $R_A=\sup_{\bar A}\rho$ and work on $r=\rho>R_A$. Each trace in (1) and its ordinary radial derivatives are available there for $u$. For $m\ge1$ an integer let $T=L/m$, $Q=2\pi/T$ and $-k<\beta<k$. With $\theta=Qt$ define a periodic function
\[
  F(r,\theta)=\sqrt r\, T\sum_{j\in\mathbb Z}
          e^{-i\beta(t+jT)} Y(r,t+jT),\qquad
  G(r,\theta)=Q\partial_\theta F(r,\theta).
\]
This uses $m$ translated families of critical planes. The second expression has the same series with $(\partial_z-i\beta)Y$ in place of $Y$, hence uses precisely the quadratic and cubic terms. At $m=1$ it uses one critical family at each $t$. Derivatives of $Y$ have $O_r((1+|z|)^{-2})$ decay on fixed compact radial intervals. This follows for the compact scattered layer and for a smooth angular addition from the differentiated smooth spherical expansion and axial symmetry. All series and derivatives on such intervals converge uniformly. Fourier coefficients, by ordinary unfolding, are
\[
 F_n(r)=\sqrt r\,\widehat Y(r,\beta+nQ),\qquad G_n=inQ F_n,
 \quad \widehat Y(r,\xi)=\int_\mathbb R e^{-i\xi z}Y(r,z)\,dz .
\]
The order-one equation gives
\[
 F_n''=\left((\beta+nQ)^2-k^2+\frac{3}{4r^2}\right)F_n .         \tag{3}
\]
For $n\ne0$ these are the decaying solutions. This follows by the compact outgoing source argument of N34, with the differentiated entire addition supported spectrally in $[-k,k]$. The latter assertion follows also by integrating first in the longitude of the incident direction.

Let $J_\beta$ solve the $n=0$ equation normalized by
$J_\beta=e^{i\sqrt{k^2-\beta^2}\,r}+o(1)$ with the corresponding differentiated asymptotic. The usual integral construction for the integrable potential $3/(4r^2)$ gives this outgoing solution and its conjugate is independent by the nonzero Wronskian. Then
\[
 F_0=c_+J_\beta+c_-\bar J_\beta,\qquad
 c_-=\frac{J_\beta F_0'-J_\beta'F_0}
                {-2i\sqrt{k^2-\beta^2}} .                        \tag{4}
\]
The true pure experiment has $c_-=0$ for every $\beta$. For a smooth additional density the vertical transform of its entire wave at $\beta$ is $(2\pi)^2 h(\beta/k)J_0(\sqrt{k^2-\beta^2}\,r)/k$ with ordinary spherical area, where $J_0$ here denotes the real Bessel function. Its radial derivative times $\sqrt r$ is a nonzero real solution of (3) up to this density factor. Hence $c_-\ne0$ precisely at each nonzero latitude of the addition. The atomic coefficient was prescribed separately. R998 fails this test on an open interval. Integrated energy subtraction (2) alone does not give (4).

The next note proves a positive, pointwise radial transfer of both $G$ and $F-F_0$ at the critical mesh for $\beta=0$, and a strict norm contraction on finitely interlaced meshes for every $\beta$. In particular the mean in (4) is the sole part not controlled by these contractions. The distinction between this mean and the cubic filtered data is essential.
