# Ordinary projections and Green reciprocity allow arbitrarily many nested real ovals

## Scope

This is a test of a proposed inference in the single-plane sound-soft problem. No scattering field is postulated or constructed. In the physical case a pair of continued fields must vanish together on the analytic curves, with the specified radiation, incidence, and real Dirichlet constraints. All of those field equations remain additional requirements. The example isolates the effect of *joint* boundary arcs even if one knows the exact ordinary projection functions in a Green formula and allows only one ordinary value for each edge coordinate.

## Statement

Write \(\mathbb D\) for the unit disk and \(\mathbb T\) for its boundary. Use independent signed meridian coordinates \(a=r+iz,\ b=r-iz\), with \(r\) signed distance in a vertical section and \(z\) height. Use the unit disk for the closed comparison section and put \(x=1/a,\ y=1/b\) on the exterior product. No noncontinuation property of the unit disk is assumed. The real locus is \(y=\bar x\).

For any positive integer \(m\) and any \(0<\delta<1\), there is a closed reduced pure one-dimensional analytic set \(S\) in the open bidisk with the following properties.

1. Its closure in the closed bidisk stays a positive distance from both coordinate axes. Its normalization consists of \(m\) open annuli, with the maps smooth on the closed annuli. The set is invariant under \((x,y)\mapsto(\bar y,\bar x)\) and \((x,y)\mapsto(-y,-x)\). On the normalization it admits a holomorphic choice of \(\sqrt{ab}\) positive along the central circles in the real locus.
2. That locus includes \(m\) strictly nested disjoint real analytic ovals in the physical signed plane, each enclosing the closed comparison disk. After revolution their interiors are bounded connected solids with connected real analytic complete embedded boundaries and connected own exteriors. The mutual gaps can be made arbitrarily large. The ovals may all be made arbitrarily close to circles after individual dilations in any fixed finite smooth norm.
3. On the face \(|x|=1,\ |y|<1\) there is at most one point of the closure for each prescribed \(x\), even counting preimages on the closed annuli. Denote its opposite coordinate by \(B(x)\) where present. Likewise denote \(x=A(y)\) on the opposite open face. Each of these domains has normalized angular length less than \(\delta\), and \(A(\eta)=\overline{B(\bar\eta)}\) on its domain. Both face coordinates vary smoothly in their own angle. At joint contacts with \(|x|=|y|=1\) the two projections have nonzero complex derivatives on the closed parameter annulus and their angle slope is positive and different from one. The number of joint preimages of either angle is uniformly finite for each construction.
4. In fact one can keep a small closed arc \(I\) of angles about zero. Over **each** angle in \(I\) on **either** face circle there are at least two joint branches from just one of the annuli taking that angle into the interior of \(I\) on the other circle. They can be chosen on a neighborhood of \(I\), real analytic in the angle, with disjoint target intervals, with strictly positive derivatives less than \(\delta\). Each is the boundary restriction of a local holomorphic correspondence carrying the open side to the open side.
5. Put
\[
 g(s,u)=\log\left|\frac{1-\bar u s}{s-u}\right|,\qquad
 P_s(\xi)=\frac{1-|s|^2}{|s-\xi|^2},\qquad d\omega=\frac{|d\arg|}{2\pi}.
\]
For some \(\epsilon>0\), for every \(s\in\mathbb D\) and \(|t|<\epsilon\), one has
\[
 \sum_{x=s}g(t,y)
 =\int_{\operatorname{dom} B}P_s(\xi)\,g(t,B(\xi))\,d\omega(\xi)
 -\int_{\operatorname{dom} A}g(s,A(\eta))\,P_t(\eta)\,d\omega(\eta).    \tag{1}
\]
The sum counts fibers of the normalization with analytic multiplicity. In particular both integrals agree for all \(|s|,|t|<\epsilon\). Thus even this full system of geometric reciprocity identities and the ordinary single-valuedness do not force a single real oval.

## Proof

### One annulus

