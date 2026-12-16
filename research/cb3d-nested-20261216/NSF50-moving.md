# NSF50-5. A small drift change fixing the full physical parameter forces a nonsmooth limiting field at the outer wall

Assume the original pure column matches, so $B$ is coaxial. This note varies only auxiliary operators. It keeps the true geometry, incident wave, wavenumber, the solution at $\lambda=1$ and the limiting scattered pattern $F_B$ as $|\lambda|\to\infty$. One can make the zero-end pattern fail continuation even as a smooth field up to the actual $\partial B$.

## Full family

Write $B_b$ for the bounded Hermitian form
\[
 B_b(v,w)=-ik\int_\Omega b\cdot(\bar v\nabla w-\nabla\bar v\, w)
\]
for a smooth real divergence-free vector field $b$, equal to $d$ near $\partial B$ and close to $d$ in $C^1$. Use the gradient metric and put
\[
 P_b=I+B_{d-b},\qquad K_b=B_b-\gamma^*\Lambda\gamma .
\]
By Poincaré, $P_b$ is strictly positive for $b$ close enough to $d$. At $\lambda=1$ the new pencil $\lambda P_b+K_b$ is exactly $I+K$ of NSF50-1. For $\Im\lambda<0$ use its inverse on the same $f$ as there. The same dissipative argument applies with $P_b$ in the norm of the imaginary part, and the large-parameter inverse is again $O(1/|\lambda|)$. For the true matched vector $W_1$ the derivative of the scalar pairing at one is $-\langle W_1,P_bW_1\rangle_V<0$ by the zero outer trace.

Choose $b$ to be the push-forward of $d$ by a volume-preserving smooth axial diffeomorphism $\Phi$ of space supported in $B$, close to the identity. Then at $\lambda=-i\varepsilon$ the interior equation after multiplication by $i$ is
\[
 -\varepsilon\Delta u+2k b\cdot\nabla u
                 -2ik\varepsilon(d-b)\cdot\nabla u=0.             \tag{1}
\]
The outer gauge conormal remains $-i(\varepsilon\partial_{\nu_B}u-k\nu_z g)$. Its limit is exactly the chord operator of NSF50-2 formed for the vertical intervals of $B\setminus\overline{\Phi^{-1}A}$. This is a description of the auxiliary characteristics, and assumes no match for any deformation of $A$.

Here are details of that limit. First omit the last term of (1) and pull back by $\Phi$. This gives $-\varepsilon\,\operatorname{div}(a\nabla)+2k\partial_z$ with a fixed smooth uniformly elliptic real matrix $a$, equal to $I$ near $\partial B$. The estimates of NSF50-2 hold with the gradient energy of $a$. In the adjoint torsion bound double the global linear barrier to dominate the bounded $O(\varepsilon)$ coefficient error. The distance barrier has leading positive coefficient $\alpha^2\nabla r\cdot a\nabla r$ in place of $\alpha^2$, so it still works for large $\alpha$. In the vertical tube barrier multiply the linear correction by a sufficiently large fixed constant to dominate the transverse quadratic error and replace the exponent $2k$ by a small positive $\beta$ with $\beta\sup a_{zz}<2k$. The resulting top term is a supersolution since its leading coefficient is $\beta(2k-\beta a_{zz})/\varepsilon$. These replacements prove the bulk convergence and trace estimate there. To restore the last term of (1), subtract the two equations with the same Dirichlet data. The zero-trace difference solves (1) with right side bounded in $L^2$ by $C\sqrt{\varepsilon}\|g\|_{H^{1/2}}$ using the bound on the real solution gradient. Testing with $e^{-z}$ times the difference gives a coercive real part uniformly controlling its squared $L^2$ norm plus $\varepsilon$ times squared gradient. Indeed $\operatorname{div}b=0$ and $b_z\ge1/2$ yield the positive volume term $k b_z e^{-z}|u|^2$ from the transport, while all lower-order diffusion and imaginary terms are absorbed by Young's inequality for small $\varepsilon$. This proves invertibility on zero traces and an $O(\sqrt{\varepsilon})$ bound for the difference in this norm. The weak conormal pairing also changes by $O(\sqrt{\varepsilon})$ after transferring the real drift to a bounded test lift. Thus the trace operator norm limit holds. Apply the same exterior inverse as in NSF50-3 to obtain the actual limiting trace and total field, denoted by $g_0^b,U_0^b$.

## Choosing regular endpoints without any geometric hypothesis

The positive-radius meridian of $\partial B$ is real analytic under our match hypothesis. Indeed $U_A$ is analytic on a neighborhood of $\partial B$ and vanishes there. Take a nontrivial real component of that solution, which cannot vanish identically on an open meridian set. Its first nonzero homogeneous Taylor polynomial at a positive-radius wall point is harmonic in the two variables since the principal part there is the ordinary planar Laplacian. Its roots on the direction circle are simple. Dividing the Taylor expansion on a line of signed radial parameter $r$ by the appropriate power of $r$ gives an analytic implicit equation for the direction near the tangent. The ordinary implicit function theorem and the smooth tangent identify the two sides of the wall with the same analytic curve. Neither the classification of pressure zeros nor analyticity of the inner wall is needed.

