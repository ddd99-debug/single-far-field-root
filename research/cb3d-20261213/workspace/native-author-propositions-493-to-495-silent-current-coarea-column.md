# Proposition 493. Complete silence of the auxiliary potential with strictly positive action carried by interior circles

## statement

Complete silence of the potential in Proposition 492 is compatible with all its positive fluxes. In a genuine nested two-wall experiment with a different incident field it can hold with exactly four interior circles contributing strictly positively each. Another genuine nested two-wall experiment at the same frequency, again with changed incidence, has a nonzero dipole instead.

For the original plane, if both bodies in a strictly nested match are rotational about the incident axis and the inner material meets the axis, then the compact current of the **whole omitted shell** has auxiliary potential zero in both open complementary regions. The shell must contain an interior phase defect with nonzero distributional curl. This implication does not assume such a pair exists.

## proof

Take the first example of Proposition 490, at unit \(k\), and let \(\theta\) be polar angle from its axis. Put \(c=a+\pi\), \(F_0(r)=\sin(r-a)\), and recall the degree four polynomial \(L\) and radial function \(w\) there. The omitted field is \((F_0+i w L(\cos\theta))/r\). Its interior zeros are four disjoint latitude circles on \(r=c\) at the four simple roots \(t_i\) of \(L\) in \((-1,1)\). Their removal leaves a connected open set. Put \(B=F_0 w'-w F_0'\). In the shell,
\[
 J_r=B L(\cos\theta)/r^2,\quad
 J_\theta=-F_0 w\sin\theta\, L'(\cos\theta)/r^3,\quad J_\phi=0 .
\]
The vector with sole azimuthal component
\[
                  A_\phi={B\over 20 r}\sin\theta\,L'(\cos\theta)
\]
there, extended by zero elsewhere, is divergence free and has curl \(J\). This follows from \(B'=20F_0 w/r^2\) and the Legendre equation \(((1-t^2)L')'=-20 L\). Both \(B\) and \(B'\) vanish at the two endpoints. The factor \(\sin\theta\) supplies regularity at the axis. Thus it is exactly the potential in Proposition 491 since the difference is entire harmonic and decays.

Near each sphere the phase differential \(b\) extends smoothly from the shell by factoring out the radial distance, with nonvanishing real part of the remaining factor. Its zero-extension curl there is a surface term, killed by \(A=0\). At each interior circle the two real components are regular transverse coordinates. In such a chart the phase differential is \(d\arg(u+iv)\), whose exterior derivative is \(2\pi\) times oriented transverse point mass, as seen by integration around a small circle. Thus (492.2) gives
\[
      H=\sum_i\oint_{C_i} A\cdot dx
        ={2\pi w(c)\over20}\sum_i(1-t_i^2)|L'(t_i)|>0 .
\]
Indeed \(F_0'(c)=-1\), so the orientation from the two gradients is that of \(\operatorname{sgn}(L'(t_i))e_\phi\). This also checks the signs independently of a choice of phase lifts.

For a contrasting example take two consecutive positive zeros of \(j_1(r)+\beta y_1(r)\), \(\beta\) real and nonzero, and total
\[
                  U=(\omega_1+i\omega_2)(j_1(r)+\beta y_1(r)).
\]
These simple zeros exist by the sine and cosine formulas and ODE uniqueness. The incident coefficient in \(j_1\) is \(1+i\beta\), with outgoing coefficient \(-i\beta\) in \(j_1+i y_1\), so the two balls share nonzero scattered data. Here \(J=|U|^2\nabla\phi\) in the shell off the axis. Its dipole \(\tfrac12\int x\times J\) has positive axial component \(\tfrac12\int |U|^2\). In particular \(A\) has a nonzero exterior tail. Directly, the far expansion of \(N J=(4\pi|\,\cdot\,|)^{-1}*J\) has no monopole by \(\operatorname{div}J=0\), and \(\int x_i J_j\) is antisymmetric by the quadratic coordinate tests. Hence with \(m=\tfrac12\int x\times J\) its first term is \((m\times x)/(4\pi |x|^3)\). Curl gives \((3\omega(\omega\cdot m)-m)/(4\pi |x|^3)\).

Finally, in the stated axial original case the true field is rotation invariant by exterior uniqueness. The full shell current is meridional and invariant under every reflection through a plane containing the axis. The potential obtained by taking curl of its Newton potential changes by the opposite sign under reflections, hence is purely azimuthal and rotation invariant. Where its curl vanishes it has component \(C/r_\perp\) with \(r_\perp\) the cylindrical radius, locally with constant \(C\). Each connected complementary open region meets the axis, so continuity forces zero there (removing the axis from a connected open region does not disconnect it, by perturbing polygonal paths). The proof of (492.2) applies with the whole shell and its original \(b\) off zeros. Its action is positive by the traveling end. Inside the shell \(U\) is analytic, nonzero almost everywhere and the same curve-support proof applies. Since \(A=0\) on both boundaries, a nonzero interior line contribution is necessary. This shows why silence of this potential alone cannot stand in for a full physical uniqueness argument.

