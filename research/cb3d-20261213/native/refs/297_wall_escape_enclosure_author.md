# Wall access and monotone approximation by smooth enclosing obstacles

Let \(A\) be an arbitrary original smooth sound-soft obstacle. Fix exactly one unit-amplitude incident plane \(p=e^{ikd\cdot x}\), \(k>0\), and its full complex far field \(F_A\). Let \(U_A\) be the physical total in the connected own exterior \(G_A\). Write \(C_\infty\) for the unique unbounded component of \(\{U_A\ne0\}\) in \(G_A\). Uniqueness follows since the scattered part is \(O(1/r)\), so this component contains every sufficiently distant point. Write \(A_\delta=\{x:\operatorname{dist}(x,\bar A)\le\delta\}\).

The following three conditions are equivalent.

1. The closure of \(C_\infty\) misses the complete wall \(\partial A\).
2. For some \(\delta>0\) there exists a bounded connected compact hard set \(K\), with connected complement and \(A_\delta\subset\operatorname{int}K\), whose variational Dirichlet far field for the same original plane is precisely \(F_A\).
3. For some \(\delta>0\) there is a strictly decreasing sequence of original smooth CB solids \(\overline{B_{n+1}}\subset B_n\) with \(A_\delta\subset B_n\) for every \(n\), all in one ball, such that \(F_{B_n}\to F_A\) in \(L^2(S^2)\) for that single plane.

Their occurrence forces a strictly positive first-frequency difference. Let \(K\) be as in 2, or the compact intersection in 3, let \(F=F_A(k)=F_K(k)\), and write \(H=\partial_k(F_A-F_K)\) with the direction held fixed. Then in the original FF4 convention
\[
 H(d)-\frac{ik}{8\pi^2}\int_{S^2}H(\theta)\overline{F(\theta)}\,d\theta
   =2k\int_{K\setminus\bar A}|U_A|^2\,dx
   \ \ge\ 2k\int_{\operatorname{int}A_\delta\setminus\bar A}|U_A|^2\,dx>0 .   \tag{1}
\]
For any sequence in 3 the smooth fields \(F_{B_n}\) converge to \(F_K\) in every \(C^m(S^2)\) at \(k\), as do their first frequency derivatives. The statements do not require a regular boundary for \(K\), or a common bound on the genus, curvature, or charts of the smooth approximants.

## Constructing the compact enclosure

Assume 1. Compactness of the true wall gives a positive distance to \(\overline{C_\infty}\). The compact \(L=\mathbb R^3\setminus C_\infty\) then contains a neighborhood of \(A_\delta\) for sufficiently small \(\delta>0\). Let \(K\) be its connected component containing \(\bar A\); the closed \(\delta\)-neighborhood of the connected \(\bar A\) is connected and, after reducing \(\delta\), is contained in \(\operatorname{int}K\). Indeed every interior point of \(L\) that belongs to \(K\) has a small connected ball in \(K\). Consequently \(\partial K\subset\partial L\). Every point there belongs to \(G_A\), by the collar separation, and \(U_A=0\) there. A nonzero point in \(\partial C_\infty\cap G_A\) would have a connected nonzero neighborhood meeting \(C_\infty\).

The complement of \(K\) is connected. A component of \(\mathbb R^3\setminus K\) disjoint from the connected \(C_\infty\) would be an open connected subset of \(L\) with boundary in \(K\). Its connected closure would lie in \(L\) and meet \(K\), contradicting the maximality of the component \(K\).

On \(\mathbb R^3\setminus K\), restrict \(U_A\), and set it equal to zero on \(K\). In a fixed neighborhood of \(\partial K\) the original wave is analytic with bounded gradient. Its zero boundary values imply \(|U_A(x)|\le C\operatorname{dist}(x,K)\) just outside \(K\), by taking a nearest point and integrating along the short connecting segment in that neighborhood. Multiplying its restriction by a Lipschitz cutoff that vanishes within \(\epsilon\) of \(K\) and equals one beyond \(2\epsilon\) gives convergence in \(H^1\) after each compact localization. The extra derivative is bounded in a shrinking outer collar. This verifies the variational hard condition even for irregular features of \(K\). Connected-exterior outgoing uniqueness identifies the restriction as the actual hard scattering solution, giving 2.

