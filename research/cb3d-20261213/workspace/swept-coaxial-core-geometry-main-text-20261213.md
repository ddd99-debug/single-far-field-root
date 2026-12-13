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

