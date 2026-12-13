# Uniqueness at a smooth continuation core swept by coaxial balls

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,\ |d|=1\) and any attainable full complex column. Assume its total at the real end has a Helmholtz continuation \(U\) to the exterior of an auxiliary original smooth solid \(C\), smooth to its boundary from outside. There is no boundary condition on \(C\).

Suppose \(\overline C\) is the union of a compact family of closed balls of positive radii centered on one real axis. Each ball in this family meets \(\partial C\) in at most one orbit of rotations about that axis (a latitude, a pole, or the empty set). The boundary need not be analytic, and the continued field has no assumed angular regularity beyond smoothness up to this wall.

The following condition concerns singularities of the continued pair \(Y=(U,\overline U)^{\mathsf T}\), with both entries holomorphically continued from real space. For a boundary frame \((y,v)\) take the exterior unit normal \(n\) at \(y\) and a real unit tangent \(v\). On
\[
                       Z=y+\lambda(n+i v),\qquad \lambda\in\mathbb C^*,
\]
a point is called ordinary if its real characteristic circle \(\{x\in\mathbb R^3:(Z-x)^2=0\}\) misses \(\overline C\) except at \(y\) and exterior signed distance has strictly positive second derivative there along the circle in arclength. Use all determinations reached from the real exterior through targets whose circles miss \(\overline C\), with the same kernel distance marking for both entries, as defined in the proof. A real target has the singleton circle consisting of that point. Squares and dot products in complex expressions are bilinear.

Assume there is **no nonempty open set of frames** on which, at every frame, both entries extend holomorphically through every ordinary point of the indicated generator on every such determination. This is an open-set test on the three-dimensional frame space, not a requirement of singularity at every target.

Then the prescribed column has exactly one original realizer. Neither it nor a competitor has to be rotational, analytic, strictly separated from the core, or of any particular topology beyond the original conditions. No existence of this kind of core for arbitrary data is claimed.

## Proof

### 1. The meridian products of real planes

