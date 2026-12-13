# A logarithmically small capacity region for all competing common exteriors at one prescribed plane

## Statement

Fix any one original smooth CB solid \(A\) with connected material, connected complete smooth one-sided wall \(\Gamma\) and connected own exterior \(G_A\), and a compact positive frequency band. For each \(e=(k,d)\) use only the genuine prescribed unit plane \(p=e^{ikd\cdot x}\) and its complete complex far field. In a fixed outward tubular collar denote the normal coordinates by \(x=y+s\nu(y)\). There are constants \(C,r_0>0\) depending only on \(A\) and the band. From the true single field of \(A\) define the compact sets on \(\Gamma\)
\[
 K_\epsilon(e)=\{q_A(e,y)=0\}\ \cup\
 \overline{\{y: U_A(e,y+s\nu(y))=0\ \hbox{for some }0<s\le\epsilon\}},
 \qquad q_A=\partial_{\nu} U_A .
\]
For every \(0<\epsilon<r_0/8\),
\[
             \operatorname{cap}_{N}\{x:\mathrm{dist}(x,K_\epsilon(e))\le 3\epsilon\}
              \ \le\ \frac{C}{\log(r_0/\epsilon)}.                            \tag{1}
\]
Here Newtonian capacity uses \(\inf\int_{\mathbb R^3}|\nabla h|^2\) over compactly supported cutoffs at least one near the set.

Let \(B\ne A\) be **any** genuine matching original body and \(E\) the unbounded component of \(G_A\cap G_B\). Bounded joint-fluid components are permitted. Put \(Q=\partial E\cap\Gamma\). At every \(y\in\Gamma\setminus K_\epsilon(e)\) and \(0<s\le\epsilon\),
\[
                 {\bf1}_E(y+s\nu(y))={\bf1}_{Q}(y).                           \tag{2}
\]
Thus a single exceptional set works simultaneously for every original rival of this same column. Within the outward collar the difference between the actual common exterior and the straight normal extrusion of its exposed portion of the known wall has capacity at most (1). In particular the area on each parallel wall where these two labels disagree is \(O(\epsilon)\), and their volume discrepancy in the entire collar of width \(\epsilon\) is \(O(\epsilon^2)\). The comparison tracks the unbounded component itself and makes no field-identification assumption in hidden fluid.

For strict outer matches \(\bar A\subset B\), (1) bounds the capacity of missing material \(\{0<\rho_A\le\epsilon\}\setminus B\), including its closure; here \(\rho_A\) is signed distance positive outside \(A\). For strict inner matches \(\bar B\subset A\), one likewise has
\[
               \operatorname{cap}_{N}(\bar B\cap\{-\epsilon\le\rho_A\le0\})
                      \le C/\log(r_0/\epsilon) .                               \tag{3}
\]
These estimates exclude exact nested imitation by a sequence retaining positive Newtonian capacity in the wrong side of collars of vanishing width, including when directions and frequencies vary throughout the band.

## Proof

The attached normal-return proof and its effective singular-set estimate give, for each \(t<r_0\), a covering by \(C/t\) balls of radius \(Ct\) of the real-quadrature normal-return feet, and the same for the singular points on the wall of that quadrature. All complex return feet belong to the first set for \(u=\Re U_A\). All complex conormal zeros belong to the second, because \(u=0\) on \(\Gamma\) and all tangential derivatives vanish there. Enlarging the balls covers the closure. In particular with \(N_s(L)=\{x:\mathrm{dist}(x,L)<s\}\),
\[
       |N_{a t}(K_t(e))|\le C_a t^2,\qquad
       \mathcal H^2(\Gamma\cap N_{a t}(K_t(e)))\le C_a t
\]
for any fixed \(a>0\). The sets \(K_\epsilon(e)\) are increasing with \(\epsilon\). Consequently for every scale \(\epsilon\le t\le r_0\) these same bounds hold for \(N_{a t}(K_\epsilon(e))\).

Take a cutoff equal to one where distance to \(K_\epsilon(e)\) is at most \(4\epsilon\), zero beyond \(r_0\), and linear in the logarithm of distance on the intervening interval. The empty set requires no cutoff. On the shell of distances \([t,2t]\) its gradient squared is at most \(1/(t^2\log^2(r_0/(4\epsilon)))\), and this shell has volume at most \(C t^2\). Summing the dyadic shells gives (1) for sufficiently small \(\epsilon\); increasing \(C\) handles the rest of the indicated range. A small mollification inside the plateau margin produces admissible smooth cutoffs with the same bounds. The support remains in a fixed bounded region.