Conversely, for any hard \(K\) in 2 let \(u_K^0\) be its variational zero-extended total. Its outer field agrees with \(U_A\) on the connected \(\mathbb R^3\setminus K\) by Rellich and unique continuation. On the open nonzero set of \(U_A\), \(v=u_K^0/U_A\) belongs to \(H^1_{\rm loc}\) and is zero or one almost everywhere. Differentiating \(v^2=v\) gives \(\nabla v=0\) almost everywhere. It is one almost everywhere on \(C_\infty\), by its value at large distances. Since \(u_K^0=0\) in the open collar of \(\bar A\) contained in \(K\), \(C_\infty\) cannot enter this collar. This proves 1 without needing classical traces at individual irregular points. The zero-or-one argument also appears for nonaxially illuminated bodies of revolution in compact-hard-realizers-revolution.md.

## Smooth exterior approximations and their scattering fields

Every bounded connected compact \(K\) with connected complement has a neighborhood basis of bounded connected smooth solids with connected full wall and exterior. Here are details suited to nested approximation. Given a bounded open neighborhood \(O\) of \(K\), choose a smaller neighborhood of \(K\) separated from \(O^c\). Each point of a large compact ball outside \(O\) can be joined to infinity by a path in \(\mathbb R^3\setminus K\), with positive clearance from \(K\). A small ball at the starting point can use the same path. Finitely many such balls show that there is an \(\epsilon>0\) so every point outside \(O\) can reach infinity in the complement of \(K_\epsilon\). Here \(K_\epsilon\) denotes the closed \(\epsilon\)-neighborhood, and points outside the large ball already escape directly.

Smoothly approximate the distance to \(K\) and take a small regular sublevel containing \(K\), with closure in \(K_\epsilon\cap O\). The connected \(K\) belongs to one open component. Retain this bounded component and fill its bounded complementary cavities. The fill stays inside \(O\), including its boundary, by the positive-clearance paths just obtained and the positive distance of the original smooth wall from \(O^c\). The closure of the resulting solid has connected exterior and its entire wall is connected and smooth. To see connectedness of this wall, each connected component of the original smooth boundary is a disjoint embedded closed surface separating space. A wall component adjacent to the unbounded exterior encloses the connected original material on its bounded side. Two disjoint such outer components would have to be nested, leaving the inner one's fluid side separated from infinity by the outer surface. All the other boundary components have been filled. Regular compact level surfaces have finitely many components. This construction inside successive shrinking open neighborhoods, also nested strictly inside the preceding smooth solid, gives \(\bar B_n\downarrow K\), \(K\subset B_n\). The same positive collar of \(A\) stays inside every \(B_n\).

Conversely a sequence in 3 has a nonempty bounded connected compact intersection \(K\) and its exterior is the increasing union of the connected \(G_{B_n}\), hence connected. Its intersection contains \(A_\delta\), so one can use any slightly smaller collar in 2. The following variational convergence applies in either direction. On a ball enclosing the materials with clearance let \(X_n\) be the local \(H^1\) space with zero Dirichlet data on \(\bar B_n\), represented by zero extension through the hard solid, with free trace on the outer sphere. Let \(X\) be the corresponding variational space for \(K\). Then \(X_n\uparrow X\) in the sense of dense increasing union. Indeed smooth tests vanishing in a neighborhood of \(K\) belong eventually to \(X_n\) by compactness and monotonicity; they are dense in \(X\) by the hard-condition definition, also for free outer traces using a cutoff near the fixed sphere.

