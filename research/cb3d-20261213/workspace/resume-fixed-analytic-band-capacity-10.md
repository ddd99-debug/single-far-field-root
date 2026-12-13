# A finite analytic neighborhood of each sphere at arbitrary fixed frequency

Fix any \(k>0\), \(d\in S^2\), center \(c\), and radius \(a>0\). Let \(F_*\) be the true FF4 of the ball \(B_a(c)\) at this prescribed unit plane. Define
\[
 L=2a,\qquad P=5+4kL,\qquad C=\frac{25k}{4\pi}+\frac{9Lk^2}{2\pi},\qquad
 \eta=\min\!\left\{\frac1{2C},\frac{\|F_*\|_\infty}{4P^2}\right\},
 \quad
 \rho=\min\{a/4,\eta/(8\pi)\},\quad
 \Sigma=\log(2a/\rho)+2 .
\]
These numbers depend only on the given sphere and experiment, since \(F_*\ne0\) by exterior uniqueness and the unit modulus of the plane on its wall. On the complex unit quadric put
\[
        T_\Sigma=\{z\in\mathbb C^3:z\cdot z=1,\ |\operatorname{Im}z|<\sinh\Sigma\}.
\]
The dot product in the quadric equation is bilinear. For some \(\delta(k,a,d)>0\), every real radial graph
\[
                 x=c+a[1+h(n)]n,\qquad n\in S^2,
 \qquad h\text{ holomorphic on }T_\Sigma,\quad \sup_{T_\Sigma}|h|<\delta,
\]
is determined among all original CB competitors by its single complex far field at \(k,d\). There is no restriction on \(ka\) or on the angular degrees of \(h\). The width \(\Sigma\) is explicit. The allowable amplitude \(\delta\) is obtained by compactness. The original unrestricted problem stays open.

## The punctured sphere continuation and its wall factor

We use the fixed-parameter stable connected-nonzero-set theorem from reference 206, including its implication that, for a reference sufficiently close to the ball, any different equal-data body is strictly inside it. A ball has connected exterior nonzero set since one can choose a rotational axis nonparallel to \(d\). Smooth small radial graphs converge in its stated Mosco sense. We use the sphere calculation in C138, original packet 4d476f403413341ab0, and its reconstruction in C142, full blob c466ae4eac3653b03fb737d5d8f8d77c54ec2354, §9.3. The following is the required local content of that calculation. [Reference 206](./stable-connected-nonzero-sets.md)

Write \(V_*(x)\) for the continued true sphere total in \(\mathbb R^3\setminus\{c\}\), \(r=|x-c|\). It vanishes on \(r=a\), and
\[
                    W_*(r,n)=V_*(c+rn)/(r-a)
\]
extends real analytically across \(r=a\), where its value is the sphere conormal. In the coordinates \(r,\mu=n\cdot d\), the sphere field and its conjugate reflection are both holomorphic in the complexified variables away from \(r=0\). Away from the polar axis, any two-dimensional real analytic common-zero patch projects to a nonconstant common-zero analytic arc in \((r,\mu)\), since the remaining azimuthal fibers are one-dimensional and the full three-dimensional zero set has empty interior. One may take a regular projected subarc by analytic rank stratification. C138's common-curve lemma for the actual sphere and its two retained phases forces the complexified arc to have \(r\) constant. Varying \(\mu\) on that arc forces a complete concentric zero sphere. Two different complete real zero spheres would force truncation to finitely many angular degrees by the radial Dirichlet energy identity on the intervening shell, contradicting the actual plane in the continued far exterior. These two steps are also reconstructed in C142 §9.3 and apply to an analytic common-zero patch without assuming an existing second obstacle. On \(r=a\), the analytic sphere conormal cannot vanish on an open set by Cauchy uniqueness. Thus the closed zero set of \(W_*\) in any compact positive radial annulus is covered by finitely many smooth analytic strata of dimension at most one, subdivided at the boundary of the annulus. These strata are polar for three-dimensional Newtonian capacity by countable exhaustion into finite regular arcs and logarithmic tubular cutoffs. In particular \(\{r>\rho,\ W_*\ne0\}\) is path connected. A compact polygonal path in the annulus can be perturbed away from the locally finite strata of codimension at least two.

Suppose \(h_j\to0\) in the indicated supremum norm and let \(A_j\) be the actual radial graphs. The next section gives true exterior-germ continuations \(V_j\) to \(r>\rho\) with \(V_j\to V_*\) in \(C^1_{\rm loc}\) there. On the graph \(r=a_j(n)=a(1+h_j(n))\), the continuation agrees with the actual Dirichlet trace by approaching on the exterior ray. Define
\[
 W_j(r,n)=\int_0^1\partial_r V_j(a_j(n)+t(r-a_j(n)),n)\,dt .
\]
The notation \(V_j(r,n)\) uses the center \(c\). For large \(j\), \(a_j>\rho\) everywhere, so this defines \(W_j\) across the complete actual wall and \((r-a_j(n))W_j=V_j\) by the fundamental theorem of calculus. On each compact positive annulus inside \(r>\rho\), \(W_j\to W_*\) uniformly, including across the wall. The paths of integration stay on one common compact annulus after enlargement toward \(a\).

