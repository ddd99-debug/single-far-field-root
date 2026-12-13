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


### 3. Two possible joint incidences per angle

Fix a real \(t\) with \(\alpha\beta\ne0\). In the open marked product at this \(t\) take the smooth curves given by \(F=0,\ D\ne0\) on which \(G=0\) holds as a germ on the full complex hypersurface \(F=0\) with azimuth varying. Denote this Riemann surface, possibly disconnected, by \(\mathcal S\). The germ test is open and relatively closed on the regular locus by identity in local implicit charts. Both coordinate projections on \(\mathcal S\) are locally biholomorphic by (5).

Let \(\Phi:E\to\{|w|>1\}\) be the exterior conformal map normalized at infinity, with \(\widehat\Phi(b)=\overline{\Phi(\bar b)}\). Put \(g=\log|\Phi|\). These maps are smooth to the boundaries with nonvanishing derivatives there by smooth boundary regularity of the Green function and the Hopf lemma, using its local harmonic conjugate. Use log coordinates \(A=\log\Phi(a),\ B=\log\widehat\Phi(b)\) with boundary angles \(\theta,\psi\), respectively. Each boundary has angular length \(2\pi\). For this section and Section 4 the letters \(A,B\) denote only these coordinates.

At every finite limit from \(\mathcal S\) with \(D\ne0\) on one or both boundaries, the common graph property persists in the following sense. Solve the first equation for the transverse azimuth \(\widetilde t\) as a function of \(a,b\) by \(F_t\ne0\), allowing both independent exterior coordinates to vary. The resulting graph is smooth up to the sides by the implicit theorem, holomorphic inside, and annihilates \(G\) on the whole local open product by identity from the approaching hypersurface germs. At an ordinary limit this gives precisely the common graph of Section 2, on solving for the interior coordinate. At a joint limit keep the first coordinate fixed on its edge. Solving for the second coordinate in terms of the first and \(\widetilde t\), its complex derivative in \(\widetilde t\) is nonzero by (5). Therefore perturbing \(t\) a little in any fixed direction in an open half-plane of complex velocities moves the second coordinate strictly into its open side. This statement uses the implicit graph on smooth extensions at the corner, whose first differential is complex linear by the one-sided holomorphic jets. At the displaced point the common graph identity follows from the preceding solution for \(\widetilde t\) by local uniqueness on the product. The same works interchanging sides.

Consequently at a fixed angle on either boundary an ordinary limit blocks every joint limit with \(D\ne0\), since an ordinary graph stays ordinary for all sufficiently small complex perturbations. Two distinct joint limits at that angle must have disjoint open velocity half-planes. Otherwise a perturbation gives two ordinary graphs there in contradiction with Section 2, retaining distinct points or markings. At most two joint limits can therefore occur. This argument counts points on the marked space, and applies even to joint sets with no relative interior.

At a joint limit locally solve \(B=H(A)\) at fixed \(t\) on a smooth extension. Denote its complex derivative there by \(s\ne0\). Points with \(\Im s\ne0\) are isolated among joint points in that chart, since the derivative of \(\Re H(i\theta)\) is \(-\Im s\). Thus they have zero length in both projections by countable charts. For \(s>0\) real the angle relation is locally an increasing smooth diffeomorphism with derivative \(s\) on this incidence set.

The case \(s=1\) has zero angular length. Otherwise in one chart take a positive-length subset. Near such a point \(\Re A>0,\ \Re H(A)>0\) describes a connected side of a Lipschitz graph over \(\Im A\), by positive derivative in the horizontal direction and taking the maximum of the two lower bounds. Here \(H\) is holomorphic with bounded derivative and gives common zeros by the preceding graph identity. Its derivative minus one has zero boundary values on positive length and must vanish identically. To justify boundary uniqueness take a smaller rectifiable Jordan region with that boundary portion retaining positive length, then map a disk to it. Arclength and harmonic measure on a rectifiable Jordan boundary are mutually absolutely continuous by the F. and M. Riesz theorem. A bounded holomorphic function on a disk continuous on the boundary and zero there on positive measure vanishes identically by Jensen's inequality and Fatou's lemma applied to the negative part of its log modulus (move a nonzero point to the center if necessary). Thus \(H=A+i\lambda\) for a real constant \(\lambda\). The common zeros continue along
\(\widehat\Phi(b)=e^{i\lambda}\Phi(a)\)
through the entire open exterior, lifting a path to the marked cover. This reaches comparable infinity, contradicting (3), since the conformal maps have linear leading terms there. The same argument excludes an open equality of the two log moduli anywhere on \(\mathcal S\), by a constant unimodular quotient.

On the disjoint union of the two angle circles let \(M_0\) be the set of angles having an ordinary limit with \(D\ne0\). For joint limits with \(D\ne0,\ s>0\) put
\[
                   J_0=\int\sum \min(1,s)\,d\theta .
\]
The counts are measurable: use the closure of \(\mathcal S\) in the finite closed product and the open test \(D\ne0\), then countably many simple implicit charts and, for positive slopes, local angular diffeomorphisms. On each such chart the projection on the first angle is injective and has continuous inverse on its incidence image; one can first exhaust by compact pieces for these counts and then disjointify. For ordinary points the local graph is likewise single-valued on the boundary. By \(\min(1,s)\le(1+s)/2\) and change of angle on the joint charts, \(J_0\) is at most half the integral of the joint degrees on both circles together. These degrees are at most two, and zero on \(M_0\). Hence
\[
                             |M_0|+J_0\le4\pi.                       \tag{6}
\]

### 4. Interior measure of the real turns

On \(\mathcal S\) put
\[
  u=g(a),\quad v=g(\bar b),\quad f=\min(u,v),\qquad \mu=-\Delta f .
\]
The Laplacian here includes area in conformal charts. The two functions are positive harmonic. Their minimum is locally Lipschitz superharmonic with density of \(\mu\) on regular equality arcs given by \(|\nabla(u-v)|\) times arclength by the jump formula. Critical equality points are isolated locally by the preceding nonidentity, with no atoms by bounded first derivatives and excision.

By (3) we can choose \(L_0=C_0-\Re((\alpha a)^2+(\beta b)^2)\) positive on the curves and tending to infinity on escape. Take a smooth convex nonincreasing cutoff \(\chi\) on \([0,\infty)\) equal to one at zero and zero from one onwards. For \(M>1\) take \(C_M\) strictly larger than \(|D|\) wherever \(L_0<2M\) on \(\mathcal S\), possible by (3) and closed-product regularity. Use
\[
                 \chi_*=\chi\left(L_0/M+\epsilon\log(C_M/|D|)\right)
\]
on that region, zero elsewhere, with \(\epsilon>0\). It is smooth subharmonic by convexity applied to a harmonic argument. For \(h>0\) its support on \(\{f\ge h\}\) is compact in \(\mathcal S\), since at finite limits retaining the cutoff the simple implicit chart and the full hypersurface identity persist, and \(|D|\) stays bounded below by a positive number.

For almost all \(h>0\),
\[
         \int_{\{f>h\}}\chi_*\,d\mu
                    \le \int_{\{f=h\}}\chi_*|\nabla f|\,d\sigma .       \tag{7}
\]
Indeed use smooth convex approximations \(\varphi\) to \((f-h)_+\) as functions of the scalar argument, with second derivatives approximate identities just to the right of \(h\). By the chain rule on the harmonic pieces with the same jump term,
\[
       \int\chi_* \varphi'(f)\,d\mu
          =\int\chi_*\varphi''(f)|\nabla f|^2-\int\varphi(f)\Delta\chi_* .
\]
We may insert an auxiliary compact cutoff identically one near the joint support; the final term has nonpositive sign as written. Coarea and differentiation of integrals give (7). For almost all levels the ties on the level have zero length, since their union has area zero.

At \(u=h,\ v\ge h\) the level density \(|\nabla u|d\sigma\) is exactly \(|d\theta|\), and likewise for the other side. Ignoring factors \(\chi_*\le1\), count the points in its support with the given angle and level on these respective loci. For fixed cutoffs the counts are uniformly bounded for \(h\) near zero: the compact closure of the relevant ranges has \(|D|\) bounded below and is covered by finitely many smooth simple implicit charts with unique root on each for either projection. Every subsequential limit at fixed angle is an ordinary or joint limit considered in Section 3. Distinct points in a simultaneous count cannot coalesce at the same marked point, by the same local uniqueness. For joint limits in the first count, \(A=h+i\theta,\ \Re H(A)\ge h\) gives \(\Re s\ge1\) by first variation. Thus only \(s>1\) needs counting almost everywhere, and for the other side the reciprocal test uses \(0<s<1\). By change of angle the two joint upper counts together integrate to at most \(J_0\). The ordinary ones cost at most \(|M_0|\). Use upper dominated convergence along a sequence of good levels tending down to zero in (7), or reverse Fatou with the uniform bound. By (6) we obtain \(\int\chi_*\,d\mu\le4\pi\). Let \(\epsilon\downarrow0\) and then \(M\uparrow\infty\) by monotone convergence to get
\[
                              \mu(\mathcal S)\le4\pi.                 \tag{8}
\]

### 5. Flux of the real walls