Take a nonnegative smooth function \(b_0\) of mean one on \(\mathbb R/(2\pi\mathbb Z)\), supported on a finite union of small closed arcs away from zero and \(\pi\), positive in the interior of those arcs, and invariant under \(\theta\mapsto\pi-\theta\). It can be chosen by adding a smooth bump and its reflection and normalizing. Fix the function before taking \(L>1\) large. On the cylinder
\[
              -L<\Re w<L,\qquad w\ \bmod 2\pi i ,
\]
set \(h(\theta)=2L(1-b_0(\theta))\). Use Fourier coefficients \(h_n\) in the convention \(h=\sum_n h_n e^{in\theta}\), so \(h_0=0\). Define
\[
 f(w)=\sum_{n\ge1}\big(c_n e^{-nw}-\bar c_n e^{nw-2nL}\big),
 \qquad c_n=\frac{2h_{-n}e^{-nL}}{1-e^{-4nL}},
 \quad
 X(w)=\exp(w-L+f(w)),\qquad Y(w)=\overline{X(-\bar w)} .
\]
These are single-valued holomorphic functions smooth to both edges, by rapid decrease of the coefficients of \(b_0\). The real part of \(f\) is zero at \(L+i\theta\) and equals \(h(\theta)\) at \(-L+i\theta\), by substitution. Thus the boundary log moduli of \(X\) are
\[
      \log|X(L+i\theta)|=0,\qquad
      \log|X(-L+i\theta)|=-2L b_0(\theta).
\]
Those of \(Y\) are interchanged. Both moduli are strictly less than one in the interior by the maximum principle. They have positive minima on the compact closed annulus. Conjugation and interchange of \((X,Y)\) come from \(w\mapsto-\bar w\). Also \(f(\bar w+i\pi)=\overline{f(w)}\), by the coefficient formula and reflection symmetry of \(h\). Thus \(X(\bar w+i\pi)=-\overline{X(w)}\), giving the second symmetry after composition. A choice of square root on the annulus is
\[
          \exp\left(L-\tfrac12(f(w)+\overline{f(-\bar w)})\right).
\]
Its square is \(1/(XY)\) and it is positive on \(\Re w=0\).

For each fixed integer \(j\ge0\) the estimates on the two halves give
\[
 \sup_{0\le\Re w\le L}|f^{(j)}(w)|=O_j(Le^{-L}),\qquad
 \sup_{\Re w=L}|f^{(j)}(w)|=O_j(Le^{-2L}).
\]
The constants can depend on the fixed bump. In particular \(X\) is injective with nonzero derivative on the closed right half for sufficiently large \(L\). In the universal strip the derivative of \(w+f(w)\) differs from one by less than \(1/2\), so integrate along straight segments, and for coincidences modulo \(2\pi i\) translate one lift first. The analogous statement holds for \(Y\) on the left. The projections on the respective full unit-modulus edges are diffeomorphisms, with angular derivatives \(1+o(1)\) for \(X\) on the right and \(-1+o(1)\) for \(Y\) on the left.

On the central circle \(w=i\theta\) one has \(Y=\bar X\). The physical oval \(a=1/X\) is an analytic radial graph since its polar angle derivative is \(-1+o(1)\) and the degree is \(-1\). It has radius \(e^L(1+o(1))\) uniformly, with smooth closeness after rescaling following from the derivative estimates. It is symmetric under \(a\mapsto-\bar a\). Its revolution is a positive radial graph over the sphere. At the two fixed axial directions the radius is even analytic in the signed polar angle there, hence analytic as a function of the cosine near those poles, by the power series in the squared angle and inversion of the cosine series in that variable. This proves the asserted smoothness and topology.

### Boundary behavior and the reduced image

At any zero of \(b_0\) the derivative \(-\partial_{\Re w}\log|X|\) on the left edge is at least \(cL\) with \(c>0\) independent of large \(L\). Indeed take on the unit-width cylinder the harmonic function with left boundary data \(b_0\) and right data zero. It is positive inside and has strictly positive derivative into the cylinder at all left zeros by the Hopf lemma. The derivative has a positive minimum on that compact set. The function \(-\log|X|/(2L)\) on the first unit width from the left dominates this harmonic function by the maximum principle and agrees with it at the left. This gives the estimate. The Cauchy–Riemann equations give the same negative sign and large magnitude for the angular derivative of \(X\) there. Reflection gives the corresponding strictly positive large derivative for \(Y\) at joint points on the right. This proves the slope assertions on both edges. Finitely many local injectivity intervals suffice on either compact joint set and give the asserted bound on preimages.

For the contracted branches take a small arc \(I=[-\eta,\eta]\) such that \(b_0=0\) on \([-2\eta,2\eta]\), with \(0<\eta<\pi/8\). On the left edge with \(|\theta|\le\eta/2\), the argument of \(Y\) lies inside \(I\), varying with derivative \(-1+o(1)\). The lifted argument of \(X\) falls at speed at least \(cL\), so for large \(L\) its image covers at least two translates of \(I\) by integral multiples of \(2\pi\) strictly inside that image. Invert on these two intervals and take the corresponding \(Y\) angles. The images are disjoint and derivatives positive \(O(1/L)\). At each of the selected joint points both maps continue holomorphically by reflection across the edge because they have modulus one on an open edge interval, and both derivatives are nonzero. The simultaneous strict interior inequalities and local invertibility give the asserted mapping of sides. The other direction follows by conjugation and interchange.

