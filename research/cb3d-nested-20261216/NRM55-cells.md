# NRM55-4. A proper end of nested phase surfaces and the actual simple Dirichlet cells

Let $H=U-p$ in a single genuine exterior and set $h=|H|$. Use the verified far-end lift
\[
                  \phi=kR+\arg Q,\qquad H=h e^{i\phi}
\]
from NRM55-2. For all sufficiently large real $T$, the level $\Lambda_T=\{\phi=T\}$ in this end is a complete smooth connected surface of revolution meeting the axis, bounding a region containing the obstacle. The regions strictly increase with $T$, and the surfaces foliate the outer end. With outward normal $\nu_T$ and $q_T=h\partial_{\nu_T}\phi$, put $F(\omega)=4\pi f(d\cdot\omega)$ for the actual far pattern. Then $q_T>0$ everywhere, and exactly
\[
 \begin{split}
    \int_{\Lambda_T} e^{-ik\omega\cdot X}q_T\,dS
          &=-\frac{e^{-iT}F(\omega)-e^{iT}\overline{F(-\omega)}}{2i},
                    \qquad \omega\in\mathbb S^2,\\
    \int_{\Lambda_T}\frac{q_T^2}{|\nabla\phi|}\,dS &=\Im F(d).
 \end{split}                                                        \tag{1}
\]
Between $\Lambda_T$ and $\Lambda_{T+\pi}$ the number $k^2$ is the first Dirichlet eigenvalue, simple on the full three-dimensional region, and the positive eigenfunction is $\Im(e^{-iT}H)$. These cells belong to a single residual field, not to a family of presumed matched obstacle deformations.

## 1. End, positivity and the two moment laws

By NRM55-2, in the radial and sheared angular variables $R,\theta$ the derivative $\partial_R\phi|_\theta$ is uniformly $k+O(1/R)$ and $\phi=kR+O(1)$ uniformly. The change to those coordinates at fixed $R$ is a smooth diffeomorphism leaving a neighborhood of each pole unchanged. Thus each large phase equals $T$ precisely at one radius per sheared angle. It lies within bounded distance of $T/k$. The graph is transverse, closes smoothly through both axes by the usual rotational regularity and the implicit function theorem, and gives nested surfaces by the strict derivative. The phase gradient is nowhere zero there and points outward. On the region between the two specified surfaces the real Helmholtz solution $\Im(e^{-iT}H)=h\sin(\phi-T)$ is positive with zero trace. For compactly supported smooth tests $v$, the ground state identity
\[
    \int (|\nabla v|^2-k^2|v|^2)
       =\int [h\sin(\phi-T)]^2
                     |\nabla(v/[h\sin(\phi-T)])|^2\ge0
\]
follows by integration by parts. This proves the first eigenvalue assertion by density and the eigenfunction itself. Simplicity follows for a smooth Dirichlet eigenfunction at equality by the same identity after exhaustion: its quotient by the positive eigenfunction extends smoothly to the boundary by nonzero normal derivative and the zero traces, and the boundary term vanishes. The region is connected by the coordinates.

On $\Lambda_T$ the outgoing field $H$ has trace $e^{iT}h$. Its exterior representation against $e^{-ik\omega\cdot X}$ is the integral of $H\partial_{\nu_T}e^{-ik\omega\cdot X}-e^{-ik\omega\cdot X}\partial_{\nu_T}H$. Apply this representation for $F(\omega)$ and the conjugate of the one for $F(-\omega)$. Their indicated linear combination cancels the trace and leaves minus the normal derivative of $\Im(e^{-iT}H)$, yielding the first equality of (1). The current $j=\Im(\bar H\nabla H)=h^2\nabla\phi$ has zero divergence; its flux at infinity equals $k\int_{\mathbb S^2}|f|^2d\omega=\Im F(d)$ in these conventions. On the surface its normal component is $h^2|\nabla\phi|$, proving the second equation.

## 2. Exact strip coordinates, including the radial coefficient

In the open meridian of the end put $dS=\rho(j_z\,d\rho-j_\rho\,dz)$, normalized to zero on the lower axis. Then
\[
              |\nabla S|=\rho h^2|\nabla\phi|,\qquad
              \nabla S\cdot\nabla\phi=0,\qquad
       \det D_{(\rho,z)}(S,\phi)=\rho h^2|\nabla\phi|^2 .
\]
Between large phase values $(S,\phi)$ is a genuine coordinate system with $-L<S<0$, $L=\Im F(d)/(2\pi)>0$. Indeed along a level of $\phi$ the derivative of $S$ has one strict sign, and its endpoint difference is the azimuthally reduced flux in (1). Let $V$ be any smooth axial Helmholtz solution there. Put $Y=V/h$. The scalar equations $\Delta_\rho h=(|\nabla\phi|^2-k^2)h$ and $(\Delta_\rho+k^2)V=0$ give
\[
       \operatorname{div}(\rho h^2\nabla Y)+\rho h^2|\nabla\phi|^2Y=0 .
\]
Transform using the displayed orthogonal gradients and their Jacobian:
\[
                 Y_{\phi\phi}+\partial_S(\rho^2 h^4 Y_S)+Y=0 .       \tag{2}
\]
The flux $\rho^2 h^4 Y_S$ tends to zero at the free axes by smoothness, since $|\nabla\phi|$ stays bounded away from zero on each compact high phase interval and $|\nabla S|$ is comparable to $\rho$ there. In particular $\int_{-L}^0 Y\,dS$ is an exact combination of the two modes $e^{\pm i\phi}$. This is also the local computation behind (1). The same equation holds on any regular physical chart with $h>0$, $\nabla\phi\ne0$ in the interior. It is not asserted that those coordinates remain a strip past critical values.

For $V=p$ the test is $Y=p/h$. On either complete physical zero wall, $h=1$ and $Y=-e^{i\phi}$. In a genuine match both walls thus have the same graph relation in the phase variables wherever those variables are regular. The equality of the high-cell data in the two exteriors follows from equality of the actual fields there. Neither simplicity of the high cells nor (2) implies simplicity of the bounded shell, and no lift through an interior vortex has been assumed.