# Proposition 494. The squared cross product of the gradients has a continuous value density through every critical value

## statement

Let \(D\) be an original solid, write \(u+i v=U_D\), and use
\[
           \Omega=\nabla u\times\nabla v .
\]
On its full own fluid, take a smooth spatial weight \(\chi\) of compact support. For a match, one may instead use any whole omitted open set \(Q=G_D\setminus\bar E\), any union of its components or the upper fluid \(E\), with the same field restricted to that open set. Denote the choice by \(Y\). For **all** \(z\in\mathbb C\) put
\[
   C_{Y,\chi}(z)=
       \int_{\{x\in Y:U_D(x)=z,\ \Omega(x)\ne0\}}\chi|\Omega|\,d\mathcal H^1 .
\]
Then
\[
 (U_D)_*({\bf1}_Y\chi|\Omega|^2\,dx)=C_{Y,\chi}(z)\,d^2z,
 \qquad C_{Y,\chi}\in C^{0,\beta}(\mathbb C)\quad(0<\beta<1/2).         \tag{494.1}
\]
For a bounded \(Y\) in this list take \(\chi=1\) on the housing and omit the subscript \(\chi\). Then, with the integral taken off \(U_D=z\),
\[
  2\pi C_Y(z)=\int_Y
       \left(k^2 J_U-\sum_{\ell=1}^3 J_{\partial_\ell U}\right)
                     \cdot\Im{\nabla U\over U-z}\,dx,\qquad
             J_g=\Im(\bar g\nabla g).                                \tag{494.2}
\]
This is a nonnegative identity on every true omitted region, even for \(z=0\) with arbitrarily complicated physical zero sets. No circulation of a singular unweighted line integral at a critical value is assumed.

## proof

The field is smooth up to the own wall with smooth local extensions. On the boundary of \(Y\), \(\Omega=0\). This holds on the own wall by Dirichlet data, and on the exposed wall in the own fluid by vanishing there and tangential differentiation. At intersections use continuity on the own side. The boundary of a union of components here adds no points in the interior of the open set from which they were selected. We give the quantitative fiber argument on these smooth local extensions, retaining only points in \(Y\). The devices of Taylor cubes and integral geometry also occur in Y. Yomdin, *Global bounds for the Betti numbers of regular fibers of differentiable mappings*, Topology 24 (1985), 145–152, DOI 10.1016/0040-9383(85)90051-5, proofs of Theorems 1.1 and 4.1, no arXiv. We need a local derivative threshold at every value in place of a bound in terms of distance to the set of critical values. The following proof is independent of those theorems.

For every small \(\epsilon>0\) and every \(0<t<1\), in a fixed compact housing the length at a given value with \(|\Omega|\ge t\) is at most \(C_\epsilon t^{-\epsilon}\), uniformly in the value. To see this, use finitely many smaller boxes in charts with bounded smooth extensions to larger boxes. On the part where \(|\Omega_i|\ge|\Omega|/\sqrt3\), projection of the regular curve to \(x_i\) has absolute tangential derivative at least \(1/\sqrt3\). It suffices by one-dimensional area integration to bound the number of preimages in each coordinate section with the corresponding two-by-two determinant at least \(t/\sqrt3\) in absolute value. This holds without any finiteness assumption on the rank-deficient fibers.