The map to the open bidisk is proper because at least one modulus reaches one on each boundary circle. It is an immersion by the two half-cylinder estimates. Each fiber is finite by properness and local injectivity. Thus near any image point the image is a finite union of regular analytic curve germs, by taking the germ at each preimage and using properness to exclude further local branches. There is no multiple parametrization on an open branch. Indeed there is a point of the right edge above \(b_0>0\), with \(|X|=1,\ |Y|<1\), and it has a unique preimage on the closed annulus since \(X\) is injective along that edge and the left edge has \(|Y|=1\). Compactness and local injectivity give a neighborhood with unique preimages also on the open side of the image. For completeness the set of source points sharing their image germ with another point is open by definition of germ equality. It is closed in the open annulus by properness and local injectivity: a limiting second point must stay distinct, and two distinct smooth curve germs not coinciding have only isolated intersection locally. Connectedness therefore makes this set empty. The parametrization separates the distinct local branches and gives the normalization of the reduced irreducible image. Irreducibility also follows by pulling back closed analytic subsets to the connected open annulus.

### Union and integral identity

Choose \(m\) such smooth bumps with pairwise disjoint closed supports of total normalized length less than \(\delta/3\), keeping the reflection symmetry and avoiding a common neighborhood of \(0,\pi\). Choose \(L\)'s successively so large and so far apart that all the preceding assertions hold, the ovals are separated as requested, and the images of the positive sets on the right under \(\theta\mapsto\arg X(L+i\theta)\) are disjoint with total normalized length below \(\delta\). This is possible by uniform convergence of those circle diffeomorphisms to the identity in \(C^1\). Those images are exactly the first ordinary domains. Their reflected images are the second ones. The irreducible curves are distinct, since each has ordinary boundary points and their ordinary domains are disjoint. Their reduced union has the normalization claimed, including at intersections by separation of the branches. The unique ordinary preimages give smooth opposite-coordinate functions on the ordinary arcs. Both maps into the bidisk stay off the coordinate axes uniformly on this finite family of compact annuli.

Finally take \(0<\epsilon<\min(|X|,|Y|)\) on the family. Apply Green's second identity on one cylinder with
\(u=g(s,X(w)),\ v=g(t,Y(w))\). The second function is harmonic through the open annulus and smooth up to the boundary. In the interior \(\Delta u\) is \(-2\pi\) times the sum of point masses at \(X=s\) with zero multiplicities of \(X-s\), by local holomorphic factorization. Neither function has a boundary singularity on the right, and on the left the first can have one when \(s=X(-L+i\theta)\). We first take \(s\) off this last smooth edge image. Green's formula, equivalently excising small disks around the zeros, gives
\[
 -2\pi\sum_{X=s}v=\int_{\partial}(v\,\partial_\nu u-u\,\partial_\nu v).
\]
On the right \(u=0\) and its outward derivative is \(-P_s(X)|X'|\). On the left \(v=0\) and its outward derivative is \(-P_t(Y)|Y'|\). These derivatives follow by differentiating the disk Green function radially at the unit circle and using conformality there. Joint points contribute zero. Changing variables by the two edge diffeomorphisms and summing gives (1).

We justify the extension in \(s\) to the left edge image for the particular bump choices used here. Choose each bump real analytic in its open positivity intervals, for example a normalized translate and rescale of \(\exp(-1/(1-u^2))\) for \(|u|<1\), zero elsewhere, paired with its reflection. Then \(X\) extends holomorphically through every point of that left edge with \(|X|<1\): subtract a local holomorphic function with the prescribed real part on the segment from the local logarithm of \(X\), and reflect the imaginary boundary values. The extension is nonconstant. For \(s\) in a small closed disk in \(\mathbb D\), all possible boundary preimages are thus in compact subsets of such intervals. At any \(s_0\) there are only finitely many left boundary preimages, each of finite order. As \(s\to s_0\), interior preimages converge in clusters preserving local multiplicity at interior preimages, while those approaching an edge preimage have bounded multiplicity and \(v\to0\) there. Compactness excludes other contributions. This proves continuity on the left of (1) with no edge preimages counted. For the second integral on the right, near an edge preimage of order \(n\) one can use a holomorphic coordinate \(u\) in which \(X=s_0+u^n\). Along the edge the coordinate is a regular simple arc. After shrinking, its projection onto its tangent is bi-Lipschitz, so the length of its intersection with any disk of radius \(h\) is \(O(h)\). Factoring \(u^n-(s-s_0)\) into \(n\) linear terms shows uniform integrability of the logarithms there, by integrating that length bound over logarithmic scales. The other factors are smooth and bounded on these compact charts, and away from these preimages convergence is uniform. This proves continuity of both integrals. The finite collection of smooth edge images has planar area zero, giving (1) everywhere by continuity. The vanishing for small \(s\) follows from the same positive minimum.

The construction tests the use of projection multiplicities and Green reciprocity alone. It does not supply any prescribed plane-wave compatibility or a pair of physical obstacles with identical far fields.
