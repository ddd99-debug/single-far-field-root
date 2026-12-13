# One-plane identification at every fixed smooth reference body and every fixed positive frequency outside a pluripolar set of directions

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix **any** original reference \(A\) and **any** prescribed \(k>0\). Let
\[
 \mathcal E(A,k)=\{d\in S^2:\ \text{some original }B\ne A
                         \text{ has } F_B(\cdot;d)=F_A(\cdot;d)\}.
\]
Then \(\mathcal E(A,k)\) is contained in a locally pluripolar subset of the complex unit quadric. In particular it has surface measure zero. Moreover, for each fixed real algebraic curve on the sphere the exceptional directions on its regular arcs are locally polar in the complexified curve parameter. In particular this holds separately on **every** great circle and every nondegenerate latitude, including choices after \(A,k\) are fixed.

There are no assumptions of genericity of the shape, convexity, symmetry, analyticity, a priori bounds on the competitor, or a common competitor for different directions. Only the one complete complex column for the individual direction is used for identification. The result allows exceptional prescribed directions and therefore leaves the unrestricted CB question open.

Here is a stronger intermediate conclusion. Fix the full angular parameter surface, or the normalization of any irreducible algebraic angular curve carrying a real arc. Apart from a countable local collection of proper analytic zero sets in this parameter, every real open zero surface patch in the reference fluid at a real parameter is a zero patch for **all** parameters of the chosen family. On a curve the exclusions for this patch assertion are countable. We will need the same assertion on each of countably many common continued charts. The additional pluripolar exclusion in the main result permits transfer even between *smaller* competitors by detecting all continuable paths at once.

## Proof

### Parameter spaces and common charts

Let \(\mathcal Q=\{d\in\mathbb C^3:d\cdot d=1\}\). Use \(M=\mathcal Q\), or take the smooth connected projective normalization of an irreducible complex projective curve of directions with a real arc and remove the finitely many points over infinity, giving \(M\). In the second case write \(d(t)\) for its map to \(\mathcal Q\); it is meromorphic on the compact curve and has a pole in at least one coordinate at each deleted point. We use real points on the regular arcs, away from singularities and ramification, which lose only finitely many directions in the curve case. Conjugation lifts to the normalization because the irreducible curve carrying the real arc is invariant under conjugation. A general real algebraic curve is handled component by component, with the finitely many isolated or singular points immaterial.

Use the analytic family and path lemma proved in the appendix at this fixed \(k\). It applies also on \(M\) in the curve case since bounded-above subharmonic functions extend through the deleted points by removability and are constant on a connected compact Riemann surface. The factor in the appendix at fixed \(k\) is a harmless nonzero constant. We may start at a real point on the free end, using a small polydisk about it. There is one locally pluripolar set of parameters outside which continuation of a single total germ along any path implies continuation of the full family along the path, with jointly holomorphic dependence and simultaneous detection of branch agreements.

For real paths the charts in the proof of that lemma can use real rational centers, polydisks invariant by conjugation, and rational radii. This version suffices for all real paths by the same subarc argument, choosing rational centers near real transition points. Use only charts constructed from a real chain this way. On each we have the two holomorphic families
\[
       f(x,t)=U_A(x;d(t)),\qquad
       g(x,t)=\overline{f(\bar x,\bar t)}
\]
with continuation along the chain understood; on the full quadric \(d(t)=t\). On real points of the path and real parameters these are the total and its conjugate. Each chart is reached from the first through finitely many such charts. For every complex parameter neither spatial function is identically zero on a chart: otherwise it would vanish back to the real end, where a complex plane cannot be cancelled by a decaying outgoing wave. For a complex direction take a ray along which its modulus does not decay. Conjugation gives the corresponding assertion for \(g\). We also use ordinary overlapping spatial balls in the actual reference fluid, independently of the path lemma. They have joint holomorphy for the entire angular family by the physical layer formula and a countable cover by such balls with real centers suffices.

### No moving common hypersurface on an angular curve

We first prove the key assertion on a one-dimensional parameter, allowing **any** nonconstant meromorphic \(d(t)\) on a compact connected Riemann surface with values in \(\mathcal Q\) off its poles, and with those poles removed. It need not have a real arc for this argument. The two families are obtained by restricting the full pair on the end to \(d(t)\), then using a finite chain of common spatial charts. For a curve with real structure as above this is exactly the indicated conjugation, and later we will also restrict the full pair to complex affine lines on \(\mathcal Q\). In the latter case the second member means restriction of the reflected **full** family, without conjugating the parameter of the line itself.

