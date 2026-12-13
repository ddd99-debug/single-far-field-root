# An open disk of mixed fluxes on closed value curves, with the exact period from the measured column

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\). Suppose two different original bodies have identical full complex FF4. For one of them \(D\), with its true \(U=U_D\), there is a bounded component \(W\) of \(\{U\ne0\}\) off the unbounded joint fluid, as proved in the appendix. Use any such component, without any assumption on the regularity of its frontier. The assertions below refer to the same physical field throughout its own fluid \(G_D\).

Take any \(\theta\in S^2\), put \(h=e^{ik\theta\cdot x}\), \(V=U/h\), and use the Hermitian current, conjugate linear in its first variable,
\[
 K(f,g)=\frac{\bar f\nabla g-g\nabla\bar f}{2i},\qquad J_f=K(f,f).
\]
Set
\[
 R=\max_{\overline W}|V|,\qquad
 H=\frac1{2\pi}\int_W |J_U|^2/|U|^2\,dx>0,\qquad F=F_D(\theta;d).
\]
For almost every complex number \(w\) in the disk
\[
                               |w|<H/(2R)                            \tag{1}
\]
there is a nonzero regular value \(z\) of \(V|_W\), with nonempty compact oriented link \(C_z=\{V=z\}\cap W\) as in the appendix, having all the following properties.

* For almost every angle \(\gamma\), the preimage **inside \(W\)** of \(z+e^{i\gamma}[0,\infty)\) is a compact oriented smooth surface \(\Sigma\) with boundary \(C_z\), allowing disconnected surfaces and closed components. Orient it by increasing \(\Im(e^{-i\gamma}(V-z))\). Write \(U_z=U-zh\). The same number \(C\) and same negative number \(A\) work for all these surfaces in the identities
\[
 \int_\Sigma K(h,U_z)\cdot n=w,\qquad
 \int_\Sigma J_{U_z}\cdot n=C\ \ge H-2R|w|>0,\qquad
 \int_\Sigma J_h\cdot n=A<-\pi/k.                                   \tag{2}
\]
Surface measure is understood in all flux integrals. At \(\theta=d\), \(U_z=s_D+(1-z)p_d\) with \(p_d=e^{ikd\cdot x}\). The letter \(w\) specifies a flux, and does not change the experiment.
* On this link of length \(L\), write \(D_V=|\nabla\Re V\times\nabla\Im V|\). Then
\[
        -2A>\max_{\alpha\in\mathbb R}
                \int_{C_z}\frac{|\nabla\Re(e^{-i\alpha}V)|^2}{D_V}\,ds
               \ \ge L>2\pi/k.                                     \tag{3}
\]
* On **any** compact oriented piecewise smooth spanning surface in \(G_D\) with the same oriented boundary, the exact possible flux triples in the order of (2) are
\[
                \big( w+m\,iF/2,\quad C+m\Im(\bar z F),\quad A \big),
                                      \qquad m\in\mathbb Z .         \tag{4}
\]
Here surfaces may be finite sums, with integer multiplicities. No ambiguity beyond the indicated period is allowed, even for an arbitrary genus of \(D\) or hidden bounded common-fluid components. All triples occur in this class. In particular \(w\) modulo this lattice is independent of the spanning choice. At \(\theta=d\) the period is nonzero.
* On an open subset of full area in the disk (1), the witnessed \(z\) can be chosen locally smoothly with invertible real differential as a function of \(w\).

Thus the same physical matching hypothesis forces a two-real-dimensional family of aperture tests with both signs of the diagonal currents and a specified mixed period. It does not imply that any of the links can be located in the known common exterior. This is a necessary condition for the original problem.

## Proof

### 1. Flux potentials for the three currents

