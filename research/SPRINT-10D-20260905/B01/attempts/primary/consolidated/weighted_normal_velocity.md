# Geometric meaning of the quadratic real displacement change

This author-derived identity is conditional on a smooth physical boundary family. It gives an exact geometric interpretation of the C12 second-order change, not an existence theorem for such a family.

# proposition prop:normal-phase-and-weighted-velocity-evolution

## statement

Let Gamma_t be a smooth moving closed sound-soft boundary, parametrized with velocity $\partial_t X=h\nu$ and surface Jacobian J relative to fixed reference coordinates. The normal points from the obstacle into the exterior; let $\mathcal H=\operatorname{div}_\Gamma\nu$ be the sum of its principal curvatures. Suppose $U_t=I_t+w_t$ is a physical Helmholtz family at fixed real k, with w_t outgoing and $U_t|_{\Gamma_t}=0$. Assume enough joint smoothness for two time derivatives and all displayed spatial derivatives, and that the first two Eulerian derivatives of w_t are outgoing in the instantaneous exterior. At a time under consideration suppose $g=\partial_\nu U$ is nonzero on the boundary. Dots on boundary quantities mean material derivatives. Put $q=\partial_t I_t$ and

\[
 Qq=\partial_\nu q-Tq,\quad
 B_g h=\operatorname{Re}\frac{T(gh)}g,\quad
 C_g h=\operatorname{Im}\frac{T(gh)}g,
\]

where T is the outgoing Dirichlet-to-Neumann map of the instantaneous exterior domain. Then

\[
 \dot g=Qq-T(gh)-\mathcal Hgh,\qquad
 \dot J=\mathcal HhJ,
\tag{58}
\]
\[
 \dot\theta=\operatorname{Im}(Qq/g)-C_g h,
 \quad \theta=\arg g\text{ with any locally chosen phase},
\tag{59}
\]

and for the real weighted normal velocity $m=h|g|^2J$,

\[
 \frac{\dot m}{|g|^2J}
 =\dot h-2h B_g h-\mathcal Hh^2
                  +2h\operatorname{Re}(Qq/g).
\tag{60}
\]

At a reference sphere, normal motion and radial graph motion have the same first speed and normal second acceleration. Thus $\dot h=H$, $\mathcal H=2/r$, and C12's real change is exactly

\[
 \widetilde H=\frac{\dot m}{|g|^2J}-2h\operatorname{Re}(Qq/g).
\tag{61}
\]

More generally, on any such moving boundary its second-order boundary equation, with $V_2=\partial_t^2U$ the Eulerian second derivative, can be written

\[
 V_2+g\frac{\dot m}{|g|^2J}+2i g h\dot\theta=0.
\tag{62}
\]

## proof

Let V be the Eulerian first field derivative. Differentiating the zero boundary condition gives $V=-gh$ on Gamma. Because $V=q$ plus an outgoing field, its normal derivative is $\partial_\nu V=Qq+TV=Qq-T(gh)$.

Differentiate $g=\nu\cdot\nabla U$ along the normal motion. The derivative of the unit normal is tangent, while $\nabla U=g\nu$ on a zero Dirichlet boundary, so their scalar product vanishes. The remaining terms give $\dot g=\partial_\nu V+h\partial_\nu^2U$. In normal coordinates, Helmholtz and the zero tangential trace give $\partial_\nu^2U=-\mathcal H g$, since U and its surface Laplacian vanish. This proves the first identity(58).

For the Jacobian identity, choose any local reference coordinates y^alpha. The induced metric is $G_{\alpha\beta}=\partial_\alpha X\cdot\partial_\beta X$. Its derivative under $\partial_tX=h\nu$ is $\dot G_{\alpha\beta}=h(\partial_\alpha\nu\cdot\partial_\beta X+\partial_\beta\nu\cdot\partial_\alpha X)$; derivatives of h multiply a normal vector orthogonal to the surface tangents. Hence $\dot J/J=(1/2)\operatorname{tr}(G^{-1}\dot G)=h\operatorname{div}_\Gamma\nu$. This proves the second identity and fixes its sign convention (an outward expanding sphere has increasing area).

Taking imaginary and real parts of $\dot g/g$ proves(59) and

\[
 \partial_t\log|g|=\operatorname{Re}(Qq/g)-B_g h-\mathcal Hh.
\]

Differentiate $m=h|g|^2J$ and substitute these two logarithmic derivatives to obtain(60), without dividing by h. On a reference sphere, the difference between a radial graph path and a normal parametrization has only tangential second acceleration; the zero-boundary gradient is normal, so the second trace formula depends only on H. Substituting $\mathcal H=2/r$ gives(61), where $\widetilde H=H-2hB_g h-2h^2/r$.

For completeness, derive(62) directly without relying on a previously proved second-order formula. Twice differentiating $U_t(X(t,y))=0$ gives

\[
 V_2+2h\partial_\nu V+\dot h\,g+h^2\partial_\nu^2U=0.
\]

Indeed $X_{tt}=\dot h\nu+h\dot\nu$, and its tangential part pairs to zero with $\nabla U=g\nu$. Substitute $\partial_\nu V=Qq-T(gh)$ and $\partial_\nu^2U=-\mathcal H g$ to obtain

\[
 V_2+g(\dot h-2hB_g h-\mathcal Hh^2)
                 +2hQq-2igh C_g h=0.
\]

Using(60), the real incident terms cancel and the last imaginary term becomes $2igh[\operatorname{Im}(Qq/g)-C_g h]=2igh\dot\theta$. This proves(62) on the general instantaneous boundary.

# Boundary of this result

The real second-order correction is therefore associated with an actual geometric density, rather than an arbitrary formal substitution. However this identity assumes a smooth family to differentiate. It has not proved a well-posed evolution for m, g or the boundary, and the physical coupled phase inverse remains unbounded in the untreated analytic scales. At the spherical seed C12 makes C_g orderzero; no analogous uniform inverse for the coupled two-boundary problem has been established. The formula guides that next estimate and does not replace it.
