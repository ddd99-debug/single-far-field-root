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



## Supporting original wall proofs

# A third-order obstruction to a second complex zero wall on a true critical circle

## Statement

For every preassigned \(k>0,d\in S^2\), take the coefficient-one incident \(e^{ikd\cdot x}\) and the full complex far field in the \(e^{ikr}/(4\pi r)\) convention. There exist smooth solid tori of revolution in the original CB class with an equatorial circle on a spherical wall patch such that, for the true total \(U\) and its radial conormal \(q\),
\[
 q=0,\qquad \Im(\overline{q_s}\,q_{ss})\ne0
\]
on the entire circle. Here \(s\) is signed meridional arclength on the spherical wall and \(n\) is signed radial distance from it using the same radial orientation for \(q\). In the analytic continuation through the wall one has, near that complete circle,
\[
                 c\,|n|(|s|+n^2)\ \le\ |U|\ \le\ C\,|n|(|s|+n^2).
\]
A nonexceptional real phase has a unique additional nodal sheet normal to the wall there; its quadratic meridional bending coefficient distinguishes it from that of every other nonexceptional phase modulo \(\pi\). The exceptional real phase has two additional sheets, with meridian tangents \(s=\pm n/\sqrt{3}\). These bodies are determined against all legal competitors by the same original complete complex far field.

More generally, at a smooth curve of complex conormal zeros of a smooth physical Dirichlet wall, a second smooth complex zero wall transverse to the first at a point with \(q_s\ne0\) requires \(\Im(\overline{q_s}q_{ss})=0\). Here \(s\) is the surface geodesic coordinate perpendicular to the critical curve. The conclusion concerns the fluid-side jet alone. In particular the actual example violates a necessary crossing condition at finite order on the very circle where its total and gradient both vanish.

## Proof

**The normalized conormal of the two apertures.** Use the true smooth tori and both aperture asymptotics of the appended construction. At unit radius the frequency \(t\) belongs to \([18/25,39/50]\), the northern opening has geodesic radius \(\epsilon\), and the southern one has radius \(\epsilon\lambda^{1/3}\), \(1/5\le\lambda\le7/10\). The fixed-\(\epsilon\) thickness is chosen before applying the two-parameter zero argument, uniformly small enough for \(o(\epsilon^9)\) accuracy of the actual conormal and its first two meridian derivatives about the equator after radial pullback. This accuracy uses convergence on a fixed smooth spherical patch away from the openings; higher local norms follow by ordinary boundary regularity there. Thus the equatorial complex zero is exact for the smooth positive-thickness body.