There is no local common analytic hypersurface of \(f,g\) in a spatial chart times this parameter curve that projects onto a spatial open set. It suffices to exclude a patch which is a graph of the parameter over the spatial variables at an ordinary point. If a hypersurface projects dominantly it has such a point by the holomorphic rank theorem. We give the propagation and the obstruction on the free end separately.

On any connected spatial chart \(X\) times the parameter curve \(M\), let \(\mathcal H\) be the union of the codimension-one components of the simultaneous zero locus. This is a closed analytic hypersurface if nonempty, by the locally finite irreducible decomposition, and its germs are the common hypersurface germs. Choose a complex linear function \(l(d)\) which has a pole at each deleted point, by avoiding the finitely many leading-coefficient cancellations. Then \(l\) is proper to \(\mathbb C\) with finite fibers. Remove from \(X\) the zero sets of the finitely many \(f(\cdot,t)\) with \(l(d(t))=0\). The resulting \(X^*\) is open, dense and connected, as removal of proper complex analytic subsets does not disconnect a domain. There are no entire parameter fibers of \(\mathcal H\) over \(X^*\). On it put
\[
             u(x)=\sup_{(x,t)\in\mathcal H} -\log|l(d(t))| ,
                \qquad\sup\varnothing=-\infty .
\]
This function is plurisubharmonic or identically \(-\infty\). Properness of \(l\) and absence of zeros on the fibers ensure local upper bounds and upper semicontinuity, including at an empty fiber. At a finite maximum a local Weierstrass polynomial in the parameter gives finitely many moving roots. The maximum of the indicated pluriharmonic values over those roots satisfies the submean inequality on every small complex line disk through the base point. For example, take all roots coalescing at that maximizing point; their mean of log moduli is harmonic by the nonvanishing holomorphic product of their \(l\)-values. This gives the inequality for the supremum. At an empty fiber it is automatic.

Thus existence of a projected open set on one chart forces the same on any nonempty open subchart. Indeed \(u\) is then not identically minus infinity and cannot be minus infinity throughout any open set. A finite fiber point here means a point with finite \(l\), and its local Weierstrass roots project onto a neighborhood. Common hypersurface germs on chart overlaps are the same. Repeating, such a component would give an open projection in the free-end chart and then in every connected spatial chart reachable on the real free end, by the same argument. This does not track one particular root through its possible collisions.

For a real unit \(\omega\) and complex \(z\) near zero put \(x=\omega/z\), starting from positive real \(z\). On \(0<|z|<\epsilon\) the two families have the expressions
\[
 \begin{split}
    f(\omega/z,t)&=e^{ik d(t)\cdot\omega/z}
                     +z e^{ik/z} A_+(z,\omega,t),\\
    g(\omega/z,t)&=e^{-ik d(t)\cdot\omega/z}
                     +z e^{-ik/z} A_-(z,\omega,t),\\
    |A_\pm(z,\omega,t)|&\le C\exp(C |d(t)|).                         \tag{1}
 \end{split}
\]
Here the amplitudes are holomorphic through \(z=0\), locally also in the complex angular coordinate. This follows directly by the fixed-frequency combined layers in the appendix. The density bound follows from the bounded inverse and the complex incident trace on the compact wall. In the kernels take the distance to wall point \(y\) as \(z^{-1}(1-2z\omega\cdot y+z^2 y^2)^{1/2}\), using the root near one. Removing the indicated factors leaves uniformly bounded kernels and normal derivatives in the layer formula. The conjugate full family uses the opposite signs. No decay or growth bound in complex direction beyond (1) is required.

Take \(\omega\) outside the finite union of exceptional sets where the dot product with one of the leading pole vectors vanishes. There is a real open patch of such directions with uniform constants on a smaller patch. At any simultaneous zero as \(z\to0\), the product of the two plane-factor equations in (1) implies \(|d(t)|\to\infty\) uniformly, so \(t\) approaches the deleted set. Consequently
\[
 \begin{split}
     L&=(d(t)\cdot\omega-1)/z,\\
     |L|&\ge c |d(t)|/|z|,\qquad
     k|\Im L|\le \log(C |z|)+C|d(t)|,\qquad
     |\Re L|\ge c' |d(t)|/|z| .                                     \tag{2}
 \end{split}
\]
The middle inequality uses both signs of the equations \(e^{\pm ik L}=-z A_\pm\); the last follows on a sufficiently small disk. The pole estimate uses noncancellation of the leading term at every pole.

