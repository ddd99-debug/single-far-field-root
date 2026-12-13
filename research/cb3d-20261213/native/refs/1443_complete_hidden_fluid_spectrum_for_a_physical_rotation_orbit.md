# The spectrum of the hidden fluid when a measured rotation fails to preserve its obstacle

## Statement

Fix a prescribed \(k>0\), the coefficient-one plane \(p=e^{ikd\cdot x}\) and the full complex three-dimensional Dirichlet far field of an original smooth CB body \(A\), with arbitrary topology. Let \(g\) rotate through \(2\pi/N\) around a specified line parallel to \(d\). If an off-origin axis is used, center the far pattern with the known translation phase. Suppose that the measured column is fixed by this rotation. Use a bounded circular cylinder \(H=\{\rho<R,\ z_-<z<z_+\}\) containing the material with a margin, in coordinates about this line.

The previous finite-orbit theorem already proves that if \(N>2kR\) and \(gA\ne A\), then \(N=2m\) and \(A,B=gA\) are exchanged, with disagreement of their actual physical fields on some bounded common fluid. Assume this remaining case; then \(m>kR\). Let \(M\) be the union of all components of the common fluid on which the two actual totals agree, and set \(Q=G_A\setminus\bar M\), \(Q'=gQ\). Let \(a\) be the number of orbits of components of \(Q\) under \(g^2\). Put \(J\) equal to the union of the off-axis rotation circles wholly contained in \(Q\). Each such circle lies in a bounded common-fluid component on which the physical totals disagree. Let \(L=Q\cap Q'\) be the union of all those disagreement components, including the portions that need not lie on full circles.

1. On the axisymmetric Dirichlet space of \(H\), with its usual three-dimensional volume measure, define the nonnegative potential to be zero on \(J\) and
\[
 V_{m,k}(\rho)=
 \left(\sum_{\ell\in\mathbb Z\setminus\{0\}}
          \frac1{(m\ell/\rho)^2-k^2}\right)^{-1}
 =\frac{k^2}{1-(\pi k\rho/m)\cot(\pi k\rho/m)}
 \quad\text{on }H\setminus J,\quad \rho>0.
\]
Then \(-\Delta+\mathbf1_{H\setminus J}V_{m,k}\) has at least \(3a\) axisymmetric Dirichlet eigenvalues **strictly less than \(k^2\)**, including multiplicity. In particular \(a\) is finite and positive. The coefficient is the exact minimum energy in the nonconstant angular Fourier modes at a fixed mean when just one required zero and its rotational translates are used. The underlying comparison here involves the two real quadratures of the original single physical wave.

2. If \(\kappa=kR/m<1/\sqrt2\), the actual Dirichlet Laplacian on \(L\), restricted to functions fixed by \(g\), has at least \(3a\) eigenvalues at or below
\[
              \frac{2k^2}{(\sqrt{1-\kappa^2}-\kappa)^2}.
\]
No smoothness of the hidden fluid boundary, separation of its components or nonresonance of its Dirichlet problem is assumed.

3. Fix the housing and \(k\). If the hidden full-circle sets for a sequence of such failures with \(N\to\infty\) are all contained in a fixed compact axially symmetric set \(K\Subset H\) that is the closure of a Lipschitz open set, then \(\lambda^{\rm ax}_3({\rm int}\,K)\le k^2\). More generally use \(3b\) if every sequence member has at least \(b\) component orbits. Consequently an a priori housing for the hidden circles with third axial Dirichlet eigenvalue strictly greater than \(k^2\) guarantees that every sufficiently high measured rotational order is shared by the physical material. The rest of the material need not lie in that smaller housing. This conclusion allows, for instance, a finite union of disjoint thin coaxial solid tori as the smaller housing, regardless of how many of them fit in the overall cylinder. More generally, if only the compact sets \(\bar J\) converge in Hausdorff distance to a possibly irregular \(K\), there is a three-dimensional real space of axisymmetric \(H_0^1(H)\) functions supported on \(K\) on which the Dirichlet Rayleigh quotient is at most \(k^2\). This last support conclusion uses no identification of the fine interior with the ordinary interior.

## Proof

