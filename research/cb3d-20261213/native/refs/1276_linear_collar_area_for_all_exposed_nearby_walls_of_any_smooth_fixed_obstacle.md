# Linear collar area for actual secondary zeros at a smooth sound-soft wall

## Statement

Fix an arbitrary original smooth CB obstacle \(A\), with no analyticity, convexity or topology assumption. Write \(\Gamma=\partial A\) and \(G_A=\mathbb R^3\setminus\bar A\). In a compact positive wavenumber band take the coefficient-one plane at any given unit direction \(d\), with true total \(U=U_A(k,d)\). The following constants are uniform also in \(\phi\) for \(u=\Re(e^{-i\phi}U)\). For small \(\epsilon>0\), set
\[
 Y_\epsilon=\{y\in\Gamma:u(y+s\nu(y))=0\text{ for some }0<s\le\epsilon\},
\]
where \(\nu\) points into \(G_A\). The strict inequality on \(s\) excludes the wall itself.

There are \(C,\epsilon_0>0\) depending only on \(A\) and the band such that \(Y_\epsilon\) is covered by at most \(C/\epsilon\) ordinary balls of radius \(C\epsilon\) for \(0<\epsilon<\epsilon_0\). In particular
\[
 \operatorname{Vol}_3((Y_\epsilon)_\epsilon)\le C\epsilon^2,\qquad
 \operatorname{Area}_\Gamma((Y_\epsilon)_\epsilon\cap\Gamma)\le C\epsilon ,
 \tag{1}
\]
where the outer neighborhood is in ambient Euclidean space. For every smooth embedded surface piece \(P\subset G_A\) on which this same real quadrature vanishes,
\[
                   \mathcal H^2(P\cap\{0<\mathrm{dist}(x,\Gamma)\le\epsilon\})
                           \le C\epsilon.                                     \tag{2}
\]
The estimate holds for the union of any number of pairwise disjoint such pieces. Under a match of the full original complex far field, \(P\) can be the entire exposed rival wall in \(G_A\). It is the entire rival wall when \(A\) is strictly enclosed. An arbitrary crossed competitor may have hidden parts on which equality of fields is not available.

For any distinct matching original rival, the exposed joint contact link on \(\Gamma\) has \(\epsilon\)-neighborhood of volume at most \(C\epsilon^2\) and uniformly bounded total length. Every exposed smooth rival face has the local area bound \(C r^2\) in balls of radius \(r\le\epsilon_0\), throughout a fixed housing containing the exposed faces. These assertions do not require bounds on the curvature, size or genus of the competitor. The linear order of (2) cannot be improved for all single real quadratures: a true transverse secondary real sheet along a physical wall circle has area comparable to \(\epsilon\) in that collar. No such real sheet is asserted to be a complete second zero wall of the complex field.

## Proof

Use Fermi charts \(x=\chi(b,s)=y(b)+s\nu(y(b))\), with \(s\ge0\) in the fluid. In such charts \(u\) satisfies
\[
                 \partial_i(a^{ij}\partial_j u)+k^2 j u=0 ,
\]
where \(j>0\) is the smooth volume density and \(a=j g^{-1}\) for the Euclidean metric in these coordinates. The mixed normal-tangential entries vanish everywhere. Reflect \(u\) oddly and the block diagonal coefficients and density evenly across \(s=0\). The resulting real solution \(\tilde u\) solves the same divergence equation weakly on the full chart with Lipschitz leading coefficients. Splitting the weak integral into two half-charts gives this directly, since the difference of the reflected test functions has zero trace. Ellipticity, coefficient bounds and the finite smooth one-sided chart norms are uniform. Let the parameter range include \(\phi\in\mathbb R/2\pi\mathbb Z\). The solutions depend continuously in each local one-sided \(C^m\) norm on this compact parameter range by the fixed smooth Dirichlet solver. No such real quadrature vanishes identically in any fluid patch, since continuation would contradict its nondecaying real sinusoidal incident part along a suitable ray.