Apply the value-plane argument of the appendix with the unit-modulus \(h\) of the statement. Let \(\Phi\) denote its compact continuous potential, so \(\Phi(0)=H\), and \(A(\cdot)\) its signed area multiplied by \(k\). Use \(\mathcal J\) for rotation by \(\pi/2\). For a smooth divergence-free real or complex current \(J\) near the interior of \(W\), bounded there, write \(\Psi_J\) for the compactly supported solution of
\[
                   -\mathcal J\nabla\Psi_J
                       = V_*\big((J\cdot\nabla V_i)_{i=1,2}\,dx|_W\big).
\]
This exists by the argument of the appendix using \(f(V)-f(0)\in H^1_0(W)\), for real and imaginary parts. In the following applications the currents are bounded on \(W\), by the true field regularity, and divergence free by the Helmholtz equations. Denote
\[
                 A=\Psi_{J_h},\qquad B=\Psi_{K(h,U)},\qquad
                 D_0=\Psi_{J_U}.
\]

The potentials are smooth near every nonzero regular value. Indeed there the fibers are compact, and for a small closed neighborhood all preimages stay in a compact subset of \(W\). In a finite set of submersion charts and a partition of unity the smooth pushforward densities are obtained by integration over the remaining coordinate with smooth compactly supported factors. Thus the gradients of the potentials are smooth, and we use the corresponding smooth representatives there. The same argument applies to \(G\) in the appendix and hence to the Hessian of \(\Phi\). The exceptional values, including zero, form a closed set of planar measure zero, by this compactness off zero and Sard's theorem.

With \(z=x_1+i x_2\) also denoting a real column in dot products on the value plane, the exact formulas are
\[
       B=zA-\tfrac12(\Phi_{x_1}+i\Phi_{x_2}),\qquad
       D_0=\Phi-z\cdot\nabla\Phi+|z|^2 A.                             \tag{5}
\]
In fact
\[
  K(h,U)=VJ_h+\frac{1}{2i}\nabla V,\qquad
  J_U=|V|^2 J_h+V_1\nabla V_2-V_2\nabla V_1.
\]
Write \(l=(1,i)^t\). By coarea and the potential definitions,
\[
       \nabla B=z\nabla A+\frac{1}{2i}\mathcal J G l,\qquad
       \nabla D_0=|z|^2\nabla A+\mathcal J G\mathcal J z .
\]
Since \(\mathcal J G\mathcal J=-D^2\Phi+2AI_2\) and \(\mathcal J l=-i l\), these are exactly the gradients of (5). All calculations hold distributionally, so compact support eliminates constants even in different gaps of the image. In particular at each nonzero regular \(z\), using currents in which \(z\) is a fixed scalar,
\[
       \Psi_{K(h,U_z)}(z)=-\tfrac12(\Phi_{x_1}+i\Phi_{x_2})(z),
              \qquad \Psi_{J_{U_z}}(z)=\Phi(z).                       \tag{6}
\]

### 2. The actual surfaces at a prescribed regular value

Fix any nonzero regular value \(z\). Discard the one ray direction through zero. Sard's theorem applied to the angle of \(V-z\) away from the fiber gives, for almost all remaining angles, a regular preimage off the fiber. At the fiber use the two submersion coordinates. The resulting surface including the fiber is compact in \(W\) since the ray has positive distance from zero. Its indicated normal gives the correct link orientation: at the boundary the outward conormal points toward decreasing real coordinate of \(e^{-i\gamma}(V-z)\), after projection into the tangent plane. Normal crossed with that conormal points along \(\nabla V_1\times\nabla V_2\).