If there were distinct matching bodies \(B_j\), reference 206 gives \(\bar B_j\Subset A_j\) for all sufficiently large \(j\). Their Hausdorff limits lie in
\[
                 K_0=\bar B_\rho(c)\ \cup\
               \{x:\rho\le r\le 2a,\ W_*(x)=0\}.
\]
Indeed, for any \(x\) with \(r>\rho\) and \(W_*(x)\ne0\), there is a compact path to the far exterior in this open nonzero set. A small ball about \(x\) can use the same path by adjoining short initial segments. On that compact union \(W_j\ne0\) for all large \(j\). Should a closed \(B_j\) meet one such path, follow it from its far end to the first encounter. Up to that point the \(B_j\) wave agrees with the continued \(V_j\) by continuation in the physical fluid along the path and by its far equality. Continuity forces \(V_j=0\) at the first encounter. The strict nesting puts that point off \(r=a_j(n)\), contradicting \(W_j\ne0\). The path may cross the graph of \(A_j\) at any angle. This argument removes its own known zero factor before applying the path test.

The second set in \(K_0\) is polar, and \(\operatorname{cap}K_0=4\pi\rho\). All bodies lie in a common compact ball, so the Hausdorff compactness of nonempty compact subsets and the outer regularity of capacity give \(\limsup_j\operatorname{cap}(\bar B_j)\le4\pi\rho<\eta\). Equivalently, every neighborhood of \(K_0\) eventually contains the entire \(B_j\). The quantitative estimate below then gives \(\limsup_j\|F_{B_j}\|_\infty\le\|F_*\|_\infty/2\). The \(A_j\) far fields converge to \(F_*\) by ordinary smooth forward convergence, a contradiction. This proves existence of \(\delta\).

## Propagation from a fixed angular tube

Translate the origin to \(c\) and absorb the incident constant phase. Set \(\sigma=\log(2a/\rho)+1/2\). Let \(Q_\beta\) be a rotation through complex angle \(\beta\) about any real axis. For \(|\operatorname{Im}\beta|\le\sigma+1/2\), \(\omega\mapsto h_j(Q_\beta\omega)\) is \(O(\|h_j\|_{\infty,T_\Sigma})\) uniformly in \(C^1(S^2)\). For the angular derivative compose with a rotation \(R_z\) about a second real axis and use Cauchy estimates in \(|z|<1/2\). The resulting points lie in the stated tube. Indeed on the quadric \(|\operatorname{Re}w|=\sqrt{1+|\operatorname{Im}w|^2}\); acting by a rotation of imaginary angle \(s\) increases \(\operatorname{arsinh}|\operatorname{Im}w|\) by at most \(|s|\), by its real hyperbolic sine and cosine matrices in the rotated plane. Real rotations preserve this quantity. Cauchy estimates on small coordinate neighborhoods also give \(C^\infty\) convergence of the real graphs.

Use the physical scattered traces \(f_j(n)=s_{A_j}(2an)\). For observations along a real angular meridian transport each point back to its fixed north pole by \(Q_\beta^{-1}\). The incident direction becomes \(Q_\beta^{-1}d\), and the rotated radial deformation is \(h_j(Q_\beta\omega)\). On the fixed annulus \(a<|x|<3a\) pull back by \(x\mapsto x+a\chi(|x|)h_j(Q_\beta\widehat x)\widehat x\), with cutoff one near \(a\), zero past \(3a/2\). The transformed Helmholtz form for real \(\beta\) extends holomorphically using the same determinant and matrix inverse expressions. Its norm perturbation from the fixed sphere operator is \(O_\Sigma(\|h_j\|_\infty)\), uniformly through \(|\operatorname{Im}\beta|\le\sigma+1/2\). The sphere annulus inverse with exterior outgoing boundary condition at \(3a\) is bounded at every positive \(k\), and its small perturbations are inverted by a Neumann series. The complex plane load on \(3a\) is analytic in \(\beta\) and bounded on this strip. The perturbed and sphere problems have the same load there for each \(\beta\). Subtraction gives an \(O_\Sigma(\|h_j\|_\infty)\) difference in \(H^1\). The coefficients are physical constants near radius \(2a\), so interior estimates give the same bound after point evaluation. This uses covariance only for real rotations. The complex-parameter problem supplies a continuation of the original angular observations.

Average over the meridians at fixed pole \(n\). Their even, \(2\pi\)-periodic latitude difference on the angle strip has cosine coefficients bounded by \(C_\Sigma\|h_j\|_\infty e^{-\sigma m}\) by contour shift. Truncation at \(m=\ell-1\) gives a polynomial in \(u=\cos\beta\) of that degree with error \(C_\Sigma\|h_j\|_\infty e^{-\sigma\ell}\) uniformly for \(-1\le u\le1\). Orthogonality to \(P_\ell\) shows
\[
 \|\operatorname{proj}_\ell(f_j-f_*)\|_\infty
       \le C_\Sigma(2\ell+1)\|h_j\|_\infty e^{-\sigma\ell}.
\]
At radii \(r>2a\) the degree \(\ell\) of the scattered difference equals this projection times \(h_\ell^{(1)}(kr)/h_\ell^{(1)}(2ka)\). The Hankel polynomial and sum-of-squares bounds used in the angular recovery proof give
\[
 \left|\frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(2ka)}\right|
                    \le e^{kr}(2a/r)^{\ell+1}\qquad(r>0).