Translate and rotate coordinates to take the axis vertical, absorbing the constant translating incident phase. The solid is rotational and meets the axis. Its closed section in any plane through that axis is a smooth closed Jordan disk \(K\) in signed coordinates \(a=r+iz\), with \(-\bar K=K\). Indeed the quotient of the connected wall by rotations is a compact connected one-manifold with boundary at the poles by the horizontal invariant tangent plane and smooth graph there, and without other boundary by transversality of meridians to the angular orbits. The quotient is an interval, reflected to form the smooth signed oval. Its bounded side is the material section. In particular the solid is topologically an open ball: a homeomorphism of the closed positive half-section to a closed half-disk taking the axial segment to the diameter, available by the Jordan-Schoenflies theorem and boundary reparametrization, lifts by rotations. The intersection with the axis is a segment in the closure. Write \(E=\mathbb C\setminus K,\ E'=\bar E\).

For a complex target use \(Z=P+iQ\) with \(P,Q\) real. Its circle for \(Q\ne0\) has center \(P\), radius \(|Q|\) and plane perpendicular to \(Q\). For independent complex \(a=r+iz,\ b=r-iz\) take
\[
                       Z=(r\cos t,r\sin t,z)
\]
at a **real** fixed azimuth \(t\). The two ends of a diameter in this real meridian are \(x=a,\ x'=\bar b\) in the signed plane notation. This follows by taking \(P\) and the two rotations of \(Q\) by a right angle in the plane. For any axial center \(c\), the squared distance of a point on the circle to \(c\) interpolates affinely between the two endpoint squared distances, with weights \((1+\cos\gamma)/2,(1-\cos\gamma)/2\) when \(\gamma\) is the circle angle from \(x\). Indeed the other diameter direction is perpendicular to the meridian. Thus the whole circle misses \(\overline C\) exactly for \(a\in E,\ b\in E'\). Call such targets free, using the same word for all complex targets whose circles miss the closed core.

If just one endpoint is on the boundary and the other is exterior, the contact is ordinary. If both are on their boundaries, distinct and off \(a+b=0\), no generating ball contains both, since equal rotational orbits in a signed plane would give equal points or opposite signed radii at equal height. Thus the only contacts are the two endpoints and both have strictly positive second variation. Here is a quantitative justification of strictness in both cases. At the first contact all balls containing it have strictly positive squared clearance at the other endpoint. This stays uniformly positive over a neighborhood of them in the compact family. The remaining balls have uniformly positive squared clearance at the first endpoint. The interpolation formula, applied after subtracting each squared radius, gives a lower bound by a positive constant times the squared angle near the first contact, uniformly over the balls. Divide by the bounded sum of distance and radius to get the same bound for distance to the union. Exterior distance is smooth there on the circle, and the angle is arclength up to a fixed factor. The other contact is treated likewise.

Extend the scattered field smoothly through the closed solid in the real variables. Its negative Helmholtz operator is a smooth compact density supported in the closed solid and flat at the boundary. The outgoing volume potential represents the extension by whole-space outgoing uniqueness. For the conjugate take conjugated density and the incoming kernel. Use the same continued square root of \((Z-y)^2\) for each real source \(y\) in both potentials, with the planes unchanged. On free paths all these roots continue and vary continuously with \(y\). At a free target there are at most two markings by connectedness, distinguished by the sign at one fixed axial interior point of height \(z_0\). In a meridian the marking is
\[
                   \xi^2=(a-iz_0)(b+iz_0).
\]
Both signs are reached by paths in the open product, since one loop around \(K\) switches them. On a smooth free face near an ordinary point use the germs on the adjacent open side. For later use at a corner, the free side is locally the intersection of the two strict clearance conditions if there are two strict contacts with independent differentials, by separation elsewhere and smooth minimization along the circle. We verify this independence below.

Finite limits and derivatives of all orders in free charts are controlled directly. For every interior source of depth \(\delta=\operatorname{dist}(y,\partial C)\),
\[
               |(Z-y)^2|\ \ge\ \operatorname{dist}(y,\mathcal C_Z)^2
                                   \ \ge\ \delta^2                       \tag{1}
\]
on free targets and their limits, where \(\mathcal C_Z\) is the circle. In fact the squared modulus factors into the squared distances to the nearer and farther points on the diameter through the projected source in the circle plane, including the limiting center case. The same inequality holds for singleton circles. On compact target sets each derivative of a kernel is bounded by a fixed power of \(1+\delta^{-1}\) times a constant depending on the derivative. The flat density makes these estimates integrable. For each interior source its determination extends locally to the limiting point and the signs agree by continuation from a connected local free side, using the axial marking. Dominated convergence gives smooth one-sided jets at smooth faces and transverse corners, with ordinary smooth extensions in the corresponding real charts. On the closed meridian product the same argument gives smooth limits with real azimuth varying, even when the endpoints agree or the complex radius vanishes: use the connected product of local exterior sides and an azimuth interval, and retain the limits of all ambient complex derivatives. The meridian parametrization itself is smooth at zero radius.

At any ordinary target the minimum clearance function has differential
\[
                               \Re(w\cdot dZ),\qquad w=n+i v,
\]
as follows by differentiating the null equation at the minimizing foot, where \(Z-y=\lambda w\). Conversely at a nonreal strict circle contact the real normal lies in the real span of \(\Re(Z-y),\Im(Z-y)\) by circle tangency. These vectors have equal positive length and are orthogonal, giving exactly one such representation with the chosen exterior normal. This local computation applies to each strict minimum at a double contact too. In the meridian chart, variation at fixed azimuth gives the two independent differentials of exterior signed planar distance at \(a,\bar b\) when both endpoints are distinct contacts. Equivalently this follows from the formula, since \(w\) lies in the complexified meridian, in one of its two null directions, and the two contacts use opposite null lines. Variation of the opposite endpoint is along the corresponding generator. In particular invertibility of a first-entry derivative in that opposite coordinate gives precisely simplicity on the ruling.

The open-set singularity assumption also implies no real extension through a core boundary point. Otherwise the real solution extends through a patch. The smooth extension into the core in the volume representation can be chosen to agree with that solution in a smaller patch neighborhood by cutoff. For frames based there, every ordinary circle stays separated from the support of the new density, by compactness. Their reached determinations all extend, a contradiction. Every realizer therefore contains \(C\): if some point of \(C\) were outside its closure, a path from it to infinity in that realizer's fluid would have a last contact with the core, and continuation along the tail would give a real extension there. The agreement at infinity is by Rellich, and the core exterior is locally a connected half-chart. Regular openness of the realizer gives the asserted inclusion. Consequently \(U\) agrees on every such own exterior with the actual total and vanishes on every realizer wall by limits.

Fix a real \(t\) and write the planes as \(e^{\pm(\alpha a+\beta b)}\), where
\(\alpha=ik(d_r(t)-i d_z)/2,\ \beta=ik(d_r(t)+i d_z)/2\)
and \(d_r\) is the radial projection. Exclude the finitely many angles, if any, at which one coefficient is zero. On all simultaneous meridian zeros on either sheet,
\[
       \Re((\alpha a)^2+(\beta b)^2)\le C_t-c_t\max(|a|,|b|)^2,\qquad c_t>0 .       \tag{2}
\]
Indeed in the large-product region let \(q^2=ab,\ m=\min(|a|,|b|),\ M=\max(|a|,|b|)\). Uniformly for all sources, the squared distance is \(ab+O(1+M)\) and the root is \(q+O(|q|/m)\) using the same sign for the pair. At comparable large moduli the product of the two scattered bounds is \(O(|q|^{-2})\), since the exponential moduli of the two leading terms cancel and the errors in the roots are bounded. This contradicts the plane product one. Thus on escape \(m=o(M)\). The roots have modulus at most \(C\sqrt{M(1+m)}\) there and (1) controls the volume kernel denominator after integration, so at a simultaneous zero \(|\Re(\alpha a+\beta b)|=o(M)\). This gives (2) since the larger weighted coordinate has imaginary part of magnitude at least \(c M\) and real part \(o(M)\).



### 2. Ordinary graphs in the full frame space

Write \(F,G\) for the entries on any selected marking. A regular ordinary graph here is a first-entry zero hypersurface on the adjacent free side reaching an ordinary target, with \(F\) simple along the ruling, \(\nabla F\cdot\nabla F\ne0\) and \(G\) vanishing on this graph. All such graphs have smooth limits to the face. Indeed the ruling is complex tangent to the face since \(w^2=0\), and the smooth implicit function theorem for a real extension of \(F\) gives a simple root in the complex ruling direction. The free side on this graph has a smooth defining function with nonzero differential, since imposing the equation of \(F\) by adding a multiple of the ruling does not change the clearance differential. A graph identity holding on an approaching open piece therefore holds on a whole smaller open side. For nearby frames the simple roots persist on the same boundary graph. One can either solve in \(\lambda\) on the frame chart, or approach by small positive normal translations of the nearby rulings. The ordinary clearance and access conditions persist by strictness and compact paths in the free region, followed by the local approach.

There is at most one such marked graph at each frame. We give the argument including the analytic input. Appendix A proves extension at all ordinary points and determinations on a generator if two derivative vectors on it are independent, or one simple common graph extends as an analytic hypersurface through the point. In either case the condition persists on a frame neighborhood (for the analytic graph, the continued graph agrees on the open side). Thus both cases are forbidden by hypothesis.

Suppose two different parameters \(\lambda_1,\lambda_2\) occur over a frame. In a small frame neighborhood their ruling derivative vectors must remain proportional. Let \(\psi_i\) be the quotient of second by first differentials on the corresponding regular graph. It is a holomorphic function on the open hypersurface, smooth to the boundary, by taking any fixed ambient derivative nonzero on the first entry. Its differential on the complex tangent plane \(L_i=\ker dF_i\) is complex linear also at the boundary. The pullbacks of the quotients by
\(P_i=y+\lambda_i w\)
are equal on the frame neighborhood.

Put \(u=n\times v\). At either boundary image point the complex coordinates \(w\cdot V,u\cdot V\) on \(L_i\) are independent, since their common ambient kernel is the ruling direction. For frame variations
\[
 w\cdot dP_i=i v\cdot dy,\qquad
 u\cdot dP_i=(1+\lambda_i k_u)\tau+i\lambda_i\delta
           \quad\text{if }dy=\tau u,\quad u\cdot dv=\delta ,
\]
where \(k_u=u\cdot dn[u]\). The second expression is a real-linear isomorphism to \(\mathbb C\), by \(\Re(1/\lambda_i)+k_u>0\). Indeed the circle has tangent \(u\) and normal acceleration component \(\Re(1/\lambda_i)\), and the signed distance Hessian in that tangent direction is \(k_u\). Hence the map onto the real boundary of each graph has rank three. On complexifying the real variations of both maps together, their image consists of all \((V_1,V_2)\in L_1\times L_2\) with \(w\cdot V_1=w\cdot V_2\): the determinant of the two displayed transverse rows in \((\tau,\delta)\) is \(i(\lambda_2-\lambda_1)\).

Differentiate the equal quotients and set \(V_2=0\) after complexification. Thus \(d\psi_1\) annihilates \(L_1\cap w^\perp\). Its pullback is killed by the fiber rotation sending \(v\) toward \(u\) and by a smooth lift of the displacement \(dy=u\). The bracket of these two vector fields also kills it and projects to \(-v\), since the first vector field is vertical and differentiates \(u\) to \(-v\). The three span the frame tangent space. Thus the quotient is constant on a relatively open patch of the boundary of the first graph. It is constant inside by extending its difference from that constant by zero across the smooth face in graph coordinates, with no distributional Cauchy-Riemann boundary term. The corresponding scalar combination of the two fields has zero Cauchy data on a noncharacteristic open complex hypersurface. The analytic equation solved for the second normal derivative forces all its jets to vanish. Continuation back to the real end contradicts independence of the two planes modulo \(O(|x|^{-1})\) remainders (use two different squared phases at infinity).

If two different markings share the parameter, nearby parameters must stay equal by this exclusion. The two graphs coincide on a whole real boundary patch, hence inside by the same zero-extension argument on the simple graph (restrict the other first entry there). The average of the two first entries is entire in \(Z\), by cancellation of the cosine over distance and the entire sine quotient, and nontrivial by plane dominance at real infinity. It vanishes on the graph. Take a constant complex ruling direction at a central point, transverse to the graph nearby. Some finite positive derivative of the average in this direction is not identically zero on the graph, by Taylor expansion in that variable. For the least such order, that derivative is nonzero somewhere on the boundary patch by the same boundary uniqueness. Its preceding derivative vanishes with a simple root there, giving an analytic extension of the graph by the implicit theorem. This too was excluded. Local uniqueness on a single marking is immediate from simplicity.

### 3. Stationary real patches are impossible

We shall count only moving meridian branches. We first show that the real continued field cannot vanish on an open patch of a smooth real surface in the core exterior everywhere tangent to the rotational vector \(X=(-x_2,x_1,0)\), with nonzero gradient. Work off the axis, which has no surface interior. Such a patch contains locally an interval of rotational orbits of arcs, by the flow of \(X\), and is analytic by the regular implicit theorem using a real component. Its complexification is common for both fields and the complex rotational vector is tangent to it. Take a real azimuth in this patch satisfying \(\alpha\beta\ne0\).

On the interior marked meridian, consider the smooth complex curve \(F=0\) where
\[
                     D_0=(a+b)F_a F_b\,(\nabla F\cdot\nabla F)
\]
is nonzero, keeping components where the ambient hypersurface germ is common and \(X F=0\) identically on that hypersurface. These are open and relatively closed germ tests on this locus, by holomorphic identity in ambient implicit charts. The physical patch gives points of this curve: both meridian partials are nonzero since the gradient is a nonzero multiple of a real meridian normal. We claim the curve has a limit with exactly one coordinate on the boundary and \(D_0\ne0\). Take an interior point and use a polynomial \(P\) in \(a\) equal to one there and arbitrarily small on \(K\), by polynomial approximation on the disk plus that point (connected complement). The holomorphic function
\[
               W_0=\exp((\alpha a)^2+(\beta b)^2)P(a)
\]
tends to zero on escape by (2). The exponential is uniformly bounded on the curve and its finite limits. Thus \(|W_0|\) at our point can exceed \(c>0\) strictly greater than the limiting supremum with \(a\in\partial K\). On the compact closure of the region \(|W_0|\ge c\) the function \(D_0\) has a finite bound by (1). Choose \(N\) so large that \(|D_0 W_0^N|\) at the selected point exceeds that bound times \(c^N\). Make the product nonconstant if necessary by multiplying by \(1+\epsilon(a-a_*)\) with sufficiently small \(\epsilon\), where \(a_*\) is the selected first coordinate, retaining the strict bound relative to the cutoff boundary. The projection to \(a\) is locally biholomorphic. Maximize its modulus on the closure of the component through the point in \(|W_0|>c\) of the kept locus, referring to this last holomorphic product. The maximum cannot occur at an interior point by local curve uniqueness and the maximum principle. Thus \(a\) remains interior, \(b\) hits its boundary and \(D_0\ne0\).

At this ordinary point the ambient common and tangency identities persist on the open side by Section 2. They hold on the graph up to an open three-dimensional boundary patch. Move to a nearby frame with \(v\cdot X(y)\ne0\), possible on any open frame set. For the holomorphic rotational vector at its target,
\[
                        w\cdot X(Z)=w\cdot X(y)=i v\cdot X(y).
\]
The first equality is skew symmetry, and the second uses rotational invariance of the core. Thus \(iX\) crosses the face transversely, yet is tangent to the holomorphic graph on its open side. This gives an analytic extension of the graph through the target. Explicitly choose the sign of the imaginary rotation so its flow points into the free side. The smooth boundary point flows to an interior graph point for a small fixed time, by flowing nearby interior graph points, using tangency and continuity. The inverse holomorphic flow applied to a small open graph at the interior point gives an analytic hypersurface through the original point agreeing with the given graph on a neighborhood on the free side, since all nearby free graph points follow the same flow inward. This contradicts Section 2. It proves the assertion on stationary patches.


### 4. Moving real-meridian frames at a double contact

Let \(\Phi:E\to\{|w|>1\}\) be the exterior conformal map normalized at infinity and \(\widehat\Phi(b)=\overline{\Phi(\bar b)}\). Put \(g=\log|\Phi|\). The maps are smooth to the boundary with nonzero derivatives by smooth boundary regularity for the Green function and the Hopf lemma, taking local harmonic conjugates. Use
\[
        A=\log\Phi(a),\qquad B=\log\widehat\Phi(b)
\]
locally with boundary angles \(\theta,\psi\), respectively. For each real azimuth under consideration take the smooth meridian curve \(F=0\) on the marked product with
\[
       D=(a+b) F_a F_b F_t\,(\nabla F\cdot\nabla F)\ne0,             \tag{3}
\]
requiring that \(G\) vanish on the **ambient** first-entry zero hypersurface as a germ. Here \(F_t=XF\) uses the rotational derivative, not a second physical measurement. This germ test is again open and relatively closed on the indicated locus. Denote the resulting Riemann surface by \(\mathcal S\). Both projections are locally biholomorphic there.

Count finite limits from the slice \(\mathcal S\) on the faces or joint boundary only with \(D\ne0\). At ordinary limits the full ambient graph property holds as in Section 2. In particular there is at most one marked ordinary limit at each angle of a given side: the meridian plane and the boundary point fix the frame, including the choice of tangent orientation since the varying opposite coordinate fixes the null line.

At joint limits with \(a=\bar b\) the target is real on the core wall. These can be ignored for almost every azimuth, in the sense of angular length on both sides. Indeed the marked trace on that real wall, parameterized by a boundary angle and the real azimuth, is smooth. At such zeros its azimuthal derivative is nonzero by (3). The zero set in these two parameters is area null by the real implicit theorem applied to a component. Use Fubini on both markings. Limits with \(a+b=0\) were removed by (3).

For all remaining joint limits we have two distinct strict contacts. Let \(h_1,h_2\) be the signed minimum clearances at the two contact neighborhoods of the circle, defined on a full target neighborhood by smooth minimization. Their differentials at the target are independent also **on the real tangent space of the complex first-entry graph**. Indeed the two complex null vectors \(w_1,w_2\) of the contacts lie in the complexified meridian, whereas \(dF\) is nonzero on the complex transverse direction by \(F_t\ne0\). Every meridian variation can be corrected to a variation in \(\ker dF\) using a complex transverse vector on which both real clearance differentials vanish. Use the independence in the meridian from Section 1. Consequently the first-entry graph in a smooth extension is cut by the two faces in a smooth transverse corner. Its part with both clearances positive is locally connected in a sufficiently small corner chart, is genuinely holomorphic, and carries \(G=0\) by the approaching common germs and identity.

Parameterize the first face of the extended graph by its frame \((y,v)\) near the first foot. To justify this, for nearby frames solve \(F(y+\lambda(n+i v))=0\) for \(\lambda\) using the smooth extension and the nonzero complex ruling derivative. All these targets have \(h_1=0\) because the first foot is still a strict local minimum with zero clearance. Conversely the minimizing foot and the null representation there recover the frame smoothly from any nearby graph point on this face. In particular on this three-dimensional frame chart
\[
                         H(y,v)=h_2(y+\lambda(n+i v))
\]
has nonzero differential at the joint limit by independence on the graph. The part with \(H>0\) gives actual ordinary common graphs reached through the free side: the neighboring free corner is connected, the markings come from the approaching free germs, and the implicit graph on that corner is common. All simplicity and noncharacteristic tests persist.

Off a pole the meridian frames of the chosen orientation form a smooth real surface in frame space, with coordinates the first angle and azimuth. Indeed \(y\) is the signed meridian boundary point rotated by that azimuth and the unit tangent is fixed in its meridian by the oriented null line. Within this surface the zero set of \(H\) where its restricted differential is nonzero has area zero. Use countably many such charts for all the joint targets and markings, varying real azimuth. They can be chosen about the considered points in the finite-dimensional second-countable space of marked configurations. Within each, any sufficiently near such joint point is the corresponding implicit root by local uniqueness. The same argument works from the other foot. Fubini therefore permits discarding, for almost all azimuths, a null set of first angles for the first-foot assertion and a null set of second angles for the second-foot assertion. At the remaining joint points the full differential of \(H\) is nonzero, so its derivative along **rotation of the tangent direction at the fixed foot** is nonzero. This is a direction transverse to the meridian frame surface. Hence one of the two small signs of rotation makes the point an ordinary common graph with exactly that perturbed frame.

At a given such meridian frame no ordinary limit can coexist with a joint limit, since the ordinary one persists for both signs of rotation. Nor can three joint limits coexist: two would give ordinary graphs for the same sign of small rotation. Distinct parameters or markings stay distinct for small perturbations. Both contradictions use Section 2 on the full frame space. This gives at most two joint limits and none with an ordinary one, at almost every angle of each side. Poles at the foot whose angle is being counted form only a finite exception.

For clarity we convert this count to the measure appropriate for limits approaching either face first. At a joint limit locally solve \(B=H_0(A)\) at fixed real azimuth on a smooth extension of the meridian product jets. Its differential at the point is complex linear by the one-sided jets. Denote the complex derivative by \(s\ne0\). Points with \(\Im s\ne0\) are isolated among joint points in that chart since the derivative of \(\Re H_0(i\theta)\) is \(-\Im s\). They have zero length in both projections by countably many charts. At \(s>0\) real the angle relation is locally a smooth increasing diffeomorphism with derivative \(s\) on the joint set. In particular angular null exceptions on one side remain null on the other for these incidences.


The case \(s=1\) has zero angular length. Otherwise in one chart take a positive-length subset. Near such a point \(\Re A>0,\ \Re H_0(A)>0\) describes a connected side of a Lipschitz graph over \(\Im A\), by positive derivative in the horizontal direction and taking the maximum of the two lower bounds. Here \(H_0\) is holomorphic with bounded derivative and gives common zeros by the preceding graph identity. Its derivative minus one has zero boundary values on positive length and must vanish identically. To justify boundary uniqueness take a smaller rectifiable Jordan region with that boundary portion retaining positive length, then map a disk to it. Arclength and harmonic measure on a rectifiable Jordan boundary are mutually absolutely continuous by the F. and M. Riesz theorem. A bounded holomorphic function on a disk continuous on the boundary and zero there on positive measure vanishes identically by Jensen's inequality and Fatou's lemma applied to the negative part of its log modulus (move a nonzero point to the center if necessary). Thus \(H=A+i\lambda\) for a real constant \(\lambda\). The common zeros continue along
\(\widehat\Phi(b)=e^{i\lambda}\Phi(a)\)
through the entire open exterior, lifting a path to the marked cover. This reaches comparable infinity, contradicting (2), since the conformal maps have linear leading terms there. The same argument excludes an open equality of the two log moduli anywhere on \(\mathcal S\), by a constant unimodular quotient.

On the disjoint union of the two angle circles let \(M_0\) be the set of angles having an ordinary limit with \(D\ne0\). For joint limits with \(D\ne0,\ s>0\) put
\[
                   J_0=\int\sum \min(1,s)\,d\theta .
\]
The counts are measurable: use the closure of \(\mathcal S\) in the finite closed product and the open test \(D\ne0\), then countably many simple implicit charts and, for positive slopes, local angular diffeomorphisms. On each such chart the projection on the first angle is injective and has continuous inverse on its incidence image; one can first exhaust by compact pieces for these counts and then disjointify. For ordinary points the local graph is likewise single-valued on the boundary. By \(\min(1,s)\le(1+s)/2\) and change of angle on the joint charts, \(J_0\) is at most half the integral of the joint degrees on both circles together. These degrees are at most two almost everywhere, and zero almost everywhere on \(M_0\). Hence
\[
                             |M_0|+J_0\le4\pi.                       \tag{6}
\]

### 5. Interior measure of the real turns

On \(\mathcal S\) put
\[
  u=g(a),\quad v=g(\bar b),\quad f=\min(u,v),\qquad \mu=-\Delta f .
\]
The Laplacian here includes area in conformal charts. The two functions are positive harmonic. Their minimum is locally Lipschitz superharmonic with density of \(\mu\) on regular equality arcs given by \(|\nabla(u-v)|\) times arclength by the jump formula. Critical equality points are isolated locally by the preceding nonidentity, with no atoms by bounded first derivatives and excision.

By (2) we can choose \(L_0=C_0-\Re((\alpha a)^2+(\beta b)^2)\) positive on the curves and tending to infinity on escape. Take a smooth convex nonincreasing cutoff \(\chi\) on \([0,\infty)\) equal to one at zero and zero from one onwards. For \(M>1\) take \(C_M\) strictly larger than \(|D|\) wherever \(L_0<2M\) on \(\mathcal S\), possible by (2) and closed-product regularity. Use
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

At \(u=h,\ v\ge h\) the level density \(|\nabla u|d\sigma\) is exactly \(|d\theta|\), and likewise for the other side. Ignoring factors \(\chi_*\le1\), count the points in its support with the given angle and level on these respective loci. For fixed cutoffs the counts are uniformly bounded for \(h\) near zero: the compact closure of the relevant ranges has \(|D|\) bounded below and is covered by finitely many smooth simple implicit charts with unique root on each for either projection. Every subsequential limit at fixed angle is an ordinary or joint limit considered in Section 4. Distinct points in a simultaneous count cannot coalesce at the same marked point, by the same local uniqueness. For joint limits in the first count, \(A=h+i\theta,\ \Re H_0(A)\ge h\) gives \(\Re s\ge1\) by first variation. Thus only \(s>1\) needs counting almost everywhere, and for the other side the reciprocal test uses \(0<s<1\). By change of angle the two joint upper counts together integrate to at most \(J_0\). The ordinary ones cost at most \(|M_0|\). Use upper dominated convergence along a sequence of good levels tending down to zero in (7), or reverse Fatou with the uniform bound. By (6) we obtain \(\int\chi_*\,d\mu\le4\pi\). Let \(\epsilon\downarrow0\) and then \(M\uparrow\infty\) by monotone convergence to get
\[
                              \mu(\mathcal S)\le4\pi.                 \tag{8}
\]


### 6. Every real wall is charged away from its core contacts

Suppose two distinct original realizers \(H,H'\) exist. The field \(X\) is tangent to the core and to any realizer at its core contact points, by enclosure.
On the real open exterior of the core the walls are real analytic locally. Indeed a nontrivial real component of \(U\) is analytic, and its zero set at a wall point there has dimension two, since it contains the wall and has no interior. Use Malgrange's theorem on smooth submanifolds in real analytic sets of equal dimension (Malgrange, *Ideals of Differentiable Functions*, VI, Proposition 3.11, also recalled by [Lebl](https://arxiv.org/abs/0710.3801)). The real component is nontrivial by the incident plane and continuation. The points where the gradient of \(U\) vanishes on this part of either wall have area zero: analytic restriction and the zero-set measure property apply since vanishing on an open part gives zero Cauchy data, impossible by zero extension and unique continuation. On the wall off the core the tangencies of \(X\) also have area zero: on each connected analytic chart a tangency set of positive area would make \(X\) tangent on the chart and give a regular open patch as excluded by Section 3. Use countably many charts.
Two distinct walls here cannot meet tangentially. Both are zeros of the same field on the closed exterior of the core, with smooth one-sided values there. At a tangency extend the common real component smoothly locally for Taylor expansions, if necessary. It has finite nonzero leading homogeneous term by analyticity off the core, and on the core by Appendix B applied to the actual physical solution on the own exterior (the jets there are those of the chosen extension by agreement on that open side). This leading term is harmonic, by the Helmholtz equation on the open side. Use common tangent graph coordinates and subtract the first graph height, preserving the orthonormal linear part. With \(x'\) tangential and \(s\) the new height, the real component is \(s W(x',s)\) by smooth division. The first nonzero homogeneous term of \(W(x',0)\) is the normal derivative of that harmonic polynomial on the tangent plane, nonzero by harmonic Cauchy uniqueness since the polynomial vanishes on the plane. Thus \(W(x',h(x'))\) has the same nonzero leading term for the second graph \(s=h(x')=O(|x'|^2)\). If unequal graph values accumulated at the center, this last function would vanish on open sets accumulating there by the second wall equation. All its jets at the center would be zero, impossible. Hence tangencies give local coincidence. Their locus is then both open and closed on the first wall, and connectedness of both walls forces equality. Consequently the intersection for a distinct pair is transverse and has area zero.


Write \(e_H(t)\) for the angular length in the signed meridian of the subset of \(\partial K\) rotating at azimuth \(t\) into \(\partial H\), using the angle of \(\Phi\). The two contact sets are closed and disjoint, because any common contact would be a tangency of the two walls. Thus
\[
                         e_H(t)+e_{H'}(t)\le 2\pi .
\]
For almost every real azimuth and almost every first angle outside the contact set of \(H\), the path in the signed meridian
\[
                a=\Phi^{-1}(R e^{i\theta}),\qquad 1\le R<\infty
\]
meets the wall of \(H\) at an off-core regular point in that plane, with
\[
    r\ne0,\quad \nabla U\ne0,\quad X\text{ transverse to the wall},\quad
    \text{the meridian plane transverse to the wall},\quad x\notin\partial H'.
                                                                      \tag{9}
\]
In fact the starting point is strictly in the material by enclosure and exclusion of contact, while the ray reaches infinity. The path avoids the axis except at two angles, since the normalized map intertwines \(a\mapsto-\bar a\) with the same reflection by normalization. On each of the signed charts off the axis and off the core the map from the wall to \((t,\theta)\) is smooth. The gradient, rotational and intersection exceptions above have null images by local Lipschitz bounds on countable charts. A meridian tangency has zero azimuth differential on the wall, hence null image by Sard. We can discard all critical values of the map to ensure that the angle varies with nonzero derivative along the slice. Fubini gives the assertion, and the same for \(H'\).

At such a regular point \(U=0\), its gradient is a nonzero complex multiple of a real normal. Thus the meridian derivatives \(F_a,F_b\) are nonzero by transversality of the slice, \(F_t\ne0\) by the condition on \(X\), and the gradient square is nonzero. The physical marking is used. The local common holomorphic hypersurface is obtained by complexifying the real wall: in local analytic graph coordinates both entries vanish by identity from the real patch. Thus this point belongs to \(\mathcal S\) in the fixed slice. On the local complex curve the antiholomorphic map \(a\mapsto\bar b\) fixes the real slice arc. Its differential reflects in the tangent line, since it is antilinear and fixes the tangent vector. Hence the real arc lies on \(u=v\), with opposite normal derivatives of \(u,v\) there. Where the angle varies, this gives
\[
                d\mu=2|\partial_n g|\,d\sigma=2|d\theta|
\]
on the arc, with \(n\) either meridian unit normal, by the Cauchy-Riemann equations for \(\log\Phi\). Applying change of variable with multiplicities on these regular real arcs (disjointify in countably many charts), each wall contributes at least \(4\pi-2e_H(t)\), respectively \(4\pi-2e_{H'}(t)\), for almost every azimuth. We used only points outside the intersection so the charges add. By (8) this forces \(e_H(t)+e_{H'}(t)=2\pi\) for almost all \(t\).

Thus the two closed contact sets on the core cover its entire wall. Indeed any relatively open gap would contain a nonpolar patch and give omitted angle on an open azimuth interval. Since the core wall is connected and the sets are disjoint, one is the whole core wall. The corresponding realizer must be the core by local equality of same-dimensional embedded surfaces, connectedness and boundedness of the material side.

A second realizer strictly contains the closed core since the two walls are disjoint. If incidence is not parallel to the axis, uniqueness for the rotational core as an actual realizer follows from Appendix C. If it is parallel, the exterior total for the core is rotational by direct uniqueness. Hence the second wall must be rotational: a transverse rotational derivative of a Dirichlet total would give zero normal derivative on an open patch, impossible by zero extension and unique continuation. Its wall off the axis has regular open parts in the core exterior, contradicting Section 3. This proves the assertion.



## Appendix A. Two independent ordinary contacts on an arbitrary smooth core and recovery of real continuation

### Local statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0,d\in S^2\). Suppose an attainable total near the real end has a Helmholtz continuation to the real exterior of an auxiliary solid \(H\) as above, smooth to its boundary from outside. No boundary condition is imposed on the auxiliary wall. Write \(Y=(U,\bar U)^t\) on this real domain. On complex points the two entries are continued holomorphically.

Let \(y\) be on that wall, \(n\) its exterior unit normal and \(v\) a real unit tangent. On the oriented generator \(Z=y+\lambda(n+iv)\), an ordinary point in this result means that \(\lambda\ne0\) is finite and the characteristic circle
\[
          \{x\in\mathbb R^3:(Z-x)^2=0\}
\]
misses the closed material except at \(y\), with strictly positive second variation there of exterior signed distance restricted to the circle. Squares and dot products in complex coordinates are bilinear. Use determinations of the pair reached from the real exterior along paths where the characteristic circles miss the closed solid, using the same determination of the kernel distance for both entries. At an ordinary contact these are germs on the adjacent open side and have smooth limits as proved below. The determinations can be chosen separately at different contacts.

Suppose at two such marked ordinary points there are common zeros of the limiting pair with **independent** vectors \(\partial_\lambda Y\) over \(\mathbb C\). Each must be a simple common graph on the adjacent open side. More precisely the zero of a scalar linear combination simple in \(\lambda\) defines a graph there on which both vanish, reaching the marked point. No such inference is made just from two pointwise zeros.

For the assertion concerning ordinary points on a single generator, one may instead assume just one such simple common graph extending as a holomorphic hypersurface through its ordinary point, transverse to the ruling. In that case use the one graph twice as sending patch, with the linear contour observations (3') below.

Then both entries extend holomorphically through **every ordinary point of this generator** on every indicated determination. Moreover if this hypothesis of two independent contacts holds for **each** \(v\) in the unit tangent circle at \(y\), the actual real total extends across \(y\) as a Helmholtz solution. In that case if the wall itself has zero Dirichlet data and \(\partial_n U(y)\ne0\), it is real analytic near \(y\).

The result is local in the anchor. It requires no bound on derivatives beyond smoothness, no sign of \(\Re\lambda\), and no convexity. It does not assert existence of the common graphs for a general pair of realizers.

### Local proof

### 1. A common analytic cap and a complex change of coordinates

Use coordinates relative to \(y=0\), with \(X\) along \(n\) and \(T\) tangential. The exterior is locally \(X>f(T)\), with \(f(0)=df(0)=0,\ f''(0)=K\). Put \(u=n\times v,\ w=n+iv\). The circle at \(\lambda w\) has center \(P=\Re(\lambda w)\), radius \(|\lambda|\), and plane perpendicular to \(\Im(\lambda w)\). It passes through zero with tangent \(u\), and for \(p\) on it
\[
     n\cdot p=\tfrac12\Re(1/\lambda)|p|^2 .
\]
Indeed the projection of \(n\) into its plane equals \(\Re(1/\lambda)P\) and \(P\cdot p=|p|^2/2\). The strict second variation condition is exactly
\[
                 K(u,u)<\Re(1/\lambda).                               \tag{1}
\]
By the nondegenerate minimum and separation elsewhere, the minimum signed distance over the circle is a smooth defining function of the adjacent open side near the target. Its differential there is \(\Re(w\cdot dZ)\), by differentiating the null square at the moving minimizing point. This holds also on small closed parameter disks and for nearby directions at the anchor. In particular the open side is locally connected.

Fix the two marked points and any one proposed receiving point. For the real continuation assertion use finitely many choices of pairs with angular neighborhoods as justified below. Enlarge the solid by replacing the graph very near zero by
\[
             f_*(T)=\tfrac12 K(T,T)+\delta_0 |T|^2
\]
and interpolating smoothly to the original graph by a cutoff in a small annulus. Choose \(\delta_0>0\) so small that (1) still holds with \(K+2\delta_0 I\), keeping strict margins. The new graph is between \(f\) and \(f_*\) near zero. It preserves the wall and domain topology by a small smooth graph isotopy. On a small patch the circles have strict quadratic clearance above even the upper graph, uniformly also on closed smaller disks and arcs. This follows by Taylor expansion along the circle. Elsewhere there is strict separation. Thus the contacts persist. Accesses to targets translated by a small fixed positive distance along \(n\) are preserved by making the cap tiny, since finitely many compact access paths have positive clearance. The final short translations down to the contacts stay on the free side even for the upper graph by the same minimum differential. Hence the physical determinations on these patches are preserved. For nearby directions one can continue from the initial translated target in the same local side. In the full-circle case first take finitely many angular neighborhoods with strict margins, free accesses and common-graph identities for the original wall. Existence of these neighborhoods follows from the regularity and graph argument below, which apply also before enlargement. The cap can then be chosen once, retaining the margins on smaller closed subarcs covering the unit circle.

Represent the scattered part of the field by finitely many interior point sources and one smooth single layer on the enlarged wall. In detail, to solve the interior Helmholtz Dirichlet problem with the scattered trace, the only obstructions are its pairings with normal derivatives of the real Dirichlet eigenfunctions at \(k^2\), by the Dirichlet Fredholm alternative and smooth regularity. The corresponding pairings for the outgoing fundamental solution at an interior point are up to sign the eigenfunction values there by Green's identity. These vectors span, since no nonzero linear combination of a basis vanishes identically. Subtract finitely many such poles to remove the obstructions. The remaining field glued continuously to its interior solution has just the single surface source from its normal derivative jump, so the representation follows by whole-space radiation uniqueness. For the conjugate use conjugate data and incoming kernels. Write the representation as plane and poles minus a layer with kernels
\[
                   e^{\pm ik\sqrt Q}/(4\pi\sqrt Q),\qquad Q=(Z-x)^2.
\]
The same construction applies on the original wall. Starting with positive distance, continue the roots along the specified paths. They are locally holomorphic in the target and vary continuously with the compact source set by nonvanishing. Equality of the two representations follows by unique analytic continuation from the real end. All terms away from the contact source are holomorphic locally by separation. The sine divided by the distance is entire in \(Q\).

Smooth one-sided jets follow directly on either smooth wall. The derivative of \(Q\) in a real source coordinate along \(v\) is \(-2i\lambda\ne0\) at contact. Choose a fixed unit scalar rotating this derivative to have strictly positive real part locally. With a smooth cutoff transfer derivatives of the scalar kernel in \(Q\) by integration by parts in that coordinate, dividing by its nonzero complex derivative and differentiating smooth coefficients. After any fixed number of differentiations the local singularity is bounded by a constant times the inverse square root of the absolute real part of the rotated \(Q\). Uniform integrability follows by that source coordinate change. Off the singular slice the chosen roots converge locally by separation and connectedness of the side. This gives continuous limits of all derivatives, hence smooth jets in the smooth side chart. Since \(w\cdot w=0\), the ruling directions are tangential to the face, and a simple scalar graph is transverse to this face. Indeed the differential of the face is unchanged on adding an arbitrary multiple of \(w\) to a variation. The smooth implicit function theorem on smooth extensions across the face gives a connected one-sided graph near the marked point. On its interior the graph is holomorphic and the common identity propagates by analytic uniqueness. This argument gives the required openness in direction. More explicitly on any sufficiently small ruling disk, varying \(v\) and approaching the disk by translating by \(s n,\ s>0\), the simple zero stays inside by the argument principle and lies on that same common graph. At \(s=0\) the limits on the disk are holomorphic in its parameter by uniform convergence. Thus simplicity and independence persist at the nearby limiting roots.

For the moment work on one arc and use notation \(v_0\) for its center. Set
\[
 C_*=(a_0+b_0)n+i b_0 v_0,\qquad
 K(u_0,u_0)+2\delta_0<2a_0<\min_i\Re(1/\lambda_i),
 \qquad u_0=n\times v_0 .
\]
The minimum uses all three points for the first assertion, just the sending points when proving real continuation. Choose \(b_0>0\) sufficiently large as specified next. Use new relative coordinates \(Z'\) for old coordinates \(x\) by
\[
 Z'=\frac{x-C_* x^2}{1-2 C_*\cdot x+C_*^2 x^2},\qquad
 x=\frac{Z'+C_* (Z')^2}{s(Z')},\qquad
 s(Z')=1+2C_*\cdot Z'+C_*^2 (Z')^2 .
\]
The inverse and the identity
\[
               (x_1-x_2)^2=(Z'_1-Z'_2)^2/(s(Z'_1)s(Z'_2))
\]
follow by substitution. The transformed parameters satisfy \(1/\lambda_i'=1/\lambda_i-2w\cdot C_*\), with positive real part at \(v_0\) and nearby, since \(w\cdot C_*=a_0+b_0(1-v\cdot v_0)\). Both maps are nonsingular near the designated points and the local source. In particular, on the transformed ruling \(w\cdot dx=w\cdot dZ'\) by differentiating the inverse.

Write \(\eta\) for the original real tangent parameter of the cap and \(Y=Y(\eta)=(X_Y,T_Y)\) for its transformed position, temporarily using \(Y\) for a source point. Its complex graph is analytic, tangent to the real plane at zero, and \(Y=\eta+O(|\eta|^2)\). At the center direction direct expansion gives
\[
 \Re((n+i v_0)\cdot Y)
    =\tfrac12 K(\eta,\eta)+(\delta_0-a_0)|\eta|^2
             -2b_0(v_0\cdot\eta)^2+O(|\eta|^3).
\]
The \(u_0\)-coefficient is strictly negative. Choose \(b_0\) so the whole quadratic form is negative definite. Uniformly on a small closed angular neighborhood \(I\) of \(v_0\) there is then a positive \(c\) such that
\[
                 \Re(w\cdot Y)\le-c|\eta|^2 .
\]
Use only a small local smooth cutoff equal to one near zero. Its support may be decreased as needed. The rest of the layer is holomorphic near each designated target, on neighborhoods allowed to shrink after this choice.

Omit primes from now on. Multiply the pair by \(s(Z)^{-1/2}\) locally on each patch. Up to a sign common to the two entries and a holomorphic vector, its local layer is
\[
 -\int_{\Gamma}\frac{\cos\sqrt{k^2 (Z-Y)^2/(s(Z)s(Y))}}
                         {4\pi\sqrt{(Z-Y)^2}}\ q(Y)\,dS_Y .             \tag{2}
\]
Here \(\Gamma\) is the parametrized transformed cap and \(q\,dS\) denotes the original vector density times the original real surface element, the cutoff and \(s(Y)^{1/2}\), taken equal to one for this last factor at zero. Integration is always in the original real parameters. The distance identity yields (2), with the relative sign constant on the connected local source patch wherever the determination below agrees up to sign. The analytic multiplier and sign are nonzero, so after absorbing this sign in each pair the two derivative lines and their independence are preserved.

Use \(a=X+i v\cdot T,\ b=X-i v\cdot T,\ z=u\cdot T\) at the target, writing subscripts for source values. At the three transformed positions \(a=z=0,\ \Re b>0\). For \(\Re a>0,\ z\) real and \(b\) in small closed disks about the positions, write \(A'=a-a_Y,\ B'=b-b_Y\). Then
\[
  \Re B'\ge c'>0,\quad
  \Re(A'+(z-z_Y)^2/B')\ge\Re a+c|\eta|^2-C|\Im z_Y|^2
                       \ge\Re a+c|\eta|^2/2 .
\]
Indeed minimize the real quadratic in \(z-\Re z_Y\) and use \(\Im z_Y=O(|\eta|^2)\). Take the product of the two right half-plane square roots of \(B'\) and \(A'+(z-z_Y)^2/B'\). For real \(a>0,\ z=0\) sufficiently close to zero the inverse targets are on the physical free side uniformly over the disks, since the minimum differential there is \(d\Re a\). Thus the branch and sign match on a nonempty open part. The layer so defined continues the physical germ to the whole indicated small rectangle in \(t=\Im a,z\) for each small \(\Re a>0\), with the other holomorphic terms continued in their neighborhoods. It has smooth limits there as \(\Re a\downarrow0\), uniformly over the disks, by the integration by parts argument above applied to the transformed square or by Section 4. For positive \(\Re a\) it is locally holomorphic even in \(z\) about every real \(z\) in the rectangle.

Use a common constant component basis making the first component simple at both roots. Write \(Y_i\) for the signed transformed pairs in this basis and \(\gamma_i\) for small positively oriented \(b\)-circles around the two roots. We have for \(a=it,\ t,z\) real near zero, uniformly in a small arc about \(v_0\),
\[
            \frac{1}{2\pi i}\int_{\gamma_i} Y_{i,2}/Y_{i,1}\,db=0.     \tag{3}
\]
Indeed the denominators on the circles stay uniformly away from zero by continuity at the original disks. Start at small real \(a>0,\ z=0\) where the physical graph gives the identity by the residue theorem, also for a neighborhood for each such \(a\). Use analytic uniqueness in \(t,z\) on the connected rectangle at fixed positive \(\Re a\) and pass to the limit. This proves (3) without requiring the entire synthetic rectangle to lie on the physical side.

For the single analytic graph version use the same cap construction, repeating its ordinary point as the two sending positions. All openness and clearance conditions in Section 1 hold just as for each separate root. The transformed analytic graph is given by \(b=d(a,z,v)\) by analytic implicit inversion since its ruling derivative test is nonzero. Shrink disks and real direction arc to put its value inside a single fixed circle \(\gamma\) around that root with a uniform separation from the contour. In place of (3) use
\[
        \frac{1}{2\pi i}\int_\gamma \frac{Y_j}{b-d(a,z,v)}\,db=0,
                         \qquad j=1,2,                               \tag{3'}
\]
where \(Y_j\) here denotes the two entries of that same transformed sending pair. This follows first on the open part near small positive real \(a\), by the common graph identity and Cauchy's formula. The graph continues to describe the true zeros in this open part since the graph extends and agrees on the adjacent side. The same connected-rectangle continuation as for (3) gives (3') on the whole small real rectangle at the limit. The following spectral estimates are common to both versions. Instructions using two independent residue rows in Section 6 concern (3); we include the replacement for (3') there.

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
This follows by integration by parts from the Gaussian integral at \(j=0\). The half-integer denominators give normally convergent remainder series, holomorphic for bounded \(H\), \(\Re B'>0\), all \(A',z'\). The identity \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives \(\cos\sqrt{HQ}/(4\pi\sqrt Q)\) for the other terms with the required branch. Substitute \(H=k^2/(s(Z)s(Y))\). At order zero in \(\exp(B'H/(4\lambda))\) the source exponent is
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

Specifically multiply (3) by the real cutoff, take coefficient \((L,0)\), and use the preceding estimates on its zero value. The two harmonic linear terms are the scalar \(-\omega/(8\pi^2 P)\) times the matrix with rows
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

Use (11) at the third transformed point, on compact \(b\)-neighborhoods in \(\Re b>0\). The third patch and its coefficient sizes were fixed before the estimates. For \(|\xi|\le c'\lambda\) with small \(c'>0\), the frequency direction stays in the interval of exponential decay. For \(|\xi|>c'\lambda\), the Gaussian together with (9) in the fixed cone and the small-support bound beyond it gives exponential decay in \(\lambda+|\xi|\). All the integrals therefore converge holomorphically on a full complex neighborhood of \(a=z=0\), using synthesis \(e^{-\lambda a+i\xi z}\); the analytic coefficients are summable there. The remainder is holomorphic there already. Equality with the true fields on the open side follows from their representation on the open part in Section 1 and holomorphic uniqueness on the local side. Invert the analytic coordinates and nonzero factors. Since the receiving point and its access were arbitrary, the first assertion follows. The decay proof itself needed only the two sending points.

### 8. Recovering the real field when every direction is available

Fix the single analytic cap chosen in Section 1. We may apply the argument with just the two sending points at any one direction on this cap. Thus each direction has an open arc with exponential estimates. Use compactness again to obtain a finite cover by smaller arcs with uniform bounds on each of them. In original real tangent parameters let \(g(\eta)\) be the untransformed single layer density including the original analytic cap area factor. Take a common smooth cutoff \(\chi\) equal to one near zero, supported where all the finitely many cutoffs equal one. Further shrinking can always be done after getting the estimates, since changes away from zero cost exponentially little by the strict gap. Undoing the constant component bases and the nonzero analytic multiplier \(s(Y)^{1/2}\), each arc has
\[
 \left|\int e^{r\phi_v(\eta)} A(\eta)\chi(\eta)g(\eta)\,d\eta\right|
       \le C e^{-\epsilon r},\qquad \phi_v(\eta)=w\cdot Y(\eta).       \tag{15}
\]
Here \(r\ge1\) and \(A\) is arbitrary holomorphic of norm at most one on a fixed complex parameter neighborhood. Indeed the inverse rational coordinate map followed by tangential projection expresses \(\eta\) as a holomorphic function of \(Y\). The multiplier neighborhoods in Section 2 can from the outset be fixed small enough for this change and the nonvanishing factors, with a common bounded parameter neighborhood containing their images. We are free to restrict the class of tests to functions bounded on a larger fixed polydisk. All phases are analytic and uniformly bounded on some fixed small polydisk on which these inverse substitutions can be made, by choosing the source neighborhoods sufficiently small from the start.

We transfer (15) to
\(\psi_v(\eta)=i v\cdot\eta-\eta^2\).
This step does not require any quantitative lower bound for \(\epsilon\). All phases on the segment from \(\phi_v\) to \(\psi_v\) have real part at most \(-c|\eta|^2\) on the real support, for some fixed \(c>0\). Their difference has zero constant and linear terms. Divide the segment into a fixed finite number of steps so that the phase increment \(D\) has \(|D|\le c|\eta|^2/4\) on the real support. At one step suppose (15) is known for the current phase with rate \(\epsilon>0\). Replace \(e^{rD}\) by its Taylor polynomial through \(m=\lfloor\delta r\rfloor\). This costs at most \(C e^{\epsilon r/2}\) in multiplier norm for sufficiently small fixed \(\delta>0\), since on the fixed complex neighborhood \(|D|\le M\) and \(\sum_{j\le m}(rM)^j/j!\) has exponential rate tending to zero with \(\delta\) by \(j!\ge(j/e)^j\). On the real support the error multiplied by the old exponential is bounded by
\[
 e^{-3c r|\eta|^2/4}
       (c r|\eta|^2/4)^{m+1}/(m+1)!\ \le\ 3^{-(m+1)} .
\]
This proves a positive rate for the next phase with exactly the same multiplier class. After finitely many steps take the least rate over the finite cover. This gives (15) with \(\psi_v\) for all directions at once.

For \(x\) in a small complex neighborhood of zero consider
\[
 \frac{1}{(2\pi)^2}\int_{\mathbb R^2_p}
 \left[\int_{\mathbb R^2_\eta}
 e^{i p\cdot(\eta-x)-|p|(\eta-x)^2}
 (1+i(p/|p|)\cdot(\eta-x))\,\chi g(\eta)\,d\eta\right]\,dp.             \tag{16}
\]
This is holomorphic there. Indeed the new factors relative to (15) have analytic norm at most \(C e^{C|x||p|}\), absorbed by the exponential gain for small \(x\). For real \(x\) the result equals \(\chi g(x)\). To verify this insert \(e^{-h|p|}\), \(h>0\), then use Fubini. For \(t=\eta-x,\ s=h+|t|^2\) the inverse transform of \(e^{-s|p|}\) at \(t\), keeping \(s\) fixed, is \(s/(2\pi(s^2+|t|^2)^{3/2})\) by the Poisson kernel formula. Integrating in the parameter from \(s\) to infinity gives \(1/(2\pi\sqrt{s^2+|t|^2})\) for the transform with the extra factor \(1/|p|\). Apply \(t\cdot\nabla_t\) at fixed \(s\) to that last expression and add. The resulting kernel is
\[
         \frac{h}{2\pi((h+|t|^2)^2+|t|^2)^{3/2}} .
\]
It is dominated by the Poisson kernel of height \(h\), and its mass tends to one by rescaling \(t=h t'\) and dominated convergence. This proves the identity on passing to \(h\downarrow0\), also justified in the outer integral of (16) by the exponential bound on the bracket.

The normal derivative jump is therefore analytic near zero on the analytic cap. For the glued field after pole subtraction, correct the interior side locally by a homogeneous Helmholtz solution of zero trace with the prescribed analytic normal derivative difference, by the analytic Cauchy theorem on the noncharacteristic cap. Values and normal derivatives now match. The joined field solves the equation distributionally, hence is analytic. Restore the pole terms and plane, which are analytic here. On the original real fluid this extension agrees with the actual field by unique continuation on the connected small exterior graph neighborhood, since it agrees above the enlarged graph. If the physical trace is zero and the normal derivative nonzero, a real scalar component with nonzero normal derivative defines the wall locally by the analytic implicit function theorem. This proves the remaining assertions.


## Appendix B. Finite boundary order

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


## Appendix C. Nonaxial single-plane uniqueness for every smooth body of revolution against unrestricted three-dimensional competitors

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