The flux of each of the above currents through this surface is exactly \(\Psi_J(z)\) for almost every such angle. Here is a justification that does not require regularity of all values on a ray. Write \(p\) for the density in the right side of the definition of \(\Psi_J\). For almost every \(\gamma\) the integral
\[
       \int_0^\infty p(z+t e^{i\gamma})\cdot\mathcal J e^{i\gamma}\,dt
                                                                         \tag{7}
\]
is the flux, identifying unit complex numbers with real columns. Indeed on the rank-two set use coarea for \(V\) and polar coordinates about \(z\), or equivalently coarea for the angle with gradient
\(\nabla\Im(e^{-i\gamma}(V-z))/|V-z|\) on the ray. Explicitly, integrating the flux against any bounded angular weight supported away from the direction of zero gives a volume integral of \(J\) paired against that angle gradient times the weight. Using the pushforward in that integral gives (7) with exactly the same weight. The factor \(1/|V-z|\) is locally integrable by submersion near the compact fiber. The rank-deficient set has volume zero and contributes nothing to these integrated fluxes. Compact support of the weight away from the direction through zero avoids the frontier of \(W\). Finally \(\Psi_J\in W^{1,1}\) with compact support is absolutely continuous on almost every such radial segment away from its center, by the Sobolev line property in polar charts. At the center we have smoothness. Thus (7) integrates \(-\partial_t\Psi_J\) to \(\Psi_J(z)\). Using the fixed three currents simultaneously gives (6) and the claimed identification for the displaced fields as well.

### 3. Selecting the mixed flux

We strengthen the supporting-slope argument of the appendix to ensure that almost all prescribed slopes have a smooth point of support with negative definite Hessian. For a real column \(p\) with \(|p|<H/R\), maximize
\[
                            \Phi(z)-p\cdot z
\]
over \(|z|\le R\). For a fixed strictly smaller closed slope disk, mollifications \(\Phi_\epsilon\) have interior maximizers over \(|z|\le R+\epsilon\), uniformly for small \(\epsilon\), since the boundary values of the mollification are zero and the central value tends to \(H\). Limits of maximizers are interior maximizers of the original function by uniform convergence and the strict margin.

Let \(K\) be the closed null exceptional value set from Section 1 in a fixed larger disk. Slopes in the smaller slope disk all of whose maximizers lie in \(K\) form a set of measure zero. In detail, for an open neighborhood \(O\) of \(K\), all maximizers of the mollified functions for any such fixed slope lie in \(O\) eventually. Otherwise compactness gives a limiting maximizer outside \(O\). The gradient image of the mollified negative semidefinite set in \(O\) has area at most \(4\int_O A_\epsilon^2\) by the area formula argument of the appendix. Take any sequence \(\epsilon\downarrow0\). The slopes under consideration belong to the lower limit of these images, so their outer measure is at most \(4\int_O A^2\) using \(L^2\) convergence. These images are measurable, for instance by taking a countable compact exhaustion of the relevant sets. Shrink \(O\) and use \(A\in L^2\). This proves the assertion. By Sard's theorem for the smooth gradient map off \(K\), excluding a further null set of slopes, every such regular maximizer has nonsingular Hessian, hence negative definite there. Exhaust the open slope disk by the smaller closed ones.

Now choose \(p=-2(\Re w,\Im w)^t\). We obtain for almost every \(w\) in (1) a nonzero regular value \(z\) such that
\[
       \nabla\Phi(z)=p,\quad D^2\Phi(z)<0,\quad
           C=\Phi(z)\ge H+p\cdot z\ge H-2R|w| .
\]
By the Hessian formula this means \(-2A(z)>\lambda_{\max}(G(z))\). In particular the fiber is nonempty since \(A\) is the signed projected area times \(k\), given on this regular set by the smooth coarea formula with the global vector potential \(k(\theta\times x)/2\). The simultaneous quadrature inequality and \(\lambda_{\max}\ge L\) follow as in the appendix. For the whole oriented link one has
\[
                        |A|\le k L^2/(4\pi).
\]
For example subtract the mean position on each arclength circle in the area integral and use Cauchy–Schwarz and the periodic mean-zero Wirtinger inequality. Sum the individual squared lengths and bound by the square of their sum. This gives \(L>2\pi/k,\ A<-\pi/k\). It proves (2)–(3) by (6) and Section 2.