We use the effective singular-set estimate, equation (4) and Theorem 1.1 of A. Naber and D. Valtorta, *Volume estimates on the critical sets of solutions to elliptic PDEs*, Comm. Pure Appl. Math. 70 (2017), 1835–1897, https://doi.org/10.1002/cpa.21708. In a fixed smaller ball for a three-dimensional solution with uniformly Lipschitz leading coefficients and bounded lower-order coefficients it bounds the volume of the \(r\)-neighborhood of the effective singular set at scale \(r\) by \(C r^2\). The constant also depends on a fixed larger-scale frequency bound. In the conventions of their equation (4), membership follows if at the center \(y\) one has \(\tilde u(y)=0\) and \(r|\nabla\tilde u(y)|\) is less than a sufficiently small fixed constant times the root mean square of \(\tilde u\) on \(\partial B_{2r}(y)\). The infimum in their definition permits evaluation at the center. Fixed chart rescalings, or equivalent ellipsoids obtained by straightening the central leading matrix, only change constants in the argument below.

There is a common frequency bound on each of finitely many such chart balls. Choose the fixed radius small enough that the Dirichlet problem on the enlarged coordinate ball is coercive by Poincaré, including every allowed \(k^2j\). A solution vanishing on that sphere would vanish inside and then vanish on a fluid patch. Thus the nonnegative boundary mass at that radius is positive for each parameter and is bounded below by compactness and continuous dependence. The energy numerators are uniformly bounded there. This also gives the bound in the equivalent generalized frequency used for variable coefficients (positive weighted boundary mass, energy with bounded lower-order terms on fixed coefficient-adapted balls). The same coercivity and compactness apply to those fixed ellipsoids. Shrink the chart cover with overlapping margins so all moving centers considered lie in the smaller balls covered by the estimate.

**A second zero on one normal produces an effective singular center.** Fix a foot \(y=\chi(b_0,0)\) and let \(s\le\epsilon\) be a return. Rescale by \(r=M\epsilon\) about \((b_0,0)\), with \(M\) fixed below and \(\epsilon_0\) small. In the rescaled coordinates write \(v\) for \(\tilde u\). There is a uniform estimate
\[
 \sup_{B_{1/2}^+} |D^2 v|\le C_0
                       \left(\fint_{\partial B_2} |v|^2\right)^{1/2}.          \tag{3}
\]
On the positive half-ball use smooth boundary elliptic estimates on a smaller half-ball with zero Dirichlet values on its flat face, bounding second derivatives there by \(C\|v\|_{L^2(B_2)}\). The coefficients on the physical side have uniformly bounded fixed smooth norms after rescaling. To dominate the volume norm by the outer boundary norm for the reflected solution, solve the adjoint problem in the full ball with zero wall there and forcing \(v\). Coercivity and global \(H^2\) Dirichlet regularity on a smooth ball with uniformly Lipschitz leading coefficients give an \(H^2\) norm at most \(C\|v\|_{L^2(B_2)}\). Its conormal on the sphere is bounded in \(L^2\) by the same number. Integrating against \(v\) yields the asserted volume estimate, by Cauchy–Schwarz on the sphere. These estimates are unchanged with uniform constants on the fixed-eccentricity adapted ellipsoids, using a smaller half-ball on the physical side.

All tangential derivatives at the origin vanish. Along the normal \(v(0)=v((s/r)e_3)=0\). Taylor's formula with (3) therefore gives
\[
          |\nabla v(0)|\le C_1(s/r)
                     \left(\fint_{\partial B_2}|v|^2\right)^{1/2}.
\]
The gradient of the odd reflection at the boundary agrees with the physical gradient in these coordinates. The root mean square is positive by small-ball coercivity and nontriviality. Taking \(M\) large, independent of \(y,e,\phi,\epsilon\), gives the strict effective singular-set criterion at scale \(r\). The same argument allows a uniform chart metric change; the physical normal segment remains of length at most \(C s/r\), transverse to the flat wall with a uniform normal component.

