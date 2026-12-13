# Compact radial slices force an open family of positive support contacts

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take arbitrary \(k>0,d\in S^2\) and a smooth strictly convex reference \(A\) with positive principal curvatures. Write \(Y=(U_A,\overline{U_A})^t\), \(q_A=\partial_\nu U_A\). In the own exterior of \(A\), suppose the physical total vanishes on even one relatively open smooth real surface patch. Then for a nonempty open set of frames \((n,v)\) (unit support normal and real tangent unit direction), at the unique supporting point \(y=y(n)\), the complex ruling
\[
                     Z=y+\lambda(n+iv)
\]
carries, with \(\Re\lambda>0\), a regular simple common root of the two fields. It belongs to a common zero hypersurface arriving from the physical side. More precisely, using the coordinates \(a=X+iY_0,\ b=X-iY_0,\ z\) in axes \(n,v,u=n\times v\) centered at \(y\), this root has \(a=z=0,\ b=2\lambda\). From \(\Re a,\Re b>0,\ z\) real the two fields are smooth up to the root, with
\[
     \partial_b Y_1\ne0,\qquad \partial_b Y_2\ne0,\qquad
     \left|\frac{\partial_b Y_2}{\partial_b Y_1}\right|\ne1,\qquad
     q_A(y)\ne0 .                                                     \tag{1}
\]
The nearby simple first-component root in \(b\) is common on the adjacent open side, in particular for all small \(\Re a>0,\ |\Im a|,|z|\) with \(z\) real, uniformly on a smaller open frame patch. The component ratio in (1) is then different from \(\bar q_A/q_A\). The frame set can be chosen with a uniform strict modulus gap. The assertion concerns the prescribed branches, with no arbitrary reversal of a fundamental solution sign.

Thus every original rival whose open material is not contained in \(A\) requires such an open family. This applies also to overlapping obstacles and does not assume axial symmetry or that the open zero patch lies beyond a ball containing \(A\). No general uniqueness is claimed.

## Proof

### 1. The filled characteristic disk

For \(Z=X_0+iV\), \(X_0,V\in\mathbb R^3\), let
\[
  D(Z)=\{X_0+h:h\cdot V=0,\ |h|\le |V|\}
\]
(a singleton at \(V=0\)). Use the open domain \(\mathcal O\) where \(D(Z)\cap\bar A=\varnothing\), which contains the real exterior. Equivalently some \(n\) strictly separates the disk:
\[
        n\cdot X_0>h_A(n)+|\operatorname{proj}_{n^\perp}V|,
        \qquad h_A(n)=\max_{\bar A}n\cdot x .
\]
This follows from convex separation. Write \(\mathcal O_n\) for that open tube. The holomorphic physical continuations on this whole domain are the two opposite planes minus the outgoing and incoming single layers of the corresponding conormals on \(\partial A\), with the principal square root of \(Q_x=(Z-x)^2\) (bilinear square). Indeed \(Q_x\) belongs to the cut \((-\infty,0]\) exactly for \(x\in D(Z)\). The formula is Green representation on the real fluid and gives one consistent branch; the domain retracts to the real exterior by scaling down \(V\).