On the section the smallest singular value at a counted point is at least \(c t\) by the upper derivative bound. Such roots are separated by at least \(c' t\) by Taylor's formula. Partition into squares of side \(t^\eta\), \(0<2\eta<\epsilon<1\). On each doubled square a Taylor polynomial of sufficiently high fixed degree \(m\) approximates the map with value error \(o(t^2)\) and derivative error \(o(t)\), by taking \(m\eta>2\). Each counted preimage persists for that polynomial and all sufficiently small coefficient perturbations in a disk of radius \(c'' t\) around it. Indeed precondition the root equation by the inverse derivative at the point and subtract it from the identity. This gives a contraction with Lipschitz bound \(1/2\) on the disk for small fixed \(c''\), and displacement \(o(t)\) at its center. These disks are disjoint for a small enough choice. To bound the number, perturb the two polynomial coordinates by adding nonzero arbitrarily small multiples of \(x^{m+1},y^{m+1}\) respectively in the two section variables. The quotient polynomial algebra by the two perturbed level equations has dimension at most \((m+1)^2\), since either power of degree \(m+1\) reduces to lower total degree. Evaluation at any finite set of distinct real roots is onto the full space of scalar lists by polynomial interpolation. Thus there are at most \((m+1)^2\) roots per square. Summing proves the length estimate, with bounded larger \(t\) handled by separation. A dyadic sum now bounds the contribution from \(0<|\Omega|\le t\) by \(C_\epsilon t^{1-\epsilon}\).

On the complement use a smooth weight
\(a_t=\chi\,\eta_0(|\Omega|/t)|\Omega|\)
with \(\eta_0=0\) up to one and \(\eta_0=1\) from two onwards. Its fiber integral is smooth in \(z\) by compact submersion charts in \(Y\). For a unit target vector \(e\) the lift \(X=(DU)^t(DU(DU)^t)^{-1}e\) moves the levels with unit velocity in that direction, where \(DU\) is the real two-row differential. On the charts
\[
       |X|\le C/|\Omega|,\qquad |\nabla X|\le C/|\Omega|^2 .
\]
For the second bound differentiate the right inverse \(B=M^t(MM^t)^{-1}\) of \(M=DU\), obtaining
\(dB=(I-BM)dM^t(MM^t)^{-1}-B\,dM\,B\).
Differentiate the weighted length by this flow, cutting the lift off outside a neighborhood of the support. The integrand is \(X\cdot\nabla a_t+a_t\,\operatorname{div}_{\rm curve}X\), bounded by \(C/t\), since \(|\nabla a_t|\le C\). Thus the integral has Lipschitz constant \(C_\epsilon t^{-1-\epsilon}\). Taking \(t=|z-z'|^{1/2}\) proves the asserted Hölder estimate. The measure identity in (494.1) is coarea on the submersion charts, the remaining spatial integrand being zero.

For (494.2), direct vector differentiation using the two Helmholtz equations gives
\[
         \operatorname{curl}\Omega
                    =k^2J_U-\sum_\ell J_{\partial_\ell U}.
\]
Extension of \(\Omega\) by zero from bounded \(Y\) is Lipschitz since it vanishes on the boundary and has bounded first derivatives. Its curl is the indicated ordinary curl extended by zero. For \(\delta>0\) the field
\[
                 B_\delta={\Im(\overline{U-z}\nabla U)\over |U-z|^2+\delta^2}
\]
has curl \(2\delta^2\Omega/(|U-z|^2+\delta^2)^2\). Integrate by parts against the extended \(\Omega\), using ordinary smooth extensions of \(U\) near the compact closure. By (494.1) the limit of the right pairing is \(2\pi C_Y(z)\), since the planar kernel \(2\delta^2/(|w|^2+\delta^2)^2\) has total mass \(2\pi\) and concentrates at zero.

For each \(z\), the phase gradient of \(U-z\) is integrable on the housing. The angle-patch argument of (492.1), also given uniformly in the shift in native 73-PC7a, applies. At an interior point all rotated real quadratures are analytic and nonconstant, so some positive-order derivative is nonzero for each, unchanged by the constant shift. At the physical wall use the same finite boundary order. Cut the projective angles into finitely many pieces as there and apply Rolle over the line segments to the shifted scalar. The level itself has volume zero by nonconstancy and analyticity. This integrable bound dominates \(|B_\delta|\) off that level and proves (494.2).

# Proposition 495. Recovery of the full complex column by two weighted lengths at any approach to the unit circle

## statement

For an actual original experiment put \(f(\omega)=F_D(\omega)/(4\pi)\). Let \(B\) be any smooth angular test and take smooth spatial weights equal outside a fixed ball to
\[
                  \chi_m(x)=B(\hat x)e^{-im k(|x|-d\cdot x)},\qquad m=0,1 ,
\]
with any smooth completion inside. Write \(C_m(z)\) for the weighted fiber integral in Proposition 494 on the full own exterior using \(\chi_m\). This is well-defined at every \(|z|\ne1\), by the uniform far asymptotic. With \(\sigma=\pm1\), uniformly in \(\alpha\) one has
\[
\begin{split}
 \lim_{\delta\downarrow0}\delta^2 C_0((1+\sigma\delta)e^{i\alpha})
   &= {k^4\over6\pi^2}\int_{S^2} B(\omega)\big(1-(d\cdot\omega)^2\big)|f(\omega)|^3\,d\omega,\\
 \lim_{\delta\downarrow0}\delta^2 C_1((1+\sigma\delta)e^{i\alpha})
   &= {\sigma k^4\over32\pi}\int_{S^2} B(\omega)\big(1-(d\cdot\omega)^2\big)
                                       |f(\omega)|^2 f(\omega)\,d\omega .
\end{split}                                                         \tag{495.1}
\]
These include critical values and arbitrary angular tests through both poles and all dark directions. Thus the two limit functionals recover the complex FF4 by division on the bright nonpolar set and continuity elsewhere. With constant weight one the first limit is strictly positive, giving rank-two preimages of **every** value sufficiently close to and off the incident circle.

## proof

For \(x=r\omega\) put \(\mu=d\cdot\omega\), \(t=kr\mu,\ s=kr(1-\mu)\). From the outgoing expansion with derivatives,
\[
 U=e^{it}\left(1+e^{is}f/r+O(r^{-2})\right),\qquad
 \Omega=k^2(d\times\omega)\Im(e^{is}f)/r+O(r^{-2}).
\]
Here \(\Omega=(\overline{\nabla U}\times\nabla U)/(2i)\). At any fixed number of Cartesian derivatives the corrections in the first formula in parentheses after 1 are \(O(1/r)\), by the compact true layer formula. We first compute weak limits in \(y=(|z|-1)/\delta\ne0\) and \(\alpha=\arg z\), then prove uniformity. Native 51-NL7 treats a related weak occupation for the demodulated field and one rapidly oscillating phase.

Test the densities
\[
               \delta^2(1+\delta y) C_m((1+\delta y)e^{i\alpha})
\]
against a continuous compact test \(g(y,\alpha)\) away from \(y=0\). By (494.1) this is the spatial integral of \(\delta\chi_m|\Omega|^2 g((|U|-1)/\delta,\arg U)\). Put \(\rho=\delta r\). The tail at large \(\rho\) vanishes, since \(||U|-1|\le C/r\) there. The contribution for \(\rho<\eta\) is \(O(\eta+\delta)\) using the gradient estimate and smoothness in the fixed housing. On compact positive \(\rho\) intervals the leading integral uses
\[
 k^4 B(\omega)(1-\mu^2)e^{-ims}\Im(e^{is}f)^2
                 g\left(\Re(e^{is}f)/\rho,t\right)\,d\rho\,d\omega .
\]
Average \(s,t\) independently modulo \(2\pi\). Indeed for integers \(a,b\) not both zero the coefficient \(a(1-\mu)+b\mu\) vanishes at most at one latitude. A Fourier mode in the phases averages to zero by the ordinary oscillatory integral in \(\rho\) and dominated convergence in angle. Uniform approximation by trigonometric polynomials in the phase variables proves the assertion.

At \(f\ne0\), substitute \(\tau=s+\arg f\) and \(y=|f|\cos\tau/\rho\). The \(t\) average is uniform \(d\alpha/(2\pi)\). For the half-axis of sign \(\sigma\) the remaining phase factors, after taking out \(|f|^3(f/|f|)^m\) and \(dy/y^2\), are
\[
 {1\over2\pi}\int_{\sigma\cos\tau>0}
           e^{-im\tau}|\cos\tau|\sin^2\tau\,d\tau
     =\begin{cases}1/(3\pi)&m=0,\\ \sigma/16&m=1 .\end{cases}
\]
At zeros of \(f\) the leading contribution is zero. This gives the claimed constants in the weak limit with factor \(y^{-2}\).

To obtain pointwise uniformity, use a smooth partition of unity by fixed-size spatial boxes of bounded overlap, chosen so small that the argument has a single branch on each remote enlarged box and its variation is less than \(\pi/2\). Put \(R\) equal to the radius of the box center. On the translated box use the real two-component map
\[
                   G=(\arg U, R(|U|-1)).
\]
After subtracting a multiple of \(2\pi\) in the first entry its derivatives through any prescribed finite order and its values are bounded uniformly in the box. This follows by taking the smooth logarithm of \(e^{-ikd\cdot x}U\) near 1. The cross Jacobian has magnitude \(R|\Omega|/|U|\). The weights, including the partition, are uniformly bounded with all fixed derivatives. The proof of (494.1) on a smooth box with interior weight uses just such bounds on an enlarged box. Thus the contribution of this box to \(C_m(z)\) is \(|z|/R\) times a function of \((\alpha,R(|z|-1))\) bounded uniformly in \(C^{0,\beta}\) for any fixed \(0<\beta<1/2\), with the angle understood periodically. This follows directly by integrating the rescaled cross Jacobian on the same fiber. The angular branches can be periodized with uniformly bounded overlap.

For \(y\) in a fixed compact set away from zero only boxes with \(R\le C/\delta\) can contribute. Consequently the rescaling \((\alpha,y)\mapsto(\alpha,R\delta y)\) has bounded norm there. The sum of \(\delta^2/R\) over those remote boxes is bounded, by counting \(O((1+j)^2)\) centers in the \(j\)-th unit annulus. Proposition 494 also controls the fixed housing. This proves equicontinuity and uniform boundedness on compact sets away from zero. The weak limits, continuous there, are therefore locally uniform. Evaluate at \(y=\sigma\). The first limit for \(B=1\) is positive by nontrivial radiation and continuity. The measured scale in this calculation is the original single unit plane.

Any bounded omitted region contributes a bounded Hölder function of the target at this circle, by Proposition 494. The divergent coefficients in (495.1) cannot distinguish that addition.