Now on this punctured disk times the angular parameter curve there can be **no** common one-dimensional analytic component. Otherwise take the union of such components and the fiber supremum
\[
                  v(z)=\sup -|\Re L|
\]
over that union, again \(-\infty\) on empty fibers. For small \(\epsilon\) no entire parameter fiber occurs, by the product equation at any fixed bounded parameter. At a maximum the sign of \(\Re L\) is locally fixed, so the term being maximized is harmonic on holomorphic roots. At the poles (2) sends it to minus infinity locally uniformly in the base. The same Weierstrass argument using the mean of the signed real parts shows \(v\) is subharmonic and upper semicontinuous with these conventions. But
\[
                              v(z)\le -c''/|z| .
\]
A subharmonic function on the punctured disk with this bound is identically minus infinity: on \(\delta<|z|<r<\epsilon\) dominate it by the harmonic radial function with boundary values \(-c''/\delta\) at \(\delta\) and zero at \(r\), and send \(\delta\downarrow0\) keeping the test point fixed. This contradiction proves the assertion about common curves.

If a common hypersurface from the spatial product reached any simultaneous zero on a real ray in this patch sufficiently far out, its restriction with \(\omega\) fixed to the two variables \(z,t\) would supply a common curve germ. Indeed a local defining equation of that hypersurface either restricts to a nonunit vanishing at the point or vanishes identically, the latter impossible by (1) and identity on the connected product. In the former case its local curve germ belongs to the codimension-one part of the global simultaneous zero locus of (1). Hence the common hypersurface locus misses an open set of **real** free-end points for all parameters. This contradicts the projection propagation, since the function \(u\) on a complex chart about this real open set cannot equal \(-\infty\) throughout a real open subset unless identically so. For this last fact use the totally real slice argument of the appendix, also for avoiding the finitely many deleted spatial zero sets. This proves the key assertion.

### Stationarity on common charts

On a one-dimensional parameter curve every common hypersurface near any point must now be spatial, independent of parameter locally. Indeed at an ordinary point where a reduced local defining function has nonzero parameter derivative, it would be a parameter graph as just excluded. If the parameter tangent is everywhere tangent to the hypersurface on the regular locus, its local flow preserves it there. Thus an ordinary patch is a product. By identity the two families vanish at each spatial point of that patch for every parameter in the connected parameter space, and by analytic continuation on the irreducible component this holds throughout the component locally. One may apply this to each irreducible germ separately.

For the full quadric the conclusion is identical. A nonzero derivative of a reduced defining function in the parameter tangent space at an ordinary point is nonzero on at least one of the two affine ruling directions of \(\mathcal Q\) through that point. These are the two null lines in the nondegenerate two-dimensional complex tangent plane, and they span it. Restricting to that affine line, which is parametrized by \(d_0+t m\) on the once-punctured sphere, gives a forbidden graph. Otherwise all parameter tangent fields preserve the sheet and the same product argument applies.

Exclude, on a given spatial chart, a countable union of proper analytic zero sets **in local parameter coordinates** as follows. At a simultaneous real zero where not every parameter gives zero at that spatial point, the two functions have no common hypersurface germ in the joint variables by the preceding conclusion. Each spatial function for that parameter is nontrivial. Choose a real spatial axis along which the two spatial germs both have finite order, and prepare in that coordinate by Weierstrass in a product neighborhood. The two monic polynomials have a resultant in the two remaining complex spatial variables and the parameters which is not identically zero. Otherwise they have a common factor over the fraction field of the convergent power series ring in the base variables and hence, by monicity and factoriality, a common hypersurface germ. In the neighborhood exclude the parameter zero set of one nonzero coefficient of the resultant as a series in the two remaining spatial coordinates. For other parameters the prepared polynomials cannot vanish together on any open real smooth surface patch in the neighborhood. Indeed projection to the two real coordinates has finite fibers there, so has a rank-two point on any such patch by the constant rank theorem at a point of maximal rank. The resultant would vanish on an open real set, hence identically for that parameter. Use a countable subcover of the indicated nonuniversal points. The neighborhoods and excluded sets can be chosen on complex coordinate charts, with the real structures respected. Proper analytic zero sets in local parameter charts are locally pluripolar; the countable collection can also be included in a locally pluripolar set across chart edges by the local-to-global pluripolarity theorem of Josefson in coordinate balls (or first restrict to countably many relatively compact subcharts). On a parameter curve the exclusions here are countable.

Thus outside the indicated exceptions, on any open real zero surface in that chart the total vanishes for **every** parameter at all points. Apply this to countably many actual-fluid charts for the intermediate assertion, and to all the real common continuation charts described earlier. This last assertion combined with the path lemma uses just one locally pluripolar exclusion independent of any prospective rival. The stationary statement does not require that the wall generating a patch be analytic.

### Comparing two different rivals of the same reference at different good directions

