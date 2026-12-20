# Countertests of the radial pressure gap

Author-side check of [radial-gap.md](radial-gap.md), §§1–7. This note gives no independent review verdict. I find no mathematical obstruction to the stated conclusion for positive radial graphs with transverse crossing and positive lower volume fraction. A [separate quantitative argument](pressure-radial-power.md) uses the same radial stress bound, polarization at the actual plane, and a normalized first-sine selector to obtain a linear volume bound and a size term in its §7.

## 1. Geometry and the two energies

For a positive radial graph the exterior of the union is connected and the half-turn preserves the normalized plane. On $\Sigma=\partial B\cap G_A$ the field for $A$ is an interior solution and coincides up to the face from the exterior with the solution for $B$. Hence both the zero trace and the conormal from $B$ are available there. On the lower boundary the relevant zero trace is that of $A$. The own solution is smooth up to its own wall and interior at the upper points for each fixed design. The seam contribution disappears upon excising a tube at fixed geometry. This operation needs no bound on total seam length across a sequence. A regular zero of the difference of the two radii gives a Lipschitz wedge in the room and no coincident open patch. Since the difference is antisymmetric under $R$, it has both signs. Vanishing of the room solution on an open component would violate continuation to infinity of the solution for $A$.

The polar transformation $u=r w$ gives the exact reduced equation and the two tests in (150). The real parts of $\int\bar u u_r$ vanish on each interval separately. At each radius $u$ and $u\circ R$ have disjoint supports up to null sets. The angular estimate used there may actually be sharpened to
\[
                    \int|\nabla_\omega u|^2\ge2\int|u|^2 .
\]
Indeed $u-u\circ R$ has mean zero and its mass and angular Dirichlet energy are exactly twice those of $u$, since the two products vanish and Sobolev gradients vanish almost everywhere on the zero sets. Apply the first positive spherical eigenvalue. The original weaker estimate already suffices.

For the weighted test one must include the positive term $\frac14\int |u|^2/r$ in the radial energy of $\sqrt r\,u$. The cross term is $\Re\int\bar u u_r=0$. The angular inequality absorbs that correction, so (151) holds irrespective of the minimum radius over the sequence. Another consequence from the **unweighted** radial inequality and the strengthened angular bound is
\[
        1-\frac{\pi^2}{W^2}\ge\frac{2}{L^2}
\]
for the nonzero room, where $L=\max a$ and $W=\max|a-b|$ in frequency-one units. Thus the approach to $\pi$ necessarily has $L\to\infty$. This elementary bound alone does not give (149).

## 2. Multiplier and radial stress

On the exterior the multiplier identity has inner flux $-(x\cdot\nu)|q|^2$ because the exterior normal points into the material and the tangential derivatives vanish. The term from the derivative of $\max(r,T)$ combines with the square norm and the gradient into $|\nabla V-i\hat x V|^2$ on $r>T$. The flux vector is continuous at $T$. For each fixed outgoing field the far-sphere integrand is $O(r^{-3})$ since $V_r-iV$ and $\nabla_{\rm tan}V$ are $O(r^{-2})$ and the leading purely imaginary product in $\Re(\bar V V_r)$ cancels. The source is $p(2iL^{-1}\partial_3\chi(x/L)+L^{-2}\Delta\chi(x/L))$ with $L^2$ norm $O(L^{1/2})$ for $L\ge1$. This proves the cited bound independently of wall slopes. The inner sign uses the body being a star, and the large-radius sign uses the actual outgoing correction.

In the product measure $dr\,d\omega$, differentiation of
\[
 E=|u_r|^2+|u|^2-r^{-2}|\nabla_\omega u|^2,\qquad
 J=2r^{-2}\Re(\bar u_r\nabla_\omega u)
\]
gives $\partial_r E+\operatorname{div}_\omega J=2r^{-3}|\nabla_\omega u|^2$. On the graph $r=b$ the top flux density per $d\omega$ is
\[
 |u_r|^2(1+b^{-2}|\nabla_\omega b|^2)
       = b^2 |q_B|^2 ,
\]
using $u_r=b(\omega\cdot\nu_B)q_B$. This equals $(\omega\cdot\nu_B)|q_B|^2\,dS/d\omega$ without a residual slope factor. The corresponding lower flux has the opposite sign. Dropping that flux and the positive volume production is legitimate only after multiplying by a nonnegative function. In (155) the multiplier also obeys $g\le r$, giving the correct upper bound. This is the point at which the actual conormal of the full second wall is essential.

For each dyadic band with nonzero mass the positive averaging kernel makes the averaged denominator everywhere positive, possibly very small. The bound on its logarithmic gradient gives $|\nabla_\omega f_j|\le2s_j$ by differentiating numerator and denominator together, with no lower bound on that denominator needed in the result. The cutoff derivative contributes only $O(1)$ to $g_r$. On the support of $u$ the adverse terms in (155) are controlled by
\[
 \int |E|\le2M,\qquad
 \int r^{-1}|\nabla_\omega u|^2=D,\qquad
 \int|u_r||\nabla_\omega u|\le\sqrt{ND}.
\]
In the last inequality use the second energy, with the weights $r,r^{-1}$. In particular multiplying the angular flux by $O(r^2)$ does not leave a factor of $L$.

