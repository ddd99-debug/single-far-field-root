# Uniqueness at a natural meridian product with a free complex azimuth

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\), unit \(d\) and attainable full complex FF4. Choose any real axis. After translation and removal of the known constant incident phase, use signed cylindrical coordinates
\[
             x=(r\cos t,r\sin t,z),\qquad a=r+iz,\quad b=r-iz .
\]
The axes of observation and incidence need not agree. Assume the following properties of the continuation of this **one column**.

* Its end total has a single Helmholtz continuation \(U\) to the real exterior of an auxiliary original smooth solid \(C\) of revolution about the chosen axis, meeting the axis. It is smooth from outside up to the wall and admits no local real Helmholtz extension across any wall point agreeing on the exterior side. There is no Dirichlet condition on \(C\). Its closed signed meridian is a smooth closed Jordan disk \(K\) in the \(a\)-plane with \(-\bar K=K\). Set \(E=\mathbb C\setminus K,\ E'=\bar E\).
* For some \(\eta>0\), the pair \(\mathcal U\) from \(U\) and its physical conjugate is holomorphic on
\[
         a\in E,\quad b\in E',\quad \xi^2=(a-iz_0)(b+iz_0),
                         \qquad |\Im t|<\eta ,                        \tag{1}
\]
where \((0,0,z_0)\in C\). Its physical values use \(b=\bar a,\ \xi>0\) and real \(t\), including signed radii. At all finite points up to the closed sides and corners it is smooth in these coordinates, locally uniformly in the strip, with one-sided derivatives. The sum of the values on the two markings extends holomorphically through the finite closed product locally, as a single-valued pair. This last property also follows from the large-coordinate convention below by taking the difference of the two signs of the distance kernel in its exponential representation.
* For both coordinate moduli sufficiently large the pair is the usual continued exterior Green representation on a fixed enclosing sphere with its two choices of distance sign. More precisely the planes are unchanged and the scattered entries use the outgoing and incoming kernels, respectively, with a common square root of \((x-y)^2\) asymptotic to either root of \(ab\) (relative error tending to zero as the smaller modulus tends to infinity), one sign on each marking. This convention follows by continuation from the physical region with both coordinates large.

**Theorem.** Suppose there is one original realizer on whose wall the rotational vector field \(X=(-x_2,x_1,0)\) is transverse at surface-almost every point. Then that realizer is unique among **all** original competitors. In particular the transversality condition holds for a nonrotational realizer strictly enclosing \(\overline C\) in its material, or for a nonrotational realizer with a real analytic wall. Nonrotational here refers only to the chosen axis.

No invariance of the field or realizer under rotations is required. There is no contact count, multiplicity bound or zero set hypothesis on the complex sides. The product, its regularity and the auxiliary real continuation are sufficient conditions. They have not been proved for general columns.

## Proof

We first bound ordinary common zero graphs on one face of the product. The argument uses the three-variable extension results proved in Appendices A–C. We then price the simultaneous exits of moving graphs by perturbing the azimuth in the complex plane. The proof concludes with the flux on the physical walls. The nonparallel incidence result for a rotational competitor is included in Appendix D. Local notation and numbering in the appendices are independent.

### 1. Domains, growth and naturality

The signed meridian description also follows from the geometry. The quotient wall of the core by rotations is a compact connected smooth one-manifold with boundary at poles: away from the axis the meridian is transverse to the angular orbits, and at an axis point the invariant tangent plane is horizontal, with a smooth rotational graph. As there are poles, the quotient is an interval. Reflection across the axis gives the signed oval and the bounded material side its disk.

Every realizer contains \(C\). Otherwise regular openness gives a point of \(C\) outside its closure. Follow a path in that realizer's exterior to infinity and use the last point on the closed core. Along the tail the realizer field agrees with \(U\), by equality at infinity (Rellich's theorem) and continuation. In a ball in that realizer's fluid at the last contact the nearby core exterior is connected in a smooth half-chart. This would extend \(U\) through the core boundary. Thus \(U\) agrees with each physical field throughout its own exterior, and vanishes on every physical wall by one-sided continuity.

The marked product is connected, since a loop once around \(K\) reverses the sign. We may avoid \(a+b=0\) on interior paths when using cylindrical coordinates, by perturbation off that complex hypersurface. Thus the two scalar entries are independent as germs, by continuation to infinity and the distinct opposite planes. The large-coordinate convention is also forced there: on the real enclosing sphere the squared distance
\[
                       (x-y)^2=ab-2x\cdot y+y^2
\]
is uniformly close to \(ab\) in relative error when both moduli are large, since \(|x|\le C(|a|+|b|)\) on the strip. Starting at large physical points and continuing in this product obtains both markings. The average of the two signed representations is entire in \(x\), since the cosine over distance term is odd in the root and the sine over distance term is entire in the square, also after source differentiation. It includes the incident pair and is not identically zero in either entry: on the real end both signed kernel contributions are \(O(|x|^{-1})\). This justifies the sum property stated above.

