# Angular variation on complete enclosing zero walls of one true obstacle

## Statement

Fix \(k>0\) and any original nonempty bounded smooth sound-soft solid \(A\subset\mathbb R^3\) with connected material, complete connected embedded one-sided boundary, and connected own exterior \(G_A\). Write \(U(d,x)\) for its true total from \(p_d=e^{ikd\cdot x}\), \(d\in S^2\). The spatial observation variable is held fixed in the angular Laplacian \(\Delta_d=\operatorname{div}_{S^2}\nabla_{S^2}\).

Consider a possible branch of original exact matches at this one frequency. For every \(d\in S^2\) let \(B_d\) be a smooth solid of the original class, \(\bar A\subset B_d\), with the same complete complex far field at just that \(d\). Assume the walls \(\Gamma_d=\partial B_d\) form a compact smooth family: their incidence in \(S^2\times\mathbb R^3\) is a smooth proper surface bundle over \(S^2\) with smoothly varying embedded one-sided fibers. The local wall charts may have arbitrary transition maps. There is no convexity, common star center, graph condition, curvature bound prescribed as a parameter, or topological restriction on the solids. The branch assumption is additional to a single CB experiment. This result concerns whether a whole branch, if it exists, can be carried from infinity to a physical point source. It does not suppose a different datum was measured on an individual rival.

Let \(q=\partial_\nu U\) on \(\Gamma_d\) where \(\nu\) is outward from \(B_d\). The normal velocity \(h\) is a covector on \(S^2\) at each wall point: \(h(X)=\partial_X x\cdot\nu\) for any locally tracked wall point and any angular tangent vector \(X\). The value is independent of the tangential tracking. Define the real quantity
\[
            C(d,x)=\Re\big(\bar q\,\Delta_d U(d,x)\big),\qquad x\in\Gamma_d .
\]
For every real smooth spatial test \(\psi\),
\[
 \int_{S^2}\!\int_{\Gamma_d}\psi\, C\,dS\,dd
 =\int_{S^2}\!\int_{\Gamma_d}|q|^2|h|^2\,\partial_\nu\psi\,dS\,dd.       \tag{1}
\]
Also \(\int_{\Gamma_d} C\,dS=0\) separately for **each** \(d\). For every spatial unit vector \(v\), let \(M=\max\{v\cdot x:x\in\Gamma_d,\ d\in S^2\}\). Every strip \(v\cdot x>M-\epsilon\), however small, contains a wall point for which \(C>0\). At that same direction the wall contains a point with \(C<0\).

Consequently, in every one of these strips there exist a direction \(d_*\), a wall point \(x_*\), fixed open neighborhoods \(O\subset S^2\) of \(d_*\), \(V\Subset G_A\) of \(x_*\), and \(c,R_0>0\), such that
\[
 \inf_{d\in O,\ x\in V}
     \left|4\pi R e^{-ikR}G_A^+(x,-Rd)\right|\ \ge\ c/R,\qquad R\ge R_0 .       \tag{2}
\]
Here \(G_A^+\) is the outgoing exterior Dirichlet Green function with free singularity \(e^{ik|x-y|}/(4\pi|x-y|)\). In particular no enclosing comparison body with \(-Rd\) in the common unbounded exterior and the same full point-source far field as \(A\) can have any portion of its wall in \(V\), even if its entire shape, topology and direction are retuned with \(R\). Inequality (2) concerns the spatial field on a fixed open set. It gives no uniform lower bound on the far-field difference for arbitrary varying bodies.

## Proof

Exterior uniqueness and equality of the one plane column give \(U(d,\cdot)=0\) on the whole of \(\Gamma_d\). All these walls are in a compact subset of the true open fluid since the family is compact and disjoint from \(\bar A\). The fixed scatterer's total is smooth there, real analytic in \(x,d\); the plane-to-scattered solution and angular derivatives can be formed by applying the fixed outgoing Dirichlet inverse to the incident traces. No exterior continuation of a different smooth obstacle is needed.