On a fixed ray the band density and its normalized angular average differ by at most $2d_j/m_j$ in $L^1(dt)$. Since $r$ and every contributing $t$ on that ray belong to a single interval of length at most four, the derivative of the unaveraged cumulative multiplier is bounded below where it is used. Integrating the normalized-density error against $r\chi_j|u|^2$ on that ray cancels $m_j$ and costs at most $C s_j d_j$. The angular averaging error estimate follows from the first geodesic moment: integrating the short-arc gradient between a uniform point and a uniformly oriented point at a given distance preserves the uniform distribution at every intermediate step. The exponential kernel has this distance moment $O(s_j^{-1})$ by spherical polar integration. The time cutoff in $V_j$ causes no angular derivative. Bounded overlap of $I_j^*$ and Cauchy–Schwarz leave the sum bounded by $C\sqrt{ND}$. If a band is empty the associated errors and main term vanish. Compact lower radii cost at most $64M$.

Thus a useful form before invoking the ambient estimate is
\[
      N\le C\int_{\partial B}(x\cdot\nu_B)|q_B|^2\,dS
\]
whenever $1-\pi^2/W^2$ is sufficiently small. The constants in all the preceding stress errors are numerical and (150) absorbs them uniformly. The original $O(L^3)$ conclusion follows.

## 3. Selecting a single conormal

With the convention $(\Delta+1)\widetilde U_D=q_D\,dS$, the zero extension of the room has upper conormal $-q_B\,dS$ and lower conormal $+q_A\,dS$. Hence $\widetilde U_A=Z+w$ and the signs in (157) agree. An estimate on the distribution of the room field alone could cancel the two endpoints; the selection step is necessary.

In the fixed scaled radial window the estimates (159) follow from
$\int r(|u|^2+|u_r|^2)\le2N$ and
$\int r^{-1}|\nabla_\omega u|^2=D$.
The norm of each derivative of $v$ in (159) is taken on a set of $dr\,d\sigma$ measure $O(L^2)$ because of the ray length bound. The functions $f,l$ themselves need not be supported there; their estimates in products use the room support of the field or of its first derivatives. The angular derivative of $l$ is controlled just by the integrated derivative of $v$. The radial derivative $f_r$ is Lipschitz at a fixed geometry for fixed $\delta$, even when $v$ has interior zeros, since the first composition is Lipschitz. No second transverse derivative of $v$ is required.

For the lost part, the smooth convex approximation of $|w_0|$ has value and derivative zero at the origin. Thus its extension creates no spurious boundary sign before taking the limit. On a smooth face where the real conormal is nonzero the sign is fixed locally on the interior side by differentiability, giving the asserted positive density. A nonnegative distribution is a positive measure, so remaining zeros cannot reduce the estimate. Pairing with the continuous $H^1$ test is valid by Lipschitz approximation. On the active radial support $w=v$, whence the mass estimate using $l\int |v|$ is valid. The conclusion after first passing to large sizes and only then taking $\delta$ small does not require a uniform pointwise trace estimate.

For the selected part, angular derivatives of the oscillatory test alone are bounded in physical units, and all terms containing the room angular derivative have the claimed smallness by Cauchy–Schwarz. In (162) the following exact identity also helps:
\[
   \operatorname{div}_\omega
       \frac{\nabla_\omega\omega_3}{|\nabla_\omega\omega_3|^2}=0
                  \quad\text{off the two poles}.
\]
In polar angle $\theta$ this vector is $-(\sin\theta)^{-1}\partial_\theta$. The tests in (158) avoid the poles. If the integrated derivative hits $v_r$, the identity $D_s v_r=\partial_r D_s v$ holds for the zero extension in distributions. The multipliers $f,f_r$ and the compactly supported smooth amplitudes define $H^1$ tests at each fixed geometry. After radial integration only $D_s v$ in $L^2$ and the stated first derivatives of $f$ or $f_r$ occur. Introducing the sharp indicator of the exposed face into that integration would not have this property. These checks support (158).

## 4. Identifying the weak limit and using its mass

The equation for the scaled modulated total has right side $L e^{-i L X_3}\beta(L\,\cdot)$ and therefore pairs with a scaled test with the factor $L^{-2}$. Off the axis its weak limit is constant on almost every vertical interval by the transport equation. In $X_3<-2$ a physical sphere of radius between $5L/4$ and $3L/2$ with integrated squared Cauchy data $O(L^2)$ follows by averaging the physical annulus estimate. There the derivative of the outgoing kernel phase $|X-Y|-X_3$ with respect to $X_3$ is at most $-1$. Fixed scaled test derivatives of the demodulated kernel amplitude are uniformly $O(1/L)$, including the physical source-normal derivative of the original kernel. The $L^1$ norms of the densities are $O(L^2)$. Two integrations by parts thus suffice to suppress the outgoing contribution. The vertical intervals needed over $|X_\perp|<4$ do reach this separated region inside $B_8$.

The scaled contribution of $w$ has squared norm $M/L^3=o(1)$. For the truncated total, zero extension across its own wall has no derivative measure due to the zero trace. Thus its physical derivatives modulated at scaled points have the stated weak limit. In the source annulus the scaled right side of (153) has leading limit
\[
           -4\int (X_3-4)\chi\partial_3\chi\,dX
                         =2\int|\chi|^2\,dX .
\]
This equals the full squared norm of the weak limit of the field and physical derivative pair. Nonnegative wall and outgoing terms can only lower the limsup. Consequently strong convergence is justified, and the zero extension on a material of fixed positive scaled volume contradicts it. This establishes the qualitative uniform gap. A shrinking volume fraction or a width outside this small-gap range remains a different question.