For either coordinate in a bounded part of the closed exterior and the other of modulus \(M\) large, the scattered entries obey
\[
                          |s^\pm|\le C e^{C\sqrt M}.                  \tag{2}
\]
This includes smaller closed azimuth neighborhoods locally in the strip. Indeed Section 5 of Appendix C applies, starting at a sufficiently large fixed first coordinate in the large-product region, and following first-coordinate paths of bounded length in a compact subset of the closed exterior. For interior endpoints we can take interior paths uniformly up to the edge by finite covering and smooth collars. At the fixed lower radial cutoff of the other variable the input bounds on both markings are uniform by the closed-side regularity; the argument there uses only these bounds, a fixed margin in \(t\) and the length and coordinate bounds. For exterior \(s\) with the large coordinate \(s^2\) the two markings are holomorphic choices of \(\xi\) for a fixed first-coordinate disk. Limits give (2) up to the edge. Exchange the variables for the other estimate.

Write the two planes as \(e^{\pm(\alpha a+\beta b)}\), with \(\alpha,\beta\) as in Appendix C. Fix any complex \(t\) in the strip with \(\alpha\beta\ne0\). On all simultaneous zeros of the pair,
\[
      \Re\big((\alpha a)^2+(\beta b)^2\big)\le C_t-c_t\max(|a|,|b|)^2
                                  \qquad(c_t>0).                      \tag{3}
\]
Indeed two moduli tending to infinity with bounded ratio are impossible. With \(q^2=ab\) on the corresponding determination and \(m\) the smaller modulus, each source distance is \(q+O(|q|/m)\). At comparable moduli that error is bounded. The kernels and their first source derivatives are bounded for the two entries by \(C |q|^{-1}|e^{\pm ikq}|\), since \(|x|/|q|\) is bounded. The product of scattered magnitudes tends to zero, contradicting the plane product one. At an escape, therefore, \(m=o(M)\). When \(m\) is large the same kernel estimates crudely give \(C(1+M)^C e^{C\sqrt{Mm}}\) for either entry's scattered term, and for bounded \(m\) use (2). At simultaneous zeros this implies \(\Re(\alpha a+\beta b)=o(M)\) in absolute value. The larger weighted coordinate thus has real part \(o(M)\) and imaginary part of magnitude at least \(c M\). This proves (3) by the sequential criterion, with constants for the fixed azimuth.

No pair extends jointly through an ordinary face point, meaning one coordinate on its boundary and the other interior. We give the details since the free transverse variable matters. Suppose \(b\) is on its boundary. A local extension with an interior \(a\) propagates to every interior \(a\) at this \(b\), and to any \(t\) in the connected strip. Indeed, as in Section 1a of Appendix A, take Taylor coefficients in the singular coordinate \(b\) centered a distance \(\delta\) inside along the normal. The bound \(C_\delta(2/\delta)^j\) along any compact path follows by Cauchy, while the initial extension gives \(C R^{-j}\) with fixed \(R>0\). Propagate by three circles through finitely many overlapping disks in the other variables, moving them one at a time and retaining small uniform disks in unused variables. The resulting convergence radius \(R^p(\delta/2)^{1-p}\) with fixed \(p>0\) exceeds \(2\delta\) for small \(\delta\). Markings can be switched by the sum property. Extension also holds for nearby boundary \(b\)'s. Thus we can take \(b=b_0\) with \(\Re b_0\ne0\), avoiding the two poles, and \(t\) real.

Near the real corner \(a_0=\bar b_0,\ b_0\) use the physical marking and the weighted pair \(Y=\sqrt{(a+b)/2}\,\mathcal U\). It satisfies
\[
      Y_{ab}=VY+WY_{tt},\qquad
      V=-(k^2+(a+b)^{-2})/4,\qquad W=-(a+b)^{-2},                     \tag{4}
\]
by the cylindrical Laplacian. We explain the local double integration used here. Given data on \(a=a_*, b=b_*\) agreeing at their intersection, start with their sum minus the common central value and iterate the double primitive of the right side of (4) on small simply connected coordinate domains. On paths of lengths at most \(L_1,L_2\), with coefficient bounds fixed, order \(n\) is bounded on a smaller transverse disk by
\[
        C_{\rm data}(C L_1 L_2)^n
             \frac{(2n)!}{(n!)^2}\max(1,\rho^{-2n}),
\]
where \(\rho\) is the transverse margin, by the two ordered integrals and Cauchy in \(t\) (coefficients independent of \(t\)). The series converges for sufficiently small product of lengths, and agrees with the given solution on common interior charts by the same estimate on the iteration remainder, or by uniqueness of the Taylor recursion at an interior crossing. Path lengths on small smooth half-charts can be taken uniformly bounded by a constant times the chart diameters.