We now justify the exact label relation. If \(y\in Q\) lies on the rival wall too, the original exposed-contact theorem gives a transverse joint contact for distinct matched CB solids (Pharos fact e069ec44db95bf21). Zero trace on the rival's nearby exposed face in \(G_A\) follows from Rellich and continuation in \(E\). On approaching \(y\), the smooth fluid-side gradient of \(U_A\) annihilates the two transverse tangent planes and hence is zero. Such \(y\) lies in \(K_\epsilon(e)\). Every remaining \(y\in Q\) is in \(G_B\) and its outward fluid half-neighborhood is locally connected and meets \(E\), so its small normal segment starts in \(E\). If \(y\in\Gamma\setminus Q\), a neighborhood of \(y\) misses \(E\), since \(y\notin E\cup\partial E\). Each initial label is therefore the one on the right of (2).

For \(s>0\) in this collar the point is in \(G_A\). Any relative boundary point of \(E\) there belongs to \(\partial B\), since a fluid ball in \(G_A\cap G_B\) meeting \(E\) is wholly in \(E\) and an interior material point cannot be in its closure. By continuity from \(E\) the known total \(U_A\) vanishes there. Changing or even touching the boundary of the initial label on the segment would therefore put \(y\) among the second complex zero feet. This proves (2) for every \(s\) as claimed. Disagreements including their closure in the closed collar are within ambient distance \(\epsilon\) of the compact set \(K_\epsilon(e)\). Formula (1), the area bound at the foot and the uniformly bounded tubular Jacobians yield all three discrepancy bounds.

For a strictly outer \(B\), \(E=G_B\) and \(Q=\varnothing\). The missing material includes the actual boundary of \(B\), not included in the open set \(G_B\); any such boundary point in the collar also gives a complex return on its normal. Thus the entire missing set and its closure lie in the same tube. For a strictly inner \(B\), an exact match forces \(\Gamma\) to be real analytic by its nodal-wall regularity, as proved in the attached material-collar argument. Across this fixed analytic wall the physical field of \(A\) extends through one inward collar uniformly in \(e\). Define the inward return sets with this continuation and \(-\nu\). They have the same nested covers and capacitary estimate by the reflected normal-return proof on the inward side. Every point of the inner candidate material in that collar has a normal segment from \(\Gamma\) whose first material hit is a genuine zero of the continued field, because it agrees with the physical \(B\)-field until that first hit. This proves (3).

The estimates concern capacities on shrinking sets at the actual prescribed experiments. They do not exclude distinct pairs whose relevant walls are separated by a fixed positive distance. In particular the old constructions of nearly closed ports and weak variational limits cannot be upgraded to an exact counterexample from capacity convergence alone.



## Supporting material and field estimates

# The material near a fixed wall for every genuinely matching nested competitor

## Statement

Fix any one original smooth sound-soft \(A\) with connected material, full compact smooth connected one-sided wall \(\Gamma\), and connected own exterior, and a compact band \(I\Subset(0,\infty)\). Incidence is always one preassigned coefficient-one plane at \(k\in I,d\in S^2\) and equality refers to its entire complex far field. The constants below are uniform over those experiments and every smooth matching competitor \(B\), including unboundedly many possible handles or arbitrarily small geometric features. Write \(\rho\) for signed distance to \(\Gamma\), positive in the exterior, on a fixed tubular collar.

If \(\bar A\subset B\), then for all sufficiently small \(\epsilon>0\),
\[
 \begin{split}
  |\{0<\rho<\epsilon\}\setminus B|&\le C\epsilon^2,\\
  \mathcal H^2\{y\in\Gamma:\mathrm{dist}(y,\mathbb R^3\setminus B)\le\epsilon\}
       &\le C\epsilon .
 \end{split}                                                                  \tag{1}
\]
If \(\bar B\subset A\), then
\[
 \begin{split}
  |B\cap\{-\epsilon<\rho<0\}|&\le C\epsilon^2,\\
  \mathcal H^2\{y\in\Gamma:\mathrm{dist}(y,\bar B)\le\epsilon\}
       &\le C\epsilon .
 \end{split}                                                                  \tag{2}
\]
The sets of wall points in the second lines admit covers by at most \(C/\epsilon\) balls of radius \(C\epsilon\), on both sides. Consequently, for a sequence of actual nested matches, possibly at varying experiments throughout the band, take any Hausdorff limit \(H\) of their full walls. Then
\[
      \operatorname{Vol}_3\!\left((H\cap\Gamma)_\epsilon\right)\le C\epsilon^2,
      \qquad \mathcal H^1(H\cap\Gamma)\le C.                                  \tag{3}
\]
Relations (1) and (2) use the volume of the actual candidate material. They allow it to approach \(\Gamma\) through small parts of the collar. In particular a family of inner screens or perforated solids whose material approaches a fixed positive-area part of \(\Gamma\) in distance cannot give exact equality along such a sequence, even when its single-plane columns converge to the target and its wall areas or genera are uncontrolled.