Write \(b=\cos\vartheta\) for the observation on that sphere, \(K_t(b)\) for the interior ball's off-diagonal outward conormal Poisson kernel with source at the north pole, and \(K_{\rm eq}(\alpha)\) for its azimuthal average with a source at polar distance \(\alpha\) evaluated at the equator. Let \(R(b,\alpha)\) be the corresponding northern average at observation \(b\), divided by \(K_{\rm eq}(\alpha)\). The southern normalized kernel is \(R(-b,\alpha)\). Write \(Z(b)=K_t(b)/K_t(0)\). Then \(R(b,0)=Z(b)\). Writing \(R=Z+\alpha^2 R_2+O(\alpha^4)\), spherical averaging about the source and the spherical Laplacian on zonal functions give
\[
 R_2(b)=\tfrac14\big[(1-b^2)Z''(b)-2bZ'(b)-Z''(0)Z(b)\big].
\]
In particular
\[
 R_2''(0)=\tfrac14\big[Z''''(0)-6Z''(0)-Z''(0)^2\big].                \tag{1}
\]

**Uniform sign from all angular momenta.** For the ball the interior Dirichlet-to-Neumann multiplier of spherical order \(l\) is \(t j_l'(t)/j_l(t)=l-c_l\), with \(c_l=tj_{l+1}(t)/j_l(t)\). For this frequency interval \(0<c_l<1/4\) uniformly. Indeed the defining alternating power series of the spherical Bessel function divided by \(t^l/(2l+1)!!\) lies between \(1-t^2/[2(2l+3)]\) and 1, by the ratios of consecutive terms. This gives \(c_l\le t^2/(2l+3-t^2/2)<1/4\).

The sequence \(c_l\) has a positive Hausdorff moment representation \(c_l=\int_0^1 v^l\,d\mu_t(v)\). To see this, start with the zero sequence and iterate \(x_l\mapsto t^2/(2l+3-x_{l+1})\). The Bessel three-term recurrence makes \(c\) a fixed point. The iterates are nonnegative and bounded by \(c\), and the map is a strict contraction in sup norm on this order interval since \(t^2/(3-1/4)^2<1\). Each iterate is a moment sequence. Indeed \(a_l=(2l+3)^{-1}=\frac12\int_0^1 v^l\sqrt v\,dv\), shifts correspond to multiplying the measure by \(v\), and products of moment sequences correspond to pushing their product measures forward by multiplication. Expand \(t^2a_l\sum_{m\ge0}(a_l x_{l+1})^m\); the masses sum to a finite number. Weak compactness on \([0,1]\) gives the representation at the limit, of mass \(c_0<1/4\).

Let \(P_v(b)=(1-v^2)(1-2vb+v^2)^{-3/2}\) be the spherical Poisson generating function \(\sum(2l+1)v^lP_l(b)\) (in this single formula \(P_l\) is a Legendre polynomial). Abel regularization of the conormal kernel then yields off the diagonal
\[
 -4\pi K_t(b)=2(2-2b)^{-3/2}+\int_0^1 P_v(b)\,d\mu_t(v).             \tag{2}
\]
In detail, the \(l\) multiplier gives \(\rho\partial_\rho P_\rho\) and the \(c_l\) multiplier gives \(\int P_{\rho v}\,d\mu_t\) before letting \(\rho\uparrow1\). On a band about \(b=0\) the kernels and any fixed number of derivatives in \(b\) converge uniformly under the integral. Distributional uniqueness of the spherical harmonic expansion identifies this smooth off-diagonal limit with the DtN kernel.

Normalize (2) at zero. The result is an average of \((1-u b)^{-3/2}\) over a probability measure on \([0,1]\), with an atom of mass at least \((1/\sqrt2)/(1/\sqrt2+1/4)>1/2\) at \(u=1\). The Laplace term has weight \(1/\sqrt2\); the remaining terms have \(u=2v/(1+v^2)\) and total unnormalized weight at most \(c_0\). Write \(m_j\) for the moments of this probability. Then \(Z'(0)=3m_1/2\), \(Z''(0)=15m_2/4\), and \(Z''''(0)=945m_4/16\). Since \(m_4\ge m_2^2\) and \(m_2\) is uniformly larger than \(1/2\), (1) gives
\[
 4R_2''(0)\ge 45m_2^2-\tfrac{45}{2}m_2>c>0,\qquad Z'(0)>c .
\]
These signs concern the full conormal kernel.

**The complex third-order jet.** Write \(Q(b)\) for the actual pulled-back conormal divided by the northern complex weight \(A_N\) of the appendix. The southern-to-northern weight ratio is \(-1+o(\epsilon^6)\) and \(|A_N|\asymp\epsilon^3\). The appendix's normalized disk moment formula applies also to the real tests \(\partial_b^j R\), \(j=0,1,2\), because these are uniformly smooth polar tests away from the two disks' observation diagonal. Its strictly positive variance constant is denoted \(C_*\). North and south are related by \(b\mapsto-b\). Thus
\[
\begin{aligned}
 Q(0)&=0,&
 \Re Q'(0)&=2Z'(0)+O(\epsilon^2),& \Im Q'(0)&=O(\epsilon^4),\\
 \Re Q''(0)&=O(\epsilon^2),&
 \Im Q''(0)&=\epsilon^4 C_*(\chi_N-\lambda^{4/3}\chi_S)R_2''(0)+o(\epsilon^4).
\end{aligned}
\]
Here \(\chi_N<-9/10\) and \(\chi_S>2/5\) throughout the interval by the rational spherical-pressure certificate in the appendix. The thickness errors are \(o(\epsilon^6)\) after division by \(A_N\). Uniformity of the disk expansion follows equivalently by passing to a convergent parameter subsequence. It follows that \(\Im(\overline{Q'}Q'')<-c\epsilon^4\) for all sufficiently small members of the construction. In the actual unnormalized conormal the absolute value is bounded below by \(c\epsilon^{10}\) in these unit-size coordinates. Multiplication of the conormal by a nonzero scalar and a real local change \(b=b(s)\) preserve nonvanishing, since the Wronskian is multiplied by the scalar's absolute square and by \((b')^3\). Radial pullback changes the conormal by a constant nonzero real factor. Ordinary spatial scaling now gives all prescribed \(k,d\).

**Intrinsic crossing test and the real nodal branches.** Use Euclidean normal distance \(n\) to a smooth wall, and geodesic coordinates \(s,y\) on it, with \(s\) signed distance from the critical curve and \(y\) along it. On the spherical example take \(s\) measured from the equator. The Dirichlet equation on the wall gives
\[
 U_{nn}=-Hq,\qquad U_{nnn}=(H^2-\partial_nH-k^2)q-\Delta_\Gamma q ,
\]
where \(\Delta=\partial_n^2+H_n\partial_n+\Delta_{\Gamma_n}\), \(H=H_0\). Since \(q=0\) along the curve, \(\Delta_\Gamma q=q_{ss}+h q_s\) there, with \(h\) real. In the plane perpendicular to the curve, the leading nonzero homogeneous term of a real quadrature with \(a_\phi=\Re(e^{-i\phi}q_s)\ne0\) is \(a_\phi n s\). In the full chart the leading term is still this one because \(q_y=0\). Any transverse second complex wall through the point must therefore have tangent plane \(s=0\). Indeed every tangent vector of that wall lies in the zero set of \(ns\), and a two-plane contained in two distinct two-planes lies in one of them. Its tangent plane consequently contains the \(n\) direction. For the phase with \(a_\phi=0\) the Hessian of the real total vanishes at the point; its Taylor coefficient on the \(n\) axis of degree three is \(-\Re(e^{-i\phi}q_{ss})/6\). A curve on the transverse wall tangent to the \(n\) axis forces this coefficient to vanish. Since all the Hessian terms of this real quadrature vanish, the same conclusion uses only its one-sided expansion. When \(q_s\ne0\) this gives the stated necessary condition.

For the constructed axisymmetric circle the Wronskian is nonzero, so the exceptional real quadrature has \(b_\phi=\Re(e^{-i\phi}q_{ss})\ne0\). Its cubic term is
\[
                    (b_\phi/6)n(3s^2-n^2).
\]
Its analytic quotient by \(n\) has a nondegenerate indefinite quadratic critical point, giving exactly two transverse analytic branches with tangents \(s=\pm n/\sqrt3\) by the real analytic Morse lemma. For every other real phase the quotient has nonzero derivative \(a_\phi\) in \(s\) at zero, so its unique secondary graph has
\[
 s=\frac{\Re(e^{-i\phi}(q_{ss}+h q_s))}{6\Re(e^{-i\phi}q_s)}\,n^2+O(n^3).
\]
The Wronskian makes this fractional linear function of the real phase line injective away from its pole. Rotation and compactness extend the statements around the entire circle. For the complex total its analytic quotient by \(n\) equals \(q_s s-(q_{ss}+h q_s)n^2/6+O(s^2+|sn|+|n|^3)\). The two coefficients in front of \(s,n^2\) are independent over \(\mathbb R\), giving the upper and lower bounds after shrinking the neighborhood. Finally the global far-field uniqueness of these same finite tori against every original body is proved in the appended construction. No assumption on a competitor's topology is involved.

## Historical scope

The original two-window example supplied \(q=0\), \(q_s\ne0\) on a true physical ring. Its corrected secondary-sheet proof uses propagation through a finite radial interval and leaves the higher branches of the derivative-null phase unspecified. The present conormal-kernel moment calculation tests the complex crossing at the wall itself, gives its finite order and proves the behavior of that phase for the chosen finite bodies. The general original CB conjecture remains open.



---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