Denote the given realizer by \(H\) and suppose \(H'\ne H\) is another. Points of a wall on \(\partial C\) are tangencies with the core, since the material contains \(C\). In particular \(X\) is tangent there. On the real open exterior of the core the walls are real analytic locally. Indeed a nontrivial real component of \(U\) is analytic, and its zero set at a wall point there has dimension two, since it contains the wall and has no interior. Use Malgrange's theorem on smooth submanifolds in real analytic sets of equal dimension (Malgrange, *Ideals of Differentiable Functions*, VI, Proposition 3.11, also recalled by [Lebl](https://arxiv.org/abs/0710.3801)). The real component is nontrivial by the incident plane and continuation. The points where the gradient of \(U\) vanishes on this part of either wall have area zero: analytic restriction and the zero-set measure property apply since vanishing on an open part gives zero Cauchy data, impossible by zero extension and unique continuation. In particular if \(H\) strictly encloses the closed core its entire wall is analytic. On a connected real analytic wall the analytic normal component of \(X\) either vanishes identically or has area-null zeros. In the former case the complete flow preserves the wall and its bounded side, giving rotational invariance. This proves the stated sufficient transversality tests.

Two distinct walls here cannot meet tangentially. Both are zeros of the same field on the closed exterior of the core, with smooth one-sided values there. At a tangency extend the common real component smoothly locally for Taylor expansions, if necessary. It has finite nonzero leading homogeneous term by analyticity off the core, and on the core by Appendix E applied to the actual physical solution on the own exterior (the jets there are those of the chosen extension by agreement on that open side). This leading term is harmonic, by the Helmholtz equation on the open side. Use common tangent graph coordinates and subtract the first graph height, preserving the orthonormal linear part. With \(x'\) tangential and \(s\) the new height, the real component is \(s W(x',s)\) by smooth division. The first nonzero homogeneous term of \(W(x',0)\) is the normal derivative of that harmonic polynomial on the tangent plane, nonzero by harmonic Cauchy uniqueness since the polynomial vanishes on the plane. Thus \(W(x',h(x'))\) has the same nonzero leading term for the second graph \(s=h(x')=O(|x'|^2)\). If unequal graph values accumulated at the center, this last function would vanish on open sets accumulating there by the second wall equation. All its jets at the center would be zero, impossible. Hence tangencies give local coincidence. Their locus is then both open and closed on the first wall, and connectedness of both walls forces equality. Consequently the intersection for a distinct pair is transverse and has area zero.

For a real azimuth \(t\), use the entire signed meridian plane \((r,z)\), in both directions from the axis. For almost every \(t\) with \(\alpha\beta\ne0\) almost every angle \(\theta\) on the first conformal circle is attained by an off-core regular point of the first wall in this plane, satisfying all of
\[
  r\ne0,\quad \nabla U\ne0,\quad X\text{ transverse to the wall},\quad
  \text{the meridian plane transverse to the wall},\quad x\notin\partial H'.
                                                                    \tag{9}
\]
To see this, the map from \((t,\theta)\) to the core wall by \(a=\Phi^{-1}(e^{i\theta})\) has full real rank away from the two poles, by regularity of the boundary map. The contact set there is area-null by transversality almost everywhere on the first wall. Therefore almost every starting point in these parameters lies **inside** \(H\), since \(\overline C\subset\bar H\). Follow the radial conformal path \(a=\Phi^{-1}(R e^{i\theta}),\ 1\le R<\infty\); the corresponding real points must meet \(\partial H\) at \(R>1\). The path avoids the axis for all but two angles, since the normalized map intertwines \(a\mapsto-\bar a\) with the same reflection by uniqueness of normalization, and its inverse does likewise. Away from the axis the two signed coordinate charts on a wall give smooth maps to \((t,\theta)\) locally, also away from the core. The area-null exceptions from gradient vanishing, wall intersection and tangency of \(X\) have null images by local Lipschitz bounds and countably many charts. The points where the meridian plane is tangent to the wall have zero differential of azimuth on the wall, so their images have measure zero by Sard's theorem. Fubini gives (9). We can in addition discard the null set of critical values of these maps to ensure nonzero angular derivative along the slice at the selected points.

At such a regular point \(U=0\), its gradient is a nonzero complex multiple of a real normal. Thus the meridian derivatives \(F_a,F_b\) are nonzero by transversality of the slice, \(F_t\ne0\) by the condition on \(X\), and the gradient square is nonzero. The physical marking is used. The local common holomorphic hypersurface is obtained by complexifying the real wall: in local analytic graph coordinates both entries vanish by identity from the real patch. Thus this point belongs to \(\mathcal S\) in the fixed slice. On the local complex curve the antiholomorphic map \(a\mapsto\bar b\) fixes the real slice arc. Its differential reflects in the tangent line, since it is antilinear and fixes the tangent vector. Hence the real arc lies on \(u=v\), with opposite normal derivatives of \(u,v\) there. Where the angle varies, this gives
\[
                d\mu=2|\partial_n g|\,d\sigma=2|d\theta|
\]
on the arc, with \(n\) either meridian unit normal, by the Cauchy-Riemann equations for \(\log\Phi\). All these arcs for the first wall together contribute at least \(4\pi\) by (9) and change of variable with multiplicities (use disjoint measurable pieces in countably many regular charts). Thus (8) leaves no positive measure for any further distinct regular arcs for almost every real \(t\).

We show \(H'\) must be rotational. Let \(\mathcal O\) be the open subset of its wall where \(X\) is transverse. It is disjoint from the axis and core. On the real exterior of \(C\) let \(\mathcal G\) be the gradient of the rotational function \(g(r+iz)\). This is well defined smoothly, also on the exterior axis by evenness in signed radius and real analyticity there. It is nowhere zero by conformality (on the axis the radial derivative is zero and the axial one nonzero). The field \(\mathcal G\) must be tangent on all of \(\mathcal O\). Otherwise on a small open patch there, both \(X\) and \(\mathcal G\) are transverse. Shrink to avoid the first wall and critical zeros. Since \(\mathcal G\) lies in the meridian plane, that plane is transverse to the wall, and \(g\) has nonzero normal derivative on the sliced arc. Thus on an open interval of real azimuths we get distinct regular arcs of positive measure exactly as above, contradicting saturation.

If \(\mathcal O\ne\varnothing\), start the positive \(\mathcal G\)-flow at a point there. It stays on \(\mathcal O\) as long as the flow continues there, since it is tangent. It cannot exit at a finite time. Indeed \(g\) increases, keeping it away from the core, and the wall is compact. At any first finite terminal time the ambient flow and its invertible differential extend there. Before that time the differential carries the initial tangent plane of the wall to the current one by local flow invariance on \(\mathcal O\). It also carries \(X\) to \(X\) since the two flows commute by rotation invariance of \(g\). Thus transversality persists at the limit, allowing further continuation. But along this forward orbit \(dg/ds=|\mathcal G|^2\) is bounded below by a positive constant on the compact part of the wall with \(g\) at least its initial positive value, whereas \(g\) is bounded above there. This contradiction shows \(\mathcal O\) is empty.

Therefore \(H'\) is invariant under rotations about the chosen axis. If the incident direction is nonparallel, Appendix D proves uniqueness for this rotational realizer among all competitors, contradicting distinctness. If parallel, its end total is invariant by direct uniqueness. Then so is the total on the first body's fluid in the differential sense \(XU_H=0\), by continuation from the end since the rotational derivative commutes with Helmholtz. At a transverse wall patch the Dirichlet value implies zero normal derivative too, impossible. This finishes the proof.




## Appendix A. Removal along a complex characteristic line with a free third variable

### Local statement

In complex Euclidean three-space use affine coordinates \((A,B,Z)\) with quadratic form \(dA\,dB+dZ^2\). Let \(L\) be a connected Riemann surface locally parametrized by \(B\) (no ramification); it marks the line \(A=Z=0\). All neighborhoods along it may be given by overlapping product charts in \((A,B,Z)\), retaining the marking. Let \(F\) be holomorphic near this marked line with
\[
        4 F_A F_B+ F_Z^2=0,\qquad F=0,\quad dF=dA
                    \quad\text{on the line}
\]
where only the last two conditions are restricted to the line. Thus the faces under consideration can curve. Let \(D\) be a smooth plane side at zero in the \(F\)-plane, tangent to the right half-plane with that inward side. Let \(Y\) be a two-component holomorphic field on the open side \(F\in D\) near the line, smooth from there to the edge, satisfying
\[
                  (4\partial_A\partial_B+\partial_Z^2+k^2)Y=0
\]
componentwise with constant \(k\). All conditions are local along \(L\), with agreement on chart overlaps on \(L\). We allow marked values at specific target charts to be replaced by \(cY+H\) with \(c\) a nonzero scalar constant and \(H\) holomorphic across the edge there, separately for each target. Denote the resulting local pairs by \(Y_i\).

Either of the following suffices for joint holomorphic extension of \(Y\) across the edge at **every** point of \(L\).

1. At two marked points there are common zero graphs of \(Y_i\), given in coordinates \((F,B,Z)\) by \(B=D_i(F,Z)\) on the open side, smooth up to the edge, through the marked points. The two vectors \(\partial_B Y_i\) along the line there are linearly independent over \(\mathbb C\).
2. At one marked point a graph of the indicated kind extends analytically, that is, \(D_1\) is holomorphic through \((0,0)\). No simplicity is required in this case.

The functions defining the graphs are holomorphic in the open side. The conclusion is about germs on the given marking, without a global single-valuedness assertion.

In particular one may use cylindrical meridian variables \(\alpha=r+iz,\ \beta=r-iz\) and the independent complex azimuth \(\phi\) about any axis. Here \(z\) is axial height, \(r\) is the local analytic radius, and \(r\ne0\). Take a smooth one-sided domain in \(\alpha\) at \(\alpha_0\), an open connected marked domain in \(\beta\) avoiding \(-\alpha_0\), and a neighborhood of \(\phi_0\). Only local products along the line \(\alpha=\alpha_0,\phi=\phi_0\) are needed. For a Helmholtz pair, e.g. a continued total and the continuation of its physical conjugate, either test with \(\beta\)-graphs over \((\alpha,\phi)\) gives extension there. The field need not have any rotational invariance. No avoidance by the associated real characteristic circles is required. These hypotheses on continuation and roots are not asserted for arbitrary sound-soft data.

### Local proof

### 1. A local layer common to the roots and an arbitrary receiving point

The point of the construction is to put the auxiliary real cap at a complex point chosen **after** the paths of continuation are known. A solution at the physical end or a free real characteristic circle will not be used. First we record a propagation fact.

#### 1a. Propagation of an already regular germ

Suppose two fields for the same equation agree up to a holomorphic germ at one point of a connected marked line. Suppose along the line their difference is defined on a common wedge
\[
             \Re A>C\big((\Im A)^2+|Z|^2\big)
\]
locally uniformly in \(B\), in small charts with \(C\) allowed to vary. Then their difference extends through every point. Here agreement up to a holomorphic germ means exactly that the difference extends there. It is enough that the difference solve an analytic linear equation for which \(Z=0\) is noncharacteristic throughout, and that the wedge be available after any analytic coordinate changes in the application.

Indeed take its value and first \(Z\)-derivative at \(Z=0\). For a small positive \(\delta\), their Taylor coefficients of order \(j\) in \(A\) at \(\delta\) are holomorphic in \(B\), bounded on compact path charts by \(M_\delta(2/\delta)^j\). This follows by Cauchy on the circle of radius \(\delta/2\). Where extension is known they have a bound \(M R^{-j}\) on a smaller open \(B\)-disk, with \(R>0\) independent of small \(\delta\). The three-circles inequality in \(B\) propagates a bound
\[
              M'_\delta [ R^{-p}(2/\delta)^{1-p}]^j,\qquad p>0
\]
to a neighborhood of any specified endpoint. In detail take a finite chain of disks along a compact path. In each disk estimate on a strictly intermediate concentric disk from the estimate on a smaller concentric disk reached already and the crude outer bound, choosing the next small disk inside the intermediate one. Such a chain exists by subdivision using uniform chart margins along the path. Multiply the positive inner weights. All disks are fixed before decreasing \(\delta\). Now the radius \(R^p(\delta/2)^{1-p}\) exceeds \(2\delta\) for small \(\delta\). Both data extend. Analytic Cauchy existence and uniqueness on the noncharacteristic plane gives extension of the difference. The solution agrees first near small positive \(A\) by the same Cauchy data, and then on a smaller connected wedge. In particular these arguments apply to our original equation and side: \(F=A+O((|A|+|Z|)^2)\) locally uniformly on the marked line.

#### 1b. Selection of a real slice with the required second variation

Join the designated roots and an arbitrary receiving point by compact paths on \(L\). In the expansion \(F(0,B,Z)=h(B)Z^2+O(Z^3)\) the eikonal equation gives \(h'=-h^2\). Either \(h=0\) throughout or \(h=1/(B+B_0)\) for a single constant \(B_0\). This follows by analytic uniqueness and differentiation of \(1/h\). Accordingly use the developed coordinate \(q=B\) or \(q=-1/(B+B_0)\), respectively. It is locally univalent. Pick a point with maximal \(\Re q\) on the compact union. Append a short lift of the segment of increasing real part with constant imaginary part, ending at a new point \(B_s\) on the marking. Write \(q_s=q(B_s)\), using the mark just chosen. On the original paths and the added segment short of this new point one has \(\Re(q-q_s)<0\).

Use a complex similarity, with \(X,T_1,T_2\) initially real for the slice:
\[
  A=X+iT_1,\qquad B=B_s+c(X-iT_1),\qquad Z=\sqrt c\,T_2,\qquad
  c=-1/q'(B_s).
\]
Its pulled back quadratic form is \(c(dX^2+dT_1^2+dT_2^2)\), so the equation has squared frequency \(\kappa_{\rm eq}^2=ck^2\). Set \(n=e_X,\ v_0=e_{T_1},\ u_0=e_{T_2}\) with this orientation and \(w_0=n+i v_0\). The desired line points in slice coordinates are \(\lambda w_0\), \(\lambda=(B-B_s)/(2c)\). The slice of \(F\in D\) has equation \(X>f(T)\) with \(f(0)=df(0)=0\), and Hessian \(K\) satisfying \(K_{22}=-2\Re(c h(B_s))\). We have
\[
 \Re(1/\lambda)-K_{22}
    =2\Re\!\left[c\left(\frac1{B-B_s}+h(B_s)\right)\right]
    =2\Re\frac{-1}{q-q_s}>0 .
\]
The right side has positive infimum along these paths including the approach on the added segment. For convenience replace a short last part of that segment by a straight ray \(B=B_s+c b,\ b>0\) small, with a short connecting arc. In fact \(q=q_s-b+O(b^2)\) on this ray and the two nearby points with real displacement \(-b\) can be joined in the \(q\) chart keeping the real displacement \(-b\); the positive lower bound persists.

Choose \(a_0\) real and \(\delta_0>0\) so that
\[
              K_{22}+2\delta_0<2a_0<\inf\Re(1/\lambda).
\]
Use an analytic cap \(X=f_*(T)=K[T,T]/2+\delta_0 |T|^2\) in a small patch. It lies on the solution side except at zero and the pair is smooth up to it. In a small real neighborhood on the side \(X>f_*(T)\) we have a representation by a holomorphic remainder plus a single layer
\[
        -\int \frac{\cos\sqrt{\kappa_{\rm eq}^2(x-y)^2}}{4\pi\sqrt{(x-y)^2}}\,
                  g(y)\,dS_y                                           \tag{1}
\]
with a smooth compactly supported vector density on the patch. To see this, place a small smooth bounded domain on the lower side with a boundary patch equal to the cap. One can round a small lower half-ball away from its center patch and apply the smooth graph translation. Choose its diameter so small that the first Dirichlet eigenvalue exceeds \(|\kappa_{\rm eq}^2|\), by comparison with a ball. Solve the interior Dirichlet problem with the same trace on a smaller patch, cut smoothly off before the end of the patch. Glue continuously there. In a smaller ball the source is just a normal derivative jump, smooth by boundary regularity. Subtraction of its cut-off fundamental solution, with sign absorbed in \(g\), leaves a homogeneous solution in the distribution sense near zero, hence real analytic there by elliptic regularity with analytic coefficients. The cosine kernel has the required point singularity and solves the homogeneous equation elsewhere, also for complex \(\kappa_{\rm eq}^2\). The analytic remainder gives a holomorphic germ; equality at real interior points yields equality of holomorphic germs. This local construction does not impose any data on another physical scatterer.

#### 1c. A common representation along the paths

From here on denote the transformed target by \(Z'\) and later \(Z\); this vector notation replaces the transverse scalar coordinate of the statement. Set
\[
 C_*=(a_0+b_0)n+i b_0 v_0,\qquad
 Z'=\frac{x-C_* x^2}{1-2 C_*\cdot x+C_*^2 x^2},\quad
 x=\frac{Z'+C_* (Z')^2}{s(Z')},\quad
 s(Z')=1+2C_*\cdot Z'+C_*^2 (Z')^2 .
\]
Here \(b_0>0\) will be large. The inverse and the identity
\[
                 (x_1-x_2)^2=(Z'_1-Z'_2)^2/(s(Z'_1)s(Z'_2))
\]
follow by substitution. The ruling point \(\lambda w_0\) goes to \(\lambda' w_0\) with \(1/\lambda'=1/\lambda-2a_0\). Thus the whole selected path short of the source point is in \(\Re\lambda'>0\). The maps are nonsingular there and at the local source. On the transformed ruling \(w_0\cdot dx=w_0\cdot dZ'\), by differentiating the inverse.

Write \(\eta\) for the original real tangent parameter of the cap and \(Y=Y(\eta)=(X_Y,T_Y)\) for its transformed position, now using \(Y\) for a source point. Its complex graph is analytic, tangent to the real plane at zero, and \(Y=\eta+O(|\eta|^2)\) identifying the tangent plane with its inclusion. At the center direction direct expansion gives
\[
 \Re((n+i v_0)\cdot Y)
    =\tfrac12 K[\eta,\eta]+(\delta_0-a_0)|\eta|^2
             -2b_0(v_0\cdot\eta)^2+O(|\eta|^3).
\]
The \(u_0\)-coefficient is strictly negative. Choose \(b_0\) so the whole quadratic form is negative definite. For real unit tangent \(v\) in a small closed angular neighborhood \(I\) of \(v_0\), write \(w=n+i v,\ u=n\times v\). There is a positive constant \(c_1\) with
\[
                   \Re(w\cdot Y)\le -c_1|\eta|^2 .
\]

Dropping primes use \(a=X+i v\cdot T,\ b=X-i v\cdot T,\ z=u\cdot T\) at the transformed target, with subscripts for source values. First take \(v=v_0\). The line has \(a=z=0,\ b=2\lambda'\). Multiply the solution by \(s(Z)^{-1/2}\) locally. With the branch equal to one at zero, the transformed singular integral is
\[
 -\int_{\Gamma}\frac{\cos\sqrt{\kappa_{\rm eq}^2 (Z-Y)^2/(s(Z)s(Y))}}
                         {4\pi\sqrt{(Z-Y)^2}}\ q(Y)\,dS_Y .             \tag{2}
\]
Here \(q\,dS\) denotes the original vector density times the original real surface element, a local smooth cutoff and \(s(Y)^{1/2}\). This density notation replaces the developed coordinate \(q\). Integration is always in the original real parameters. The cutoff equals one near zero.

First take the support in (1) sufficiently small before introducing the final cutoff, absorbing changes in the analytic germ near zero. For sufficiently small \(a,b>0,\ z=0\) real in these transformed coordinates, the real part of \((Z-Y)^2\) is at least \(ab+|\eta|^2/2\). Indeed \(Y^2=|\eta|^2+O(|\eta|^3)\), and the terms of first order in \(\eta\) of \(-a b_Y-b a_Y\) are imaginary. The square root with positive real part agrees in the distance formula with the original choice, first at the transforms of real \(x=\epsilon n\), by continuity in the connected cap from \(\eta=0\). On this real positive rectangle in \(a,b\) the inverse target lies in the given open side: the pullback of \(F\) is zero at \(a=z=0\) for all such \(b\) and its differential there is \(da\). Take the rectangle within the chart of the holomorphic remainder. Consequently (2), initially without the extra cutoff, gives the representation by continuation from the real interior. For fixed small positive \(b=b_*\) on the transformed straight ray, the portion away from zero remains holomorphic through \(a=z=0\), also for \(b\) near \(b_*\), by the same strict estimate off zero. This holds for **any** further shrinking of the cutoff. We have obtained the desired representation modulo a holomorphic germ at the starting point \(b_*\) of the remaining compact paths.

Choose the final support small for these remaining paths. Along them \(\Re b\) has a positive lower bound. For \(A'=a-a_Y,\ B'=b-b_Y\), on small \(b\)-neighborhoods we have
\[
 \Re B'\ge c'>0,\qquad
 \Re(A'+(z-z_Y)^2/B')\ge\Re a+c_1|\eta|^2/2-C|\Im z|^2 .
\]
Indeed minimize the real quadratic in \(\Re(z-z_Y)\), use \(\Im z_Y=O(|\eta|^2)\), and shrink the patch. Use the product of the two right half-plane square roots of \(B'\) and \(A'+(z-z_Y)^2/B'\). It gives (2) holomorphic in a wedge as in Section 1a and matches at the starting point by the choice for positive real \(a\), initially at \(\eta=0\). Both the integral and the transformed solution solve the transformed homogeneous equation in the wedge. For the integral this follows locally from the distance identity away from the null cone of each source. The equation has analytic coefficients with \(z=0\) noncharacteristic because the transformation is conformal with nonsingular factor, by the same distance identity. The given side contains a common wedge by \(dF=da\) on the line in these coordinates. Apply Section 1a to the difference. Overlapping charts suffice, continuing the target square root of \(s\) along each path. We conclude that at each target the transformed field is given by (2) plus a holomorphic germ. A change by \(cY+H\) as allowed in the statement can be divided by its constant \(c\); the remaining correction after transformation is again holomorphic. Thus the singular layer is **identical** at the targets, with any marking and square root choices absorbed as above. No assertion about the continuation of the discarded remote layer by itself has been used.

#### 1d. The two integral identities

Use small target disks in \(b\), one about each sending point and one about the receiving point (repetition is harmless). Change the common constant component basis, if needed, to make the first component simple at both sending points in test 1. Its derivative lines remain independent since the line parameter changes nonsingularly and only nonzero scalar factors act at the zeros. Write \(Y_i\) for the resulting transformed pairs, with the density in (2) in the corresponding basis. Along \(a=z=0\) at \(v=v_0\), the layer has continuous limits holomorphic in \(b\) on the chosen disks, also obtained by approach in \(a>0\); this follows from the integrable bound \(C/|\eta|\) above and uniformity in \(b\). The same bound holds for \(\Re a\ge0,\ z\) real, \(a,z\) small, uniformly for all \(v\) close to \(v_0\), using the same target germs on smaller disks and the same strict source estimate for \(w\). For \(\Re a>0\) the layer is holomorphic even about each of these real \(z\)'s.

In test 1 choose small positively oriented circles \(\gamma_i\) in \(b\) about the simple roots excluding any other first-component root in their closed disks at the central parameters. We have
\[
       \frac{1}{2\pi i}\int_{\gamma_i} Y_{i,2}/Y_{i,1}\,db=0            \tag{3}
\]
for \(a=it,\ t,z\) real near zero, uniformly in a small arc about \(v_0\). Indeed the denominators on the circles stay uniformly away from zero by continuity. At \(v_0,\ z=0\) and small real \(a>0\) the whole disk is on the open side. The common graph gives the interior common zero there by implicit inversion: at the line the graph equation in \((F,B,Z_{\rm old})\) differentiated along the line has nonzero \(b\)-derivative, since both \(F\) and the original transverse coordinate are fixed on the line. One may use smooth extensions first, and the resulting nearby solution is on the open side by the disk property. The first-component root count stays one. Thus (3) holds by residues. Fix one such small positive \(a\). The same argument holds near it for all nearby \(v,t,z\) since the whole disk still lies in the open side and the graph persists. Continue the identity for each of these \(v\)'s by analyticity on the connected rectangle \(0<\Re a<\epsilon,\ |\Im a|,|z|<\epsilon\) with \(z\) real, using the layer representation, and take limits. This does not require the whole rectangle to be in the original side.

In test 2 the analytic graph in the new coordinates is \(b=d(a,z,v)\) by the same inversion, with uniform analytic bounds in \(a,z\) for nearby \(v\). Instead use the two identities
\[
        \frac{1}{2\pi i}\int_{\gamma} \frac{Y_{1,j}}{b-d(a,z,v)}\,db=0,
                         \qquad j=1,2.                               \tag{3'}
\]
A single small circle enclosing the graph value suffices. The same argument proves these identities. The linear version of the estimate for (3) will be specified below.

For the meridian application rotate the azimuth origin to \(\phi_0\) by a complex orthogonal rotation. At \(\phi=\phi_0\) the signed radial, axial and remaining transverse coordinates are affine Cartesian coordinates. Use \(A=(x+iz-\alpha_0)/n_0,\ B=n_0(x-iz)\), with \(x\) the first Cartesian coordinate and \(n_0\) the complex unit inward normal of the planar side. The last transverse Cartesian coordinate is the scalar \(Z\) of the statement. The holomorphic function \(F=(r+iz-\alpha_0)/n_0\) satisfies the eikonal identity and \(dF=dA\) along the line since \(r=x\) there, choosing this root locally. The product side and graphs have the required form after smooth implicit inversion, since the derivative of \(\beta\) along the line is \(1/n_0\) and \(d\phi\) vanishes along it. This proves the claimed specialization once the following estimates are established.

### 2. Analytic multipliers from derivatives of a single spectrum

At the fixed support write \(Y=(X,T)\) and
\[
 E_p(Y)=e^{r X+i p\cdot T},\quad r=|p|,\qquad
 C_A(p)=\int_\Gamma E_p(Y) A(Y) q(Y)\,dS_Y,\quad C=C_1.               \tag{4}
\]
In this proof \(A\) ranges over functions bounded by one and holomorphic on a fixed complex neighborhood of the small transformed source patch, taken within the nonsingular chart. Fix closed angular neighborhoods \(I_2\Subset I_1\Subset I\) of the center direction, with inclusion in relative interiors. The bound (5) below uses real directions \(p/r\in I\). The norm and constants can absorb any fixed change of field basis. We claim that for \(r\) sufficiently large and any fixed sufficiently small \(\delta>0\), \(N=\lfloor\delta r\rfloor\), there are coefficients with
\[
 C_A(p)=\sum_{|\gamma|\le N} c_\gamma(p,A)\partial_p^\gamma C(p)
                       +O(e^{-c_\delta r}),\qquad
 |c_\gamma|\le C_0^{|\gamma|+1} .                                    \tag{5}
\]
The constants except the exponential rate can be taken uniform as \(\delta\) decreases. This assertion is independent of the zero equations. We prove it since an absolute estimate of a differently weighted source integral need not transfer a directional exponential bound.

Let \(v=p/r\), \(\mathcal D=\partial_X+i v\cdot\partial_T\). The analytic wall has graph \(X=f(T)=O(T^2)\) at the support. In variables \(H=T-i v X,\ S=X-F(H)\), its equation is \(S=0\) by analytic inversion and \(\mathcal D=\partial_S\). Construct holomorphic amplitudes \(b_j\), \(j\ge0\), by
\[
            2\mathcal D b_j=-\Delta b_{j-1},\quad b_{-1}=0,\qquad
            b_0|_\Gamma=A,\quad b_j|_\Gamma=0\ (j>0).                \tag{6}
\]
Here and below the conditions on the graph are local. On a uniform small polydisk \(\|b_j\|\le C_1^{j+1}j!\). In detail use coefficientwise majorants in \(w=S+H_1+H_2\); the Laplacian in these coordinates has order two and coefficients majorized by \(K/(1-cw)\) for fixed large \(c,K\). The initial function is majorized by \(K/(1-cw)\). Induct with \(K D^j j!(1-cw)^{-1-2j}\). At the step to \(j\), two derivatives cost \(O(j^2)\) and add two to the exponent; the coefficient adds one, and the primitive in \(S\) removes one and costs \(O(1/j)\). Lower derivative orders fit the same bound. Enlarge \(D\) and shrink the polydisk, uniformly in \(v,A\); the analytic changes at the origin have uniformly bounded inverses on small polydisks. Thus in the original \(X,T\) coordinates the absolute sums of homogeneous coefficients of degree \(l\) are bounded by \(C_2^{j+l+1}j!\). Write \(b_j(0,T)=\sum_\gamma b_{j\gamma}(iT)^\gamma\), at the **plane** \(X=0\).

Set \(H_\gamma=E_p^{-1}\partial_p^\gamma E_p\). For \(a_0=|\gamma|\), this is a polynomial in \(r^{-1}\) with coefficient of \(r^{-h}\) homogeneous in \(Y\) of degree \(a_0-h\), \(0\le h\le a_0\), of absolute coefficient sum at most
\[
                C_3^{a_0+1} a_0!/(a_0-h)! .
\]
Indeed take the coefficient of \(\xi^\gamma\) times \(\gamma!\) in
\(\exp((|p+\xi|-r)X+i\xi\cdot T)\), using the holomorphic square root near \(p\). Scale \(\xi=r\eta\) and take the term of exponential order \(a_0-h\), using Cauchy on a fixed small \(\eta\)-polydisk. At \(X=0\) the polynomial is just \((iT)^\gamma\). Since each \(\partial_p^\gamma E_p\) is harmonic in \(Y\), its amplitude coefficients satisfy the recurrence in (6) with the corresponding plane data, by equating powers of \(r^{-1}\) at fixed \(v\).

Form the polynomial
\[
       \sum_{j+|\gamma|\le N} r^{-j} b_{j\gamma} H_\gamma
                          =\sum_{a=0}^N r^{-a} P_a(Y).
\]
Each \(P_a\) has degree at most \(N-a\). These coefficients obey the same recurrence and have plane values equal to the truncations of \(b_a(0,T)\) through that degree. In fact \(P_a\) equals the Taylor polynomial of \(b_a\) through degree \(N-a\). Induct in \(a\): for \(a=0\) use the constant transport equation, and at each next step the Laplacian lowers the previous available order by two and the transport primitive from the plane restores one. Uniqueness of the polynomial with those plane data and that \(\mathcal D\)-derivative follows from transversality to the plane.

On a small fixed patch of \(\Gamma\) the sum of the errors is therefore bounded by
\[
       C\sum_{a=0}^N (C_4/r)^a a!\,(C_4|Y|)^{N-a+1}
                           \le C e^{-c_\delta r},
\]
choosing the patch and then \(\delta\) sufficiently small. Here \(\sum r^{-a} b_a=A\) exactly on the patch. We choose the source cutoff supported within this patch, where \(|E_p|\le1\). Integrate after multiplying by \(E_p q\) and use \(c_\gamma=\sum_{j\le N-|\gamma|}r^{-j}b_{j\gamma}\); the geometric bound in (5) follows at once. This proves (5).

### 3. Passing a saturated exponential estimate to every multiplier

Let \(F\) be nonnegative, smooth on the unit circle and extended homogeneously of degree one, with \(F(0)=0\). Its support in angle will be small. For \(B>0\) put
\[
 G_B(p)=B F(p)/(B+F(p)),\qquad W(p)=\exp(\varepsilon G_B(p)).
\]
Fix \(d_0\ge 5\). For a small number \(0<A_*<1\) and a large integer \(N_0\), suppose
\[
           |C(p)|\le A_*(1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/8.    \tag{7}
\]
The assumption (7) here and in the bootstrap is on \(p/r\in I_1\) only, and the conclusion (8) is used on \(p/r\in I_2\). All constants in the following bound are independent of \(A_*,N_0,B,\varepsilon\), provided \(N_0\) is sufficiently large depending on \(A_*\) and \(0\le\varepsilon\le\beta^2\) for sufficiently small \(\beta\):
\[
          |C_A(p)|\le C_6 A_* (1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/4 .
                                                                         \tag{8}
\]
Uniformly for all \(A\) there is arbitrary real rapid decrease, also for each fixed number of derivatives, by the strict support gap and integration by parts in the real cap parameter along \(p/r\), for directions in \(I_1\) and a slightly larger arc within \(I\). For complex \(p'\) with \(|p'-p|\le c r\) the same argument gives
\[
    |C_A(p')|\le C_M(1+r)^{-M}\exp(C|\Im p'|^2/r).                   \tag{9}
\]
Indeed take \(r'=\sqrt{p'\cdot p'}\) on the branch near \(r\). Comparing to the real frequency \(\Re p'\), whose direction remains in \(I\), the real exponent is bounded above by \(-c' r|\eta|^2+C|\Im p'||\eta|\) since \(|r'-|\Re p'||\le C|\Im p'|\). Complete the square. The full phase derivative on the graph in the real frequency direction has modulus bounded below by \(c' r\), and higher derivatives cost \(O_j(r)\). The same bounds apply to \(C\).

For \(m\ge1,\ m\le\delta r\) put \(\alpha=\max(\beta,\sqrt{m/r})\). We may take \(\beta>0\). The estimate (7) implies
\[
       |\partial_p^\gamma C(p)|\le C A_* (1+r)^{-d_0}
                          W(p)^{-1}(C\alpha)^m,\qquad |\gamma|=m.     \tag{10}
\]
Here are details of the complex interpolation. We have \(|\nabla G_B|\le C\), \(|\nabla^2 G_B|\le C/r\) uniformly away from zero, by the chain rule and \(|\nabla F|^2\le C F/r\), the latter by the nonnegative smooth angular function and Taylor's inequality. At any real center near \(p\) restrict the spectrum to a complex line of real unit direction. Multiply by the exponential of the real affine tangent of \(\varepsilon G_B\) minus \(C\varepsilon\zeta^2/r\) in line displacement \(\zeta\). On the diameter of a disk of radius \(c\alpha r\) the result divided by \(C A_*(1+r)^{-d_0}\) is bounded by one by (7). On the semicircle the log modulus is at most \(C\alpha^2 r\) by (9), increasing the lower bound on \(N_0\) depending on \(A_*\). Both halves of the disk have harmonic measure of their circular arc bounded by \(C|\Im\zeta|/(\alpha r)\) in the inner half disk, by odd reflection from the diameter and scaling. The subharmonic bound at imaginary displacements at most \(c' m/\alpha\) is thus \(Cm\) for a small fixed \(c'\). At real shifts of this size the log weight costs \(O(\varepsilon m/\alpha)=O(m)\). Taking real centers at the real parts of the proposed complex displacements gives the bound on a complex polydisk of radii \(c''m/\alpha\). Cauchy's estimate gives (10). Choose the displacement fractions small enough for all real centers and diameters to remain within \(I_1\) when starting in \(I_2\). The diameter ranges stay above \(N_0/8\) by the choice of small constants.

Now take \(\delta\) in (5) small enough that the geometric factors in (10) and (5) are summable in \(m\), also taking \(\beta\) small. The constants in (10) can be fixed before these choices. Further decrease the upper bound on \(\beta\) so that \(\varepsilon G_B(p)\le c_\delta r/2\). The exponential error in (5) is absorbed for \(N_0\) large, proving (8). In particular the same interpolation procedure with (8) as the diameter bound applies to all these spectra above a slightly larger threshold.


### 4. The local Fourier series with analytic coefficients

From now on let \(\lambda\) denote a continuous Fourier variable. For real \(t,z\) near zero, \(a=it\), and \(b\) on a fixed compact part of \(\Re b>0\), the harmonic part of (2), meaning the cosine replaced by one, has symbol
\[
 D_{A,h}(\lambda,\xi;b)=
     -\frac{\lambda^{-h}}{8\pi^2\lambda}\, e^{-b\theta}
             C_A\big((\lambda-\theta)v-\xi u\big),\qquad
          \theta=\xi^2/(4\lambda),                                    \tag{11}
\]
with \(A=1,\ h=0\), integrated over \(\lambda\ge\lambda_0,\ \xi\in\mathbb R\) against \(e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi\), modulo holomorphic functions. Take \(\lambda_0\) large and fixed. The full (2) is the same expression plus terms with \(h\ge1\) and normalized \(A\) as in Section 2, each multiplied outside its Fourier integral by a holomorphic coefficient. At order \(h\) their summed uniform coefficient bounds on a fixed complex target neighborhood are at most \(C^{h+1}/h!\), also allowing dependence on \(v,b\). Choose these neighborhoods on the three patches separately, always avoiding \(s(Z)=0\).

Indeed for independent squared wave number \(H\) the kernel representation with \(A'=a-a_Y,\ B'=b-b_Y,\ z'=z-z_Y,\ Q=A' B'+(z')^2\) uses
\[
 \frac1{8\pi^2}\int_{\lambda_0}^{\infty}\int_{\mathbb R}
       e^{-\lambda A'-B'(\xi^2-H)/(4\lambda)+i\xi z'}\,
                                  \frac{d\xi\,d\lambda}{\lambda}.
\]
For positive real parts of \(A',B'\) and \(\Re(Q/B')>0\), integrate first the Gaussian to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+H B'/(4\lambda))\). On expanding the last exponential in \(H\) use, with \(s_0=Q/B'\),
\[
 \int_{\lambda_0}^\infty \lambda^{-1/2-j}e^{-\lambda s_0}\,d\lambda
 =\Gamma(1/2-j)s_0^{j-1/2}
   -\sum_{l\ge0}\frac{(-s_0)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian integral at \(j=0\). The half-integer denominators give normally convergent remainder series, holomorphic for bounded \(H\), \(\Re B'>0\), all \(A',z'\). The identity \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives \(\cos\sqrt{HQ}/(4\pi\sqrt Q)\) for the other terms with the required branch. Substitute \(H=\kappa_{\rm eq}^2/(s(Z)s(Y))\). At order zero in \(\exp(B'H/(4\lambda))\) the source exponent is
\((\lambda+\theta)X_Y+i((\lambda-\theta)v-\xi u)\cdot T_Y\);
the real frequency has length \(\lambda+\theta\). At positive order \(h\) take the source multiplier \((b-b_Y)^h/s(Y)^h\), normalized in its fixed analytic neighborhood, and the target factor \(s(Z)^{-h}\) with the scalar constants. This proves (11) with the stated coefficients. For the complex source the Gaussian in real \(\xi\) before integration has additional real exponent bounded by \(C|\xi||\eta|^2\), absorbed with part of the Gaussian and the longitudinal strict support term \(c\lambda|\eta|^2\) by shrinking the cap patch. This justifies absolute convergence for \(\Re a>0\). For passage to the limit use the uniform real rapid decrease detailed below. The formulas on complex target neighborhoods used for remainders concern the analytic factors only, until decay of the main spectra is established.

Here are details of the sampling used below. For \(1\le\omega\le2\), large integer \(N_0\), and small fixed \(c_*>0\), replace each continuous integral modulo an analytic function near the origin by the smooth series
\[
 T_{A,h}=\omega\sum_{\substack{l\ge N_0,\ j\in\mathbb Z\\
                              |j|\le c_*\omega l}}
           D_{A,h}(\omega l,j;b)e^{-i\omega l t+i j z}.              \tag{12}
\]
Its real absolute coefficient sum tends uniformly to zero as \(N_0\to\infty\); it is analytic off the torus origin. The local remainders and the analytic bounds off any fixed neighborhood of the origin are uniform for fixed \(N_0\) in all these parameters including \(A,h\).

Choose \(c_*>0\) so small that for all output directions in a fixed small arc about \(v_0\), the directions in (11) for \(|\xi|\le 3c_*\lambda\) belong to a compact subarc of the interior of \(I_2\). The output arc for (3) may be further reduced without changing this choice. Off \(|\xi|\le 2c_*\lambda\), use the elementary bound
\[
           |C_A(p')|\le C\exp(\sigma(\lambda+\xi^2/\lambda))
\]
for the frequencies of (11), including small complex shifts of size at most a small fixed multiple of \(\lambda\) in \(\lambda,\xi\). This follows from the exact square root \(\lambda+\theta\), the same size bound for the frequency, and an arbitrarily small fixed \(\sigma>0\) by first choosing a sufficiently small source support. Choose it so that the Gaussian \(e^{-b\theta}\) absorbs this cost with a fixed strict margin on that complement, also for sufficiently small relative shifts. Thus the real rapid decrease needed above follows from (9) in the cone and Gaussian decay elsewhere. The choices require lower bounds for \(\Re b\) and upper bounds for \(|b|\) only on fixed compact disks and do not use the eventual angular radius of the exponential gain.

More precisely, on complex shifts of \(\lambda,\xi\) of size at most \(\eta\lambda\), with real initial \(\lambda\ge\lambda_0\), the symbol in (11) has bound
\[
                    C\exp(C\eta^2\lambda-c_2\xi^2/\lambda).            \tag{13}
\]
In fact the argument of \(C_A\) moves by \(O(\eta(\lambda+\xi^2/\lambda))\) and its analytic square root remains \(\lambda+\theta\) in the shifted variables. For \(|\xi|\le 2c_*\lambda\) use (9) and absorb the \(\eta^2\xi^2/\lambda\) loss and the change \(O(\eta(\xi^2/\lambda+|\xi|+\eta\lambda))\) of the Gaussian exponent into the displayed bounds. Elsewhere use the preceding small-support bound and the strict Gaussian margin. The factor \(\lambda^{-h}\) has modulus at most one on these complex neighborhoods. The same exponential estimate with polynomial prefactors holds for any fixed derivatives by Cauchy on small disks. At shifts of size at most \(M\log\lambda\) with any fixed \(M\) we still have arbitrary polynomial decrease for \(|\xi|\le C\lambda\) by (9) and the Gaussian, also for fixed derivatives.

For detail on localization, smooth the lower end of the \(\lambda\) cutoff on a fixed compact interval. This changes the integral by an analytic function because of Gaussian decay in \(\xi\). The resulting spectrum is Schwartz on the real plane. Its inverse integral is analytic off the origin and on \(|(t,z)|\ge r_0>0\) extends to complex balls of a fixed radius there with bound \(C_{r_0}(1+|(t,z)|)^{-4}\). To see this first multiply by \((1+t^2+z^2)^2\) by integrating by parts on the spectrum. The compact \(\lambda\)-transition is bounded on fixed small strips. Above that transition, for center \(w=(t,-z)\), deform the two frequency coordinates by the imaginary vector \(-i\eta\lambda w/|w|\). The damping from the phase is \(e^{-\eta\lambda|w|}\), which dominates (13) for \(\eta\) small depending on \(r_0\), even with small complex changes of \(w\), using the remaining Gaussian for the \(\xi\) term. The finite lower edge swept out by the deformation has bounded integral by the same Gaussian and nonpositive real phase at the center. The deformation is justified on truncated rectangles by Stokes for the holomorphic two-form. On the moving end at \(\lambda\to\infty\) for intermediate shift size \(\eta'\lambda\), the near-zero shift portion \(\eta'\lambda\le M\log\lambda\) admits arbitrary polynomial decay by the same integration by parts on the source chart for \(|\xi|\le C\lambda\), since the imaginary part of the phase derivative remains comparable with \(|p|\), and (13) away from this range is Gaussian. On the rest take \(M\) large and use the phase damping. The \(\xi\)-ends go to zero by the Gaussian at each fixed finite \(\lambda\) truncation. First prove equality at real centers, then use the deformed representation for the local holomorphic extension. Division by \((1+t^2+z^2)^2\) gives the asserted bound.

Periodize this inverse integral with periods \(2\pi/\omega,2\pi\). All noncentral copies sum analytically near zero by the bound just obtained. Fourier integration of the periodization gives the sampled coefficients with factor \(\omega\) in (12), by ordinary Fourier inversion. Removing any remaining finite lower band of longitudinal indices changes it by an analytic function. Removing the indicated off-cone terms changes it by another analytic function by the real Gaussian bound. This proves all assertions, including uniform smallness by real rapid decrease.

### 5. A torus product estimate

For clarity we give the nonlinear Fourier argument explicitly, adapting the supporting-plane calculation of the native investigation (Propositions 265–267). The labels S1–S4 below are local to this section. Temporarily write \(N=N_0\), \(A=A_*\), and \(n\) in Fourier indices for an integer, unrelated to the support normal. Use any of the scalar tails in (12), with either component, any normalized source multiplier and any \(h\ge0\). We write \(C_{\rm src}\) for the corresponding scalar spectrum in (11). Use the output arc and cone of Section 4, so all real frequencies being sampled are in a compact subarc of the interior of \(I_2\). Small difference rectangles and their small relative enlargements in the interior estimates below stay within \(I_2\), by decreasing the fixed fractions. On \(I_2\), by (8)
\[
         |C_{\rm src}(p)|\le C A(1+|p|)^{-d_0} W(p)^{-1},
                     \qquad |p|\ge N/4 .                                \tag{S1}
\]
Take \(0<\beta\) small, \(\beta N\le1\), \(0\le\varepsilon\le\beta^2\). Write \(Z_1=e^{-i\omega t}-1,\ Z_2=e^{iz}-1\), and let \(Z^s\) be any product of \(s\) such factors. For \(j\ge1,\ s\ge0,\ j+s\le c\beta^2 L\), with a small fixed \(c\), we have
\[
 |[Z^s T_1\cdots T_j]_{L,0}|
 \le (C A)^j(C\beta)^s(1+L)^{-d_0-1}\, W(Pv)^{-1},\qquad
      P=\omega L,\quad 1\le\omega\le2.                               \tag{S2}
\]
Brackets denote Fourier coefficients on this torus in the convention of (12). Uniformity includes \(b\) on the indicated compact sets, and all \(h\), since each extra factor \((\omega l)^{-h}\) is at most one in modulus even on the complex disks used below. The constants are independent of \(A,N,\beta,\varepsilon,B,\omega\) under our choices. We always test in the direction \(v\) chosen anew at the output.

For \(l\ge N\) set \(p_{ln}=(\omega l-(n^2)/(4\omega l))v-nu\).

Put \(D=(i/\omega)\partial_t\), so its eigenvalue on a series term is \(l\). For \(m\ge0\), the coefficient of \(Z^m D^m T\) at indices \((l,n)\) is a mixed backward difference of order \(m\) of \(l^m[T]_{l,n}\), up to sign. It vanishes for \(l<N\). We claim that for \(l\ge N\) its absolute value is bounded by
\[
 CA(1+l)^{-d_0-1}(C\beta)^m(l+m/\beta^2)^m
 \max_{\mathcal I}\left\{ W(p_{l'n'})^{-1}e^{-c_1(n')^2/l'}\right\},   \tag{S3}
\]
where \(\mathcal I\) uses lattice indices in the tail cone and cutoff with \(0\le l-l',n-n'\le m\) (both differences in this interval). An empty maximum means zero. The constants in the Gaussian can be decreased a fixed number of times. For \(m=0\) this follows immediately from (S1) and (11).

Here are details of the gain for \(m>0\). If \(m\ge c_0 l\) with a fixed small \(c_0>0\), the triangle estimate on differences suffices, since \((1+l)/(1+l')\le1+m\) and \(\beta(l+m/\beta^2)\ge m/\beta\). The same estimate works when \(l\le 2N\) since \(\beta l\le2\). For remaining indices with \(|n|\ge c_* \omega l/2\), take \(c_0\) small enough that all contributing \(|n'|\ge c_* \omega l/4\). Retain half the real Gaussian and use the other half \(e^{-c_2 l}\). This pays for \((C\sqrt{m/l})^m\) since \((m/2)\log(l/m)\le c_2 l+C_2 m\) with a fixed \(C_2\). In every case \(\sqrt{m/l}\le \beta+m/(\beta l)\). Thus the sharp cutoff causes no boundary loss. In the remaining case \(m<c_0l,\ |n|<c_*\omega l/2,\ l>2N\), the whole difference rectangle is in the uncut range.

To bound derivatives on this rectangle set \(\alpha=\max(\beta,\sqrt{m/l})\). Work at any real point of the rectangle in the two frequency variables, using the same formula for the symbol without the lattice sampling. Its frequency \(p_0\) has length comparable to \(l\). We first show that within complex displacements \(O(m/\alpha)\) in these variables the continued spectrum satisfies
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}W(p_0)^{-1} e^{C m}.                      \tag{S4}
\]
For clarity, real rapid decay and (9) of Section 3 can be combined to the stronger bound
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}\exp(C|\Im p|^2/l)
\]
for real part comparable to \(l\) and \(|\Im p|\) a sufficiently small fraction of \(l\), by increasing the lower bound on \(N\). Indeed integration by parts on the wall chart along the real tangential frequency still has denominator comparable to \(l\), the derivatives of the exponent are \(O_j(l)\), and the modulus has the completed-square bound. Use more than \(d_0\) integrations, with compact support in the chart. This avoids any interpolation loss in polynomial factors.

In these two frequency variables take any real center near the rectangle and restrict to a complex line through it with real unit direction, variable \(\zeta\). The log weight \(\varepsilon G_B(p)\) on the real interval has a real affine tangent with error at most \(C\varepsilon|\zeta|^2/l\), by the derivative bounds and the rational frequency parametrization. Multiply the spectrum by the exponential of that affine function minus \(C\varepsilon\zeta^2/l\), and divide by \(CA(1+l)^{-d_0}\). Its modulus on the real diameter is at most one by (S1). On the semicircle of radius \(c_3\alpha l\) it is bounded by \(\exp(C\alpha^2 l)\) using the preceding complex bound and \(\varepsilon\le\alpha^2\). In the inner half disk the harmonic measure of the circular arc is at most \(C|\Im\zeta|/(\alpha l)\), by scaling and odd reflection of the harmonic measure across the interior diameter. Apply the two-constants estimate in both halves. At imaginary displacements at most \(c_4 m/\alpha\) this gives the exponent \(Cm\). Real motions of the center of this size cost at most \(C\varepsilon m/\alpha\) in log weight. Taking the real center at the real part of any proposed complex argument gives (S4) for a fixed small radius factor, sufficient for bidisk Cauchy estimates.

On the same bidisk the Gaussian factor in the symbol has bound \(C\exp(-c n^2/l+Cm)\), by absorbing the mixed term and using \((m/\alpha)^2/l\le m\). The \(l^m\) multiplier costs at most \((Cl)^m\). Derivatives of total order \(m\) thus cost at most \(m!(C\alpha/m)^m\le (C\alpha)^m\) times these bounds. Express the differences as unit-step integrals of the derivatives. The weight at the rectangle and at a lattice corner differs by at most \(e^{Cm}\), and the Gaussian comparison costs at most \(e^{Cm}\) upon decreasing its constant. Since \(\alpha l\le\beta(l+m/\beta^2)\), (S3) follows.

We next distribute these gains without selecting a distinguished large internal frequency. Apply \(D^s\) to the whole expression on the left of (S2), then divide its target coefficient by \(L^s\). Say \(r\) derivatives hit the \(s\) factors of \(Z^s\). There are at most \(\binom{s}{r}s^r\) choices of these derivatives and their assigned factors, all differentiated nonconstant terms being unit monomials or zero. At least \(s-r\) undifferentiated factors remain. Distribute one of these to each derivative hitting a tail. Reserve any extra \(Z\)'s as ordinary trigonometric polynomials. The resulting monomial shifts have size at most \(s\) in each coordinate and total absolute coefficient cost at most \(2^s\). For the \(j\) tails the derivative counts \(m_i\) sum to \(s-r\), with multinomial coefficients, and (S3) applies individually.

In every convolution term \(\sum l_i\) is between \(L-s\) and \(L\), and the corresponding maximizing \(l'_i,n'_i\) of (S3) satisfy \(|\sum l'_i-L|+|\sum n'_i|\le 4s\). To compare weights use homogeneity **before saturation**. For those indices,
\[
 F(p_{l'_i n'_i})=\omega l'_i F(v)-n'_i\partial_u F(v)
                  +O((1+(n'_i)^2)/l'_i).
\]
Summing, and using subadditivity and monotonicity of saturation, gives
\[
 G_B(Pv)\le\sum_i G_B(p_{l'_i n'_i})
                   +C\left(s+j+\sum_i(n'_i)^2/l'_i\right).
\]
Consequently the weight factors can be replaced by \(W(Pv)^{-1}e^{C(s+j)}\) times a remaining Gaussian, for sufficiently small \(\beta\). The remaining Gaussian is treated below before summing the indices.

The factors in the derivative sum obey, with \(x^{\overline h}=x(x+1)\cdots(x+h-1)\),
\[
 (l_i+m_i/\beta^2)^{m_i}
        \le C^{m_i}\beta^{-2m_i}(1+\beta^2 l_i)^{\overline {m_i}}.
\]
This follows by comparing the \(j'\)-th factor to \((\beta^2 l_i+m_i)j'/m_i\). The multinomial sum of the rising factorial products is
\((j+\beta^2\sum l_i)^{\overline {s-r}}\), by expanding \((1-x)^{-\gamma}\). After the powers of \(\beta^{-2}\) this costs at most \((C L)^{s-r}\) under the size condition in the statement.

For the Fourier convolution estimate one may separate the Gaussian from this multinomial sum uniformly, even for \(m_i>l_i\). Indeed (S3) with \(n'_i\) in the cone implies \(|n_i|\le C l_i+m_i\). For \(|n_i|\le 2 C l_i\) the inequality \(n_i^2/l_i\le C'((n_i')^2/l'_i+m_i)\) follows by splitting \(m_i\ge l_i\) and its complement. For larger \(|n_i|\) the factor \(e^{-c_5|n_i|}\) can be inserted at cost \(e^{C' m_i}\). Thus independent summable factors can always be retained of the form
\[
                 (1+l_i)^{-d_0-1}
          \exp(-c_6\min(n_i^2/l_i,|n_i|)).
\]
Their convolution at the shifted target is bounded by \(C^j(1+L)^{-d_0-1}\): one longitudinal index is at least \((L-s)/j\), use its pointwise bound and sum the others in \(\ell^1(\mathbb Z^2)\), absorbing the polynomial in \(j\). This bound does not depend on the particular allocation of the order, and the rising-factorial sum above applies pointwise before summing the indices.

Combining and dividing by \(L^s\), the remaining factor is at most
\[
       C^s\sum_{r=0}^s\binom{s}{r}(s/L)^r\beta^{s-r}
                  \le(C'\beta)^s .
\]
This proves (S2).

### 6. Two residues and the uniform exponential bound

Keep \(N=N_0,\ A=A_*\), and use \(F\) supported on a sufficiently small angular interval about the given direction, positive on a smaller interval. For each of the two circles in (3) write the corresponding field as \(H+T\), dropping the patch index for this calculation. Here \(T\) is the sum of all tails in (12) with their analytic coefficients from Section 4; it includes the harmonic tail with multiplier one. Thus \(H\) is holomorphic near the real rectangle, uniformly in \(v,\omega,b\) for fixed \(N\), and \(T\) is uniformly small there on the real rectangle for large \(N\). The first entry \(H_1\) stays uniformly separated from zero on the circles, with bound independent of large \(N\). Shrink analytic neighborhoods depending on \(N\) to retain these bounds to a fixed factor. Expand the quotient on the real rectangle as
\[
 \frac{H_2}{H_1}
   +\frac{T_2}{H_1}-\frac{H_2T_1}{H_1^2}
   + \sum_{j\ge2}\left(
      \frac{H_2(-T_1)^j}{H_1^{j+1}}
       +\frac{T_2(-T_1)^{j-1}}{H_1^j}\right).
\]
Expand each \(T\) into its analytic coefficients times the individual periodic tails. Summed over all multiplier choices for a fixed \(j\), the suprema of the coefficients on the analytic neighborhood are bounded by \(K^{j+1}\), \(K\) independent of \(N\), because \(\sum_h C^{h+1}/h!\) is finite. Expand these analytic coefficients in \(Z_1,Z_2\) from Section 5. The sums of absolute Taylor coefficients at degree \(s\) are bounded by \(K^{j+1}D_N^s\), for \(D_N\) finite at each fixed \(N\). The coordinates are uniformly comparable for \(1\le\omega\le2\).

We justify passage from this **local** identity to estimates of global Fourier coefficients. Choose a small inner box and a larger box strictly inside the real patch, in torus coordinates \((\omega t,z)\), on which the Taylor tails of any such coefficient beyond order \(S\) are bounded by \(K^{j+1}2^{-S}\). Use a cutoff equal to one on the inner box supported on the larger, bounded between zero and one and with derivatives in the first coordinate of order \(h\le M\) bounded by \((C_N M)^h\). For instance convolve the indicator of an intermediate box with \(M\) normalized short intervals of width proportional to \(1/M\) in each variable and a smaller smooth mollifier, staying within the margins. Differentiating one interval per derivative proves the estimate. The cutoff is understood as a function on the real torus.

Take \(M=\lfloor c_N L\rfloor\) with \(c_N>0\) small. The analytic term with \(j=0\), times the cutoff, has coefficient at \((L,0)\) bounded by \(C_N e^{-\tau_N L}\) by integrating by parts \(M\) times and using Cauchy bounds. For \(j\ge1\) truncate the expansion at \(j\le J,\ s\le S\), with \(J=S=\lfloor\kappa L\rfloor\) and \(\kappa>0\) small. Since the tails have arbitrarily small real sup norm for large \(N\), the errors on the larger box are \(O(2^{-S}+2^{-J})\), after taking \(N\) sufficiently large independently of \(\kappa\). Now replace the cutoff by one on the truncated terms. The difference is supported away from the origin. There the periodic tails are analytic with fixed uniform bounds depending on \(N\), by Section 4. All estimates are taken after summing the absolute analytic coefficient bounds for the individual tails. Thus the coefficient error for each term of orders \(j,s\), including its Taylor coefficient, is bounded by
\[
         C_N^{1+j+s}(C_N M/L)^M.
\]
Indeed on a fixed smaller complex neighborhood away from the origin all its analytic factors together have sup norm at most \(C_N^{1+j+s}\); take derivatives by Cauchy and use the cutoff bounds. The order-zero estimate for the complement of the cutoff needs no differentiation at its inner zero region. Choose \(c_N\) sufficiently small and then \(\kappa\) sufficiently small. The sum of these errors is exponentially small in \(L\), uniformly in \(v,\omega,b\). This proves the replacement, with some positive rate depending on the choices. No global division by \(Y_1\) was used.

Assume (7) for one saturation parameter \(B\). Take \(\beta\) small enough with \(\beta N\le1\), \(C\beta D_N\) sufficiently small, and decrease \(\kappa\) so that \(J+S\le c\beta^2 L\). Use (S2) and integrate over either contour. The parts with \(j\ge2\) or \(j=1,\ s\ge1\) cost at most
\[
          C_7(A^2+A\beta D_N)(1+L)^{-d_0-1} W(Pv)^{-1},\qquad
                             P=\omega L .                             \tag{14}
\]
This follows by summing geometric series for small \(A\), with \(C_7\) independent of \(N,\beta,B,A\). For \(j=1,\ s=0\), only the chosen output frequency is tested, so each positive \(h\) contributes the further factor \(P^{-h}\) in (11). These terms together cost at most \(C_8 A P^{-1}(1+L)^{-d_0-1} W(Pv)^{-1}\) for \(L\ge N\) by (8) and the summable coefficient bounds. Thus only the harmonic part remains.

In test 1 specifically multiply (3) by the real cutoff, take coefficient \((L,0)\), and use the preceding estimates on its zero value. The two harmonic linear terms are the scalar \(-\omega/(8\pi^2 P)\) times the matrix with rows
\[
     \frac{1}{2\pi i}\int_{\gamma_i}
      \left(-\frac{H_2(0,0;b)}{H_1(0,0;b)^2},
                        \frac{1}{H_1(0,0;b)}\right)\,db
\]
acting on \(C(Pv)\). In fact \(\xi=0\) gives \(\theta=0\) exactly. At the initial direction, as \(N\to\infty\) these rows tend uniformly in \(\omega\) to
\[
                  \frac{1}{R_{i,1}}\left(-\frac{R_{i,2}}{R_{i,1}},1\right),
                  \qquad R_i=\partial_b Y_i
\]
at the corresponding roots, by uniform convergence on the contour and the residue formula for a common simple zero. They are independent by hypothesis. In a smaller fixed angular interval they therefore have a uniform inverse bound for all large \(N\), by continuity of the actual contour integrals and uniform smallness of the real tails. The support of \(F\) is chosen within this interval. The inverse bound can be fixed before the smallness choices below.

For (3') use the same estimate with only the linear term. In detail the analytic term is the low part \(H_j/(b-d)\), and the only tail coefficient in component \(j\) before expanding (12) is \(1/(b-d)\). The denominator is bounded away from zero on the circle in a fixed analytic neighborhood, independently of \(N\). Thus the coefficient bounds, Taylor truncation, cutoff replacement and (14) apply with no terms having two or more tails, retaining the \(s\ge1\) part for one tail. For \(s=0\) the positive orders \(h\) still cost the extra factor \(P^{-1}\), and the two harmonic signal rows in place of the displayed matrix are exactly the coordinate rows, since
\[
                \frac1{2\pi i}\int_{\gamma}\frac{db}{b-d(0,0,v)}=1.
\]
The uniform invertibility needed in the rest of the argument follows in either case.

Choose \(A>0\) sufficiently small that (14)'s quadratic cost after inversion and multiplication by \((1+P)^{d_0} W(Pv)\) is at most \(A/8\). Choose \(N\) sufficiently large for all the estimates above and so that the unweighted supremum \((1+r)^{d_0}|C(p)|\) on \(I_1\) at \(r\ge N/8\) is below \(A/8\). Choose \(\beta\) sufficiently small as above so the other part of (14) costs at most \(A/8\), then the truncation and localization constants. For each large \(r\) choose an integer \(L\) with \(r=P=\omega L,\ 1\le\omega\le2\). The positive-\(h\) cost is at most \(A/8\) for sufficiently large \(r\). The localization errors are exponentially small with constants now fixed independently of \(\varepsilon,B\); since \(G_B\le C r\), we can take \(0\le\varepsilon\le\varepsilon_0\le\beta^2\) so that these errors after inversion and weighting also cost at most \(A/8\) at all sufficiently large \(r\). On the remainder of \(I_1\) outside the output interval the weight is one. On the remaining bounded range decrease \(\varepsilon_0>0\) again so that the weighted supremum stays below \(A/2\) there, uniformly in \(B\).

We have improved the bound (7) to \(A/2\). At \(\varepsilon=0\) the strict starting bound holds. For each fixed \(B\) the weighted supremum is continuous in \(\varepsilon\) since \(G_B\le B\). It therefore stays below \(A\) up to \(\varepsilon_0\) for every \(B\). Let \(B\to\infty\); (7) and (8) now give exponential decay on a smaller angular interval of \(C\) and **all** the required \(C_{\rm src}\), uniformly in the unit multiplier class.

### 7. Continuation

Use (11) at the third transformed point, on compact \(b\)-neighborhoods in \(\Re b>0\). The third patch and its coefficient sizes were fixed before the estimates. For \(|\xi|\le c'\lambda\) with small \(c'>0\), the frequency direction stays in the interval of exponential decay. For \(|\xi|>c'\lambda\), the Gaussian together with (9) in the fixed cone and the small-support bound beyond it gives exponential decay in \(\lambda+|\xi|\). All the integrals therefore converge holomorphically on a full complex neighborhood of \(a=z=0\), using synthesis \(e^{-\lambda a+i\xi z}\); the analytic coefficients are summable there. The remainder is holomorphic there already. Equality with the true fields on the open side follows from their representation on the open part in Section 1 and holomorphic uniqueness on the local side. Invert the analytic coordinates and nonzero factors. The receiving point was arbitrary, so this proves both tests on the marked line.


## Appendix B. An analytic prescription on a moving common zero with an unrestricted third variable

### Local statement

Let \(a,b,t\) be three complex coordinates. On small disks in \(a,t\) times the open side of a smooth plane arc in \(b\) let a pair \(Y=(u,v)^t\) be holomorphic, smooth up to the arc, solving
\[
                Y_{ab}=V(a,b)Y+W(a,b)Y_{tt}.                       \tag{1}
\]
The scalar coefficients are holomorphic through the edge and \(W\ne0\). Work locally on a graph \(a=A(b,t)\) holomorphic on the open side and smooth up to the arc, with \(Y=0,\ u_a\ne0\) there, also on the edge. Assume the following prescription with a **nonconstant** function \(P(a,t)\) holomorphic on a neighborhood of the indicated interior variables, including those at the limiting graph:
\[
                    v_a=P(a,t)u_a\quad\text{on the graph}.           \tag{2}
\]
The graph itself is unknown. Then either \(Y\) extends jointly through the edge at graph points over a relatively open nonempty part of the arc and a transverse disk, or
\[
                      v_a=P(a,t)u_a
                  \quad\text{as an ambient holomorphic identity}.    \tag{3}
\]
Statements are local, allowing all neighborhoods to be shrunk. In particular if (3) fails, every subarc with the stated hypotheses has a smaller subarc of extension.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any such original experiment at \(k>0,\ |d|=1\), any axis and local cylindrical variables \(r,z,t\) (radius, height, azimuth), allowing complex values, \(r\ne0\). Set
\[
   a=r+iz,\qquad b=r-iz,\qquad
   Y=\sqrt r\, (U_H,\overline{U_H})^t.
\]
Take joint analytic continuations from the real end, away from the complex axis \(a+b=0\), using a local square root and continuing the physical conjugate as a holomorphic function. Either coordinate order and any common constant invertible change of component basis are allowed. If the continuation and root have the stated side regularity, and (2) holds, the extension alternative is compulsory. The nonconstancy assumption on \(P\) can be dropped if the common graph has a noncharacteristic open part. In particular this last condition holds on a connected analytic continuation of a regular common graph issuing from a smooth real zero sheet with nonzero gradient, when continuing through regular graph charts.

Thus the conormal quotient on one such ordinary graph at a nowhere extendible product edge cannot be prescribed by another interior branch if that prescription is analytic in the interior coordinate and the azimuth. The hypotheses about the side, graph and prescription are not assumed to hold for arbitrary data.

### Local proof

### 1. A quantitative analytic evolution observation

Write \(l=a-A(b,t)\), and center \(t\) at a fixed point, denoted by zero. Subscripts on functions of \(b,l,t\) use these variables fixed except for the one differentiated. Denote integration from 0 to \(l\) by \(I\), evaluation at \(l=0\) by \(E\), and \((f-Ef)/l\) by \(S f\), regarding an evaluated function as independent of \(l\). We give the estimates for the analytic evolutions used below.

For coefficients \(f_{jm}\) of \(l^jt^m\) take
\[
 \|f\|_R=\sum_{j,m\ge0}|f_{jm}|\frac{j!\,m!}{(j+m)!}R^{j+m}.
\]
This is a Banach algebra by the binomial inequality (choose \(j\) and \(j'\) elements in two separate groups before allowing arbitrary choices of \(j+j'\)). It is bounded by the absolute series norm and dominates that norm at \(R/2\). Use the same space for functions of \(t\) only by inclusion. Evaluation \(E\), constants and extraction of finitely many fixed Taylor coefficients at \((0,0)\) are bounded uniformly when \(R\) ranges in \([R_0,R_1]\) with \(0<R_0<R_1\) small, as are multiplication by \(l\), \(I\) and \(I f/l\). The following operators from radius \(R\) to radius \(s\), \(R_0\le s<R\le R_1\), have norm at most \(C/(R-s)\):
\[
          \partial_l,\quad\partial_t,\quad S,\quad
                  I\partial_{tt},\quad
                  l^{-1}I(l\,\partial_{tt}\,\cdot\,).                \tag{4}
\]
For total degree \(n=j+m\) each lowers degree by one and has coefficient cost at most \(n\) after including the factorial weights. For instance \(S\) has ratio \(n/j\) when \(j>0\); the last two operators have weighted ratios \(n\) and \(n(j+1)/(j+2)\) on monomials with \(m\ge2\). Use \(n s^{n-1}(R-s)\le R^n\). These estimates are for a full transverse disk. Treating \(I\partial_{tt}\) as a bounded operator in a fixed ordinary sup norm would not be justified.

Here is a precise consequence. For an unknown finite tuple \(X\) in these spaces let
\[
                      X_b=G(b,X).                                   \tag{5}
\]
It suffices that \(G\) be holomorphic on a fixed small ball about the initial data at every radius \(R\) above, taking values at the smaller \(s\) with bound \(C/(R-s)\), compatibly on restriction. All balls may have a common radius as measured at their respective \(R\). Then one has analytic solutions with a positive time radius at some smaller fixed spatial radius, uniformly if these constants, radii and the time disk for the right side are uniform. We include the series argument for this observation.

Let \(\zeta=b-b_*\), \(X=X_*+\sum_{j\ge1}X_j\zeta^j\). Expand \(G\) at \((b_*,X_*)\). Its \((p,h)\)-term (power of \(\zeta\), multilinear degree in \(X-X_*\)) has operator bound \(C D^{p+h}/(R-s)\) by Cauchy estimates and polarization. Indeed the multilinear norm is at most \(h^h/h!\) times the homogeneous polynomial norm by taking the coefficient of the product of \(h\) scalar variables of radii \(1/h\). The constants can thus be fixed uniformly. Compute \(X_{n+1}\) from the degree \(n\) coefficient divided by \(n+1\). With \(R_1\le1\), suppose
\(\|X_j\|_s\le M_j/(R_1-s)^j\) for the earlier positive indices, at every \(s<R_1\). Estimate the right side at input radius \(R=s+(R_1-s)/(n+1)\) for \(n\ge1\), and \(R=R_1\) for \(n=0\). For \(p+\sum j_i=n\) this costs, after division, at most
\[
           \frac{e C D^{p+h}}{(R_1-s)^{n+1}}\,\prod_i M_{j_i}
\]
because \((1+1/n)^n\le e\). Choose the \(M_j\) from the scalar power series
\[
              M(x)=\frac{x e C}{(1-Dx)(1-D M(x))},\qquad M(0)=0.
\]
It converges by the analytic implicit theorem and has nonnegative coefficients. This proves the bounds, convergence at all smaller radii for small \(\zeta\), and (5) by substitution, leaving a radius margin to apply the right side. Recursion gives uniqueness among analytic germs.

We shall always start at interior \(b_*\) close to a chosen smooth edge point. All initial functions in our applications are uniformly holomorphic on fixed spatial polydisks and converge there on smaller disks up to the edge. Thus taking \(R_1\) sufficiently small gives uniform norm bounds, also for inverses of the required functions with nonzero central values. Analytic functions of bounded unknowns near their central values are defined by convergent algebra series, since the nonconstant coefficient tails can be made uniformly small and we can use a small ball about the data. Time-dependent analytic coefficients are uniform for \(b\) near the edge point. The evolution agrees with the given solution near \(b_*\) by recursion, using smaller spatial radii if needed. Taking \(b_*\) along the inward normal sufficiently close to the edge gives extension across it. More explicitly the uniform time disk contains a fixed small edge chart and the segment from \(b_*\) to the edge, and the base and chart can be taken in a common small connected one-sided chart. Analytic identity there identifies the incoming branch. One may always shrink spatial disks so the inverse shift \(l=a-A(b,t)\) and the given functions are defined on common neighborhoods during this comparison.

### 2. The first divided equation

Put \(B=A_t,\ L=A_b,\ v_*=V(A+l,b),\ w=W(A+l,b)\), and
\[
       Q=Y_a(A+l,b,t),\qquad  Y(A+l,b,t)=I Q .
\]
By the chain rule at fixed original \(a\), the transverse derivative is \(\partial_t-B\partial_l\). Thus
\[
 Q_b=(L+w B^2)Q_l-2 w B Q_t-w B_t Q
                      +v_* I Q+w I Q_{tt}.                           \tag{6}
\]
Already, if \(A\) is analytic through a piece of the edge, (6) gives extension by Section 1 with known \(A,B,L\). This covers \(A_b\equiv0\), since then \(A\) is independent of \(b\). Suppose from now on \(A_b\not\equiv0\).

Define
\[
   q=Q_1,\qquad p=P(A,t),\quad p_1=P_t(A,t)+P_a(A,t)B,\quad
   h=(Q_2-pq)/l .
\]
The quotient is holomorphic and smooth to the edge by (2) and the integral formula for a divided difference. Here \(p_1=p_t\) on the actual solution. Put
\[
      p_2=P_{tt}(A,t)+2B P_{at}(A,t)+B^2 P_{aa}(A,t)+P_a(A,t)B_t .
\]
Subtract \(p\) times the first equation (6) from the second and move \(p_b q=P_a(A,t)Lq\) to the right. With \(P_a\) in the next formulas evaluated at \((A,t)\) this gives
\[
\begin{split}
 l h_b={}&(L+wB^2)(h+l h_l)-2wB l h_t-wB_t l h
             + v_* I(l h)+ w I(l h_{tt})\\
          &+w\big(p_2 I q+2p_1 I q_t-2B p_1 q\big)-P_a L q .           \tag{7}
\end{split}
\]
In particular
\[
            (Eh-P_a E q)L=(Ew)\big(2B p_1 E q-B^2 E h\big).           \tag{8}
\]

Suppose first that \(Eh-P_a E q\) is not identically zero. Find a boundary point where it does not vanish. Indeed, if a holomorphic function on the one-sided product, continuous to the edge, vanishes there on an open subarc times a transverse disk, it vanishes inside. Fix \(t\), extend by zero, use the distributional Cauchy-Riemann equation with zero jump and then identity. This argument also shows that finitely many nonidentically zero factors can be made simultaneously nonzero at an edge point, by taking their product.

Take (8) for \(L\) by division. Evolve \(A,B,q,h\) by \(A_b=L,\ B_b=\partial_t L\), (6) for \(q\), and (7) with \(S\) applied to its right side for \(h_b\). This is (5). To check the derivative losses, \(L\) uses only evaluations, products, analytic substitution and division with nonzero denominator, all bounded on a fixed ball. Its \(t\)-derivative costs one loss as in (4). In (7) the terms with explicit factor \(l\) lose it by cancellation. For the rest, \(S[(L+wB^2)h-2wB p_1 q-P_a L q]\) has one loss by (4). The remaining primitives divided by \(l\) have at most one loss, since \(p_2\) contains just the single derivative \(B_t\), \(I q/l\) is bounded, \(I q_t/l\) costs one derivative and \(I(l h_{tt})/l\) is in (4). No two such losses are multiplied in one term. The bounds hold on the whole ball with \(A,B,q,h\) independent, since the right sides use the displayed algebraic formulas and \(S\). They coincide with the equations on the incoming solution. This proves extension in this case, reconstructing the pair by integrating \((q,pq+l h)^t\).

### 3. Reduction of every higher degeneracy to one scalar

It remains to treat \(Eh=P_a E q\) identically. From (8), \(Ew\ne0,\ E q\ne0\), we obtain
\[
                   B\big(2P_t(A,t)+P_a(A,t)B\big)=0 .               \tag{9}
\]
Either \(B=0\) identically or the second factor is identically zero. In the latter case \(P_a(A,t)\) cannot vanish identically. Otherwise \(P_t(A,t)\) vanishes too, and \((b,t)\mapsto(A(b,t),t)\) has open image somewhere since \(A_b\not\equiv0\), contrary to nonconstancy. Consequently about suitable boundary points we have
\[
        A_t=F(A,t),\qquad F=0\quad\text{or}\quad F=-2P_t/P_a
\]
with \(F\) analytic. Center \(t=0\) at the chosen transverse point. The solution of this scalar analytic ordinary differential equation with value \(\xi\) at zero has the form \(D(\xi,t)\), holomorphic jointly near the chosen data, by ordinary analytic existence with parameter (or integral contraction on a disk). In particular
\[
                    A(b,t)=D(\xi(b),t),\qquad \xi(b)=A(b,0).
\]
This reduction is available before the higher-order test below.

Put \(J=v_a-P(a,t)u_a\) in the original variables. It vanishes at the root and so does \(J_a\), since \(Eh=P_a E q\). Unless (3) holds, there exists a least \(m\ge2\) such that \(\partial_a^m J\) restricted to the root is not identically zero, by Taylor expansion at the roots. Choose the center above so this derivative is nonzero at the limiting root there, together with \(P_a(A,t)\ne0\) when required, by the product boundary argument. Differentiate the identity \(\partial_a^{m-1}J(A(b,0),b,0)=0\). It gives
\[
      \xi_b=-\frac{\partial_a^{m-1} J_b}{\partial_a^m J}
                         \Big|_{a=A(b,0),\ t=0}.                     \tag{10}
\]
The partial derivative in the numerator keeps \(a,t\) fixed, so by (1)
\[
 J_b= V(v-Pu)+W(v_{tt}-P u_{tt}) .
\]
With \(Y=I Q\) in moving variables the last two transverse second derivatives are given by the entries of
\[
           I Q_{tt}-2 B Q_t+B^2 Q_l-B_t Q .
\]
Thus (10) is a holomorphic scalar function of \(b,\xi\) and a **fixed finite list of Taylor coefficients of \(Q\) at \((l,t)=(0,0)\)**. In particular the derivative order in (10) costs no radius loss in Section 1, since extraction is at the center in both spatial variables. The known analytic functions \(D,D_t,D_{tt}\) supply \(A,B,B_t\) and \(L=D_\xi(\xi,t)\xi_b\). Evolve \((\xi,Q)\) by (10) and (6), substituting (10) in \(L\). All terms satisfy (5) by (4) and boundedness of the fixed evaluations, after restricting to a ball with nonzero denominator. This proves extension. The only remaining alternative is (3).

### 4. Exclusion of the ambient identity for the physical plane

In the cylindrical application the equation before weighting is
\[
        U_{rr}+r^{-1}U_r+U_{zz}+r^{-2}U_{tt}+k^2 U=0 .
\]
Multiplication by \(\sqrt r\) gives (1) with
\(V=-(k^2+(a+b)^{-2})/4,\ W=-(a+b)^{-2}\).
At a common zero the quotient is unchanged by this weight. If (3) holds, then
\[
                      \det(Y_a,Y_{ab})=0                             \tag{11}
\]
on an open set, since \(P\) is independent of \(b\). This determinant identity persists under common constant changes of basis, so we may undo any such change. Continue it back to the physical end on the incoming path in cylindrical coordinates. Changes of local square root by sign do not change it. On the connected real end off the axis, real analytic identity gives (11) everywhere in the corresponding cylindrical convention. If a choice of signs for the radial coordinate is changed on returning, the positive-radius chart interchanges the two coordinates up to signs and shifts azimuth by \(\pi\), so it suffices to check both orders.

Absorb any constant unit incident phase from a translation by a constant diagonal change. For a fixed real azimuth let \(d_r\) be the component of \(d\) along that radial direction and \(d_z\) its axial component. Choose the azimuth so \(d_r^2+d_z^2>0\). Write \(p=e^{ik(d_r r+d_z z)}\),
\[
               c_a=ik(d_r-i d_z)/2,\qquad c_b=ik(d_r+i d_z)/2.
\]
At \(z=0,\ r\to+\infty\), in the indicated order,
\[
 \begin{split}
      Y_a&=\sqrt r\,(c_a p,-c_a p^{-1})^t+O(r^{-1/2}),\\
      Y_{ab}&=\sqrt r\,(c_a c_b p,c_a c_b p^{-1})^t+O(r^{-1/2}).
 \end{split}
\]
Indeed the scattered field and its fixed Cartesian derivatives through order two are \(O(1/r)\) there, by the exterior Green representation on a fixed enclosing sphere and differentiation of the outgoing kernel. The same holds for its conjugate with incoming kernel. Hence the determinant is \(2r c_a^2 c_b+O(1)\), impossible. Interchanging indices yields the other contradiction.

Finally, for constant prescription the scalar \(v-Pu\) has both zero trace and zero first differential on the graph by (2) and tangential differentiation. At a noncharacteristic graph point all Taylor coefficients vanish by the equation in graph coordinates, solving successively for the second and higher normal derivatives. Analytic continuation to the end contradicts independence of the opposite planes modulo \(O(1/|x|)\) errors (take sequences of points going to infinity with two different values of the squared incident phase). Noncharacteristicity somewhere follows for a regular graph continued from a regular real zero sheet: the conormal at a real regular point is a nonzero complex multiple of a real normal, so its bilinear square is nonzero. The vanishing of that square on a whole open part would propagate along the regular complex hypersurface, since local defining differentials differ by nonzero factors. This completes the proof.


## Appendix C. A moving common graph for two equations with different transverse coefficients

### Local statement

Let \(a,b,t\) be independent complex variables. In local products of disks in \(a,t\) and the open side of a smooth plane arc in \(b\), let two holomorphic pairs \(Y_i=(u_i,v_i)^{\mathsf T}\), \(i=1,2\), smooth up to the edge, solve
\[
               Y_{i,ab}=V_i(a,b)Y_i+W_i(a,b)Y_{i,tt}.                 \tag{1}
\]
The scalar coefficients are holomorphic across the edge with \(W_1-W_2\not\equiv0\). On the same moving graph \(a=A(b,t)\), holomorphic on the open side and smooth to the edge, assume
\[
     Y_i=0,\quad u_{i,a}\ne0,\qquad
             \frac{v_{1,a}}{u_{1,a}}=\frac{v_{2,a}}{u_{2,a}}=p(b,t)
\]
also at the edge. Assume \(A_t\not\equiv0\) and \(p\) nonconstant. Then one of the following holds:

* Both pairs extend holomorphically across the edge near graph points over a relatively open nonempty subarc and transverse disk.
* The two derivative ratios coincide identically as **ambient** germs,
\[
                       u_{1,a}v_{2,a}-v_{1,a}u_{2,a}=0.                \tag{2}
\]

All statements allow local shrinking. The same alternatives hold when starting over any smaller open subarc.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Here is a physical application with explicit continuation hypotheses. Choose any axis at the prescribed \(k>0, |d|=1\). Write \(a=r+iz,\ b=r-iz,\ t=\) azimuth in local cylindrical coordinates, with \(r\ne0\); one may reverse \(a,b\). Use continuations \(\mathcal U_i\) of the physical total and its physical conjugate together, starting from the real end of the same single experiment. Let \(h\) be a biholomorphic germ, not the identity, and form
\[
    Y_1(a,b,t)=\sqrt{(a+b)/2}\,\mathcal U_1(a,b,t),\qquad
    Y_2(a,b,t)=\sqrt{(h(a)+b)/2}\,\mathcal U_2(h(a),b,t) .
\]
We may apply the same constant invertible component change to both. Suppose the preceding graph and regularity hypotheses hold. The roots in the original coordinates are thus paired by an analytic function of the interior coordinate alone. Impose the following condition at large \(b\).

For all interior \(a,t\) in small open disks the two germs with first coordinates \(a,h(a)\) can be continued simultaneously in \(b\) from the local side to infinity. This continuation is joint on small parameter neighborhoods. For large \(|b|\) both pairs of **unweighted scattered terms** (the two planes removed in the original basis) are holomorphic for \(|s|\) large with \(b=s^2\), bounded locally uniformly in the parameters by \(C\exp(C |s|)\). The paths to this region use the regular coordinates. Section 5 gives sufficient product hypotheses for this estimate.

Then the extension alternative is compulsory. Nonconstancy of \(p\) follows if at least one graph has a noncharacteristic open part for its equation. This result treats the specified pairing, with no restriction on azimuthal dependence except the stated continuation and genuine motion of the root. Neither the existence of such a product nor this pairing is inferred for general data.

### Local proof

### 1. Analytic scales
Use exactly the evolution observation and notation of Appendix B, Section 1, including (4) and (5). The proof and all norm estimates are there.

### 2. Velocities at the graph

Continue to write \(l=a-A(b,t)\) and put
\[
 B=A_t,\quad L=A_b,\quad T=p_t,\quad M=p_b,\qquad
 Q_i=Y_{i,a}(A+l,b,t),\quad Y_i(A+l,b,t)=I Q_i .
\]
Set \(q_i=Q_{i,1}\) and \(g_i=(Q_{i,2}-p q_i)/l\), analytic at \(l=0\) with smooth one-sided dependence by the graph condition. Use
\[
           r_i=\frac{Eg_i}{Eq_i},\qquad w_i=W_i(A,b).
\]
Thus \(r_i\) is the \(a\)-derivative at the graph of the ambient derivative ratio. Temporarily suppress \(i\) in computations, and write \(w=W_i(A+l,b),\ v_*=V_i(A+l,b)\). The fixed original \(a\) derivative in \(t\) becomes \(\partial_t-B\partial_l\). Equation (1) then yields
\[
        Q_b=(L+w B^2)Q_l-2w B Q_t-w B_t Q
                       +v_* I Q+w I Q_{tt}.                         \tag{6}
\]
Subtract \(p\) times the first component from the second, accounting for the derivatives of \(p\):
\[
 \begin{split}
 l g_b={}&(L+w B^2)(g+l g_l)-2wB l g_t-wB_t l g+
              v_* I(l g)+w I(l g_{tt})\\
       &+w(T_t I q+2T I q_t-2 B T q)-M q .                           \tag{7}
 \end{split}
\]
At \(l=0\) this is precisely the pair of scalar equations
\[
               M=(L+w_i B^2)r_i-2w_i B T,\qquad i=1,2.               \tag{8}
\]

Throughout the proof, finitely many factors holomorphic on the connected side product and smooth to its edge, none identically zero, can be made nonzero together at a boundary point. Otherwise the product vanishes on the edge times a transverse disk; fixing \(t\) and extending by zero, the distributional Cauchy-Riemann equation has no jump term. Thus the product vanishes identically by holomorphic uniqueness.

If \(r_1-r_2\not\equiv0\), select such an edge point and solve (8) for \(L,M\). They are bounded holomorphic functions of the state \(A,B,p,T,q_i,g_i\) on the balls of Section 1. Evolve
\[
      A_b=L,\qquad B_b=\partial_t L,\qquad
      p_b=M,\qquad T_b=\partial_t M                                  \tag{9}
\]
and use the first component of (6) and the right side of (7) with \(S\) applied for \(g_b\). These equations hold on the given solution. They define the evolution even for free state variables on a full small norm ball. The derivative losses in (5) hold: use (4) on \(L,M\) for (9); (6) has only the losses in (4); in (7) cancel the explicit \(l\) when present, use \(S\) on \((L+wB^2)g-2wBTq-Mq\), and divide the integrals by \(l\). In particular \(I q/l\) is bounded with no loss, and \(I q_t/l\) and \(I(l g_{tt})/l\) have one loss. There is no product of two losses. This proves extension by Section 1, integrating \((q_i,pq_i+l g_i)^{\mathsf T}\) in \(l\).

### 3. Identical first ratios

Suppose \(r_1=r_2=r\) on the graph. Since \(A_t\not\equiv0\), \(w_1-w_2\not\equiv0\) by the open image of \((b,t)\mapsto(A,b)\) at a regular point. Equation (8) gives
\[
                        Br=2T,\qquad M=L r.                          \tag{10}
\]
In particular \(r\not\equiv0\) by the nonconstant phase hypothesis. Equality of the mixed derivatives of \(p\) now gives
\[
                  \partial_t L=\frac{B}{r}\,r_b-\frac{2L}{r}\,r_t .  \tag{11}
\]
We use this on small disks with \(r\ne0\).

Suppose (2) does not hold. Write \(R_i=v_{i,a}/u_{i,a}\) in the original variables. There is a first \(m\ge2\) for which \(\partial_a^m(R_1-R_2)\) on the graph does not vanish identically, by Taylor expansion and the lower equalities. Choose an edge point where this and \(r\) are nonzero and center \(t\) there. Differentiating the preceding vanishing jet at \(t=0\) gives
\[
 L(b,0)=
 -\frac{\partial_a^{m-1}\partial_b(R_1-R_2)}
              {\partial_a^m(R_1-R_2)}
                            \bigg|_{a=A(b,0),\,t=0}.                  \tag{12}
\]
The numerator takes the partial \(b\)-derivative at fixed \(a,t\). In particular \(\partial_b R_i\) is computed by the quotient rule on the two \(a\)-derivatives, replacing their \(b\)-derivatives by (1). In moving variables \(Y_i=I Q_i\) and the second transverse derivatives at fixed \(a\) are
\[
                   I Q_{i,tt}-2B Q_{i,t}+B^2 Q_{i,l}-B_t Q_i .
\]
Every extraction in (12) is at \(l=t=0\); even the \(t\)-derivatives here require only fixed Taylor coefficients. Consequently the right side of (12) is a bounded holomorphic scalar function of the state of Section 2 on the chosen balls. It does not require \(L\) or \(M\).

To solve (11) on the full transverse disk, define \(r=Eg_1/Eq_1\) even off the incoming solution. Compute \(r_b\) by its quotient rule with (6) for \(q_1\), and (7) followed by \(S\) for \(g_1\), using \(M=Lr\). The result has the form \(f_0+f_1L\), with no derivatives of \(L\): it only occurs linearly, and \(S\) and \(E\) commute with multiplication by it. We specify the estimates ensuring that solving (11) actually avoids a derivative loss. In the transverse variable put
\[
                |f|_{-,R}=\sum_{j\ge0}|f_j|\,R^j/(j+1).
\]
Multiplication by a function with the ordinary scalar series norm at \(R\) is bounded in this weaker norm by that series norm. The primitive \(J\) from zero in \(t\) takes the weaker norm to the ordinary one with cost \(R\). For each of the one-loss operations in (4), composition on the left with \(E\) maps the two-variable norm at \(R\) to the weaker norm at the **same** radius with cost at most \(1/R\). This follows from the monomial calculation, since after evaluation the degree \(n-1\) surviving is entirely in \(t\). The same bound holds up to constants with bounded analytic coefficients outside the operation, using multiplicativity of \(E\). It also holds for \(E(I q_t/l)\), which is \(\partial_t E q\). Thus \(f_0,f_1,r_t\) are bounded holomorphic maps on the full state balls to the weaker scalar space at the same radius. In detail, (7) after division uses \(S\) of products of regular factors, first derivatives times regular factors, and the primitives accounted for in Section 2. There is never multiplication of two weak factors. The same applies when the coefficient of \(L\) is extracted by subtracting the expressions for \(L=1\) and \(L=0\).

Write \(F=(B f_1-2r_t)/r,\ G=B f_0/r\). These are bounded in the weaker space. Set
\[
                 L=e^{JF}\left(L(b,0)+J(e^{-JF}G)\right),\qquad M=Lr
\]
with (12). The resulting functions take values boundedly and holomorphically in the **ordinary** space at the same radius. On the incoming solution this is (11) with the correct initial value. Hence the evolution (9), (6), (7) for the state in Section 2 now satisfies exactly the same one-loss estimates. Extension follows again. This proves the stated alternatives, including all finite orders of coincidence.

### 4. The two physical exponentials

With the indicated cylindrical variables, multiplying the Helmholtz equation by the square root of the radius gives (1) with
\[
    V_1=-\tfrac14(k^2+(a+b)^{-2}),\quad W_1=-(a+b)^{-2},\qquad
    (V_2,W_2)=h'(a)(V_1,W_1)(h(a),b).
\]
Indeed in cylindrical coordinates the Laplacian is
\(\partial_r^2+r^{-1}\partial_r+\partial_z^2+r^{-2}\partial_t^2\), and in the second equation only the first coordinate is changed. Equality of the two \(W\)'s identically would give equality of their double poles as rational functions of \(b\), forcing \(h(a)=a\). If \(p\) is constant, in each pair the second component minus \(p\) times the first has vanishing value and full differential on the graph by tangential differentiation. At a noncharacteristic point this implies zero as a germ by successive differentiation of the equation solved for the second normal derivative. Continuing to the physical end contradicts independence of the opposite incident planes modulo decaying remainders, as can be seen along sequences with different squared plane phases.

Suppose (2) holds. Undo the common change of basis and absorb a constant translating phase by a common invertible diagonal change. Write \(a_1=a,\ a_2=h(a)\), and \(d_r(t)=d_x\cos t+d_y\sin t\) in coordinates with the chosen axis vertical. The planes are
\[
 e^{\pm(\alpha a_i+\beta b)},\qquad
 \alpha=ik(d_r(t)-i d_z)/2,\quad\beta=ik(d_r(t)+i d_z)/2 ,
\]
with the coefficients interchanged for the reversed order. Both are nonzero for generic \(t\), since \(d\) is a real unit vector. Define
\[
 \begin{split}
 D_i&=\partial_{a_i}+\frac1{2(a_i+b)},\\
 P_i^\pm&=\left(\pm\alpha+\frac1{2(a_i+b)}\right)e^{\pm\alpha a_i},
 \qquad S_i^\pm=D_i(\text{unweighted scattered entry } \pm).
 \end{split}
\]
The derivative in \(D_i\) is taken before substitution. Cancel the nonzero square roots and the factor \(h'\) in (2). By continuation we have
\[
       (P_1^+ e^{\beta b}+S_1^+)(P_2^- e^{-\beta b}+S_2^-)
       -(P_1^- e^{-\beta b}+S_1^-)(P_2^+ e^{\beta b}+S_2^+)=0.         \tag{13}
\]
For fixed generic parameters the coefficients of \(1,e^{\beta b},e^{-\beta b}\) are holomorphic outside a disk of \(s\) and bounded by \(C e^{C|s|}\), by the growth hypothesis and Cauchy estimates in the parameters (with \(h'\ne0\)).

Each coefficient vanishes separately. In a fixed sector of positive aperture with \(\Re(\beta s^2)\ge c|s|^2\), (13) bounds the coefficient of the positive exponential by \(C e^{-c|s|^2+C|s|}\). A nonzero holomorphic function on the exterior has circular mean of log modulus bounded below by an affine function of log radius at large radii, since this mean is finite and convex in log radius by subharmonicity. One can see convexity by rotational averaging and comparison with the radial harmonic interpolant on annuli, first for the regularized log modulus \(\log(|f|^2+\epsilon)/2\), then by local integrability at isolated zeros on circles. The sector bound and global bound contradict this lower bound. Use the opposite sector for the negative exponential, then (13) for the constant term.

Set \(\lambda_\pm=P_2^\pm/P_1^\pm\) at large \(|s|\). Thus
\[
     S_2^-=\lambda_+ S_1^-,\qquad S_2^+=\lambda_- S_1^+,\qquad
      (\lambda_- -\lambda_+)(P_1^+P_1^--S_1^+S_1^-)=0.                 \tag{14}
\]
The last second factor cannot vanish identically in the joint variables. Otherwise continue its identity back on the first path to the physical real end. There \(P_1^+P_1^-=-\alpha^2+1/(4(a+b)^2)\), and \(S_1^+S_1^-=O(r^{-2})\) at fixed height and generic real azimuth as \(r\to+\infty\). This follows from the real exterior Green representation on a fixed enclosing sphere, differentiating its kernels once. The opposite plane entries here are the original physical pair even if the two determinations used different paths: this comparison uses only the first germ and retraces its own continuation. Either radial convention yields the contradiction (changing radial sign interchanges the two variables up to signs and shifts azimuth by \(\pi\)). Hence the first factor vanishes identically. For fixed generic parameters send \(b\) to infinity in \(\lambda_+=\lambda_-\). This gives \(e^{\alpha(a_2-a_1)}=e^{-\alpha(a_2-a_1)}\). After cancellation the same equality as a rational identity in \(b\) gives
\[
                  \frac{1}{a_1+b}=\frac{1}{a_2+b}
\]
by cross multiplication and \(\alpha\ne0\). This contradicts the stipulated nonidentity. The weight in the derivative is essential for this last inference.

### 5. A sufficient condition for the growth hypothesis

Here is a way of checking the large-coordinate condition using a transverse neighborhood of fixed positive width. Work separately on each branch reached jointly in \(b\) as in the statement. Suppose for \(|b|\) sufficiently large the continued unweighted scattered entries are holomorphic in the exterior of \(s\) with \(b=s^2\) and in the first coordinate along a compact piecewise smooth path from a sufficiently large positive \(a_*\) to the desired first coordinate, also in small neighborhoods. Assume the continuation there is joint with \(t\) in a fixed complex disk about the chosen azimuth, uniformly for large \(|b|\) and along the path. At \(a_*\) assume it is a large-product determination of the ordinary exterior Green representation, using the outgoing and incoming kernels with the continued sign of their common distance. Here sufficiently large means large relative to a fixed enclosing sphere and the azimuth disk as detailed below. A compact family of final short path extensions can cover a smaller first-coordinate neighborhood. These are sufficient conditions for the growth bound; no boundedness over the unbounded product is included in them.

At \(a_*\) the bound follows directly. For real source \(y\) on the fixed enclosing sphere centered at the chosen origin the squared distance to the complex target \(x\) is
\(a_* b-2 x\cdot y+y^2\) with \(|x|\le C(|a_*|+|b|)\) on the azimuth disk, using ordinary norm in the estimate. Choose \(a_*\) and then the lower bound of \(|b|\) large enough that the error from \(a_* b\) has modulus at most half its modulus. On either sign the complex distance has size comparable to \(|s|\) with fixed \(a_*\). Kernels and first source derivatives are bounded by \(C e^{C|s|}\), which suffices by integration. The same bound holds for the weighted scattered entry. Along the path and for uniformly large \(|b|\), a holomorphic square root of \((a+b)/2\) can be taken as \(s\sqrt{1+a/b}/\sqrt2\) up to sign.

Write \(Z\) now for one weighted scattered component before any reparametrization by \(h\), satisfying (1) with \(V_1,W_1\). Let the first-coordinate path have length at most \(H\), also allowing a short final extension. At \(b=R e^{i\theta}\) with the chosen lift integrate the mixed equation from \(a_*, b_0=D e^{i\theta}\) on the first path and the radial segment, where \(R\ge D\) and \(D\) is a large fixed constant. The input
\[
         Z(a_*,b)+Z(a,b_0)-Z(a_*,b_0)
\]
is bounded uniformly by \(C_D e^{C_D\sqrt R}\) on a slightly smaller azimuth disk along these paths, by compactness at fixed \(D\). The integral operator is a double primitive along the paths of \(V_1+W_1\partial_{tt}\) acting on \(Z\). We have \(|V_1|\le C,\ |W_1|\le C/|b|^2\) with \(C\) independent of large \(D\).

Iterate the equation. At order \(n=j+m\) with \(j\) scalar terms and \(m\) transverse second derivatives, the coefficients are independent of \(t\). At a further reduced disk with fixed margin \(\rho>0\), Cauchy estimates give the bound
\[
     C_D e^{C_D\sqrt R}
       \frac{(CH)^{j+m}}{(j+m)!}
          \frac{R^j}{j!}\frac{D^{-m}}{m!}
                   \frac{(2m)!}{\rho^{2m}} .
\]
Indeed order the first path variables, then sum the radial ordered integrals over all interleavings. The separate radial simplexes give the indicated factors by integrating \(1\) and \(x^{-2}\) from \(D\) to \(R\). Since \((j+m)!\ge j!m!\) and \(\binom{2m}m\le4^m\), take \(D\) so large that \(4CH/(D\rho^2)<1/2\). The sum in \(m\) is geometric and the sum in \(j\) is bounded by \(e^{2\sqrt{CHR}}\) by comparison with the square of a scalar exponential series. For each fixed \(R\) the iteration remainder tends to zero by the same estimate with the actual supremum on the compact product paths and larger closed azimuth disk in place of the input bound. Thus the series gives the required \(C e^{C|s|}\) bound. Dividing by the weight preserves it. This proves the sufficient condition and completes the proof.


## Appendix D. Nonaxial single-plane uniqueness for every smooth body of revolution against unrestricted three-dimensional competitors

### Local statement

Fix any \(k>0\), \(d\in S^2\), and exactly the coefficient-one plane \(p(x)=e^{ikd\cdot x}\). Let \(A\) be any original smooth sound-soft CB material invariant under all rotations about a real line \(\ell\). Suppose \(d\) is not parallel to \(\ell\). For any original CB material \(B\), equality of the complete complex FF4 for this one plane implies \(B=A\). The material, entire embedded one-sided smooth boundary, and whole exterior of each body are connected. There is no restriction on size, location, meridian shape, topology, intersection of the exteriors, analyticity of either wall, symmetry of the competitor, or possible interior Dirichlet eigenvalues. This includes every solid circular ring torus at every nonaxial incidence. The unrestricted conjecture for general references and the all-size axial-incidence question are separate.

### Local proof

Work in coordinates on the reference axis with cylindrical variables \(r,\phi,z\), \(\xi=e^{i\phi}\). A coordinate translation contributes the same fixed unit phase to the original plane in both physical problems. Its horizontal component is nonzero, so
\[
 p=p_c\exp\{ik(r\mu(\xi)+d_z z)\},\qquad
 \mu(\xi)=c\xi+\bar c/\xi,\quad c\ne0,\quad |p_c|=1 .
\]
The rational map \(\mu:\mathbb C^*\to\mathbb C\) is proper of degree two, and \(|\xi|+|\xi|^{-1}\le C(1+|\mu|)\).

**The actual exterior germ at large radius.** Let \(m\in\mathbb Z\) denote azimuthal order. Projection commutes with the exterior Dirichlet problem for \(A\). On a fixed bounded neighborhood of its wall the \(m\)-th projected incident plane and any fixed finite number of its Cartesian derivatives are bounded by \(C D^{|m|}/|m|!\). Indeed the projection is proportional to \(e^{im\phi+ikd_z z}J_{|m|}(k|d_\perp|r)\). The leading azimuth monomial is a multiple of \((x_1\pm ix_2)^{|m|}/|m|!\), and the remaining Bessel series in \(r^2\) and its fixed derivatives are uniformly bounded after taking a fixed exponential slack. This includes the axis. The bounded fixed-geometry exterior Dirichlet solution map, with ordinary up-to-boundary regularity on the smooth wall, gives the same type of bound in \(L^1(\partial A)\) for each **projected actual conormal** \(q_m\), since its problem has precisely the projected incident field. All constants are independent of \(m\); one may use the solution map from a sufficiently high fixed Sobolev boundary norm to the conormal norm.

For \(|r|>r_*\) and \(z\) in any fixed bounded complex disk, first take real observation azimuth zero. The true layer representation of each scattered projection has physical root
\[
 \sqrt{(Z-y)^2}=r-y_1+O(1/r)
\]
on the entire complex infinity disk, by expanding the root of \(r^2-2r y_1+y_1^2+y_2^2+(z-y_3)^2\), uniformly on the real compact wall. Thus the radial coefficients of \(r e^{-ikr}s_A\) there are bounded by \(C D^{|m|}/|m|!\) and holomorphic even at \(1/r=0\). Normal summation against \(\xi^m\) gives a single-valued holomorphic outgoing amplitude bounded by \(C\exp\{C(1+|\mu|)\}\) for all \(\xi\in\mathbb C^*\), uniformly on this radial exterior and the specified height disk. In particular the total field there is entire as a function of the added complex rotation angle, also locally uniformly on complex neighborhoods of large-radius real points.

**Propagation of entire dependence on rotation through the true fluid of the competitor.** Denote its physical field by \(V=U_B\) and let \(X=-x_2\partial_{x_1}+x_1\partial_{x_2}\). For any \(x\in G_B\), the functions \(a_j(x)=X^jV(x)/j!\) are real analytic. On small complexified neighborhoods of any compact fluid path they are holomorphic and locally bounded by \(C^{j+1}\). Indeed the real analytic solution extends holomorphically to smaller complex balls and \(V(Q_s x)\) there is holomorphic for a fixed small complex angle \(s\), with Taylor coefficients \(a_j(x)\). By Rellich, on a far open region these are the coefficients of the actual reference field. On some open complex ball there the radial estimate above gives
\(\limsup_j\sup|a_j|^{1/j}=0\), by Cauchy's estimate on every fixed circle of the complex rotation angle.

This zero root bound propagates locally uniformly along any compact path in the connected own fluid \(G_B\). To see this take a finite chain of overlapping complex balls along the path, with a larger fixed ball of holomorphy at each step, and use the three-radius inequality for the supremum of a holomorphic function on concentric balls. It follows by applying the one-variable three-circle inequality on complex lines through the center. A root bound tending to zero on an inner ball and the fixed \(C^{j+1}\) bound on the outer ball give a root bound tending to zero on any fixed intermediate ball. The chain can be chosen by taking a uniform sufficiently small radius on each compact complex chart chain, stepping by less than a quarter of that radius, so the next inner ball lies in the previous intermediate one. Analytic extensions on overlaps used along the path agree with the actual fluid germ. Consequently
\[
                 T(s,x)=\sum_{j\ge0}s^j a_j(x)
\]
is entire in \(s\) and holomorphic on a **fixed local complex neighborhood of each fluid point for all \(s\)**, with normal convergence on every compact \(s\)-disk. The function is \(2\pi\)-periodic in \(s\), since this identity holds for the far reference germ and propagates in \(x\) by the identity theorem for each \(s\). For sufficiently small real \(\delta\) in a fluid chart, \(T(s,Q_\delta x)=T(s+\delta,x)\) follows first near small angles from the actual field and then for every complex \(s\) by its identity theorem. Equivalently, on any short real fluid orbit arc the angular continuation agrees with \(V\). These arguments only differentiate the physical solution in its own open fluid.

Suppose that at some \(x_0=(r_0,\phi_0,z_0)\in\partial B\), \(X\cdot\nu_B\ne0\). In particular \(r_0>0\). In a small real chart its smooth wall is the graph \(\phi=f(r,z)\); one side is its fluid. Choose a neighboring angular value \(\phi_*\) on the fluid side at the *same* \((r_0,z_0)\), still in the graph chart. The local angular continuation based at \(\phi_*\) is holomorphic across that graph for \((r,z)\) in a fixed complex bidisk and for all \(\xi\in\mathbb C^*\), by the preceding propagation and periodicity. For real \((r,z)\) near \((r_0,z_0)\) it has value zero at \(\xi=e^{if(r,z)}\), by continuation along the short true fluid arc and continuity at the real wall. This requires no analytic regularity of \(f\).

**A meridian path to the physical infinity germ.** Take a continuous piecewise smooth path in \(G_B\) from \((r_0,\phi_*,z_0)\) to a distant point and then on a radially outward horizontal ray at fixed height and azimuth. It may be chosen to miss the real axis: a curve in an open three-dimensional set can be perturbed off a line, or one can use a small polygonal perturbation of its compact portion. Its finite portion has positive clearance from the wall and the axis. Parametrize by \(0\le t<\infty\) so \(r_{\rm path}(t)=t+C_0\), \(z_{\rm path}(t)=z_\infty\) for all sufficiently large \(t\), and choose a continuous real lift \(\phi_{\rm path}(t)\). The two continuous functions \(r_{\rm path}(t)-t,z_{\rm path}(t)\) extend to continuous functions of \(u=1/(1+t)\) on \([0,1]\). Approximate them uniformly by real polynomials \(P(u),H(u)\), keeping their values at \(u=1\) exact by an arbitrarily small constant adjustment. Then
\[
                 r(t)=t+P((1+t)^{-1}),\qquad z(t)=H((1+t)^{-1})
\]
are rational functions real on the positive ray. With the approximation sufficiently close, the lift by the same \(\phi_{\rm path}(t)\) stays in the true fluid, has positive radius and starts at \((r_0,\phi_*,z_0)\). On the unbounded tail this follows also from boundedness of \(B\) and divergence of radius. At complex infinity \(r(t)=t+O(1)\) and \(z(t)=O(1)\).

For each finite path point choose a fixed nearby base azimuth \(\phi_b\) from its fluid chart. At \((r(t),\phi_b,z(t))\) apply \(T(s,x)\), with \(\phi_b+s=\phi\) and \(\xi=e^{i\phi}\); the choice of logarithm does not matter by periodicity. This gives holomorphy on a fixed small complex \(t\)-disk times the entire \(\mathbb C^*\). Consecutive such charts along the lifted path agree on overlaps: their nearby real base angles are joined in a common fluid chart, the short-angle shift identity gives equality for every \(\xi\) at nearby real \(t\), and holomorphic uniqueness gives the complex overlap. One may localize the \(t\)-disks in their natural order along the real interval. Repetitions in the spatial projection of the path correspond to different real parameter values and need no identification. The resulting branch therefore exists on a thin complex neighborhood of any fixed compact interval of the positive \(t\)-axis, times \(\mathbb C^*\). On the large positive tail it agrees with the reference germ. On a full complex infinity disk \(|t|>L_0\) that germ exists by the radial estimate, since \(r(t)=t+O(1),z(t)=O(1)\) there.

There is thus a conjugation-invariant compact \(K\subset\mathbb C_t\), with connected complement \(D\) containing \(0\) and \([0,\infty)\), on whose full product \(D\times\mathbb C^*\) this branch \(W(t,\xi)\) is single-valued and holomorphic. Explicitly take a large closed disk together with a narrow open notch removed along the nonnegative real radius, extending a little to the left of 0, and let \(K\) be the remainder. Cut the notch through the right edge of the disk. Take the disk radius well past \(L_0\) and the notch sufficiently narrow inside the path neighborhoods so that its overlap with the infinity germ is confined to the positive end where the two agree. Rounded ends or a finite thin rectangle suffice. The complement of the resulting compact set is connected. Its shape can depend on this individual path. In particular no statement about global continuation through a prescribed flat cut or through the interior of a competing body has been used.

On \(|t|\) large the two physical phases have the form
\[
 W=p_c\exp\{ik(r(t)\mu+d_z z(t))\}+t^{-1}e^{ikt}A_+(t,\xi)
\]
and \(W^\sharp(t,\xi)=\overline{W(\bar t,1/\bar\xi)}\) has the conjugate plane phase and \(t^{-1}e^{-ikt}A_-(t,\xi)\). Both amplitudes are bounded by \(C e^{C(1+|\mu|)}\). The factor \(t/r(t)\) and \(e^{\pm ik(r(t)-t)}\) are bounded at infinity. Removing \(r(t)-t\) and \(d_z z(t)\) from the plane phases costs at most \(C e^{C(1+|\mu|)}\) in either sense.

**Compact-cut argument.** On the common zeros of \(W,W^\sharp\) at large radius the product of their two phase equations gives \(|t|^2=|A_+A_-|\), and their separate absolute values give \(|\operatorname{Im}(k(\mu-1)t)|\le C(1+|\mu|)\). The latter bound extends trivially to bounded \(|t|\). The common zero set is proper, since for large positive real \(t\) and real azimuth the plane has unit modulus while the scattered field decays. On each irreducible one-dimensional analytic component, \(|t|\) is bounded over bounded \(\mu\)-disks by the product bound. The following compact-cut conclusion forces \(t\) constant there.

For completeness, the closure of the part above \(|\mu-1|\le n\) is compact in \(\mathbb C^*\times\mathbb C\) by properness of \(\mu\); added ends are in \(t\in K\). The holomorphic maximum comparison uses the base circle and all cut ends. An excess interior maximum on a local parametrized analytic branch is excluded by adding a small positive multiple of \(|\xi|^2+|t|^2\) to the logarithm of the modulus and applying the subharmonic maximum principle. Weierstrass preparation and local curve parametrization supply the finitely many branches and include ramification and vertical branches. Put \(L_n=L(n+2)\) with \(L\) larger than the phase constant and \(4k(1+\sup_K|t|)\). On the base circle and ends the holomorphic function
\[
 \frac{\tanh\big(\pi k(\mu-1)t/(8L_n)\big)}{\mu-1}
\]
with its removable value at \(\mu=1\), has modulus at most \(1/n\). On the curve the argument has imaginary part of modulus \(\le\pi/8\), so \(|\tanh|\le1\); at cut ends the argument has modulus \(<1/2\) and \(|\tanh w|\le2|w|\). Compact comparison and \(n\to\infty\) give \(|t|\le8L/(\pi k)\) throughout the curve.

For any point there at \(t_1\notin K\), polynomial separation in one complex variable gives a polynomial \(P_1\) with \(\sup_K |P_1|=1<|P_1(t_1)|\). This follows by Runge approximation on \(K\cup\{t_1\}\), whose complement is connected. The logarithm of the supremum of \(\max(1,|P_1(t)|)\) over each \(\mu\)-fiber of the curve, with floor one also at an empty fiber before taking the logarithm, is bounded above, upper semicontinuous, and subharmonic on \(\mathbb C\). Upper semicontinuity follows by the compactness and cut-end floor. For harmonic comparison on a disk with nonnegative harmonic majorant \(h\) at its boundary, take a holomorphic \(H_1\) with real part \(h\) and compare \(P_1(t)e^{-H_1(\mu)}\) on the curve over the disk. The floor ensures the bound also at cut ends. Continuous harmonic boundary data may first be approximated by harmonic polynomials on the closed disk. The subharmonic function is constant by Liouville's theorem, with positive value by the selected fiber. Its maximum is therefore attained at an actual curve point. The maximum principle on the complex curve makes \(P_1(t)\) constant on its irreducible component, hence \(t\) constant. This proves the asserted conclusion, including for cuts not lying on the real line.

At the initial wall chart, for every real \(t\) sufficiently close to zero on the positive side,
\((t,e^{if(r(t),z(t))})\) is a common zero by the physical trace and conjugation. Near its initial point a proper analytic set in the complex surface has finitely many curve branches and isolated points. Each of those branches belongs to a closed irreducible analytic curve component of the one-dimensional part in the product and hence has constant \(t\). This cannot contain the displayed arc with its interval of different \(t\). The contradiction rules out every transverse angular wall point of \(B\).

**Returning to the original pair.** The vector field \(X\) is thus tangent to the full smooth compact wall of \(B\), including the axis where \(X=0\). Its rotation flow preserves the wall and its bounded material side. Both obstacles now possess the same rotation symmetry. Rotating the one measured equality gives equality of the two *actual* columns for every incident direction \(Qd\) in the nontrivial circular orbit, with the common unit phase from any affine origin correctly canceling. If \(A,B\) were distinct, regular openness gives for one \(j\) a nonempty bounded open \(W_j=G_j\setminus\bar E\), where \(E\) is the unbounded common exterior: take an interior point of the other material outside the first closure. For each such direction the true \(U_j\) vanishes continuously on the boundary of \(W_j\), coming from its own smooth wall or from the exposed boundary of \(E\) by equality there. The restriction belongs to \(H^1_0(W_j)\), by truncating each continuous real and imaginary part away from its zero level then smoothing in the interior; bounded gradients up to the true wall on the bounded region and vanishing of the gradient almost everywhere on the zero set give convergence in \(H^1\). These are Dirichlet eigenfunctions at \(k^2\). Any finite number associated to distinct directions are linearly independent: a dependence continues throughout connected \(G_j\), while at infinity a sum of distinct plane waves cannot decay unless all coefficients vanish, as its growing-ball mean squared modulus tends to their squared-coefficient sum. There are infinitely many distinct \(Qd\). Bounded open sets have finite-dimensional Dirichlet eigenspaces by the compact embedding of zero-extended \(H^1_0\). This contradiction proves \(A=B\).

The two-phase compact-cut continuation uses the historical C140/C142 curve method. The transport of entire angular dependence through the unrestricted competitor's **own** fluid and the rational meridian through a transverse wall chart are what allow the compact exceptional parameter set to be chosen afresh for every path.

### Appendix E. Finite boundary order

The elementary finite-order argument below is from the archived C033 exposed-contact proof, Lemma 1.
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
