# Exact spherical reflection, radial tails and the two plateau terms

The auxiliary field in this note is obtained by continuing a **true** exterior Dirichlet total on a material containing the entire central ball. It need not satisfy Helmholtz on the actual exterior of any other material. The geometric coordinates and the two contact types are those of edge-ray-geometry.md. We use $u$ for the total field to keep the coordinate $U$ unambiguous.

## 1. Logarithmic-radius continuation for Helmholtz

Use $r=|X-O|$, $t_{\log}=\log(r/R)$ and $\omega=(X-O)/r$. In this section write $s=t_{\log}$ on the exterior side. In $r\ge R$ set the genuine exterior field $u$ equal to zero in the material, and put
$$
 v(s,\omega)=(Re^s)^{1/2}u(O+Re^s\omega),\qquad s\ge0.
$$
The trace $v(0,\omega)$ is zero everywhere since the whole core ball is contained in the material closure. The field is locally Lipschitz, smooth off the physical wall, with distributional source on the latter. In $s>0$ its equation is
$$
 [\partial_s^2+\Lambda+p(s)]v=f,\qquad
 \Lambda=\Delta_{S^2}-\tfrac14,\quad p(s)=k^2 R^2 e^{2s},
$$
where $f$ is the wall source in these coordinates. This follows by direct substitution or from the three-dimensional radial Laplacian. In physical coordinates the source of the zero extension in the open region $r>R$ is the fluid-side normal derivative of the total times area measure, with the normal pointing into the fluid. This sign follows by integration by parts using the zero Dirichlet value.

For $\sigma>0$ on the inside use $\sigma=-t_{\log}$, $p_-(\sigma)=k^2R^2e^{-2\sigma}$. Define a real kernel on $0\le s\le\sigma$ by
$$
 K_{\sigma\sigma}-K_{ss}=(p(s)-p_-(\sigma))K,\qquad
 K(\sigma,0)=0,\qquad
 K(\sigma,\sigma)=\frac12\int_0^\sigma(p(v)-p_-(v))\,dv . \tag{R6}
$$
For existence extend $p(s)$ evenly to $s<0$, and prescribe the negative of the last boundary value at $s=-\sigma$. In variables $\xi=(\sigma+s)/2$, $\eta=(\sigma-s)/2$ the equation is $K_{\xi\eta}=a(\xi,\eta)K$ with continuous coefficient
$a=p(|\xi-\eta|)-p_-(\xi+\eta)$. Writing $d(\sigma)$ for the diagonal value, solve
$$
 K(\xi,\eta)=d(\xi)-d(\eta)+
       \int_0^\xi\int_0^\eta a(\alpha,\beta)K(\alpha,\beta)\,d\beta\,d\alpha .
$$
On each finite rectangle the iterates of the integral operator are bounded by $C^j(\xi\eta)^j/(j!)^2$. Thus the solution exists and is unique, antisymmetric under exchange and zero at $\xi=\eta$. It is smooth up to the sides of the original triangle on compact sets. For this last claim the integral gives bounded continuous first derivatives directly. On $\xi\ge\eta$ one can repeatedly differentiate the single integrals for $K_\xi,K_\eta$, splitting the latter at its interior diagonal when necessary. The coefficients and the solution on the other triangle are the reflected ones. At each order the integrands on the two closed triangles have the previous-order one-sided derivatives, the differentiated endpoint terms use at most that same order, and the resulting derivatives have continuous one-sided limits. This proves the stated regularity by induction.

For $Jv(\sigma)=\int_0^\sigma K(\sigma,s)v(s)\,ds$ take
$$
 w(\sigma,\omega)=-v(\sigma,\omega)-Jv(\sigma,\omega).
$$
It obeys
$$
  (\partial_\sigma^2+\Lambda+p_-)w=-f-J f . \tag{R7}
$$
In fact the commutator
$(\partial_\sigma^2+\Lambda+p_-)(I+J)-(I+J)(\partial_s^2+\Lambda+p)$
has diagonal coefficient $p_--p+2(K_\sigma+K_s)(\sigma,\sigma)$, integral kernel $K_{\sigma\sigma}-K_{ss}+(p_--p(s))K$ and endpoint terms $K(\sigma,0)v_s(0)-K_s(\sigma,0)v(0)$. Every term is zero by (R6) and the trace. This computation extends to distributions here by integrating against compactly supported smooth angular and radial tests. More explicitly, pairing first in the angles gives continuous functions of $s$ whose first derivatives have locally bounded variation from the equation and the wall measure. Their traces from the right exist at zero. Ordinary one-dimensional integration by parts for these functions gives the same formula, and angular differentiation commutes with the radial kernel. The finite surface measure in compact shells gives these variation bounds up to $s=0$ as well.

Define $\widetilde u=r^{-1/2}w$ inside $0<r<R$. Since $w(0)=0$ and $w_\sigma(0)=-v_s(0)$, the continuation and its first radial derivative match in the distributional trace at $r=R$. There is no spurious sphere source. In particular where the original surface coincides with a sphere patch and both sides of such a patch are clear of the remaining sources, this is an analytic continuation by the interior Helmholtz equation. For an interior point $Y$, $X=O+R^2(Y-O)/|Y-O|^2$ is its exterior inverse, and the first term is exactly
$$
              -\frac{R}{|Y-O|}\,u(X) . \tag{R8}