## Proof

The attached second-normal-zero estimate for a real quadrature \(u=\Re U_A(k,d)\) gives the following quantitative fact. The feet \(y\) whose physical outward normal has a second zero of \(u\) before distance \(\epsilon\) are covered by \(C/\epsilon\) balls of radius \(C\epsilon\), uniformly over the band and sphere. Any fixed enlargement of all these balls still has \(O(\epsilon)\) area on \(\Gamma\) and \(O(\epsilon^2)\) ambient volume. The coefficient-one traveling plane makes this real quadrature nontrivial for all parameters.

For an outer candidate, the inner physical total has zero trace on its complete wall, by Rellich on the whole connected exterior of \(B\). A normal segment from \(y\in\Gamma\) starts inside \(B\). To reach any point of its complement in \(0<\rho\le\epsilon\), it must first meet \(\partial B\) at a strictly positive distance at most \(\epsilon\). Its foot belongs to the preceding cover. All missing collar material therefore has projection onto this \(O(\epsilon)\)-area footprint. The tubular Jacobian is bounded and the thickness is \(\epsilon\), giving the first line of (1). If the ambient distance of \(y\) to the complement is at most \(\epsilon\), a nearest complement point lies in this collar (allow its outer endpoint). Its normal foot is within \(2\epsilon\) of \(y\). Enlarge the covering balls to obtain the second line including the covering assertion.

In the inner case an actual match forces \(\Gamma\) to be real analytic. Indeed the fixed inner competitor's physical total is free in a whole neighborhood of \(\Gamma\), equals \(U_A\) in \(G_A\), and vanishes on \(\Gamma\). A nontrivial real analytic scalar quadrature has this smooth hypersurface in its zero set; the smooth zero-wall analyticity theorem in the original contact and continuation work applies. One direct local justification chooses a direction transverse to the wall where the scalar germ has finite order on the line. The leading homogeneous polynomial excludes at most a proper set of directions, so such a transverse line exists. Weierstrass preparation writes the local smooth graph as a root of a monic polynomial with analytic coefficients. To identify this smooth root, use the subanalytic graph argument. Here the analytic zero hypersurface has finitely many local strata and over the two-dimensional graph disk finitely many real roots. Partition that disk into finitely many connected definable cells on which the roots are continuous and strictly ordered with constant multiplicities. A continuous graph root selects one fixed index on each connected cell. Taking their finite union with this choice gives a subanalytic graph. Tamm's theorem upgrades its prescribed smoothness to analyticity. Thus when \(A\) has any nonanalytic wall germ the inner assertion is vacuous.

On the fixed now analytic \(\Gamma\), the actual family \(U_A(k,d)\) extends across a common two-sided collar jointly analytically and with bounded fixed smooth norms. This follows from parameter-holomorphic exterior solvability, joint analytic elliptic Dirichlet regularity on the analytic product wall and a finite cover, as in the archived uniform-interior-material-clearance-through-the-entire-frequency-band.md. The extended field itself vanishes on \(\Gamma\). Apply the second-normal-zero proof on its inward side, with \(s\) reversed. In Fermi coordinates the same equation, small-scale elliptic bounds, nontriviality, and trace-zero reflection hold; only a fixed compact collar of the known wall is used. The result is the same size bound for feet with a second inward zero.

Take \(x=y-s\nu(y)\in\bar B\), \(0<s\le\epsilon\). The inward normal segment from \(y\) first hits the closed set \(\bar B\) at \(s_*\in(0,s]\). Before that point it lies in the connected open fluid of \(B\) and inside the uniform continuation collar. The continued \(U_A\) and the actual \(U_B\) agree on an open exterior neighborhood of \(y\), and hence along the segment up to the first-hit boundary by interior unique continuation and continuity. At that boundary \(U_B\) vanishes. The foot \(y\) therefore lies in the inward-return cover. Tubular integration gives the first line of (2), and the ambient-nearest-point argument used in (1) gives the second. This reasoning uses only first hits; it does not continue the physical field through an unknown rival.