For local smooth selection we record why the supporting inequality also persists. The convex function of \(p\) given by the maximum on the original disk is Lipschitz there (indeed globally as a function of the slope). At differentiability points the maximizer is unique, since each maximizing \(z\) supplies the subgradient \(-z\). By the Lipschitz differentiability theorem we may assume this additionally outside a null set. At a unique regular maximizer with negative definite Hessian, all maximizers for sufficiently close slopes stay in a small neighborhood of this point by compactness and uniqueness. The inverse function theorem for \(\nabla\Phi\) then gives the unique local smooth selection with invertible differential. Taking the union of these neighborhoods proves the open full-area assertion.

### 4. Exact period of the measured experiment

Each current is divergence free in \(G_D\). Differences of compact oriented spanning surfaces with the same oriented boundary are closed cycles in \(G_D\); their flux equals an integer times the flux on a large sphere with outward orientation, with the **same integer** for all the currents. One may use the standard homology of a connected obstacle exterior by Alexander duality with \(\bar D\cup\{\infty\}\) in the three-sphere. This compact locally contractible set has two components, so \(H_2(G_D;\mathbb Z)=\mathbb Z\), and a large sphere is primitive since it has degree one about a point of \(D\). Integrating the closed flux two-forms gives the assertion by Stokes. Equivalently one may extend the currents after cutting off to zero very near \(\bar D\), avoiding the given cycle, and use its constant integer winding on the connected neighborhood of \(\bar D\) containing the artificial divergence. Every multiple can be added by adjoining copies of large spheres.

The spherical flux of \(J_h=k\theta\) is zero, and that of \(J_U\) is zero by the true Dirichlet wall. For the mixed term,
\[
             \int_{S_{\rm large}} K(h,U)\cdot n
             =\frac{1}{2i}\int_{\partial D}e^{-ik\theta\cdot x}
                                      \partial_n U\,dS=iF/2 .
\]
The last equality follows directly from the negative outgoing single layer of the true pressure and the stated FF4 normalization. For clarity, the zero extension of the total has Helmholtz source \((\partial_n U)dS\), the outgoing fundamental solution has source minus a point mass, and whole-space outgoing uniqueness gives this representation of the scattered part. Substitution into \(U_z=U-zh\) gives (4). At \(\theta=d\) the period is nonzero since the optical identity in this convention is
\(\Im F_D(d;d)=k\|F_D(\cdot;d)\|_2^2/(16\pi^2)>0\).
Indeed the flux of \(J_{U-h}\) on the large sphere is \(-2\Re(iF_D(d;d)/2)\) by the calculation above, and its limit is the right side by radiation. Identically zero far field is excluded by the plane and the zero trace. This proves the theorem.

### Appendix. Scalar potential, rank, compact component and integrability


# A scalar potential on the complex value plane of every missing nonzero component

### Appendix statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\). If two distinct original obstacles have the same full complex column, then for one of them, say \(D\), its true total \(U\) has a bounded component \(W\) of \(\{U\ne0\}\) in its own exterior, disjoint from the unbounded common exterior. All the following assertions apply to **every** bounded nonzero component of this true field. No smoothness of the boundary of that component is required.