$$
The second term involves one integral over the intervening logarithmic radii. Equation (R7) shows the support rule: each exterior wall source $X$ contributes only its inverse point $X'$ and part of the radial segment from $X'$ to $O$. Indeed if its exterior logarithmic radius is $s$, the integral places it at $\sigma\ge s$ in the same direction. All statements here are on compact punctured regions away from $O$. No growth estimate or removability at $O$ is needed. In particular replacing (R8) alone by the full Helmholtz reflection is essential at nonzero frequency.


## 2. The genuine first-mode equation

For the geometry in edge-ray-geometry.md, after rotation too, every source from the extension above projects into $\bar D$ and so does $O$. The original exterior sources used here are only at radii $>R$. The spherical parts where $r=R$ no longer give a distributional source. Put
$$
 F(\rho,t)=\int_0^{2\pi}\cos\phi\,\widetilde u(\rho,\phi,t)\,d\phi .
$$
Outside the closed projected disk this solves
$$
 [\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_t^2+k^2-\rho^{-2}]F=0.
$$
At infinity the incident wave is even in $x$, so its first cosine coefficient is zero, and the scattered term is outgoing. The function $F(\rho,t)\cos\phi$ is a regular three-dimensional outgoing solution outside the solid of revolution of $\bar D$, including through the axis. This follows also by writing the projection as a rotation average and even part in the corresponding azimuth. If $F$ vanishes on $\partial D$, the exterior Dirichlet uniqueness theorem yields $F=0$ on the entire unbounded complement. The trace exists from the Lipschitz regularity and (R7) on compact sets off $O$. The projected torus is smooth and has connected exterior by the shape of $D$.

Conversely an open exposed segment of $L$ with $\partial_x u=0$ forces this entire first mode to be zero. Near the segment the coefficient has the analytic expansion $F=\sum_{j\ge0} f_j(t)\rho^{2j+1}$ by Taylor expansion and angular integration, with $f_0=\pi\partial_x u$ there. The equation gives
$4(j+1)(j+2)f_{j+1}=-(\partial_t^2+k^2)f_j$.
Hence it vanishes near the segment and throughout the connected complement by continuation. Thus it reaches both sides of the core and its continued interior wherever the projected geometry is clear. This implication uses the complex reading. If only a fixed real projection vanishes on the segment, the same proof first gives vanishing of that projected real part, then the regular outgoing mode of fixed complex phase vanishes by the outgoing uniqueness argument. For example conjugation after the fixed phase makes the same solution both incoming and outgoing, forcing its far field to vanish.


## 3. The unavoidable pairing on a platform

For the center $O=(0,h,0)$ on the mirror, at fixed $U,\tau$ in a branch $\sigma=\operatorname{sgn}x$, the physical angular measure after changing variable to $q$ is
$$
 \cos\phi\,|d\phi|=\frac{\sigma R^2}{2h\rho(U)\,q^2}\,dq
$$
with $dq$ a positive measure. In fact $y=(U+2h^2-R^2-R^2/q)/(2h)$, and $|dy|=\rho|\cos\phi|\,|d\phi|$ there. At the inverse coordinate $V=qU$ the physical radius parameter at the target is $1/q$. Holding $V,\tau$ fixed while varying $q$ gives the measure $\sigma R^2dq/(2h\rho(V))$. Inversion preserves the sign of $x$ and (R8) multiplies the value at the image by $-q^{-1/2}$.

Fix one platform $\tau=\pm.15$ of (R2), with $I=[.2,3.8]$ in the coordinate $U$. Let $g(U,q,\sigma)$ be any angular contribution localized on an exterior source chart with both $U$ and $qU$ in $I$. In its principal reflected contribution use exactly the same $g$ at the inverse point and the multiplier in (R8). For the weighted reading
$$
                  \mathcal M(U)=\rho(U)\,U^{-3/2} F(U,\tau)
$$
the direct term before integrating in $q$ is
$$
               \frac{\sigma R^2}{2h} U^{-3/2}q^{-2}g(U,q,\sigma).
$$
At $V=qU$ the reflected term is exactly its negative, since $V^{-3/2}q^{-1/2}=U^{-3/2}q^{-2}$. Also $d\log V=d\log U$ at fixed $q$. Therefore
$$
    \int_I \big[\mathcal M_{\rm dir}(U)+\mathcal M_{\rm image}(U)\big]
                              \,d\log U=0. \tag{R9}
$$
The statement holds for integrable angular contributions with this paired support and for their distributional limits when the integral is continuous under that limit. It holds independently on each sign branch. Fixed disjoint $q$ charts still obey the same cancellation after summation. In the interior of both platform intervals, freezing a contact at constant $q_i$ produces opposite translations by $\log q_i$ in $\log U$ at this principal level. When a contact follows a varying $q_i(U)$, one must push the density forward with its Jacobian, and (R9) for the paired part remains valid.

This calculation does **not** annihilate the entire physical reading. It leaves unpaired angular regions, the Volterra term of (R7), and all effects of global propagation of the original solution. After motion of the central ball off the mirror the angular factor is no longer aligned with the transverse center direction and the equal-weight calculation changes. In particular (R9) identifies a compatibility condition for a direct-plus-leading-image model, without furnishing an exact adjoint vector for the full nonlinear controls.