Choose $\Phi=\Phi_s$ to be the flow for small time $s$ of a smooth axial divergence-free field supported in $B$ and equal to $(x,y,-2z)$ near $\bar A$, with the axis as the vertical coordinate. For example use the curl of $-\chi(X) X\times (x,y,-2z)/3$ with an axial cutoff equal to one near $\bar A$ and supported in $B$. The points of $\Phi_s^{-1}A$ have maximum transverse radius in the closure
\[
                          R=e^{-s}\max_{\bar A}\rho>0 .
\]
Arbitrarily small $s$ give a regular value $R$ of $\rho$ on $\partial B$ by Sard's theorem. Choose a point of $\overline{\Phi_s^{-1}A}$ at radius $R$. It is strictly in $B$. In a meridian near this position there is one interval between two analytic transverse $B$ endpoints $z_\pm(\rho)$ continuing the vertical interval of $B$ containing this point. For $\rho>R$ close enough its interior meets no $\Phi_s^{-1}A$. For every $\rho<R$ sufficiently close it contains material of $\Phi_s^{-1}A$. Indeed an inward short segment from the radius maximizer, tangent to the radial coordinate line, lies in the material by smoothness and the extremal supporting plane. The top shell segment therefore starts at the inner wall on this side. Other segments are allowed, and only projection-regular fibers are used for the trace pairing.

## The transition is incompatible with smoothness

Suppose $U_0^b$ were smooth up to both of these outer patches. The transport law gives on the lower patch
\[
 (\partial_\nu-ik\nu_z)U_0^b=0
\]
across the whole interval. On the upper one it gives
\[
 (\partial_\nu+ik\nu_z)U_0^b(\rho,z_+(\rho))=
 \begin{cases}
 0,&\rho<R,\\
 2ik\nu_z\, e^{ik(z_+(\rho)-z_-(\rho))}U_0^b(\rho,z_-(\rho)),
                                                &\rho>R .
 \end{cases}                                                         \tag{2}
\]
These equalities first hold a.e. and then pointwise on their open sides by the assumed smoothness. All multipliers on the second line are nonzero near $R$. Thus the lower trace vanishes to infinite order at $R$. Its normal derivative does also by the first relation.

For clarity, infinite-order vanishing here forces the zero solution. The axial function $u=U_0^b/p$ solves the meridian Laplacian equation with bounded first-order terms near that lower point, and homogeneous Neumann condition. Straighten the analytic curve by a local conformal chart, obtained by complexifying its regular analytic parametrization. The transformed equation still has a planar Laplacian principal part and bounded smooth first-order terms. The zero Cauchy jets force every partial derivative at the point to vanish by recursion from the equation. Reflect $u$ evenly across the straight boundary. It is locally $H^2$ and satisfies $|\Delta u|\le C|\nabla u|$ a.e., with infinite order vanishing at the origin including its derivatives through order two.

One elementary continuation estimate is
\[
        \|r^{-\sigma}\nabla v\|_2
                      \le 2\|r^{1-\sigma}\Delta v\|_2
\]
for compactly supported $H^2$ tests on a punctured planar disk and positive half-integers $\sigma\in\mathbb Z+1/2$. In $\log r$ and angle coordinates, conjugate by $e^{-\sigma\log r}$ and use Fourier variables $\xi,n$. The squared Laplacian multiplier is
$(\xi^2+(\sigma-|n|)^2)(\xi^2+(\sigma+|n|)^2)$,
at least $(\xi^2+\sigma^2+n^2)/4$. Apply the estimate with a radial cutoff equal to one for $r<r_0/2$ and zero beyond $r_0$, first cutting off at a smaller radius and passing to zero there by flatness. Choose $r_0$ small to absorb $C|\nabla u|$ in the interior. The error from the outer cutoff is bounded by a fixed constant times $(r_0/2)^{-\sigma}$. Sending $\sigma$ to infinity gives zero gradient for $r<r_0/4$, hence $u=0$ there by flatness. Exterior continuation now contradicts the unit plane. This proves the claimed failure of smoothness.

In particular the limiting pattern for this auxiliary drift cannot come from an outgoing source compactly supported strictly inside $B$: otherwise its emitted field and the incident wave extend analytically through both patches and exterior uniqueness identifies their sum with $U_0^b$. The original physical pattern at $\lambda=1$ does have such a continuation via $A$. There is no proved uniform continuation estimate connecting these two parameters. The zero-end singularity by itself does not forbid their coexistence.