Allow any auxiliary, possibly complex, Helmholtz solution \(h\) on a neighborhood of \(\overline W\), nonzero there, admitting a smooth real phase there. It is a test, with no change to the measured experiment. Write
\[
 V=U/h,\quad V_1=\Re V,\quad V_2=\Im V,\quad
 \alpha=|h|^2,\quad J_h=\Im(\bar h\nabla h),\quad
 R=\max_{\overline W}|V|,\qquad
 E=\int_W\frac{|\Im(\bar U\nabla U)|^2}{|U|^2}\,dx.
\]
Use tests with \(V\) of real rank two at some point of \(W\). This last condition is automatic for all of the exponential tests specified below. Use the following data on the **same** regular fiber for every entry of a symmetric matrix:
\[
 \begin{split}
    C_z&=\{x\in W: V(x)=z\},\qquad
    D_V=|\nabla V_1\times\nabla V_2|,\\
    G_{ij}(z)&=\int_{C_z}\frac{\alpha\,\nabla V_i\cdot\nabla V_j}{D_V}\,ds,\qquad
    L(z)=\int_{C_z}\alpha\,ds .
 \end{split}
\]
For nonzero regular values these are finite unions of closed smooth curves, oriented by \(\nabla V_1\times\nabla V_2\). Empty fibers give zero. Define \(A\) uniquely by
\[
             (\partial_2 A,-\partial_1 A)_i
                    =V_*\big((J_h\cdot\nabla V_i)\,dx|_W\big),
       \qquad A=0\text{ outside a compact set},                       \tag{1}
\]
as a two-component distribution. Whenever \(\operatorname{curl}B=J_h\) on a neighborhood of \(\overline W\), this is simply
\[
                              A(z)=\int_{C_z} B\cdot dx
\]
almost everywhere. There is no global vector potential requirement in (1).

There is a compactly supported continuous real function \(\Phi\) on the value plane, in \(W^{2,1}\), with
\[
       D^2\Phi=\mathcal J^t(G+2A I_2)\mathcal J,\qquad
       \mathcal J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
       \boxed{\ \Phi(0)=E/(2\pi)>0\ } .                              \tag{2}
\]
The central value is independent of the test, including its amplitude. Write \(\lambda_1\le\lambda_2\) for the eigenvalues of \(G\), and \(t_+=\max(t,0)\). The quantitative consequence is
\[
 \begin{split}
 \int_{\mathbb C}(-2A-L)_+^2\,d^2z
   &\ \ge\ \int_{\mathbb C}(-2A-\lambda_1)_+(-2A-\lambda_2)_+\,d^2z\\
   &\ \ge\ \frac{E^2}{4\pi R^2}.                                    \tag{3}
 \end{split}
\]
In particular on a positive-area set of regular values,
\[
              -2 A(z)>
        \int_{C_z}\frac{\alpha|\nabla\Re(e^{-i\theta} V)|^2}{D_V}\,ds
                    \quad\text{for every real }\theta.              \tag{4}
\]
There is no choice of different values for different real quadratures in this inequality.

All tests \(h=e^{ik(a+i b)\cdot x}\) with **real** \(a,b\), \(a\cdot b=0\) and \(|a|^2-|b|^2=1\), are allowed. For \(b=0\), \(A\) is \(k\) times the total signed area with multiplicity in projection perpendicular to \(a\). For \(b\ne0\), set
\[
              c=(b\times a)/(|b||a|),\qquad \alpha=e^{-2k b\cdot x}.
\]
On the value set where the second integrand in (3) is positive the weighted directed lengths obey
\[
   \frac{\int_{C_z}\alpha(1+c\cdot T)\,ds}{L(z)}
                  <1-\frac{|b|}{\sqrt{1+|b|^2}},                    \tag{5}
\]
where \(T\) is oriented unit tangent. Thus the test can demand arbitrarily small weighted mean square deviation from one prescribed unit tangent. Moreover the set in (5) selected by that positive integrand carries
\[
              \int_{\{-2A>\lambda_2\}} L(z)^2\,d^2z
             \ \ge\ \frac{E^2}{4\pi R^2 (|a|/|b|-1)^2}.             \tag{6}
\]
Both the weighting and the fibers depend on the test.

These are restrictions on an actual possible hidden component. They do not identify its interior level curves from the measured column or by themselves exclude all two-wall eigenfields.

### Appendix proof

### 1. A true bounded component and the test fields