\]
The upper estimate follows by comparing each coefficient with the highest coefficient and summing the exponential as in (7) there. The denominator is bounded below by its highest term in the positive modulus square. Consequently this outgoing expansion of the difference converges uniformly and is \(O(\|h_j\|_\infty)\) on compact radial annuli with \(r>2a e^{-\sigma}\), which include \(r>\rho\). Its distributional Helmholtz equation and interior regularity give \(C^1_{\rm loc}\) convergence there. Adding the punctured sphere field produces \(V_j\). This step only needs the fixed tube above, also for angularly infinite deformations. [Angular propagation and Hankel estimates](./resume-sommerfeld-angular-wall-recovery-09.md)

## An explicit small-capacity far-field estimate in a fixed ball

For every true smooth hard material \(D\subset B_L(c)\) with \(C\operatorname{cap}(\bar D)\le1/2\), one has
\[
                   \|F_D\|_\infty\le 2P^2\operatorname{cap}(\bar D).
\]
Capacity here uses the full-space energy \(\int|\nabla\phi|^2\). Put \(\tau=\operatorname{cap}(\bar D)\) and let \(\mu\) be the signed physical single-layer source on its smooth full wall, with \(s=G_k*\mu\) outside and \(G_k*\mu=-p\) on the wall, \(G_k(x)=e^{ik|x|}/(4\pi|x|)\). This source is obtained by zero-extending the true *total* field through the body. Its energy norm satisfies \(\|\mu\|_*^2=\int (G_0*\mu)\overline{d\mu}\) for \(\|\cdot\|_*=\|\cdot\|_{\dot H^{-1}}\).

If \(|\psi(y)|\le A\) and \(|\nabla\psi(y)|\le B/|y-x|\), the three-dimensional Hardy inequality \(\|\phi/|\cdot-x|\|_2\le2\|\nabla\phi\|_2\) gives
\[
           |\langle\mu,\psi\rangle|
           \le (A+2B)\sqrt\tau\,\|\mu\|_* .
\]
Use \(\phi\psi\) as test, where \(\phi=1\) near \(\bar D\) and \(\|\nabla\phi\|_2\downarrow\sqrt{\tau}\). Clipped cutoffs suffice. This permits complex \(\psi\) with a weak derivative and a possible point singularity, which carries no mass of the smooth surface density. In particular for any globally \(C^1\) bounded \(v\) with bounded gradient the estimate on \(\bar D\) is \((5\|v\|_\infty+4L\|\nabla v\|_\infty)\sqrt\tau\|\mu\|_*\). Multiply \(v\) by the radial cutoff that is one on \(B_L(c)\), declines linearly to zero at \(2L\), then take \(x=c\). Bounded Lipschitz \(v\) obey the same estimate.

Let \(J(r)=(e^{ikr}-1)/(4\pi r)\). The integral formula \(J(r)=(ik/(4\pi))\int_0^1e^{ikrt}\,dt\), the direct first derivative of the quotient, and \(J''+2J'/r=-k^2e^{ikr}/(4\pi r)\) yield
\[
 |J|\le k/(4\pi),\quad |J'|\le k^2/(8\pi),\quad
 r|J'|\le k/(2\pi),\quad r\|D^2J\|\le k^2/(2\pi).
\]
For the last bound the radial Hessian has eigenvalues \(J''\) and \(J'/r\). The bounded first derivative has a weak derivative locally bounded by a constant times \(1/r\), without a point mass. Apply the Hardy test first to \(J(x-\cdot)\) and then to each directional first derivative, allowing complex unit directions. It gives for \(v=J*\mu\)
\[
  \|v\|_\infty\le \frac{5k}{4\pi}\sqrt\tau\|\mu\|_*,
  \qquad \|\nabla v\|_\infty\le\frac{9k^2}{8\pi}\sqrt\tau\|\mu\|_* .
\]
Differentiation here is valid weakly, or by integrating the bounded first derivative against the smooth wall density and ignoring at most a single point on it. The localized bounded-function estimate gives
\[
             \left|\int v\,\overline{d\mu}\right|\le C\tau\|\mu\|_*^2 .
\]
Each real unit-direction plane costs at most \(P\sqrt\tau\|\mu\|_*\) in this pairing. Pair the true wall equation with \(\bar\mu\) and separate \(G_k=G_0+J\). Absorption gives \(\|\mu\|_*\le2P\sqrt\tau\). Pairing against the real observation planes yields the claimed FF4 bound. The archived diameter-free small-capacity singleton also supplies a qualitative capacity threshold for the compactness proof above. [Absolute capacity theorem](./absolute-capacity-singleton.md)