The original orbit theorem supplies the two exchanged bodies. For clarity, \(Q\) and \(Q'\) are open and bounded inside the housing: every point beyond the housing reaches infinity in the common fluid. The finite-orbit proof gives a solo exposed disk and open material of one body in the other's fluid, so \(Q\ne\varnothing\). It also proves directly that \(Q\cap Q'\) consists exactly of the disagreement components. A point in the open common fluid has a ball contained in its own component, so a component omitted from \(M\) cannot meet its closure there. The sets satisfy \(g^2Q=Q\). A full circle in \(Q\) lies also in \(gQ\), and connectedness puts it in one disagreement component. Its compactness shows that the union \(J\) of such circles off the axis is open.

On every connected component \(C\) of \(Q\), both real quadratures of \(U_A\) restrict to Dirichlet eigenfunctions at \(k^2\). On its boundary in \(\partial G_A\) the physical trace vanishes. At any other boundary point it equals the limit from \(M\), on which it is the field of \(B\), and the point is on \(\partial B\). The original smooth field has bounded gradient on bounded parts up to its own wall. Truncating each real quadrature at levels \(\pm\epsilon\) toward zero gives \(H^1_0(C)\) membership by continuous vanishing on its boundary. Linear independence holds on each component since a real linear dependence would continue through all of \(G_A\) and contradict the coefficient-one traveling wave at infinity. The bottom Dirichlet eigenvalue on a connected bounded open set is simple with a positive normalized eigenfunction (by the variational principle, interior positivity and simplicity of the Dirichlet ground state). Thus \(\lambda_1(C)<k^2\). Rotations through \(g^2\) preserve the full physical field. Extend its two real quadratures on a component orbit by zero off that orbit. Add the real positive normalized first eigenfunction on each member of that orbit, taking the same normalization on each congruent component. These three real functions are invariant under \(g^2\), linearly independent and orthogonal across different orbits. Their span has Rayleigh quotient at most \(k^2\). A finite collection of \(b\) orbits gives a \(3b\)-dimensional space \(P\subset H^1_0(Q;\mathbb R)\). The number of eigenvalues below or at \(k^2\) of the bounded housing is finite, so there are only finitely many orbits. Take all of them, with \(b=a\). A vector of \(P\) can have Rayleigh quotient exactly \(k^2\) only if it has no ground-state component on any orbit.

Extend \(v\in P\) by zero. On almost every off-axis rotation circle write the Fourier expansion \(v=\sum_{\ell}v_\ell(\rho,z)e^{im\ell\phi}\) with its usual normalized circular mean \(v_0\). The rotation through \(g^2\) gives precisely these allowed frequencies. If the circle is incomplete in \(Q\), its \(H^1\) trace on the circle vanishes at every omitted angle in its continuous representative. Indeed approximate in \(H^1\) by smooth functions supported in \(Q\), averaging over the finite symmetry if needed. Fubini and a subsequence give strong \(H^1\) convergence on almost every circle in annuli away from the axis; one-dimensional embedding gives uniform convergence there. At an omitted angle \(\phi_0\) this yields
\[
             \sum_{\ell\ne0}v_\ell e^{im\ell\phi_0}=-v_0 .
\]
The positive weights \(w_\ell=(m\ell/\rho)^2-k^2\) then give \(\sum_{\ell\ne0}w_\ell|v_\ell|^2\ge V_{m,k}(\rho)|v_0|^2\) by Cauchy–Schwarz. The minimizer of the angular problem with fixed mean is \(v_\ell=-v_0 e^{-im\ell\phi_0}/(w_\ell\sum_{j\ne0}1/w_j)\), which has finite \(H^1\) circle norm. Thus this coefficient is exact for that single missing orbit, including on real functions for real mean. The series formula for the cotangent follows from the logarithmic derivative of Euler's product for \(\sin(\pi x)/(\pi x)\) at \(0<x=k\rho/m<1\). On a complete circle the sum of the high-mode energies is still nonnegative.

Parseval in the three-dimensional Dirichlet form now gives
\[
 \int_H\!\left(|\nabla v_0|^2 +\mathbf1_{H\setminus J}V_{m,k}|v_0|^2\right)
                  \le k^2\int_H |v_0|^2 .
\]
The omitted nonnegative terms include all \(\rho,z\) derivatives of the nonzero Fourier modes, and the possible strict inequality in the energy of \(v\). The mean map is injective on \(P\): a zero mean would leave only frequencies with angular Rayleigh quotient at least \(m^2/R^2>k^2\). It takes values in the stated potential form domain; the singularity on the axis is immaterial to the measure and the integral bound is part of the inequality. The nonnegative form on \(H^1_0(H)_{\rm ax}\cap L^2(\mathbf1_{H\setminus J}V_{m,k}\,dx)\) is closed, densely defined and has compact resolvent.

The displayed inequality is strict on every nonzero image vector. A nonzero ground-state component already makes the original Rayleigh inequality strict. Otherwise choose an orbit where \(v\) is a nonzero actual real quadrature. If \(v\) were axisymmetric as a whole, the infinitesimal generator of rotation would annihilate that quadrature in an open subball and hence in all of the connected actual fluid by commutation with Helmholtz and analytic continuation. Since \(p\) is axial, in the free exterior the outgoing rotation derivative of \(s_A\) would have a zero real quadrature. An outgoing Helmholtz field real up to constant phase on the free exterior is zero by the imaginary sphere flux and Rellich. Therefore the full scattered far field would be axially symmetric. Rotating the actual body through all angles would preserve its data; the independently established finite-fiber theorem at a single plane then makes this continuous orbit constant, contrary to \(gA\ne A\). Thus some nonconstant Fourier component of \(v\) is nonzero. Its axial derivative has positive squared integral since the component is compactly supported in axial height and cannot be constant in \(z\). This is among the discarded terms. Compactness of the unit sphere of the finite-dimensional mean image and min-max give strictness for the \(3a\)-th eigenvalue.

For the second assertion use the real pullback operator \(T\) of the rotation \(g\). On the functions in question \(T^2v=v\), and \(Tv\) is supported in the hard space for \(Q'\). Write \(e=(v+Tv)/2,\ o=(v-Tv)/2\). The functions are mutually \(L^2\)-orthogonal and the nonzero angular frequencies of \(o\) have absolute value at least \(m\). Thus \(\|o\|_2\le\kappa\|v\|_2\) and \(\|e\|_2\ge\sqrt{1-\kappa^2}\|v\|_2\). The median
\[
      W(v)={\rm median}(v,Tv,0)
           ={\rm sgn}(e)(|e|-|o|)_+
\]
is a real \(g\)-invariant hard test on \(L\). It vanishes quasi-everywhere outside both open sets since median is zero when either argument is zero, so membership follows from the \(H^1_0\) characterization. It is odd and \(L^2\)-continuous as a function of \(v\). Its gradient equals the gradient of one of \(v,Tv,0\) almost everywhere (weak gradients coincide almost everywhere on equality levels). Consequently
\[
 \|W(v)\|_2\ge(\sqrt{1-\kappa^2}-\kappa)\|v\|_2,\qquad
 \|\nabla W(v)\|_2^2\le2\|\nabla v\|_2^2 .
\]
For each unit vector of \(P\) take its \(3a-1\) real inner products after this median map against the first \(3a-1\) real eigenfunctions of the \(g\)-invariant Dirichlet problem on \(L\). This is an odd continuous map from \(S^{3a-1}\) to \(\mathbb R^{3a-1}\), so it has a zero by Borsuk–Ulam. If \(L\) were empty the lower norm estimate would already contradict nonzero \(P\); otherwise its invariant hard space is infinite dimensional by averaging local tests over the finite group. The nonzero median at that zero and min-max yield part 2.

Finally \(V_{m,k}\to+\infty\) uniformly for \(0<\rho\le R\) as \(m\to\infty\), directly from the series bound \(\sum_{\ell\ne0}1/w_\ell\le(2R^2/(m^2-k^2R^2))\sum_{\ell\ge1}\ell^{-2}\). Choose three real orthonormal vectors in the low spectral subspace of part 1 (or \(3b\) when available). Every combination has Rayleigh quotient at most \(k^2\). Compactness in \(L^2(H)\) and weak \(H^1_0(H)\) convergence give the same dimension of axisymmetric limits. Their \(L^2\) mass outside the respective \(J\)'s tends to zero. Under the compact containment or the Hausdorff hypothesis the limits are supported in \(K\), and weak lower semicontinuity bounds the Rayleigh quotient of every combination. A Lipschitz open set admits the usual \(H^1_0\) characterization by zero extension across its boundary, giving the claimed eigenvalue bound. For a torus of central radius \(b\) and minor radius \(t<b\), the meridian disk inequality gives its lowest axial eigenvalue at least \((b-t)/(b+t)\) times the first Dirichlet eigenvalue of the radius-\(t\) disk. A union of disjoint such tori with every bound above \(k^2\) already satisfies the sufficient hypothesis. No energy bound on the measured physical fields is involved.

The earlier discrete-symmetry theorem gave an unconditional orbit dichotomy and a volume bound on \(J\). Here the hidden fluid supplies three spectrally independent axial tests per orbit and actual low Dirichlet states on its disagreement components. The conclusions concern failure of a measured rotation and leave an arbitrary pair at the original prescribed measurement open.



# Original finite-orbit, finite-fiber and contact results

# Finite rotational symmetry of a single measured column and large hidden chambers

## Statement

Let each material be a nonempty bounded path-connected open subset of three-space with compact connected smooth one-sided embedded boundary and connected complete own exterior. Use the original sound-soft Dirichlet condition on that entire boundary, the Sommerfeld outgoing condition for the scattered field, prescribed real \(k>0\), unit direction \(d\in S^2\), incident plane \(p=e^{ikd\cdot x}\) with coefficient one, and full complex FF4 amplitude. Fix a line ℓ parallel to \(d\) and let \(T\) be rotation by \(2\pi/N\) about ℓ, \(N\ge2\) an integer. Let \(D\) be a legal material. Assume the measured far field of \(TD\) equals that of \(D\) at this same prescribed plane. This hypothesis is a test on the single measured function: for \(y\in\ell\), \(e^{ik\theta\cdot y}F_D(\theta)\) must be invariant under the corresponding linear rotation. Let \(m\) be the number of distinct materials in the orbit of \(D\) under \(T\), and let \(r=\sup_{x\in D}\operatorname{dist}(x,\ell)>0\).

1. If \(m\ge3\), then \(N<2kr\). No condition on hidden components of any intersection of exteriors is required.
2. If \(m=2\) and the two actual fields agree on every component of their common fluid, then again \(N<2kr\). This includes connected common fluid. Thus if \(N\ge2kr\), failure of the actual symmetry requires an orbit of exactly two materials, and a bounded common-fluid component on which their physical fields differ. In particular, in the class of individual convex obstacles \(N\ge2kr\) forces \(TD=D\).
3. Suppose \(m=2\) and \(N>4kr\). There is an open rotationally invariant set \(J\), every point of which lies on an entire circle about ℓ contained in a single bounded common-fluid component where the two physical fields differ as functions. If \(S_3\) is any valid whole-space Sobolev constant in \(\|v\|_6^2\le S_3\|\nabla v\|_2^2\), then
   \[
   |J|\ \ge\ \frac{(1-(4kr/N)^2)^{3/2}}{S_3^{3/2} k^3}.
   \]
   Points on the axis are omitted from \(J\). Disagreement of fields on a component means that the functions there are not identically equal. They can agree on a set of points in that component.

The one historical exposed-contact input is the following scoped assertion of Pharos e069ec44db95bf21: two distinct equal-data CB materials cannot have a point on the boundary of their unbounded common fluid at which their smooth walls have the same outward normal. The remaining arguments are supplied here. The bounds apply to isolated finite rotations. The unrestricted CB problem remains open.

## Proof

Write \(T x=y+O(x-y)\), where \(Od=d\). The plane is invariant under \(T\). Exterior direct uniqueness gives \(U_{TD}(Tx)=U_D(x)\). In coordinates centered at \(y\) the FF4 coefficient of \(U_D-p\) is \(e^{ik\theta\cdot y}F_D(\theta)\), as follows from the far field of the translated observation point. The rotated centered coefficient is obtained by precomposition with \(O^{-1}\). Thus the data test in the statement is equivalent to the assumed equality and all members of the finite cyclic orbit have the very same single-plane data. Label the distinct materials \(D_0,\ldots,D_{m-1}\) cyclically, with complete own exteriors \(G_j\) and physical fields \(U_j\). Then \(T D_j=D_{j+1}\) with indices modulo \(m\) and the fields transform by the same rotation.

There is an exposed patch belonging to just one member of any such orbit with \(m>1\). Maximize any nonzero linear functional on the compact union of the closed materials, at a point \(z\). Every material attaining the maximum there has the same outward normal, in the maximizing direction, by smoothness and one-sidedness. The outward open ray from \(z\) belongs to the unbounded common fluid for any two attaining materials. Their same-normal contact at \(z\) would violate the stated pair theorem. Thus exactly one member attains at \(z\); the other finitely many closed materials are a positive distance from it. A small ball about \(z\) misses them and meets the maximizing material in an open set. The ball is connected to infinity in the complement of those other materials by the outward ray. By cyclic transitivity each individual member has such a solo patch.

First let \(m\ge3\). For each \(j\), let \(E_j\) be the unbounded open component of the exterior of the union of all closed materials except \(\overline{D_j}\). Rellich and continuation imply that on \(E_j\) there is a single field \(V_j\), equal there to \(U_h\) for each \(h\ne j\). Indeed \(E_j\) is an unbounded connected subset of each relevant pair's common fluid. For \(j\ne l\), choose an index \(h\ne j,l\). Then \(V_j=U_h=V_l\) on *every* part of \(E_j\cap E_l\), directly by these two individual identifications. This uses no continuation from infinity within that intersection.

Define open regions
\[
 C_j=E_j\setminus\overline{\bigcup_{l\ne j} E_l}.
\]
They are bounded and pairwise disjoint; \(TC_j=C_{j+1}\). The open part of \(D_j\) in its solo ball belongs to \(E_j\), and is interior to \(D_j\), so cannot meet the closure of any \(E_l\) for \(l\ne j\). Thus \(C_j\) has nonempty interior. All \(C_j\) lie in the closed cylinder of radius \(r\) about ℓ since every point outside that cylinder communicates with infinity outside every material.

The restriction \(v=V_j|_{C_j}\) has zero values on its entire boundary in the sense of continuous limits from \(C_j\). At \(x\in\partial E_j\), there is a wall through \(x\) of some \(D_h, h\ne j\): a point interior to a removed material cannot be approached from \(E_j\), and a ball entirely in their common fluid meeting \(E_j\) belongs to \(E_j\). Along \(E_j\), \(V_j=U_h\), whose limit is zero there. A point \(x\in E_j\cap\partial C_j\) lies in \(\partial E_l\) for some \(l\ne j\), by finiteness and because it is approached by \(C_j\). In a small ball contained in \(E_j\), approach \(x\) through \(E_l\cap E_j\). There \(V_j=V_l\), and the preceding own-wall argument for \(V_l\) gives the required limit. In \(E_j\) itself \(V_j\) is smooth. It has bounded value and gradient on bounded subsets even up to the edge of \(E_j\), using a single \(U_h\) with \(h\ne j\), smooth up to its full fixed compact wall. Hence \(v\in H^1(C_j)\). Its real and imaginary parts belong to \(H^1_0(C_j)\): truncate a real part \(f\) to \(\operatorname{sgn}(f)(|f|-\epsilon)_+\), which is supported in a compact subset of \(C_j\) by continuity with zero boundary values; these truncations converge in \(H^1\), using vanishing of the weak gradient almost everywhere on the zero level. Apply the same argument to the imaginary part. This proof uses no boundary regularity of \(C_j\). Since the field solves Helmholtz on \(C_j\), testing against its conjugate in the weak Dirichlet form yields
\[
 \int_{C_j}|\nabla v|^2=k^2\int_{C_j}|v|^2. \tag{1}
\]
The integral on the right is positive: zero on any open subball of \(C_j\) would propagate through the connected \(E_j\) to infinity, contradicting the incident unit plane and decay of the scattered field.

For later use, if an open set \(C\) and its rotation by angle \(0<\beta\le\pi\) are disjoint, every arc of its intersection with a rotation circle off the axis has angular length at most \(\beta\). Otherwise the arc contains two points differing by exactly \(\beta\). The one-dimensional Dirichlet interval inequality on those open arcs gives, for \(v\in H^1_0(C)\),
\[
 \int_C \rho^{-2}|\partial_\phi v|^2\ \ge\ (\pi/\beta)^2\int_C\rho^{-2}|v|^2,
 \qquad \rho=\operatorname{dist}(x,\ell).
\]
For compactly supported smooth tests this follows circle by circle with cylindrical volume element \(\rho\,d\rho\,dz\,d\phi\); for general \(v\) use \(H^1_0\) approximation and Fatou on compact annuli away from the axis and exhaust. For \(C=C_j\), \(\beta=2\pi/N\), the disjointness holds even if the orbit size is a proper divisor of \(N\). Since \(\rho<r\) almost everywhere on \(C_j\) and \(v\ne0\), \(1\) gives \(k^2>(N/(2r))^2\).

It remains to treat two exchanged bodies. Write \(A=D_0,B=TD_0\) and \(G_A,G_B\) for their own exteriors. Let \(M\) be the union of all open components of \(G_A\cap G_B\) on which \(U_A=U_B\). It includes the entire unbounded component. The transformation rules for the actual fields and \(T^2 A=A\) show \(TM=M\). Put
\[
 Q_A=G_A\setminus\overline M,\qquad Q_B=G_B\setminus\overline M=TQ_A.
\]
Each is open, bounded and lies in the radius-\(r\) cylinder. Their intersection is precisely the union of the components of disagreement: an interior ball in any such component is disjoint from \(M\). \(Q_A\) is nonempty since the solo patch of \(B\) contains points interior to \(B\) that lie in \(G_A\). On \(\partial Q_A\cap\partial G_A\), \(U_A\) has zero limit by its own boundary condition. At all other boundary points \(x\in G_A\cap\partial Q_A\), approach through \(M\). Such an \(x\) lies on \(\partial B\): in the open common fluid a ball about \(x\) is in a single component and could not border \(M\), and the interior of \(B\) cannot be approached from \(M\). Hence \(U_A(x)=\lim_M U_B=0\). The preceding restriction, truncation and testing argument applies verbatim to \(v=U_A|_{Q_A}\), giving a nonzero \(H^1_0(Q_A)\) field satisfying \(1\). If all components match, \(Q_A\cap Q_B=\varnothing\); the same angular inequality proves part 2. For convex \(A,B\) their common fluid is connected. If the closures meet, their union is star-shaped with respect to any common point, so every exterior point can escape radially. If they are disjoint, their positive separation permits any connecting path outside a containing ball to be reached by a curve avoiding both: for example, from an exterior point \(x\) strictly separate \(x\) from each compact convex material by a plane and take a ray direction with nonnegative dot product against both separating normals pointing towards \(x\) by choosing a nonzero common perpendicular. That whole ray misses both. This latter ray argument also covers intersecting convex materials.

For part 3 note \(N\) is even, put \(s=N/2\). Since \(T^2Q_A=Q_A\), every off-axis circle section is invariant under rotation by \(2\pi/s\). Unless it is the whole circle, every component arc has length at most \(2\pi/s\): rotate any missing point around that finite subgroup. Let \(J\) consist of points on the off-axis circles contained wholly in \(Q_A\). Compactness of a full orbit and openness of \(Q_A\) make \(J\) open and rotationally invariant. Its circles also lie in \(TQ_A=Q_B\), hence each circle is contained in a single component of disagreement by connectedness. The Dirichlet arc inequality on the incomplete sections, with the same approximation for \(v\), now gives
\[
 \int_{Q_A\setminus J}|v|^2\le(2r/s)^2\int_{Q_A}|\nabla v|^2
 =(4kr/N)^2\int_{Q_A}|v|^2.
\]
Extend \(v\) by zero to all space. Hölder and Sobolev give \(\int_J|v|^2\le |J|^{2/3}S_3 k^2\|v\|_2^2\), using Sobolev on the modulus for complex \(v\). Combining the last two inequalities yields the volume bound and nonemptiness. Every assertion concerns the same original incident plane and the physical fields on their own full exteriors.


# Finiteness of the complete actual fixed-plane obstacle fiber

Fix k>0 and d in S^2, and the coefficient-one incident field p(x)=exp(ik d dot x). An admissible obstacle D is a bounded open one-sided C-infinity subset of R^3 whose exterior G_D=R^3 minus closure(D) is connected. Neither D nor its boundary is assumed connected. No convexity, analyticity, symmetry, nesting, size, multiplicity or finite-parameter restriction is imposed. Let U_D=p+s_D be its actual sound-soft total field, zero on the whole boundary, with s_D outgoing.

For every prescribed full complex far-field function F, the class of all admissible D having far field F is FINITE.

A carrying geometric conclusion is the following. In any family of at least three distinct such same-data obstacles for which ONE set E is the unbounded component of G_i intersect G_j for every distinct pair, set K=R^3 minus E and O_i=boundary(K) intersect G_i. For each j different from i, O_i is a union of connected components of the compact smooth surface boundary(D_j). All nonempty O_i are pairwise disjoint. At most one O_i is empty. Consequently no infinite family with that fixed pairwise filled hull exists.

This is unconditional fiber finiteness for the entire stated physical class, not original alternative A: the finite fiber has not been proved to contain at most one member. It constructs no exact same-plane counterpair. No normalization of the physical incidence or deletion of boundary sources is used. No fixed-nonzero-parameter entire-incidence claim about the canonical dipole constructions is made.


# Complete standalone finiteness proof

# Finite outer-region coding for an actual single-plane scattering fiber

Fix k>0, d in S^2, and the coefficient-one incidence p(x)=exp(ik d dot x). An admissible obstacle is a nonempty bounded open one-sided C-infinity subset of R^3 with connected exterior G_D=R^3 minus closure(D). Neither obstacle nor boundary connectedness, convexity, nesting, symmetry or a size bound is assumed. Its total field U_D=p+s_D has zero trace on the whole boundary and s_D is outgoing. Fix one admissible D_* and its actual field U_*=p+s_*. Let H be the complete class of admissible D with the same full complex far field as D_*.

Choose R so that closure(D_*) is contained in B_R and |s_*(x)|<1 for all |x|>=R. Such an R exists. Put

 v_2(k)=12 pi^2 (3/5)^(3/2) k^(-3),
 N_*=floor(volume(B_R minus closure(D_*))/v_2(k)).

(1) The open set O_*={x in G_*: U_*(x)!=0} has exactly one unbounded connected component C_infinity and finitely many bounded connected components C_1,...,C_M, with M<=N_*. Each bounded component C_i supports TWO linearly independent real functions in H_0^1(C_i) solving -Delta u=k^2 u weakly; in particular volume(C_i)>=v_2(k). No smoothness or noncriticality of the nodal boundary is assumed.

(2) For D in H, let E_D be the UNBOUNDED connected component of G_* intersect G_D. Then closure(D) is contained in B_R, and boundary(E_D) intersect G_* is contained in {U_*=0}. Each C_i, including C_infinity, is wholly inside or wholly outside E_D; C_infinity is inside. The binary code

 I(D)={i in {1,...,M}: C_i is outside E_D}

determines E_D exactly. Consequently the number of distinct unbounded common-exterior regions E_D over the COMPLETE fiber H is at most 2^M, hence at most 2^N_*.

This counts filled-union exterior regions, NOT necessarily distinct obstacles. Bounded common-exterior cavities are retained. There is no assertion that fields coincide on those cavities.

(3) The actual upper fiber H_+={D in H: D_* is a subset of D} has cardinality at most 2^M. Its members are exactly the admissible supersets whose entire new boundary in G_* lies in {U_*=0}; necessity and sufficiency use the same physical U_* and its outgoing part. If any finite list of actual members A_1,...,A_J of H is contained cofinally below H (each D in H contains at least one A_j), then H is finite, with the sum of their corresponding upper-fiber bounds as an upper bound. Existence of such a finite list is NOT asserted.

(4) The finite exterior-menu bound can be made UNIFORM over all anchors in H: the same R just chosen works for every anchor, so each has at most K=2^floor(|B_R|/v_2(k)) distinct common-exterior regions with other members of H. If H is infinite, it contains a countably infinite subfamily of DISTINCT obstacles D_1,D_2,... and ONE fixed unbounded open set E such that, for every i!=j, E is the unbounded component of G_(D_i) intersect G_(D_j). Thus every pair in this subfamily has exactly the same filled-union exterior, and all its actual fields equal the same field on E. This is a necessary structure for an infinite physical fiber, not proof that such a subfamily exists or is impossible. No equality of fields in its bounded common-exterior cavities is asserted.

These are standalone physical statements for the fixed coefficient-one plane and the original admissible class. They do not prove full-fiber finiteness, full-class uniqueness, or an exact counterpair. They do not supply entire incidence for the affine or exponential-gap dipole constructions. The original goal remains UNRESOLVED.


# Primary grounding and exact dependency boundary

Primary paper LZ: Hongyu Liu and Jun Zou, "Uniqueness in an inverse acoustic obstacle scattering problem for both sound-hard and sound-soft polyhedral scatterers," Inverse Problems 22 (2006), 515--524, DOI 10.1088/0266-5611/22/2/008. Author PDF https://www.math.cuhk.edu.hk/~zou/publication/inverseliu06.pdf is saved as LZ.pdf with pdftotext extraction LZ.txt. The definitions, Section 2 carrying reflection construction, and complete Section 3 proof were read.

Its Theorem 2 states: a compact polyhedral scatterer in R^N, N>=2, with connected complement and boundary composed of finitely many cells (closures of open subsets of affine hyperplanes, permitting solid polyhedra and screens), is uniquely determined by a single full complex far-field pattern for one plane exp(ik x dot d), with k>0,d fixed. In its terminology the Dirichlet set consists of points admitting a local ZERO HYPERPLANE, not the whole complex zero set. Lemma 4 continues each flat patch in its hyperplane. The proof reflects by Euclidean isometries, transports zero planes along a path in the exterior, and uses a uniform positive path clearance to force a contradiction. Curved reflection does not preserve Delta+k^2, so this uniqueness theorem is NOT applied to our arbitrary smooth obstacles. The present proof uses neither a reflected field nor a nodal-plane ordering. Its components are those of {U!=0} for the full complex field. Source statements about several sound-hard waves likewise do not apply.

Primary spectral provenance LY: Peter Li and Shing-Tung Yau, "On the Schrodinger equation and the eigenvalue problem," Communications in Mathematical Physics 88 (1983), 309--318, DOI 10.1007/BF01213210, no arXiv id. Its classical Dirichlet sum bound is sum_(j<=q) lambda_j >=[n/(n+2)](2pi)^2 |B_1|^(-2/n) q^(1+2/n) |Omega|^(-2/n) for a bounded domain in R^n. The Euclid PDF retrieval actually failed with SSL EOF; its web endpoint returned a challenge and the publisher endpoint supplied only a preview. These failures are recorded in src0.json. We have NOT claimed to read its inaccessible original proof, and do NOT invoke that theorem from an abstract. Section 1 below proves the exact, slightly more directly phrased phase-space estimate needed here from Fourier Plancherel and Bessel; it works for q arbitrary orthonormal H_0^1 eigenfunctions, without relying on the first-q hypothesis. The classical origin of that Fourier argument is acknowledged; it is not counted as a new spectral inequality.

Native theorem searches were actually run for the fiber and Fourier subgoals. The returned torus, elastic-medium and multi-incidence results were not applicable and were not imported. Relevant exact outputs are in search.json and tool records. C015's supplied f018 statement is used only for a statement-level scope comparison; no absent carrying proof is a premise.

All local PDE/Fourier ingredients required by the new proof are stated and justified below. No canonical dipole coefficient, source-tail bound, old verifier result, or source hash is a mathematical assumption. The full original uniqueness target is not submitted as proved.


# Proof of finite outer-region coding

## 0. Scope, conventions and basic dependencies

All functions and domains below are the ACTUAL fields and obstacles in S.md. No freely prescribed boundary residual, truncated incident wave, auxiliary standing wave, or complex continuation across an unproved domain is used. Lebesgue volume is denoted |A|. Complex Sobolev spaces mean two real Sobolev components. Fourier transform is unitary: fhat(xi)=(2pi)^(-3/2) integral exp(-i xi dot x) f(x) dx. H_0^1(Omega) is the closure of C_c^infinity(Omega) in H^1, also for nonsmooth open sets.

We use basic Fourier Plancherel/Bessel identities, smooth-boundary Dirichlet regularity for the stated physical solution, and the elementary local analyticity/unique continuation of constant-coefficient Helmholtz solutions. Brief local justifications sufficient here are as follows. On any sufficiently small ball compactly contained in a Helmholtz solution domain, Green representation on a slightly larger concentric sphere writes the field as layer kernels with sources separated from the ball. The kernel exp(ik|x-y|)/(4pi|x-y|) is real analytic in x away from y, with convergent Taylor expansions on smaller balls, also after normal differentiation in y. Thus the field is real analytic locally. A real analytic function zero on a nonempty open set is zero on a connected domain, by propagation of its vanishing Taylor series through overlapping balls. A nonzero real analytic function on a connected domain has a measure-zero zero set: cover by small boxes in rotated coordinates where a finite derivative in the final coordinate is bounded away from zero; on each line the restricted function then has finitely many zeros by Rolle's theorem. Such boxes exist at each point, since otherwise all derivatives vanish there. Fubini and a countable subcover prove the assertion.

For clarity, the far-field uniqueness fact used here can be seen directly from outgoing spherical harmonics. Outside a ball containing both obstacles, each outgoing difference has expansion sum a_lm h_l^(1)(kr) Y_lm(theta), obtained by projecting the PDE and selecting the outgoing radial solution. Its far-field harmonic coefficient is a_lm (-i)^(l+1)/k. Zero far field implies every coefficient zero, hence zero on that exterior ball; local analyticity then propagates equality precisely throughout the UNBOUNDED common-exterior component. We make no assertion on other overlap components. The corresponding expansion and smooth Dirichlet solutions are classical physical PDE facts, not a premise about inverse uniqueness. The radial equation follows by projection using Delta_S Y_lm=-l(l+1)Y_lm; its two solutions are j_l and y_l, and Sommerfeld selects h_l^(1)=j_l+i y_l. Equivalently one can obtain this expansion from Green representation on a sphere, where the smooth trace coefficients give normal convergence outside any larger sphere. This also justifies projection of the far field without interchanging a nonuniform high-degree asymptotic.

No old certificate or old PASS is a proof dependency. The phase-space estimate below is proved in full and only uses Plancherel and Bessel. Its connection with Li--Yau is literature provenance, not a missing black box.

## 1. Two-field volume estimate on arbitrary bounded open sets

Let Omega be a bounded open set of volume V, and let f_1,...,f_q be real L^2(Omega)-orthonormal members of H_0^1(Omega) satisfying -Delta f_j=k^2 f_j weakly. Their zero extensions lie in H^1(R^3). Testing with f_j and applying Plancherel gives

 integral F(xi) dxi=q,  integral |xi|^2 F(xi) dxi=q k^2,
 F(xi)=sum_j |fhat_j(xi)|^2.

Bessel's inequality in L^2(Omega), applied to the function (2pi)^(-3/2) exp(i xi dot x), gives 0<=F(xi)<=V/(2pi)^3=:B. This cap does NOT contain an extra factor q. Put L=(6pi^2 q/V)^(1/3), so B |B_L|=q. For |xi|<L both factors in

 (|xi|^2-L^2) [F(xi)-B 1_(|xi|<L)]

are nonpositive, and for |xi|>L both are nonnegative. Integrate. The mass difference is zero. Therefore

 q k^2 >= B integral_(|xi|<L) |xi|^2 dxi
          = (3/5) q L^2.

It follows that

 V >= 6pi^2 q (3/5)^(3/2) k^(-3).                 (1)

In particular q=2 gives v_2(k). This proof does not require boundary regularity of Omega, a full eigenbasis, or that k^2 be its first eigenvalue.

## 2. Actual plane asymptotics force two independent real restrictions

Write U_*=u+i v. Both u and v are real analytic Helmholtz solutions on the connected G_*. They are linearly independent on EVERY nonempty open subset of G_*. Indeed, a real relation alpha u+beta v=0 on such a set propagates to G_*. At infinity it would imply

 alpha cos(k d dot x)+beta sin(k d dot x)+O(1/|x|)=0.

For any nonzero (alpha,beta), choose c with alpha cos(kc)+beta sin(kc)!=0 and a unit e perpendicular to d. Along x=c d+n e the first expression is a fixed nonzero number whereas its error tends to zero. Contradiction. This is where the exact plane and the actual outgoing decay are used. A constant-phase auxiliary field would not satisfy this step.

The real analytic zero set Z_*={U_*=0} has measure zero in G_* (it is contained, for example, in the zero set of the nontrivial u). Its critical points are NOT discarded.

## 3. Full H_0^1 restriction to a bounded complex nodal component

Choose R as in the statement. Since |p|=1, U_* has no zeros for |x|>=R. The connected exterior of the ball is contained in one component C_infinity of O_*. Every unbounded component must meet that exterior, so it is the unique unbounded one; all other components are contained in B_R minus closure(D_*).

Let C be any bounded component of O_*. Extend U_* by zero inside closure(D_*), calling the extension w, and multiply by a smooth compact cutoff equal to one on a neighborhood of closure(B_R). This is a continuous compactly supported H^1(R^3;C) function: smooth-boundary zero Dirichlet trace gives its H^1 zero extension. On a bounded neighborhood of B_R it is also Lipschitz, because the physical field is smooth up to the compact C-infinity boundary and vanishes there. The component C is a component of {w!=0} in this neighborhood, and w vanishes on its whole boundary, including boundary points on D_*.

Here is an explicit restriction argument, avoiding any regularity assumption on boundary(C). For epsilon>0 define on C

 w_epsilon=(1-epsilon/|w|)_+ w,

and set it to zero elsewhere. Its support is a compact subset of C: any limit point from C with |w|>=epsilon remains in the same nonzero component by continuity and a connected small ball. The map z -> (1-epsilon/|z|)_+ z is Lipschitz. Cutting its value to zero outside C creates no jump because it vanishes in a neighborhood of boundary(C); equivalently it is locally the composition or zero. Thus w_epsilon is H^1 with compact support in C and can be mollified within C, so belongs to H_0^1(C).

As epsilon decreases to zero, these functions converge in H^1(R^3) to w 1_C. For values use domination by |w|. For gradients on C, the error tends to zero almost everywhere and is bounded by a fixed multiple of |grad w|: outside {|w|<=epsilon} its additional term has factor at most epsilon/|w|, and inside that set both derivatives are uniformly bounded by |grad w|. On the complement the gradients are zero. The dominated-convergence argument may first be applied to differences of two cutoffs to avoid presupposing that the limit has a weak derivative. Consequently w 1_C is an H^1 limit, and U_*|C lies in H_0^1(C). Its real and imaginary parts belong to the real H_0^1(C).

The Helmholtz equation holds weakly on C by restriction; density of C_c^infinity(C) extends the weak identity to H_0^1(C) tests. By Section 2 its two real parts are independent there. Gram--Schmidt gives q=2 orthonormal real eigenfunctions and (1) gives |C|>=v_2(k).

Distinct components are disjoint open sets. Applying this bound to any finite selection gives M v_2(k)<=|B_R minus closure(D_*)|. Hence there are finitely many, with M<=N_*. This proves part (1), including all critical nodal points and nonsmooth component boundaries.

## 4. Competitor radius and boundary of the unbounded common exterior

Fix any D in H, with no inclusion assumption, and let E be the unbounded component of G_* intersect G_D. Far-field equality and Section 0 give U_D=U_* on E.

First D cannot reach radius R. If r_max=max_closure(D) |x|>=R, let x_0 be a maximizing boundary point. Its outward radial ray {(1+s)x_0:s>0} is outside closure(D), outside closure(D_*), and connected to infinity in their common exterior. Thus it lies in E. The equality there and continuity up to x_0 give U_*(x_0)=U_D(x_0)=0, contradicting |U_*|>=1-|s_*|>0 for radius>=R. Hence closure(D) is contained in B_R. This proof uses only the component reaching infinity.

If x belongs to boundary(E) intersect G_*, then x belongs to boundary(D). To see this, it cannot be in D, since a neighborhood would be disjoint from E. If it were in G_D, a small ball around x would lie in G_* intersect G_D; that connected ball meets E and must lie in the same component, contradicting x in boundary(E). Thus x in boundary(D). Approach x through E. Continuity of U_* in G_* and the whole zero trace of U_D give U_*(x)=0. Therefore

 boundary(E) intersect G_* is a subset of Z_*.             (2)

Every connected component of O_* is wholly inside or wholly outside E, since (2) prevents any crossing of boundary(E) within that component. The component C_infinity is inside E, since they both contain the exterior of B_R.

## 5. Codes determine the exact open exterior, not only its measure

We need a small geometric fact to handle possible cavities and contacts. E is regular open, meaning E=int(closure(E)). Let K=closure(D_*) union closure(D). Each closure is regular closed because the obstacle is one-sided C-infinity, and their finite union is regular closed: K=closure(D_* union D). The set H_0=R^3 minus K is open, and E is one of its components. If x is in int(closure(E)) and in K, the regular-closed property gives a point of D_* union D inside an arbitrarily small ball about x; an open neighborhood of that point is disjoint from closure(E), contradiction. Thus x in H_0. A small connected ball in H_0 about x meets E, so belongs to E and x in E. The reverse inclusion E subset int(closure(E)) is automatic. This proves regular openness even when union boundaries touch or meet nonsmoothly.

Two competitors with the same I(D) have identical intersection with O_* by Section 4. Their exteriors differ, if at all, only in Z_* inside G_*, and neither exterior meets closure(D_*). Thus their symmetric difference has measure zero. Two regular open sets that agree almost everywhere are equal: if x lies in E_1 but not in closure(E_2), a small ball in E_1 minus closure(E_2) has positive measure; otherwise E_1 subset closure(E_2), hence E_1 subset int(closure(E_2))=E_2. Interchange indices. This proves injectivity of the code into possible exteriors, and the bound 2^M in part (2).

The proof has NOT replaced E by all of G_* intersect G_D. Bounded components of that intersection can lie outside E, including inside cells coded as removed. No equality of U_* and U_D there was used or obtained.

## 6. Exact upper-fiber application and the finite-anchor conditional

If D_* subset D, then G_D subset G_*. Connectedness of G_D implies E_D=G_D. Its code therefore determines G_D, hence closure(D), hence D by one-sided regular openness. Part (2) proves |H_+|<=2^M, covering nonnested supersets as well as inclusion chains.

Here is also the claimed exact physical characterization. Necessity follows from equality of fields on G_D and continuity on its boundary. Conversely, take any admissible superset D of D_* whose boundary points in G_* all satisfy U_*=0. A boundary point of D in closure(D_*) must lie on boundary(D_*): no point of the open D_* can be on boundary(D). Thus U_* has zero trace there as well. The restriction of the ACTUAL U_* to G_D solves (Delta+k^2)U=0, has zero trace on the ENTIRE boundary of D, and is p plus the restriction of the same outgoing s_*. Exterior Dirichlet uniqueness identifies it with U_D. One may justify that standard uniqueness by Green's identity, whose imaginary part on a large sphere gives zero outgoing far-field norm for a homogeneous-incident zero-trace difference, followed by Section 0. Therefore its far field is exactly the given F. This is a genuine admissible physical test, with no incidence substitution.

Finally, if actual same-data obstacles A_1,...,A_J are such that each D in H contains at least one A_j, then H is a subset of the union of their upper fibers. Each upper fiber is finite by what was just proved, so the sum of their respective bounds bounds |H|. This proves the stated conditional and nothing about existence of these anchors.

## 7. Uniform menu and the actual infinite-fiber reduction

Section 4 showed that EVERY obstacle of H is contained in B_R. Each of its fields equals U_* outside B_R, so the very same R has |s_D|<1 there. The bounded-component estimate applied with D as anchor has at most floor(|B_R|/v_2(k)) components, regardless of D. Hence each anchor has at most K=2^floor(|B_R|/v_2(k)) distinct unbounded common-exterior regions with other members of H.

Suppose H is infinite, and take a countably infinite set of distinct members. Color the unordered pair {D,D'} by its actual unbounded common-exterior open set E_(D,D'). This is a symmetric color; there need not be finitely many colors globally. At each vertex at most K colors occur by the uniform menu estimate.

Here is the elementary selection argument, including the part for a merely locally finite set of colors. Choose a vertex v_1, and among its finitely many colors choose one, L_1, attained on an infinite remaining set T_1. Choose v_2 in T_1, and an infinite T_2 subset T_1 minus {v_2} on which edges from v_2 have one color L_2. Continue, using the finite pigeonhole principle at every step. Then for m>n, the edge from v_n to v_m has color L_n. There can be no more than K distinct colors among the L_n: if K+1 distinct ones occurred by some finite stage, any later v_m would have K+1 distinct colors incident to it. One of the finitely many colors L_n therefore occurs infinitely often. Restrict to those v_n. Every edge in this infinite subfamily has that one color, a single ACTUAL open set E.

All obstacles of this subfamily avoid E and all fields equal the initial field there by the physical equality already proved. The compact regular closed set R^3 minus E is the filled union of every pair, with its bounded common-exterior cavities included. Nothing in the color argument identifies the fields in these cavities, removes them, or gives a common admissible inner anchor. This proves exactly part (4), which is a full-fiber necessary condition useful for the downstream attack.

## 8. Final scoped theorem and first unproved implication

Sections 1--7 prove precisely parts (1)--(4) of S1.md under its physical assumptions. The exact scope retains every component of the obstacles and the same fixed coefficient-one plane. The elementary phase-space bound, phase independence, radius existence, and pairwise filled-difference ideas are background. The consequence proved here is a finite menu of actual unbounded common exteriors for the complete fiber, finite actual upper fibers (not only chains), and the uniform-menu reduction of any hypothetical infinite fiber to one fixed pairwise filled hull.

No statement of full-class uniqueness follows. Distinct obstacles can have the same code unless inclusion is known. No actual counterexample to uniqueness or to full-fiber finiteness has been produced. The first missing implication of this new route is control of all actual same-data competitors within one fixed filled-hull class, sufficient to exclude an infinite such class; finite physical inner anchors would suffice but are not constructed. Even full-fiber finiteness would still require excluding a distinct pair.

The older affine/exponential-gap entire-incidence arrow remains unresolved and unexcluded. This proof makes no application of their canonical F/core construction and needs no replay of it. It is a separate structural attack with the original plane throughout.


# New carrying argument: exclusion of accessible tangent openings

## Dependencies and source status

The exact phase008 finite-menu statement and its full proof appear earlier in this submission. They are reconstructed mathematics, not a historical verdict premise. Only their finite-menu/homogeneous-family conclusions and elementary physical PDE facts are needed. The compactness/cavity-volume theorem and its normalization are NOT used. The phase008 author-only EDGE proof is not imported: all geometry needed below is proved directly, and no nonzero normal derivative is assumed at an edge.

Primary grounding is Agnid Banerjee and Nicola Garofalo, "Quantitative uniqueness for elliptic equations at the boundary of C^{1,Dini} domains," arXiv:1605.02363v1, paper_id BG1605.02363, Theorem 1.1. Its precise assertion is: on a bounded connected C^{1,Dini} domain Omega, with uniformly elliptic Lipschitz matrix A (ellipticity constant lambda and Lipschitz bound K), real potential V in W^{1,infinity} bounded there by M, and a bounded real weak W^{1,2} solution of div(A Du)=V u, suppose u is continuous and zero on an open boundary portion Gamma containing boundary(Omega) intersect B_2(x0), x0 in Gamma, with sup_(Omega intersect B_1(x0)) |u|>=1 and ||u||_infinity<=C0. Then for sufficiently small r, sup_(Omega intersect B_r(x0)) |u|>=B r^{C(1+sqrt(M))}, with positive B,C and the small radius depending on dimension, ellipticity, Lipschitz bound, C0 and the Dini character. Dini means the modulus of continuity of the boundary normal has finite integral against dr/r. Smooth boundaries satisfy this locally. The paper's Sections 3--7 carry the shifted-center frequency proof; its first variations (4.13), (4.16), (4.21), and the dyadic iteration (7.1)--(7.9) were read along with their supporting argument.

We do NOT apply that general theorem as an unproved black box, nor claim a uniform frequency bound across obstacles. The exact qualitative constant-coefficient smooth-boundary fact needed here is proved in full in Lemma 1 below. The proof specializes the same classical frequency mechanism: a harmonic lift removes the potential, identity principal coefficients remove all matrix changes, and C^2 geometry permits an O(r^2) center displacement. All actual boundary terms are kept. BG.pdf and BG.txt are the downloaded primary paper and its text inside phase009. The related Kenig--Zhao arXiv:2102.07281 was downloaded but its singular-set theorem is not a proof dependency. The native theorem searches returned no applicable full-fiber finiteness result; off-target Maxwell, elastic and polyhedral results are not imported.

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.

## Lemma 2: an accessible tangent secondary zero sheet is impossible

Let u be as in Lemma 1 near 0, with domain z>f(s), s in R^2, f(0)=0, Df(0)=0. Let g be another smooth graph, g(0)=0, Dg(0)=0. Suppose an open set A in the s-plane contains a truncated open cone with vertex 0 and nonempty angular interior, and for all s in A sufficiently near 0,

 g(s)>f(s),  u(s,g(s))=0.

Then these assumptions are incompatible with nonzero u.

To prove this, let m>=1 be the least nonzero derivative order of u at 0, which exists by Lemma 1, and P_m its nonzero homogeneous Taylor polynomial. Smooth one-sided Taylor expansion is legitimate in a smooth graph chart, or using a local smooth extension. Since (Delta+k^2)u=0 on the side, continuity of its differentiated equations to the boundary gives Delta P_m=0. The zero trace and f(s)=O(|s|^2) give P_m(s,0)=0.

Put delta(s)=g(s)-f(s)>0 on A. The ENTIRE short vertical segment from f(s) to g(s) belongs to the closure of the true solution side. The fundamental theorem of calculus gives the exact identity

 0=[u(s,g(s))-u(s,f(s))]/delta(s)
   =integral_0^1 partial_z u(s,f(s)+tau delta(s)) d tau.       (6)

This division is by the strictly positive geometric gap ONLY at s in A, not by a normal derivative or by a positive lower bound on that gap. Uniform Taylor expansion of partial_z u, together with f,g=O(|s|^2), turns (6) into

 0=partial_z P_m(s,0)+o(|s|^{m-1}).                         (7)

For m=1 the error is o(1); for m>=2 the change in the homogeneous polynomial derivative due to a vertical O(|s|^2) displacement is O(|s|^m). Evaluating on rays s=r omega in the cone and dividing by r^{m-1} shows partial_z P_m(omega,0)=0 on an open set of directions. The homogeneous polynomial partial_z P_m(s,0) therefore vanishes identically on R^2. A harmonic polynomial with P(s,0)=partial_z P(s,0)=0 is zero: expand P=sum z^a p_a(s), with p0=p1=0, and use (a+2)(a+1)p_(a+2)=-Delta_s p_a. This contradicts P_m!=0 and proves the lemma, including infinitely flat geometric gaps.

## Lemma 3: three actual members force common tangency at an opening edge

Consider a family of at least three members with one fixed pairwise E as in S. Set K=R^3 minus E. We first give all elementary geometric and physical facts used below, independently of the old EDGE derivation.

Every closure(D_i) lies in K. If x is on boundary(K) and in G_i, then for every j!=i it lies on boundary(D_j): otherwise a small common-exterior ball meeting E would put x in E, or an obstacle interior would separate it from E. In a boundary chart of D_j contained in G_i, its connected exterior half-chart meets E and so is in E. Thus boundary(K) agrees there with boundary(D_j), and its exterior is the actual D_j exterior side. In particular O_i is open relative to boundary(D_j), and U_i=0 there by equality with U_j on E and its whole Dirichlet trace.

The O_i are pairwise disjoint: a point in O_i intersect O_j would have a connected common-exterior ball meeting E, which again would put the point in E. They are relatively open in boundary(K). A point y in the boundary of O_i relative to boundary(D_j), j!=i, lies on boundary(K) by closedness, but in none of the O_h. Indeed membership in O_h would give a relatively open neighborhood in boundary(K) disjoint from O_i if h!=i; if h=i it would be an interior point of O_i in boundary(D_j). Thus y belongs to every closure(D_h), and to no interior D_h since E approaches it. Hence y belongs to every boundary(D_h).

Choose l distinct from i,j. Along O_i, the smooth boundaries of D_j and D_l both agree with boundary(K), with the same outward normal pointing to E. By their continuity, their outward normals at y coincide. Use Euclidean coordinates with y=0 and that normal e_3. Near 0, D_j and D_l are the subgraphs z<f_j(s), z<f_l(s), with f_j(0)=f_l(0)=0 and Df_j(0)=Df_l(0)=0.

In a sufficiently small cylinder, the open epigraph z>max(f_j(s),f_l(s)) is connected: raise points vertically to a common height above both graphs, connect horizontally and descend. It is exactly the local common exterior of j,l, meets E (since E approaches 0), and therefore lies in E. In particular it contains every sufficiently small ray segment epsilon v with v_3>0, because both graphs are O(|s|^2).

Since D_i is disjoint from E and 0 is on its smooth boundary, its interior tangent halfspace {v:nu_i(0) dot v<0} cannot meet {v:v_3>0}. Otherwise for a vector in both, small positive multiples belong simultaneously to D_i and to that epigraph E. The only unit normal with this property is nu_i(0)=e_3. Thus all three walls have the same oriented tangent plane at y, and D_i is locally a subgraph z<f_i(s) with Df_i(0)=0. On O_i in this chart, f_j(s)>f_i(s) and the actual U_i is zero on the upper graph. This is actual exterior geometry, not equality of fields in bounded common-exterior cavities.

## Lemma 4: every opening is clopen on each other obstacle boundary

Fix j!=i. We proved that O_i is relatively open in the compact smooth surface Gamma_j=boundary(D_j). Suppose it has a nonempty relative boundary. There is an accessible boundary point obtained as follows. In a surface chart about any such boundary point, choose a point q of O_i sufficiently close to the complement. The Euclidean distance in chart coordinates from q to the closed complement of O_i is a positive number r, smaller than the distance to the edge of the chart. The disk B_r(q) is contained in O_i and touches its complement at a point y in the chart. Near y this disk contains a truncated open cone. A smooth change to tangent-plane graph coordinates at y preserves the existence of a smaller such cone.

By Lemma 3 all relevant walls are tangent at this y. In common coordinates, the image of O_i in the s-plane contains the just-constructed cone, lies strictly above the graph of D_i, and carries zero actual U_i. Take u=Re U_i. This real field is nonzero on every open subset of the connected G_i: otherwise analytic continuation and its cosine-plus-O(1/|x|) plane asymptotics give a contradiction, exactly as in the carrying finite-menu proof. It is smooth up to the whole boundary and zero there. Lemma 2 therefore applies and gives a contradiction. Thus O_i has empty relative boundary in Gamma_j; it is both open and closed, hence a union of its connected components. No assumption that every opening initially has an edge has been made: the conclusion includes openings that were clopen from the start.

## Lemma 5: exclusion of an infinite fixed-hull physical family

For completeness, all but at most one O_i are nonempty. Write Omega=int(K). The regular openness of E proved in the carrying finite-menu argument implies K=closure(Omega). If D_i!=Omega, then G_i intersects Omega. Otherwise Omega subset closure(D_i), hence K subset closure(D_i), and D_i=Omega by regular openness of D_i. Choose a point of G_i intersect Omega and a path in the connected open G_i to a point outside a ball containing K. The path crosses boundary(K) at a point of G_i, giving a point of O_i. Conversely if D_i=Omega, then closure(D_i)=K and O_i is empty. There is at most one such distinct obstacle.

Fix any index j in an infinite family. For all other indices i except the possible one just discarded, O_i is nonempty. Lemma 4 makes them pairwise disjoint nonempty unions of connected components of Gamma_j. A compact smooth surface has only finitely many connected components: its components are open because it is locally connected, and the open cover by components has a finite subcover. Thus only finitely many such O_i can occur, a contradiction. This proves the exclusion using one fixed actual smooth boundary, with no uniform geometric regularity assumption across different obstacles and no estimates on the actual inner amplitudes.

## Final theorem: unconditional finiteness, with the original remaining obligation

Suppose the full same-plane far-field fiber were infinite. Discard an empty obstacle if that convention is allowed; this leaves an infinite class of nonempty admissible obstacles. The exact finite-menu/homogeneous-family theorem and complete proof reproduced earlier then provide an infinite subfamily with one fixed pairwise E. Lemma 5 excludes it. Therefore the entire original fiber is finite.

The argument respects fixed k,d and coefficient one throughout, whole boundary zero traces, outgoing scattered fields, and all allowed obstacle/boundary components. It never normalizes away the exterior field, deletes a boundary surface source, assigns arbitrary Cauchy data, assumes equality in disconnected bounded overlaps, or assumes analytic boundary Taylor convergence. Only finite Taylor order at one accessible contact is used, and that was proved directly.

No assertion of original alternative A follows: a finite fiber can still have two or more distinct actual members. No admissible counterpair was constructed. The first remaining original physical arrow is to exclude or exactly realize a distinct pair in such a finite same-plane fiber. In particular the third-member geometry used in Lemma 3 is not present for an arbitrary isolated pair; it cannot be silently reused there.

Reproducibility: p.py writes the exact UTF-8 S.md, the carrying C.md, this N.md, complete P.md and req1.json with write_bytes. No floating-point certificate is needed or claimed. The statements and proofs are submitted as one complete standalone physical finiteness theorem; all local carrying lemmas precede its final theorem. The frozen phase008 files remain unchanged.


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