We detail smoothness facts used below. At any real supporting point, all field derivatives at \(Z\to y\) from \(\mathcal O\) tend to their ordinary one-sided real jets. To see this choose a separating normal \(n'\) for each such \(Z\); \(n'\to\nu(y)\) by uniqueness. For each fixed support use \(X\) along \(n'\) and \(t\) the tangential coordinates, with the origin at the corresponding support. In the real half-space \(X>0\) the high tangential Fourier part of either layer is
\[
 \frac1{(2\pi)^2}\int_{|p|>2k+1} e^{-\mu X-i p\cdot t}
       \frac{C_\pm(n',p)}{2\mu}\,dp,\qquad
 \mu=\sqrt{|p|^2-k^2},
\]
\[
 C_\pm(n',p)=\int_{\partial A} q_\pm(x)\,
          e^{\mu X_x+i p\cdot t_x}\,dS_x,\quad
              q_+=q_A,\quad q_-=\bar q_A .
\]
Here the real half-space transform follows by solving the one-dimensional normal ODE of the free Green function with decaying exponential and unit jump in magnitude. The bounded-frequency terms are analytic, using the outgoing or incoming square root at \(|p|<k\), obtained by the corresponding small imaginary part and limit, with an integrable singularity at the threshold. The spectra decrease faster than any power uniformly in support normals, by a uniform strict support gap outside a small graph and integration by parts inside the graph in the direction \(p/|p|\). The derivative of the imaginary phase in this direction is \(|p|\), and derivatives of the exponent are \(O_j(|p|)\). On \(\mathcal O_{n'}\) the high integral is holomorphic, as \(\Re X>|\Im t|\). It agrees with the layers there by uniqueness. On bounded portions of the closed tube all derivatives are uniformly absolutely convergent since \(|p|-\mu=O(1/|p|)\). This proves the assertion by dominated convergence in converging frames.

At a nonreal boundary point of \(\mathcal O\), suppose the separating plane has normal \(n\) not parallel to \(V\). Then its disk touches \(\bar A\) at a single point \(y=y(n)\) by strict convexity, and this point is on the rim of \(D\). In the disk plane \(X_0-y\) is a positive multiple of the projection of \(n\) onto that plane. Therefore, writing \(Z-y=\lambda(n+iv)\) with \(\lambda=n\cdot(Z-y)\), we have \(\Re\lambda>0\). Indeed \(Z-y\) is null, and its real and imaginary parts span the real two-plane generated by \(n,V\), determining the real unit tangent \(v\) in the formula. Conversely every such point with \(\Re\lambda>0\) lies on this boundary since \(n\) supports the disk at \(y\), and small translations along \(n\) separate it.

In a neighborhood of this target the boundary is smooth. The plane meets the interior of the material if it is transverse at \(y\), as here. Minimize the smooth exterior signed distance to the wall over the nearby disks. At the touch it has strictly positive derivative moving from the rim to the interior in the radial direction and a strictly positive second derivative along the rim (the circle acceleration has positive normal component and the wall distance Hessian is positive on the tangent plane). The minimum is unique locally and away from this rim point there is strict clearance. Consequently near the target the signed minimum on the rim defines the open side by its positive sign. The minimum point is smooth by the implicit function theorem. Its differential in signed clearance is
\[
                        \Re(w\cdot dZ),\qquad w=n+iv,                  \tag{2}
\]
by differentiating \((Z-y_{\rm rim})^2=0\) at the contact. In particular \((y,v,\lambda)\) are smooth boundary coordinates: the touching point, its normal and the displayed formula recover the parameters smoothly. The layer continuations have smooth one-sided jets here. On the source wall use a local real coordinate in the \(v\) direction at \(y\). The corresponding derivative of \(Q_x\) at contact is \(-2i\lambda\ne0\) with nonzero imaginary part. For any fixed number of target differentiations, transfer derivatives of the scalar kernel in \(Q\) to this source coordinate by integration by parts, dividing by that nonzero derivative and using a smooth cutoff. After transfer the kernel on compact charts has bound \(C|\Im Q|^{-1/2}\) with \(\Im Q\) a valid source coordinate, uniformly integrable. The remaining sources avoid the cut. Change to the \(\Im Q\) coordinate on the small chart to pass to the limit away from its zero slice by dominated convergence. This gives continuous limits of the jets of every order; they are the one-sided smooth derivatives in a boundary chart. Use ordinary smooth extensions locally for implicit functions below.

### 2. A bounded cut of a common analytic hypersurface

A subpatch of the given real zeros has nonzero conormal by Cauchy uniqueness, and is real analytic by the implicit function theorem on a real quadrature. Its complexification is a common zero hypersurface. Its real normal cannot be parallel to \(d\) throughout an open subpatch: such a plane patch would continue as zero on the whole connected exterior part of that plane by real analyticity (a compact convex planar section has connected exterior), contradicting the unit plane with a decaying correction. The conormal phase cannot be constant modulo \(\pi\) on any open subpatch, since this would give zero Cauchy data for a fixed real quadrature, impossible from infinity. Thus choose a regular point \(x_*\) with normal not parallel to \(d\) and with nonzero tangential differential of the ratio of the two conormals. Take a fixed real derivative \(\partial_e\) transverse there and use
\[
       N=\nabla Y_1,\qquad f=\partial_e Y_1,\qquad g=\partial_e Y_2,\qquad
       \rho=g/f .
\]
At the chosen point \(fg\ne0,\ N\cdot N\ne0\), and a component \(J\) of \(N\wedge(f\nabla g-g\nabla f)\) is nonzero. Take real orthonormal \(e_1,e_2\) perpendicular to \(d\) and set \(w_\pm=e_1\pm i e_2\). The holomorphic function
\[
               L=fg\,(N\cdot N)\,J\,(w_+\cdot N)(w_-\cdot N)
\]
is nonzero at \(x_*\).

Choose **any** \(c\in A\) such that \(x_*-c\) is not parallel to the real surface normal at \(x_*\), and put \(R=|x_*-c|>0\). Intersect the common germ with
\[
                            (Z-c)^2=R^2 .                             \tag{3}
\]
This gives a complex curve germ by transversality. The part of (3) in \(\mathcal O\) is bounded. Indeed \((X_0-c)\cdot V=0\) and \(|X_0-c|^2=R^2+|V|^2\). The distance of \(c\) to the rim is
\[
          \sqrt{R^2+|V|^2}-|V|
               = R^2/\big(\sqrt{R^2+|V|^2}+|V|\big),
\]
which would become smaller than the radius of an interior ball at \(c\). Every nonreal boundary target on this slice has a separator with normal not parallel to \(V\): the plane of its disk contains the interior point \(c\), ruling out a parallel normal. Thus every nonreal boundary point of the slice at loss of disk clearance has the positive ruling and the smoothness of Section 1.

For precision, take the irreducible component of the analytic pair-zero set in the full \(\mathcal O\) containing the starting hypersurface germ, and the irreducible curve component of its intersection with (3) through that germ. These are closed relative analytic components, the latter of dimension one by the initial transverse intersection. Its closure in space is compact by (3), and it has a point on \(\partial\mathcal O\) where \(L\ne0\). In fact \(L\) is continuous to this closure by Section 1. A positive maximum of its modulus in the interior would make it constant on the irreducible curve by the maximum principle on its normalization, and the curve cannot be compact in affine space by the same principle on coordinate functions. Hence a positive modulus occurs on the boundary in all cases.

That point cannot be real. For if \(Z_j=X_j+iV_j\) on the curve approaches \(y\in\partial A\) with \(L(y)\ne0\), then \(q_A(y)\ne0\). Write \(s_j>0\) for the distance from \(X_j\) to \(\bar A\), \(n_j\) for the normal at its nearest point. By integrating along the real normal and then along \(X_j+i t V_j,\ 0\le t\le1\), which remains in \(\mathcal O\), the jet limits in Section 1 give
\[
              0=Y_1(Z_j)=q_A(y)\,(s_j+i n_j\cdot V_j)
                                        +o(s_j+|V_j|).
\]
Thus eventually \(V_j\ne0\), \(s_j=o(|V_j|)\), \(n_j\cdot V_j=o(|V_j|)\). A separating normal \(n'_j\) for the disk tends to \(\nu(y)\). We have
\[
   s_j\ \ge\ n'_j\cdot X_j-h_A(n'_j)\
       > |\operatorname{proj}_{(n'_j)^\perp} V_j|
                       =(1+o(1))|V_j|,
\]
a contradiction. This argument is what permits the sphere to meet the reference wall on the real plane section of the slice.

### 3. A support contact with nonreal projective phase

Let \(Z_*\) be this nonreal boundary point. The first zero graph \(M\) is regular up to the face, since \(N\cdot N\ne0\), and (2) has nonzero restriction to its tangent \(T=N^\perp\) because \(w\) is null whereas \(N\) is not. More explicitly, take an ordinary smooth extension of the first field and its zero graph, a real four-manifold with complex tangent at the approached boundary. The open side on \(M\) is connected on small adapted charts by transversality. The approaching full hypersurface component contains a relatively open piece of that graph in the open side (it has dimension two complex and the first zero is regular). Therefore the graph on this side is common by analytic identity. Its boundary \(S=M\cap\partial\mathcal O\) is a smooth real three-manifold with the same contact structure locally. In particular both fields vanish there and their gradients are related by \(\nabla Y_2=\rho N\) by continuity from the common graph. Shrink to keep \(L\ne0\).

We claim \(w\cdot N\ne0\) on some open subpatch. If it vanishes on the entire patch, the two real directions of the complex \(\lambda\) fiber in Section 1 are tangent to \(S\) everywhere, since they give \(w,iw\) tangent to the first zero graph in the face. Their flows preserve \(S\) locally, so at fixed \(y,v\) the two fields vanish on an open \(\lambda\) disk in the fiber. Each is holomorphic on the entire half-plane \(\Re\lambda>0\) on that ruling. For instance take the limit in the support plane Fourier representation of Section 1, where the exponential is now \(\exp((p\cdot v-\mu)\lambda)\) for high frequencies. All derivatives converge normally on compact subsets by rapid decay. Hence there is vanishing on the whole half-plane.

This last identity is impossible here. Since \(L\ne0\), the null direction \(w\) with \(w\cdot N=0\) cannot be proportional to either \(w_\pm\). Hence \(d\cdot w\ne0\), because the null lines in the complexified plane perpendicular to \(d\) are exactly those two lines. Choose a fixed \(\theta\in(-\pi/2,\pi/2)\) with \(\Im(e^{i\theta}d\cdot w)\ne0\). At \(\lambda=t e^{i\theta}\), one of the two planes grows exponentially in \(t\). Both layers grow at most like \(C\exp(C\sqrt t)\) there. Indeed with \(s=|x-y|\) for a source \(x\) we have
\[
 Q_x=s^2+2\lambda\, w\cdot(y-x),\qquad
  \Re(e^{-i\theta}Q_x)\ge s^2\cos\theta,\qquad |Q_x|\le C(1+t),
\]
so the denominator is bounded below by a constant times \(s\), integrable after inversion on the surface. This is also the one-sided layer value: approach by adding \(\epsilon n\) to \(Z\). The rotated real part gains nonnegative terms from the support inequality, the term \(2t\epsilon\), and \(\epsilon^2\cos\theta\). The translated disk is strictly separated. Dominated convergence applies. The plane cannot cancel this bound. This proves the claim.

On a smaller patch \(S\) therefore projects diffeomorphically to an open set of \((y,v)\): the kernel of the projection on the ambient face is the \(\lambda\) fiber and \(w\cdot N\ne0\) makes its intersection with \(TS\) zero. Use the unique Gauss map to change to \((n,v)\) and write the map to \(S\) as
\[
                  F(y,v)=y+\lambda(y,v)(\nu(y)+iv).
\]
On this graph
\[
                  w\cdot dF=i v\cdot dy,
\]
since \(w^2=0\). The two-dimensional real plane \(\ker(v\cdot dy)\) maps isomorphically onto the complex line \(T\cap w^\perp\). The differential of \(\rho\) is complex linear on \(T\) by the one-sided holomorphic jets and does not vanish on all of \(T\), by \(J\ne0\). If \(|\rho|=1\) on the patch, its real derivative on \(S\) has image in a real line, so it must vanish on that complex line. Thus \(\rho\circ F\) is killed by rotation of \(v\) and by a smooth lift of the perpendicular unit tangent \(u\) on the real wall. Their bracket projects to \(-v\) for the positive rotation convention and supplies a third independent direction. The function is therefore constant on the patch. This would force the complex-linear differential on \(T\) to annihilate the real three-plane tangent to \(S\), which is impossible. Consequently we can shrink to a uniform modulus gap. The real conormal cannot vanish throughout the open projected set by Cauchy uniqueness on the wall, so shrink once more to ensure \(q_A\ne0\).

Finally, at fixed frame \(\partial_b Y_1=w\cdot N/2\) and \(\partial_b Y_2=\rho\,\partial_b Y_1\), with \(fg\ne0\). In the coordinates of the statement any nearby point with \(\Re a,\Re b>0,\ z\) real is in the strictly separating tube for that frame. The simple \(b\) root exists by the smooth implicit function theorem from the one-sided limits and lies in this open side for \(\Re a>0\). It lies on the common graph already proved there, so is a root of both components. Uniformity follows by taking a smaller relatively compact frame patch. This proves (1) and the stated contact properties.

### 4. Rivals

If a realizer \(B\) is not contained in \(A\), regular openness supplies a point of \(B\) outside \(\bar A\). Follow a path to infinity in the connected fluid of \(A\). Its last contact with \(\bar B\) gives a patch of \(\partial B\) inside that fluid with the local \(B\) fluid side in the unbounded common fluid. Rellich and interior continuation identify the two fields there, so the \(A\) field vanishes on this real patch. The proof applies without any assumption about bounded components of the joint fluid.