Let \(D,D'\) be a distinct matching pair, labeled so \(D'\setminus\bar D\) is nonempty, possible by the smooth one-sided boundaries. Write \(O\) for the unbounded joint fluid. Equality in \(O\) follows from Rellich uniqueness and continuation. In the own fluid of \(D\) the relative frontier of \(O\) lies on the other wall and has \(U=0\) by the continuous limits. Indeed any point of the joint fluid has a connected neighborhood in it. A point of \(D'\setminus\bar D\) where \(U\ne0\) exists by unique continuation from the incident end. Its nonzero component cannot meet \(O\), and is bounded since all sufficiently distant points are in \(O\). This argument does not use equality in any bounded joint fluid.

Now take any bounded nonzero component \(W\). The zero extension of its restriction of \(U\) is Lipschitz with compact support, by local smoothness to the wall, bounded gradient on the relevant compact part of the closure and zero trace on the whole frontier of \(W\). One may use segments to a first exit to obtain the Lipschitz bound, including when a segment between points in \(W\) leaves it. The same holds for \(V\). Each restriction belongs to \(H^1_0(W)\): truncate the modulus from below by replacing a complex function \(f\) by \((1-\epsilon/|f|)_+ f\), extended by zero at its zeros. These Lipschitz functions have compact support in \(W\), and converge in \(H^1\) by bounded derivatives of the truncation and dominated convergence. In particular
\[
 \int_W |\nabla U|^2=k^2\int_W |U|^2,\qquad
 \int_W\Im(\bar U\nabla U)\cdot\nabla\psi=0                          \tag{7}
\]
for any smooth real \(\psi\) near the closure, using the test \(U\psi\) in the weak equation. If \(E=0\), the phase is locally constant on \(W\), so a fixed real quadrature is zero there and hence on the connected own fluid. This contradicts the coefficient-one incident plane plus a decaying scattered wave at infinity. Thus \(E>0\).

We verify the exponential rank assertion. Rank at most one throughout \(W\) would extend by real analyticity of all minors to the entire own exterior. At the incident end write
\[
       V=e^{k b\cdot x+ik(d-a)\cdot x}(1+\epsilon(x)),
           \qquad \epsilon=e^{-ikd\cdot x}s_D(x).
\]
Here \(\epsilon\) and its gradient are \(O(1/|x|)\). If \(b\ne0\), \(b,d-a\) are independent, since \(a\cdot(d-a)<0\) and \(a\cdot b=0\). Hence the two gradients of log modulus and local phase are independent for large \(|x|\). In the remaining case \(b=0\) we treat nonforward and forward real directions separately.

For \(a\ne d\) choose \(\omega\ne d\) with \(F_D(\omega;d)\ne0\) and \(\omega-d\) not parallel to \(d-a\). This is possible since the far field cannot vanish identically by the boundary condition and Rellich uniqueness. At \(x=t\omega\),
\[
 \nabla\epsilon=ik(\omega-d)\frac{e^{ikt(1-d\cdot\omega)}}{4\pi t}
                                    F_D(\omega;d)+O(t^{-2}).
\]
Choose a sequence of \(t\)'s tending to infinity making the real part of the scalar numerator nonzero with fixed magnitude. The log-modulus gradient and the phase gradient \(k(d-a)+O(1/t)\) are then independent. For \(a=d\) put \(s=t(1-d\cdot\omega)\) and vary \(s,\omega\) independently away from \(d\). Then
\[
     V=1+e^{iks}\big(f(\omega)/s+O(s^{-2})\big),\qquad
             f=(1-d\cdot\omega)F_D(\omega;d)/(4\pi).
\]
The expansion in parentheses differentiates termwise in angular coordinates and in \(s^{-1}\), locally away from \(d\), by the outgoing representation over a fixed sphere (after phase removal the compact-source kernel expansion converges for large radius). The modulus squared of \(f\) is nonconstant since it vanishes at \(d\) and is positive somewhere. Take an angular derivative \(\partial\) with \(\Re(\bar f\,\partial f)\ne0\). The leading two real-plane derivative vectors after rotation and rescaling are \(ik f,\partial f\), which are independent. This proves the rank assertion.

### 2. The equilibrium identity on the value plane

Under the rank condition the Jacobian is positive almost everywhere on \(W\), since a nontrivial analytic minor has a null zero set. Nonzero regular fibers are compact in \(W\), hence finite unions of smooth circles. The critical values are null by Sard's theorem. By coarea \(G\) is an integrable positive semidefinite matrix density, the pushforward of \(\alpha\,(\nabla V_i\cdot\nabla V_j)_{ij}\,dx\). Likewise the right side \(P\) in (1) is an integrable vector density, supported in \(\{|z|\le R\}\). It has zero divergence: for smooth tests \(f\),
\[
                \int P\cdot\nabla f=\int_W J_h\cdot\nabla f(V)=0
\]
since \(\operatorname{div}J_h=0\) and \(f(V)-f(0)\in H^1_0(W)\). For this last membership one can repeat the truncation argument above, using the zero-gradient property almost everywhere on a zero set.

Consequently (1) has a unique compactly supported distributional solution in \(W^{1,1}\cap L^2\). Indeed mollify \(P\) and use an ordinary smooth potential of the curl-free rotated field, normalized to vanish outside the enlarged support disk. The gradients converge in \(L^1\), and the potentials are Cauchy in \(L^2\) by the planar inequality
\(\|A\|_2^2\le\|\partial_1 A\|_1\|\partial_2 A\|_1\)
for compact smooth functions, obtained by integrating on each coordinate line and multiplying. The limit vanishes off the disk and is unique. For a smooth vector potential \(B\), integration by parts with \(f(V)-f(0)\) and \(\operatorname{curl}B=J_h\) gives
\[
 \int_W J_h\cdot\nabla V_i\, f(V)
    =\int_W B\cdot\big(\nabla f(V)\times\nabla V_i\big).
\]
To justify the identity, apply the curl integration formula to \((f(V)-f(0))\nabla V_i\) by approximating the scalar factor in \(H^1_0\) and using the smooth interior gradient and its zero curl. The omitted constant contributes zero on the left by \(V_i\in H^1_0\). Coarea now gives (1) for the stated circulation with its indicated sign, hence that representation by uniqueness.

The quotient equation reads
\[
   \operatorname{div}(\alpha\nabla V_1)=2J_h\cdot\nabla V_2,\qquad
   \operatorname{div}(\alpha\nabla V_2)=-2J_h\cdot\nabla V_1.
\]
Use the same scalar tests \(f(V)-f(0)\) and again \(\int_W J_h\cdot\nabla V_i=0\). With divergence taken rowwise this gives
\[
               \operatorname{div}G=-2\mathcal J P=-2\nabla A .
\]
In particular \(H=G+2 A I_2\) is integrable with compact support and has zero divergence. Its rotation \(\mathcal J^t H\mathcal J\) is the Hessian of a compactly supported continuous function. To see this, mollify. The two rows of the rotated matrix are curl-free, so after integrating once, setting the primitives to zero outside the enlarged disk, symmetry makes the vector of primitives curl-free as well. Integrate again with the same normalization. The first primitives converge in \(L^2\) as above and the second converge uniformly since for compact smooth functions on the plane
\(\|f\|_\infty\le\|\partial_1\partial_2 f\|_1\).
Thus the claimed \(\Phi\in W^{2,1}\) exists and vanishes outside \(|z|\le R\).

### 3. The exact height

In polar directions \(\hat r,\hat\theta\) about any value \(z_0\), integration gives
\[
 4\pi\Phi(z_0)=
     \int_{\mathbb C} \big(G_{\hat\theta\hat\theta}
                                    -G_{\hat r\hat r}\big)\,d^2z
   =\int_W\alpha\big(|\nabla V|^2-2|\nabla|V-z_0||^2\big)\,dx .       \tag{8}
\]
Indeed the first difference equals \(D^2\Phi[\hat r,\hat r]-D^2\Phi[\hat\theta,\hat\theta]\); the scalar \(A\) cancels. For smooth compact potentials the circular integral drops the angular second derivative, leaving the radial integral of \(r\Phi_{rr}-\Phi_r\) with the angular integration understood, giving \(4\pi\Phi(z_0)\). Mollification gives the first identity by \(L^1\) convergence of Hessians and uniform convergence of potentials. The second is coarea, and the value fiber can be ignored by the almost everywhere rank condition.

Write \(\rho=|U|,\ H_0=|h|,\ b_U=\Im(\nabla U/U),\ b_h=\Im(\nabla h/h)\). Then
\[
 \begin{split}
 \int_W H_0^2|\nabla(\rho/H_0)|^2
 &=\int_W |\nabla\rho|^2+(\Delta H_0/H_0)\rho^2\\
 &=\int_W \rho^2(|b_h|^2-|b_U|^2).
 \end{split}
\]
The first equality is expansion and integration by parts using \(\rho\in H^1_0\). The second uses \(\Delta H_0/H_0=|b_h|^2-k^2\) and (7). At zero the right side of (8) is the difference of the angular energy \(\int_W\rho^2|b_U-b_h|^2\) and that radial energy. The mixed term vanishes by (7) applied to the real phase of \(h\). We obtain exactly \(2E\), proving (2).

### 4. A simultaneous estimate at regular values

Let \(\Phi_\epsilon\) be the convolution with a nonnegative smooth approximate identity supported in a disk of radius \(\epsilon\), and \(G_\epsilon,A_\epsilon\) the same convolutions. On \(|z|\le R+\epsilon\), for every slope vector \(p\) with \(|p|<\Phi_\epsilon(0)/(R+\epsilon)\) the function \(\Phi_\epsilon(z)-p\cdot z\) has an interior maximum for small \(\epsilon\), by the boundary values and positivity at zero. There \(\nabla\Phi_\epsilon=p\) and its Hessian is negative semidefinite. The area formula for this gradient on the negative semidefinite set therefore gives
\[
 \pi\,\frac{\Phi_\epsilon(0)^2}{(R+\epsilon)^2}
 \le \int_{\mathbb C}(-2A_\epsilon-\lambda_1(G_\epsilon))_+
                        (-2A_\epsilon-\lambda_2(G_\epsilon))_+\,d^2z.
\]
Indeed the integrand there is the absolute determinant, and it vanishes elsewhere. The integrand converges almost everywhere by differentiation of integrals and continuity of eigenvalues. Because \(G_\epsilon\ge0\) it is dominated by \(4A_\epsilon^2\), which converges in \(L^1\) by \(A\in L^2\). Uniform integrability on the fixed larger disk gives convergence of the integrals. This proves the second inequality in (3).

Pointwise on regular fibers
\[
                       \tfrac12\operatorname{tr}G\ge L
\]
since \(2D_V\le|\nabla V_1|^2+|\nabla V_2|^2\). The arithmetic-geometric mean bound on the two deficits where both are positive proves the first inequality. The set on which both are positive must have positive measure, and (4) is the Rayleigh quotient bound there after omission of the null exceptional set.

For the exponential tests \(J_h=k a\alpha\). If \(b=0\) use \(B=k(a\times x)/2\). If \(b\ne0\) take
\[
                    B=\frac{\alpha}{2|b|^2}(b\times a)
\]
whose curl equals \(J_h\) by direct differentiation. Thus \(-2A=-(|a|/|b|)\int_{C_z}\alpha\,c\cdot T\,ds\). On the selected set \(-2A>\lambda_2\ge L\), proving (5), and there \(-2A-L\le (|a|/|b|-1)L\). The same arithmetic-geometric mean bound now gives (6) from the positive lower estimate in (3). This completes the proof.