Finally for either nesting order,
\[
      \{y\in\Gamma:\mathrm{dist}(y,\partial B)\le\epsilon\}
\]
is contained in the corresponding covered set. If \(\partial B_j\to H\) in Hausdorff distance, for each sufficiently small \(\epsilon\) take one index with Hausdorff error less than \(\epsilon\). Every point of \(H\cap\Gamma\) then belongs to this covered set for that index. Enlarging the balls gives (3) uniformly, including for a sequence switching nesting order. The Hausdorff one-measure estimate follows from the scaled ball coverings. If a fixed positive-area wall subset lies within distances tending uniformly to zero of the inner material, (2) already contradicts it. The same contradiction holds for merely pointwise convergence of the distances to zero on such a subset by bounded convergence of the indicators at each fixed tolerance and then sending the tolerance to zero.

## Relation to the original constructions

The frequency-uniform earlier clearance theorem fixed the incident direction in its unrestricted positive inner clearance conclusion. Here both \(k\) and \(d\) may vary over their entire compact family; the conclusion controls actual material volume and footprints on both sides, including situations where a minimum distance might approach zero. The archived aperture constructions include sequences with data convergence and with collapsing or perforated material near an entire known wall. The estimates distinguish such convergence from exact equality for any family retaining a positive-area approach. A single pair sitting a fixed distance away still satisfies all collar estimates. Its existence is the remaining original question.



## Supporting collar estimates and original analytic continuation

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



## Supporting collar estimates and original analytic continuation

# A uniform material-free collar at every frequency for an interior one-plane competitor

## Statement

Fix any original smooth sound-soft CB body \(D\), a single prescribed direction \(d\in S^2\), and \(L<\infty\), \(L>0\). At each \(0<k\le L\) use just the coefficient-one plane \(e^{ikd\cdot x}\) and the complete complex far field. There exist \(t,\delta>0\), depending on \(D,d,L\), such that **every** distinct original CB competitor \(C\) with those same data and \(\bar C\subset D^{+t}=\{x:\operatorname{dist}(x,\bar D)<t\}\) satisfies
\[
                         \bar C\subset D,\qquad
               \operatorname{dist}(\bar C,\partial D)\ge\delta .
\]
In particular for all frequencies in the band, all strictly interior competitors are confined to the same compact core of the reference. The gap is between the entire material of the varying candidate and the entire reference wall. There is no compactness, regularity scale, topology or parameterization requirement on the candidates. If \(D\) has a non-real-analytic wall germ, the positive outer tolerance \(t\) can be chosen to admit no distinct equal-data candidate at all. No frequency or direction in addition to the actual measured experiment forms part of a claimed data equality.

The analytic-reference case has a further uniform-in-direction statement. Use the real analytic continuation of the actual \(U_D(k,d)\) across its entire real analytic wall. There is a fixed two-sided collar, independent of \(k,d\) for \(0\le k\le L\), and a subanalytic set \(S\subset[0,L]\times S^2\) with uniformly finite frequency fibers and dimension at most two, such that off \(S\) this continued field has no smooth open two-dimensional common zero sheet in the collar away from the wall itself. Even at conormal zeros it has no additional sheet there. In this assertion the frequencies that are set aside may depend on direction. Outside the union of \(S\) and the exterior nodal-sheet discriminant, any different exact competitor stays inside the fixed inner edge of that collar.

## Proof