Call a real parameter good if outside the path and stationarity exclusions. Consider the collection of **all** original solids \(B_i\) realizing the column of \(A\) at at least one good parameter \(t_i\), with its direction \(d_i\). Different \(i\) may have different chosen directions. Include \(A\) itself. The free-end point can always be taken sufficiently far out for comparing any two given candidates: from the original base point first follow the same real path in the reference end to that point. Equality there with the corresponding physical germ of \(B_i\) is guaranteed by Rellich. For each \(i\), the entire chosen family of \(A\) continues as a single-valued family in \(G_i=G_{B_i}\), by the path lemma since the tested \(t_i\) does. At \(t_i\) it equals \(U_{B_i}(\cdot;d_i)\). No claim of a simultaneous Dirichlet trace on \(B_i\) has been made.

For \(i,j\) let \(E\) be the unbounded component of \(G_i\cap G_j\). On \(E\) the continued families agree from the end. At any \(x\in G_i\cap\partial E\), the smooth wall of \(B_j\) has a full local patch there in \(G_i\); its fluid side locally lies in \(E\) since that side is connected and meets \(E\). On this patch the \(G_i\) continuation at parameter \(t_j\) vanishes, by the true \(B_j\) trace approached through \(E\). It is a real open zero patch on a common continuation chart obtained via a path in \(G_i\). The stationarity result at \(t_j\) now makes it zero also for \(t_i\). In particular
\[
                    U_{B_i}(\cdot;d_i)=0\quad
                                \text{throughout }G_i\cap\partial E.    \tag{3}
\]
We use this on both sides, without ever identifying branches in hidden components. The transfer in (3) is local to the exposed portion in the other fluid. The fields of \(B_i,B_j\) at an arbitrary new direction need not agree.

Let \(W_i=G_i\setminus\bar E\). This is bounded. On any nonempty component \(W\) the restriction of \(U_{B_i}(\cdot;d_i)\) is a nonzero Dirichlet eigenfunction at \(k^2\). Indeed the boundary inside the fluid lies in \(\partial E\), with zero trace by (3), and on the own wall the trace is zero by its physical condition. Smoothness up to the own wall gives bounded function and gradient on the bounded region. The restriction is in \(H^1_0(W)\) even on an irregular component: cut off at small modulus by a Lipschitz cutoff zero below \(\epsilon\) and one above \(2\epsilon\), with derivative bounded by \(2/\epsilon\). The resulting fields are compactly supported in \(W\) and converge in \(H^1\) by dominated convergence and vanishing of the gradient almost everywhere on the zero set. Nontriviality follows by interior continuation in \(G_i\) to the incident plane at infinity. By the Euclidean Sobolev inequality applied to zero extension and the energy identity, every such \(W\) has volume at least \(c k^{-3}>0\) with an absolute constant.

There can only be countably many distinct \(B_i\). Here are details that exclude a thin but separating barrier from the compactness argument. In the space of pairs of compact sets \((\bar B_i,\partial B_i)\) with the product Hausdorff metric, any given pair in our collection is isolated. If others converge to it, choose a sufficiently small fixed outer tubular enlargement of its material. The exterior of the enlarged solid is connected by smooth collar isotopy, and lies in \(E\) for the comparison with each sufficiently late term. Moreover every compact subset of the original open material lies inside the later open materials eventually. Indeed the boundary convergence leaves uniformly positive clearance on the compact set, and convergence of the closed materials prevents any point of it being outside with such clearance. Thus the two omitted regions in this comparison are eventually both contained in a collar of arbitrarily small fixed volume. If the bodies differ, at least one omitted region is nonempty: one open material protrudes beyond the other's closure by regular openness of smooth one-sided solids, and this protrusion is disjoint from \(\bar E\). This contradicts the volume bound. The space of compact pairs is separable and second countable by approximation with finite rational sets, giving countability of its isolated subfamily.

Finally for a fixed \(B\ne A\) only finitely many real unit directions can match. Choose a nonempty omitted component for this fixed pair. At every matching direction the true total of the indicated side is a Dirichlet mode there by the same zero trace argument, now simply by equality on the unbounded joint exterior. These modes are complex linearly independent for distinct directions in every finite selection. A dependence would continue in the connected own exterior to infinity, where a finite sum of distinct incident planes would decay. Averaging its squared modulus on expanding spheres gives the sum of squared coefficients in the limit, impossible for a nonzero combination. The Dirichlet eigenspace is finite dimensional by zero extension into a bounded ball and compact Sobolev embedding. Thus among good parameters the directions allowing *any* different rival form only a countable set. Adding this to the exception proves the theorem. All families used in the proof range over possible single measurements; identification at one good direction assumes no other measured inputs.

### Appended analytic continuation lemma and physical family