Take \(a_*\) interior near \(a_0\) and use the established extension at \(a_*,b_0\). Take \(b_*\) interior sufficiently close to \(b_0\). Use as data this extended \(b\)-trace and the original \(a\)-trace at \(b_*\). This gives extension on a small exterior half-chart in \(a\) reaching \(a_0\) times a full disk across \(b_0\), decreasing the latter disk as necessary. Conjugating and interchanging \(a,b\) and the two entries gives the reverse extension, since this symmetry holds on the physical diagonal and hence on the local product by holomorphic identity (conjugate \(t\) also). Choose interior crossing points now sufficiently close to the corner to use these two traces in the same double integration on full small disks. This extends through the real corner, contradicting real naturality. The argument with the first face is identical.


### 2. At most one ordinary moving outlet

Write \(F,G\) for the entries of the unweighted pair on a marked chart. We use the holomorphic test
\[
   D=(a+b)F_a F_b F_t\,\big(4(a+b)^2 F_a F_b+4 F_t^2\big).            \tag{5}
\]
Off \(a+b=0\) the last factor is \((a+b)^2\) times the bilinear gradient square in physical coordinates. Only contacts with \(D\ne0\) will be counted. At a first or second face, call a point ordinary if the other coordinate is interior, and require that the simple first-entry graph be common, i.e. on its adjacent open side both entries vanish on it, with **complex azimuth varying**. Smoothness to the face gives the one-sided implicit graph by smooth extension and the real implicit function theorem, holomorphic on the open side. At all such graphs the ratio of second to first differentials is well defined and holomorphic with smooth limits. Indeed the graph is a hypersurface and both entries vanish on it.

We prove that at a fixed \(b\) on its boundary and fixed \(t\) there is at most one marked ordinary common graph with (5) nonzero. Use the reversed order for the other face.

First, if two markings have identically the same graph on an open side, that graph annihilates the first entry of the entire average from Section 1. This forces analytic extension of the graph through some smaller face piece. In fact choose the least positive order of an \(a\)-derivative of that average not vanishing identically on the graph. Such an order exists by Taylor expansion in \(a\), since otherwise the average vanishes on an open set. The preceding derivative is zero on the graph with simple root somewhere at the face, by the one-variable zero-extension argument in Appendix B. The analytic implicit function theorem gives the extension there. Test 2 of Appendix A now contradicts naturality. In using either test of Appendix A, the line is marked by varying the interior \(a\) at the fixed \(b,t\). We may connect any two interior points in \(E\) by a marked path, adjusting signs if necessary by the sum property (a constant minus sign and an analytic correction). The exceptional \(a=-b\) is on the boundary, so the line meets no complex axis. The test applies to the continued pair by (4) before weighting, equivalently the original Cartesian Helmholtz equation. Its meridian specialization permits either order by reversing the axial coordinate.

Suppose now two such graphs \(a_i=A_i(b,t)\) are distinct as germs in the coordinate. At all nearby boundary parameters the two derivative vectors with respect to \(a_i\) are proportional. Otherwise test 1 of Appendix A contradicts naturality. This holds also for complex \(t\) near the chosen one. The identity therefore holds on the open side by fixing \(t\) and using the same boundary uniqueness. In particular the two conormal quotients
\[
                  G_{i,a}/F_{i,a}=G_{i,b}/F_{i,b}
\]
are equal to one another on the paired graphs. All the denominators used are nonzero by (5).

#### 2a. Projection with a Jacobian factor

We claim the complex Jacobian of \((A_1,A_2)\) in \((b,t)\) is identically zero. Suppose not. Select an interior configuration where it is nonzero with distinct \(a_1,a_2\) and fix that azimuth \(t_*\), taking \(\alpha\beta\ne0\), possible by openness. Use three independent variables \(a_1,a_2,b\), with the two independent markings of \((a_i,b)\), at fixed \(t_*\). Set
\[
      J=F_{1,b}F_{2,t}-F_{2,b}F_{1,t},\qquad
      D_*=(a_1-a_2)J D_1 D_2 .
\]
The subscript on \(F_i\) indicates the marked pair at \((a_i,b)\). Here \(J\) equals the stated Jacobian times \(F_{1,a}F_{2,a}\), by implicit differentiation. Work on the solution locus of \(F_i=0\) with \(D_*\ne0\). It is locally a smooth complex curve parametrized by \(b\). Keep the points where the implicit graphs with \(t\) also varying satisfy as germs both second-entry equations and the quotient equality. This is an open and relatively closed condition on the curve: in an interior implicit chart these are holomorphic identities in \((b,t)\); identity on any open part implies the identities throughout a connected smaller chart. The selected locus contains the chosen configuration.