Take a unit-speed angular geodesic, and move wall labels along its normal, so \(x'=h_X\nu\) for \(X\) its tangent. Such a tracking is obtained by canceling the tangential velocity of any local surface parametrization. Along this path use a dot for a derivative following the surface, and \(U_X,U_{XX}\) for first and second geodesic derivatives at a fixed spatial position. The fixed-position and moving traces are related by
\[
  U_X=-h_X q,\quad
  \dot q=\partial_\nu U_X+h_X\,\partial_{\nu\nu}U,\quad
 0=U_{XX}+2h_X\partial_\nu U_X+h_X^2\partial_{\nu\nu}U+\dot h_X q .
\]
In the second equality \(\dot\nu\) is tangent and \(\nabla_x U=q\nu\). In the third, the tangential part of \(x''\) likewise drops out. With \(H=\operatorname{div}_{\Gamma}\nu\) (positive on an outward oriented sphere), the Helmholtz equation at the smooth zero wall gives \(\partial_{\nu\nu}U=-Hq\). Hence
\[
 \Re(\bar q U_{XX})=-\dot{(|q|^2h_X)}-H|q|^2 h_X^2 .
\]
The area element has derivative \(Hh_X\,dS\). Differentiating the actual surface integral cancels the curvature contribution, with the remaining differentiated weight \(\dot\psi=h_X\partial_\nu\psi\). Taking an orthonormal trace in geodesic coordinates gives the identity on the angular manifold
\[
 \int_{\Gamma_d}\!\psi C\,dS=
 -\operatorname{div}_{S^2}\left(\int_{\Gamma_d}\psi|q|^2h^\sharp\,dS\right)
 +\int_{\Gamma_d}|q|^2|h|^2\partial_\nu\psi\,dS.
\]
Here \(h^\sharp\) is metric dual. All quantities are smooth including at \(q=0\). Integrating over the closed sphere proves (1). For the separate zero integral use Green's second identity in \(B_d\setminus\bar A\) on \(\bar U\) and \(\Delta_d U\), both homogeneous Helmholtz solutions there. The first vanishes on both boundaries and the second vanishes on the fixed wall of \(A\). Taking real parts on the other wall gives the claim.

At any point achieving the joint maximum \(M\), the outward normal is \(v\): the material is bounded, its maximum linear height is attained on its wall, and its interior is on the lower side of the supporting plane. Compactness and continuity give a uniform top strip on which \(\nu\cdot v>1/2\). Use a narrower strip contained in the one requested. Choose \(\psi=\chi(v\cdot x)\) nonnegative, zero below this narrow strip and with \(\chi'>0\) inside it. The integrand on the right of (1) is nonnegative. If the integral vanished, \(|q||h|=0\) throughout the open part of the swept wall in this strip. In each individual wall disk \(q\ne0\) is dense, since otherwise the Helmholtz field and its conormal would both vanish on an open smooth disk, impossible for the true unit plane by Cauchy uniqueness. Continuity therefore gives \(h=0\) on the entire open cap of the surface bundle. Near a maximizing point represent the fibers as graphs over their common tangent plane in a fixed spatial coordinate system. Their angular derivatives are zero since their normal velocities vanish and the chosen graph axis is transverse. On smaller product neighborhoods the graph is independent of \(d\). Fix one point \(x\) on that graph. Then \(x\in G_A\) and \(U(d,x)=0\) on an open angular disk. Real-analytic continuation on \(S^2\) gives this for all \(d\). Mixed reciprocity identifies these values, up to the fixed nonzero Green normalization and reversal of the observation direction, with the full outgoing far field of \(G_A^+(\cdot,x)\). That far field cannot vanish identically: Rellich's lemma and unique continuation in \(G_A\setminus\{x\}\) would eliminate its pole. This contradiction proves strict positivity of the integral and hence \(C>0\) at some wall point in the strip. The zero integral at this direction forces a negative value as well.

For completeness the Green reciprocity used here follows by applying the bilinear Green formula in the exterior to a total plane and the point Green function, with their vanishing obstacle traces, and extracting the point source and the plane contribution on a large sphere. Equivalently the symmetry of the outgoing Green kernel follows from the same identity for two point sources with small balls removed. Its leading far asymptotic in its second variable is then the first term of (3) below. Rellich uses the scattering amplitude of the whole Green function, including its known free outgoing part.

Put \(t=1/R\) and \(V_t(d,x)=4\pi R e^{-ikR}G_A^+(x,-Rd)\). On a fixed compact fluid neighborhood of the selected cap and in the norms of every fixed finite order there,
\[
                 V_t=U+\frac{t}{2ik}\Delta_d U+O(t^2).                    \tag{3}
\]
In fact the free normalized point source has expansion
\(p_d[1+t(-d\cdot x+ik(|x|^2-(d\cdot x)^2)/2)]+O(t^2)\).
The coefficient is \(\Delta_d p_d/(2ik)\). The expansion holds also in smooth trace norms on the fixed compact obstacle. Applying the fixed exterior solution operator yields the scattered part with the same derivatives and uniform remainder.

Pick \(C(d_*,x_*)>0\). In particular \(q\ne0\). Use the above family graphs as reference, then write a local normal collar \(x=y+s\nu_d(y)\), with \(y\in\Gamma_d\). Shrink the neighborhoods so \(C\) and \(|q|\) have strictly positive lower bounds along these local walls. Uniformly in the wall and direction coordinates,
\[
 U=q s+O(s^2),\qquad V_t=q s+t\,\Delta_d U(d,y)/(2ik)+O(s^2+t|s|+t^2).
\]
All denominators below are bounded away from zero. For \(|s|\ge Kt\) with \(K\) large and the collar narrow, the first term dominates and \(|V_t|\ge c_1 |s|\). For \(|s|\le Kt\),
\(\Im(\bar q V_t)=-t C(d,y)/(2k)+O_K(t^2)\), giving \(|V_t|\ge c_2t\). A smaller fixed spatial neighborhood \(V\) of \(x_*\) lies in those collars for every \(d\) in a smaller fixed angular neighborhood \(O\). This proves (2), independent of any proposed new wall motion. For a strictly enclosing comparison body and pole outside its closure, the exterior of that body is the unbounded common exterior. Equal point-source far fields give equality up to its whole wall, and (2) excludes an intersection with \(V\).

## Previous results and scope

The archived angular-frequency discriminant allows an exceptional fixed frequency at which exterior complex nodal surfaces exist in all directions. The finite, globally subanalytic list for all enclosing rivals of an analytic reference does not supply a smooth branch over the entire sphere. The earlier fixed-pair theorem uniform-green-pole-separation-at-infinity.md excludes a series of distant poles for two fixed bodies, with the order bounded by a chamber multiplicity. Formula (1) concerns moving entire walls. It yields a first-order lower bound throughout an open spatial patch even for independent retuning of the point-source comparison walls. Neither an isolated exact original pair nor a nonsmooth angular branch is excluded here.