On these spaces use the Helmholtz form with the outgoing spherical Dirichlet-to-Neumann operator \(T_k\):
\[
 a_k(u,v)=\int(\nabla u\cdot\nabla\bar v-k^2u\bar v)
                       -\langle T_k\gamma u,\gamma v\rangle .
\]
The plane supplies the smooth outer load \(\partial_\nu p-T_kp\). The form has a uniform Gårding estimate on every subspace with compact \(L^2\) terms in the ball and on the outer sphere. For example the principal diagonal of \(T_k\) on spherical harmonics is negative of order one, with bounded order-zero remainder. If the norms of the solutions were unbounded, their unit rescalings would have weak limits in \(X\) solving the homogeneous limiting equation by density. Real outgoing uniqueness on the connected complement gives zero; compactness of both \(L^2\) terms and the energy estimate contradict normalization. The same argument for the actual fields, using approximation of the limiting field by tests in \(X_n\), yields strong \(H^1\) convergence in the ball. The outgoing Cauchy representation on a sphere exterior to the housing and interior regularity in its annulus give convergence of far fields in every angular \(C^m\). This proves \(2\Rightarrow3\) and \(3\Rightarrow2\).

At \(k>0\) the form and load are differentiable in frequency, with bounded derivative on these common spaces, by the spherical outgoing operator or its Hankel diagonal. The same compactness contradiction gives a uniform inverse bound on \(X_n\) for general residuals tending to zero in the dual norm. Differentiating the equation gives the load derivative minus \(a_k'(u_n,\cdot)\), which converges by the strong convergence of \(u_n\). The limiting equation is the derivative of the invertible problem on \(X\). The same argument for this equation gives strong convergence of the derivatives and angular \(C^m\) convergence of their far fields. These steps use only the fixed \(k\) and local differentiability of the corresponding forward families.

## Strict slope at a shielding equality

For \(D=A,K\), differentiate the actual exterior equation while keeping \(D,d\) fixed. In the variational hard space \((\Delta+k^2)\dot U_D=-2kU_D\). On a large sphere the two total fields and their spatial derivatives at \(k\) agree. Subtract Green's identities on the two fluids using the differentiated field and the conjugate undifferentiated field as tests. This can be done on the ball using the two hard spaces, so neither boundary conormal of the rough compact need be defined. With \(Z=\dot U_A-\dot U_K\) outside the housing one obtains
\[
       \int_{S_r}\big(Z\partial_r\bar U_A-(\partial_r Z)\bar U_A\big)
                       =2k\int_{K\setminus\bar A}|U_A|^2\,dx .
\]
Both actual totals here are zero-extended in the respective energy identities. At \(k\), \(Z\) is outgoing with far field \(H\). Indeed the common incident derivative cancels, and the derivative of the outgoing fundamental solution acting on the zero difference of Cauchy data on a surrounding sphere contributes nothing. The Green flux against \(\bar p\) is \(H(d)\) in the displayed sign, by the representation of an outgoing solution. The flux against the conjugate common scattered field tends to \(-2ik(4\pi)^{-2}\int H\bar F\), by the outgoing asymptotics. This proves (1). The lower bound is strictly positive by the open material collar and interior unique continuation. In particular
\[
 \liminf_n\|\partial_k F_A-\partial_kF_{B_n}\|_\infty
 \ \ge\
 \frac{2k\int_{\operatorname{int}A_\delta\setminus\bar A}|U_A|^2\,dx}
 {1+\tfrac{k}{8\pi^2}\|F_A\|_{L^1(S^2)}}
\]
for every decreasing sequence in 3. The smooth strict-nesting frequency identity is proved in frequency-crossing-flux.md; the argument here takes the canonical possibly singular outer obstruction itself and its monotone smooth approximations.

A literal smooth enclosing match would imply 1 immediately. The equivalence does not promote a singular outer boundary to a smooth exactly matching one. Nor does small far-field error along 3 alone supply an exactly equal original pair. A proof that every original \(A\) has wall access would rule out all such monotone approximate enclosures with a fixed clearance. That universal assertion remains open here.