For this fixed \(t_*\) take
\[
          W_0=\exp((\alpha a_1)^2+(\alpha a_2)^2+2(\beta b)^2)P(b).
\]
A polynomial \(P\) can be chosen equal to one at the selected \(b^*\) and arbitrarily small uniformly on \(\bar K\), the conjugate closed disk, by polynomial approximation on its union with that exterior point (connected complement). By (3) on each pair the exponential factor is bounded on all such configurations and tends to zero faster than any polynomial at every escape. Its bound applies also to their finite limits. Thus we can choose \(P\) so the modulus at the selected point exceeds a positive \(c\) which strictly exceeds its supremum for limiting configurations with \(b\in\partial\bar K\), referring here to the modulus of \(W_0\). The portion \(|W_0|\ge c\) has compact closure in the finite closed marked product, and \(|D_*|\) is bounded there. For large \(N\), the function \(D_* W_0^N\) at the selected point has modulus greater than the supremum at \(|W_0|=c\). We can also exceed \(c^N\) times the bound on \(|D_*|\) on this compact closure.

Take the connected curve component containing that point in \(|W_0|>c\) on the kept locus. Make the last holomorphic function nonconstant on it, if needed, by multiplying by \(1+\epsilon(b-b^*)\) for sufficiently small \(\epsilon\), preserving the strict bounds relative to the cutoff boundary. At a maximum of its modulus on the closure, \(|W_0|>c,\ D_*\ne0\), and \(b\) is interior. If both \(a_i\) were interior, the local curve chart and relative closedness would put the maximum on the same open component, impossible. Consequently at least one \(a_i\), say \(a_1\), is on its boundary. This use of a maximum needs no finite global number of sheets of the zero curve.

At that limit \(J\ne0\), so the two equations \(F_i=0\) can now be solved for \(b,t\) in terms of the **independent variables** \(a_1,a_2\). The implicit functions are smooth to the faces by smooth extensions and the real implicit theorem (the complex derivative in \(b,t\) is invertible), holomorphic in the interior. Both second-entry identities and quotient equality hold on the whole nearby open product in \(a_1,a_2\), since there are interior points from the component with these identities on neighborhoods in the two complex variables, and we may take connected product sides. In particular keep \(a_1\) at its boundary and choose \(a_2\) interior even if both were boundary points. The new \(b,t\) remain interior by continuity.

In this last chart the second equation solves for \(a_2\) as a holomorphic function of \(b,t\) **through** the point, since the second pair is entirely interior and \(F_{2,a}\ne0\). Its quotient therefore prescribes a holomorphic function of \(b,t\). The first equation solves for \(b\) over the side of \(a_1\) and a transverse disk in \(t\), since \(F_{1,b}\ne0\). These two solutions together are precisely in the implicit chart just constructed by local uniqueness. Thus the first graph is common with the stated prescription throughout that one-sided product. Apply Appendix B with the coordinate order exchanged, weighting the pair by the square root of the radius, which does not affect the quotient at a zero. The noncharacteristic condition follows from (5). We obtain extension across a piece of the first face, a contradiction. This proves the claim.

#### 2b. Paired graphs

Both \(\partial_b A_i\) are nonzero. If their Jacobian vanishes, then on the interior the second graph is locally an analytic function \(h\) of the first graph alone. We need this dependence also near the original face. Use \((b,A_1)\) as coordinates instead, since \(\partial_t A_1\ne0\). Near the face the inversion in \(t\) is smooth up to the edge, holomorphic inside and available on a product of a \(b\)-side and a full \(A_1\)-disk. The Jacobian identity says that \(A_2\) at fixed \(A_1\) has zero \(b\)-derivative. Thus \(A_2=h(A_1)\) with \(h\) holomorphic on a full disk and locally biholomorphic by \(\partial_b A_i\ne0\). By distinctness it is not identically the identity.

Apply Appendix C. Its common graph is \(A=A_1\), with \(A_t\ne0\); the equal derivative ratios are exactly the common quotient proved above, since composition with \(h\) and multiplication by the weights only scale the two differentials at zeros. The graph is noncharacteristic by (5). To check continuation at large \(b\), join the initial interior \(b\) to the large-modulus region avoiding both excluded axis values for the central parameters, then take small neighborhoods. The cover and (2) give the required simultaneous continuation and bounds there. Thus both pairs would extend across a face piece, again impossible. This finishes the ordinary count.