We use the historical fixed-datum finiteness theorem C023, the independently reviewed exterior nodal-sheet frequency theorem, and the exposed-contact and analytic-wall implications for original bodies. Precisely, a fixed attainable complex column at fixed \(k,d\) has only finitely many actual smooth realizations; at all but finitely many \(k\le L\) for each \(d\), any distinct realizer is compactly inside \(D\). At *any* experiment, if \(\bar C\subset\bar D\) for distinct equal-data bodies then the inclusion is compactly inside: contact would be an exposed tangent contact of two true complete walls with access from the outside of \(D\), forbidden by the exposed-contact theorem. An interior realizer forces the entire wall of \(D\) to be real analytic, by the nodal-wall regularity implication for the true field of \(C\) across it. The original scope includes hidden common fluid and unrestricted topology. [C023 full proof, Git blob 3b123a408f4903246430eef2dcbf1ffed7a6fcf5](https://github.com/ddd99-debug/single-far-field-root), [physical exposed-contact proof](pharos/facts/e069ec44db95bf21.md), [fixed direction frequency theorem](frequency-divisor-exclusion.md), [joint exterior discriminant](angular-frequency-discriminant.md)

Suppose first that \(\Gamma=\partial D\) is real analytic. There is one tubular collar for the whole compact parameter set on which \(U_D(k,d,x)\) has a joint real analytic extension across \(\Gamma\). For the parameter dependence use the true outgoing problem on a sphere enclosing \(D\); its variational inverse continues analytically in the frequency near every \(k\in[0,L]\), including the coercive zero-frequency problem, with analytic plane forcing in the local direction coordinates. The spherical radiation operator is analytic there. Thus the local exterior solution is holomorphic in complexified parameters with values in \(H^1\). For joint analyticity up to the real wall, regard real and imaginary parts of the complex parameter coordinates as extra Euclidean variables and add their Laplacians to \(\Delta_x\) in the Helmholtz equation. Those added Laplacians vanish by parameter holomorphy. The resulting system has scalar elliptic principal part and analytic lower-order coefficients, homogeneous Dirichlet values on the analytic product boundary, and smooth local boundary regularity before the analytic estimate. Analytic elliptic Dirichlet regularity gives convergent joint Taylor expansions up to and across the boundary. Finite patching and compactness give one collar. At zero frequency \(U_D\) is the equilibrium total with positive exterior normal derivative everywhere by the Hopf lemma. [Morrey and Nirenberg, analytic elliptic boundary estimates](https://doi.org/10.1002/cpa.3160100204)

Let \(\rho\) denote signed distance positive into the fluid, real analytic on a smaller fixed collar. Analytic division in a normal coordinate gives \(U_D=\rho V\) there, with \(V\) joint real analytic (complex valued). We need a fact at points of \(\Gamma\), including \(V=0\). Fix a direction \(d_0\). In the variables \((k,x)\) the two real quadratures of \(V(k,d_0,x)\) have **no common complex analytic divisor through any real point \((k_0,y)\) with \(y\in\Gamma,\ 0\le k_0\le L\)**.

Indeed any common complex factor through the point yields a common real analytic nonunit \(g\) through it: use a real monic Weierstrass representative for a conjugation-invariant irreducible factor, or multiply a different factor by its conjugate. This works in the complexification of the real-analytic quadratures and uses unique factorization. The spatial germ \(g(k_0,\cdot)\) cannot be identically zero, since \(V(k_0,d_0,\cdot)\) is not identically zero. The real field itself is nontrivial on the exterior by the prescribed plane asymptotics (at zero frequency use the real equilibrium solution). Choose a nontrivial real quadrature of \(U_D(k_0,d_0,\cdot)\). Its first nonzero spatial Taylor term \(H\) at \(y\) is homogeneous harmonic, by Helmholtz. With the exterior normal chosen in the positive \(x_3\) direction, the factorization through the wall and \(g\) gives, for real homogeneous polynomials with \(\deg G>0\),
\[
                                  H=x_3 G Q ,
\]
where \(G\) is the first spatial homogeneous term of \(g(k_0,\cdot)\), and a nonzero constant is absorbed in \(Q\).

The factor \(G\) takes both strict signs in the **open exterior hemisphere**. If its degree is even and it has one weak sign there, antipodal symmetry gives the same weak sign on the whole sphere. Orthogonality of the harmonic \(H\) to the lower-degree polynomial \(x_3Q\) gives \(\int_{S^2}G(x_3Q)^2=0\), impossible. If the degree is odd, the sign on the lower hemisphere is reversed. Continuity then forces \(G\) to vanish on the equatorial plane, so \(x_3^2\) divides \(H\). A harmonic polynomial with zero Dirichlet and normal data on a plane is identically zero, by recursion in the normal power. This is also impossible.

Thus \(g(k_0,x)\) takes opposite signs at two actual exterior points in the chart, as close to \(y\) as desired, and in one small connected exterior neighborhood inside the chart. They retain opposite signs at every sufficiently close real frequency. A sign-changing real analytic function in a connected open set in three dimensions has a two-dimensional zero germ there: a zero set everywhere of dimension at most one cannot disconnect it, by local real analytic stratification and perturbation of compact paths. Hence the actual exterior field would have a common two-dimensional zero sheet for an interval of positive frequencies at fixed \(d_0\). The fixed-direction exterior frequency theorem excludes this. At \(k_0=0\) one can also use the nonzero Hopf derivative directly. This proves the divisor claim.

For clarity, the claim is about a divisor in the **joint** variables \((k,x)\); individual frequency slices can have a sheet. Coprimality implies that the common complex zero set of the two quadratures of \(V\) in these four complex variables has dimension at most two near each boundary point for fixed \(d_0\). This local bound holds for the \((k,x)\)-fibers at every sufficiently close direction \(d'\), on a smaller box. For example choose a generic coordinate among linear combinations of the four complex variables so that a nonzero first germ is Weierstrass regular. Its prepared polynomial, with \(d'\) as parameter, is finite in that coordinate. Its resultant with the remainder of the second germ is not identically zero in the other three variables at \(d_0\), by coprimality. A nonzero Taylor coefficient remains nonzero near \(d_0\). In a smaller polydisc the common zeros therefore lie finite over a proper hypersurface in the other three coordinates for each such \(d'\). If a germ was a unit there are no nearby common zeros. This also gives the corresponding real dimension bound at real points.

Cover the compact parameter and boundary product by finitely many interiors of compact real analytic coordinate boxes on which the preceding fiber bound holds in a larger box. Shrink the collar to a positive uniform width so that its product with the whole parameter set lies in their union. Let \(S\) consist of experiments for which the spatial common zero set of \(V\) has dimension at least two in at least one of these open boxes at that parameter. Using restricted analytic functions on the larger compact boxes and coordinate charts, \(S\) is subanalytic, by definable fiber dimension and finite union. For each fixed \(d'\), the total real zero set in \((k,x)\) on each relevant box has dimension at most two. A finite definable constant-rank stratification of its frequency projection implies that only finitely many frequencies can have a two-dimensional fiber: a rank-one stratum of dimension at most two has fibers at most one-dimensional, while a connected rank-zero stratum has one fixed frequency. Definable uniform finiteness gives a common finite bound on all direction fibers and \(\dim S\le2\). Outside \(S\), removing the known factor \(\rho\) leaves no spatial sheet of the extended field on the two sides of the wall anywhere in this one collar. [Bierstone and Milman, subanalytic sets](https://doi.org/10.1007/BF02699126)

Choose a positive \(\eta\) smaller than the collar width and tubular radius. If the closed material of a strictly interior competitor enters \(-\eta<\rho<0\), consider a closest point of its compact material to \(\Gamma\). This is on its smooth wall and maximizes signed distance among its points in the collar. The normal segment going toward \(\Gamma\) is free of the candidate for every point above this maximum and goes on to the exterior. Its fluid at the exposed point is on the positive side, and contains a small connected open neighborhood on that side joined by this segment through the collar to the original exterior of \(D\). The true field of \(C\) agrees there with the known analytic continuation from outside \(D\), by Rellich and unique continuation along the segment inside the extended field's domain. More explicitly start just past the closest point in the outward direction, and attach the connected one-sided local fluid of \(C\) in a small ball about that point; its overlap with the free segment neighborhood is open. Hence the continued field has zero trace on a relatively open genuine patch of \(\partial C\), strictly inside the collar. The quotient \(V\) vanishes on this surface since \(\rho<0\), and \((k,d)\in S\). Therefore at all other experiments every strictly interior realizer stays at distance at least \(\eta\).

Now fix the original \(d\). The union of the exterior exceptional frequencies and the frequency fiber of \(S\) is finite on \((0,L]\). At every remaining frequency any different competitor is strictly inside \(D\) and already has clearance \(\eta\). At the finite exceptional frequencies there are only finitely many individual realizers in total by C023. Each strictly interior one has positive clearance by compactness. Every other distinct one has some material a positive distance outside \(\bar D\), by exposed tangency exclusion. Taking a sufficiently small positive minimum over these finite lists yields both \(t\) and \(\delta\); empty lists require no reduction. This proves the first assertion including all exceptional frequencies.

Finally, for a smooth \(D\) having any nonanalytic wall germ a strictly interior realizer is impossible at any frequency. The exterior theorem leaves only finitely many possible frequencies for different realizers at the fixed \(d\). At each of them the finite-fiber theorem and exposed contact again leave finitely many bodies with positive exterior overshoot. A sufficiently small \(t\) excludes all of them. This completes the claim under the original smooth conditions.