Apply the cited volume bound for each chart. A maximal disjoint packing by chart balls of radius \(r/4\) centered in its portion of \(Y_\epsilon\) has at most \(C r^2/r^3=C/r\) members. Enlarging them covers that portion. A finite cover and the bi-Lipschitz coordinate bounds give the stated physical covering. The ambient volume and surface area estimates (1) follow because the fixed compact smooth wall has area \(O(r^2)\) in each such ball.

**Local area of the actual sheets.** For the fixed compact range of parameters and a fixed bounded closed piece of the fluid including the wall, smooth physical real zero sheets have area at most \(C t^2\) in every sufficiently small ball of radius \(t\). Here is a direct argument that also covers arbitrarily curved sheets. At every point some finite spatial derivative of \(u\) is nonzero. In the open fluid use analytic uniqueness. At the wall, flatness of all its one-sided smooth jets would give vanishing to infinite order of the reflected solution, contrary to strong unique continuation for the Lipschitz elliptic equation and its nontriviality. Use a smooth local extension of the one-sided solution to work in convex coordinate boxes against straight lines. Such an extension, continuous in the finitely many required smooth norms, can also be made up to any specified finite order by successive reflected dilations with coefficients matching the one-sided normal jets. It is used here only for counting zeros by Rolle's theorem, and need not satisfy the physical equation beyond the wall.

If the first nonzero tensor considered has order \(m>0\), its diagonal polynomial is nonzero on an open cone. Choose three linearly independent directions in that cone. For each direction the \(m\)-th derivative is bounded away from zero with fixed sign on a product of a spatial box and a parameter neighborhood. Each parallel line in that box consequently meets the zero set at most \(m\) times. For \(m=0\) there are no zeros nearby. Take a finite such product cover of the compact parameter-spatial region and a common Lebesgue radius. For any smooth embedded zero sheet the area formula for projection along each of the three directions bounds the integral of the absolute normal projection by \(m\) times the projected area of the ball. The sum of the three absolute normal projections is bounded below by a positive constant on all unit normals. This proves the uniform \(Ct^2\) bound in charts and hence in Euclidean space. It applies to disjoint pieces together because the number of intersections is a count of the whole zero set along each line.

Every point of a sheet at physical exterior distance at most \(\epsilon\) has a unique normal foot in \(Y_\epsilon\) in the fixed tubular collar. Hence all of it is in the union of the \(O(\epsilon^{-1})\) enlarged balls of radius \(O(\epsilon)\) from (1). Summing the local sheet area bound proves (2).

Under a full original match, Rellich and the connected unbounded common fluid give zero trace of the known field on the exposed rival faces in \(G_A\), including all of \(\partial B\) in strict enclosure. The exposed joint contacts of distinct rivals are smooth transverse circles by the archived original contact theorem. At each such contact, continuity of the known gradient up to its own wall from the fluid and the true zero traces on the incident exposed face make the gradient annihilate the two distinct tangent planes. Thus \(u=\nabla u=0\) there. The reflected true singular set is a subset of every effective singular set. The same volume estimate gives \(C\epsilon^2\) for its tube. A packing at each scale by \(O(\epsilon^{-1})\) balls gives the uniform Hausdorff one-measure bound and hence total length of the disjoint smooth circles. A single housing for the exposed faces follows from the uniform \(O(1/r)\) scattered field of the fixed reference and its unit incident modulus.

For sharpness at the level of a single real quadrature, the earlier independently audited physical torus construction, a-third-order-obstruction-to-a-second-complex-wall-on-a-genuine-critical-circle.md, gives a smooth secondary real zero sheet transverse to the physical wall along a full circle. Any relatively compact subarc of positive length on this circle supports exterior sheet area at least \(c\epsilon\) for small \(\epsilon\), by smooth transverse coordinates and the coarea formula for signed distance restricted to that sheet. That same example has no second complex wall there. The earlier finite-jet sublevel estimates (historical Git blob 09ecef2ef23ffaecae6c7cb3a3b14bfea1693ac9, section 10) estimate small prescribed conormal quadratures by an order-dependent power. The codimension-two estimate used here concerns a *second zero on the same physical normal*, and yields the linear cap-area bound uniformly without analytic wall regularity.

