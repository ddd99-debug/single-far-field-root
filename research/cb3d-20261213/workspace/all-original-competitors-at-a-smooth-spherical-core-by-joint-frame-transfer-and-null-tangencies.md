# Single-plane uniqueness at a smooth spherical core by transfer between frames and null tangencies

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\) and one attainable complete complex column. Suppose the total at the real end has a Helmholtz continuation to \(|x|>R\), smooth up to the sphere from outside, with \(R>0\). An arbitrary real center is allowed after translating the coordinates and normalizing the incident phase. The sphere need not be sound-soft. Use the holomorphic field pair \(\mathcal U=(U^+,U^-)\) issuing from the total \(U\) and its conjugate, on the two lifts of the domain of complex targets with real characteristic circle strictly outside the closed ball. See Appendix A and the proof for the definition. Throughout, squares of complex vectors and dot products used in holomorphic expressions are bilinear.

Assume there is no nonempty open set of frames \((n,v)\), with \(n,v\) real orthogonal unit vectors, such that at every frame in this set **both** fields on **both** lifts extend holomorphically through every point
\[
                 Rn+\lambda(n+iv),\qquad |R+2\lambda|>R.             \tag{1}
\]
This is a condition on the singularities of the single continued pair. It only concerns open sets in the three-dimensional space of frames.

For \((\omega,\phi)\in S^2\times \mathbb R/(2\pi\mathbb Z)\), take the one-sided limits of the two fields and their complex gradients at
\[
                              Z=R e^{i\phi}\omega ,
\]
marking the central square root by \(R e^{i\phi}\). These limits exist. Define \(J\) by the following tests at this marking.
* Both values vanish. The map \((\omega,\phi)\mapsto\mathcal U(R e^{i\phi}\omega)\) has real differential of rank one.
* For \(N=e^{i\phi}\nabla U^+(Z)\), there is a nonzero complex scalar \(c\) such that
\[
                cN=T+i a\omega,\qquad T\in T_\omega S^2
                     \text{ real},\quad a\in\mathbb R,\quad |T|>|a|.
\]
In particular this gradient is nonisotropic. These tests do not include points where both gradients vanish. The parameter pair \((-\omega,\phi+\pi)\) represents the same target with the other marking.

Under the hypotheses above, the original material is unique against **every** original competitor. No size or regularity assumption on \(J\) or any other simultaneous boundary zero set is made. The proof first forces an analytic surface patch in \(J\) if there are two realizers, then excludes it. The timelike terminology refers to \(|T|>|a|\).

This is a criterion on continuation of the prescribed column. Smooth continuation to such a sphere with the indicated ordinary singularities has not been established for arbitrary data.

## Proof

### 1. The lifts, real directions and growth

We use the spherical representation of Appendix A. There is also a useful volume representation. Extend the scattered field smoothly inside, unchanged outside the sphere, using the exterior normal jets in a collar, and set \(g=-(\Delta+k^2)s\) for this extension. Such an extension follows by summing the jets times normal monomials divided by their factorials with cutoffs equal to one near zero, supported close enough that the \(j\)-th term has \(C^{j-1}\) norm at most \(2^{-j}\) for \(j>0\), then cutting off on the inner side. Thus \(g\) is smooth and compactly supported in the closed ball, flat at its boundary. By radiation uniqueness
\[
 U^\pm(Z)= e^{\pm ikd\cdot Z}+
     \int_{|x|\le R} g_\pm(x)\frac{\exp(\pm ik r_x)}{4\pi r_x}\,dx,
       \quad r_x^2=(Z-x)^2,\quad g_+=g,\quad g_-=\bar g .             \tag{2}
\]
The marking at \(x=0\) fixes all \(r_x\) by continuation in the real ball. The two lifts are connected to the real end. Indeed for any point write
\[
 Z=e^{i\phi}(a\omega+i b\eta),\quad
    \omega,\eta\text{ real orthogonal unit},\quad a\ge b\ge0,
                      \qquad r_0=e^{i\phi}\sqrt{a^2-b^2}.
\]
Here \(Z^2\ne0\) by avoidance at the center, so \(a>b\), by taking out the phase of the marked root. The minimum distance of its real characteristic circle from zero is \(a-b\). To check, for \(Z=P+iV\) the squared minimum is
\[
              |P|^2+|V|^2-2|P\times V|=(a-b)^2
\]
including the real case. Thus \(a-b>R\), and decreasing \(b\) to zero and then moving the phase to zero gives a path on the specified lift to the physical real end. The volume and surface formulas agree on both lifts by identity. All the same assertions hold locally in complex dimension three before taking plane sections.

At contact with \(a-b=R\), all derivatives in (2) have continuous limits. Indeed for \(x\) in the ball
\[
       |(Z-x)^2|\ \ge\ \operatorname{dist}(x,\mathcal C_Z)^2
                   \ \ge\ (R-|x|)^2                                 \tag{3}
\]
where \(\mathcal C_Z\) is the circle. The squared modulus in the first comparison is the product of \(l^2+(s-|V|)^2\) and \(l^2+(s+|V|)^2\) for the longitudinal coordinate \(l\) of \(x-P\) along \(V\) and perpendicular length \(s\). The lower bound, flatness and dominated convergence give the assertion on bounded sets, since the root for each interior source has its unique limit obtained along the segment from zero. In particular the marked traces on the rotated sphere are smooth in their real parameters, by taking \(R+\epsilon\) in place of \(R\) and using the uniform derivative limits. Smoothness in any closed local product of half-planes used below follows the same way. Derivatives on the boundary refer to these limits.

There is no point of the real sphere through which the exterior continuation has a local real analytic Helmholtz extension. Otherwise one can choose the extension of \(s\) to agree with that solution near a smaller sphere patch, by a smooth cutoff. The support of \(g\) then misses a neighborhood of this patch. At every point of (1) anchored on the smaller patch the characteristic circle touches the ball only at its anchor by Appendix A. Consequently (2) is holomorphic near each such target on both lifts: the squared distances on the compact support are uniformly nonzero locally and the limiting roots are the marked ones by continuation from the adjacent side. This would give a forbidden open set of frames.

Every realizer therefore contains the open ball. Otherwise smooth regular openness gives a point of the ball outside the closed realizer. Join it to infinity in the connected own fluid. The last meeting with the sphere is then in this fluid, whose field agrees on the exterior side there with the ball continuation by Rellich and continuation from the end, contradicting nonextension. For this argument use a path eventually outside a fixed large ball. Hence each realizer's entire fluid lies outside the closed ball, and the same continued field equals its total there and up to its boundary. This uses no joint exterior assumption.

Choose any oriented real plane \(E\) through zero with orthonormal basis \(e_1,e_2\), with \(d\) having nonzero projection on \(E\), and use independent coordinates
\[
    u=Z_1+i Z_2,\qquad w=Z_1-i Z_2,\qquad
    Z=\tfrac12(u+w)e_1+\tfrac1{2i}(u-w)e_2.
\]
Here \(Z^2=uw\) and \(a-b=\min(|u|,|w|)\), by the cross product formula. The domain of the slice is \(|u|,|w|>R\) with the two determinations of \(\sqrt{uw}\). On this slice
\[
          d\cdot Z=\gamma u+\bar\gamma w,\qquad
           \gamma=(d\cdot e_1-i d\cdot e_2)/2\ne0 .
\]
For simultaneous zeros escaping to infinity on either lift let \(M=\max(|u|,|w|), m=\min(|u|,|w|)\). Then \(m/M\to0\). Otherwise on a subsequence with \(m\ge c M\) we have \(r_x=r_0+O(1)\) over the ball, \(|r_0|\ge c' M\), by expanding the root. The product of the two layer bounds is \(O(M^{-2})\) since the imaginary exponents at the center cancel, contradicting the unit product of the plane moduli. In the remaining regime \(|r_x|=O(\sqrt{mM+M})=o(M)\). Estimates (2)–(3) give \(|\Im(d\cdot Z)|=o(M)\) by using the growing plane sign. Thus the imaginary part of the larger coordinate multiplied by its own coefficient \(\gamma\) or \(\bar\gamma\) is \(o(M)\), and
\[
          \Re\big((\gamma u)^2+(\bar\gamma w)^2\big)
                            =|\gamma|^2 M^2+o(M^2).                    \tag{4}
\]
All fixed-order derivatives of (2) on this zero set have at most exponential growth in \(M\), by (3) and flatness. This estimate applies even when one coordinate approaches its edge extremely fast.


### 2. Multiplicity at an ordinary contact

We need the following consequence of Appendix A. At each frame in (1) there is at most one marked point in that range which is a limiting **ambient** common graph, simple in the ruling parameter for \(U^+\), with \(\nabla U^+\cdot\nabla U^+\ne0\) there. Here the common graph is required on the interior side. We give the proof to include the issue of signs.

For a given such graph the simple root and the graph at the ordinary face persist for nearby frames. The field pair is smooth up to this face by (2)–(3), or by Appendix A. The one-sided graph meets the face transversely since the differential of clearance is \(\Re((n+iv)\cdot dZ)\), annihilating the ruling, whereas that ruling derivative of \(U^+\) is nonzero. A smooth extension and the implicit function theorem give a connected smaller side of the first graph. Vanishing of the second component on any interior open part then gives the common identity on the whole side by analytic uniqueness. These same arguments show that if points of true ambient common graphs approach such a simple limiting point from the interior, the limiting graph has precisely this property.

Suppose two distinct parameter values occur. In a small open frame chart they stay distinct. The two ruling derivative vectors must be proportional throughout that chart by Appendix A and the no-open-set hypothesis. We recall the differential argument ruling this out. Write \(w_0=n+iv\), \(u_0=n\times v\), \(y=Rn\), \(P_i=y+\lambda_i w_0\), \(L_i=\ker d U_i^+(P_i)\), for the two marked graphs. The ratio \(\psi_i\) of the second derivative to the first is the restriction to the contact of a holomorphic ratio on the corresponding graph, smooth to its one-sided boundary. Indeed locally use a fixed ambient derivative nonzero on the first entry, since the differentials there are proportional. Its differential on \(L_i\) is complex linear up to the boundary. The maps \(P_i\) have real rank three: on real variations,
\[
             w_0\cdot dP_i=i v\cdot dy,\qquad
 u_0\cdot dP_i=(1+\lambda_i/R)t+i\lambda_i\theta
       \quad\text{if }dy=t u_0,\ u_0\cdot dv=\theta .
\]
The last expression is a real-linear isomorphism to \(\mathbb C\) by \(\Re(1/\lambda_i)+1/R>0\). The coordinates \(w_0\cdot V,u_0\cdot V\) are independent on \(L_i\), since their common ambient kernel is the ruling. After complexifying the real variations of both maps together, their image is exactly
\[
                 (V_1,V_2)\in L_1\times L_2,\qquad
                          w_0\cdot V_1=w_0\cdot V_2 .
\]
In fact the determinant of the two rows acting on \(t,\theta\) is \(i(\lambda_2-\lambda_1)\). Differentiating the common ratio \(\psi_1=\psi_2\) and taking \(V_2=0\) gives that the first ratio differential annihilates \(L_1\cap w_0^\perp\). Thus on the frame chart both the fiber rotation \(X\) sending \(v\) toward \(u_0\) and a smooth lift \(Y_0\) of \(dy=u_0\) at fixed angle kill \(\psi_1\). Their bracket also kills it, and projects onto \(-v\). These three fields span, so the ratio is constant \(c\) on a smaller chart.

The image of this chart is open in the smooth real three-dimensional boundary of the first complex graph by the rank computation. The ratio on the graph must then be constant inside as well. For example in local holomorphic graph coordinates extend the difference from the constant by zero across the smooth face; there is no distributional \(\bar\partial\) boundary term by its zero trace, hence the extension is holomorphic. Now \(U^- -c U^+\) has zero Cauchy data on an interior noncharacteristic graph patch, so vanishes there as an ambient germ by solving the analytic equation recursively in a transverse variable. Continuing on the connected lift contradicts the independent plane terms at the real end, where the two scattered fields tend to zero.

If two different markings occur at the same parameter, the graph continuations on a smaller frame chart must stay at equal parameters by the preceding argument. At these endpoints the average of the opposite-lift pairs vanishes. This average \(\mathcal P\) is entire: (2) gives the planes plus integrals against \(\pm i\sin(k\sqrt Q)/(4\pi\sqrt Q)\). By the elementary spherical integral for the sinc function they are planes plus spherical Fourier transforms of smooth densities. Since the averages vanish on the open boundary patch of the first graph, they vanish on its interior by the same zero-extension argument. But the entire pair cannot have a common complex hypersurface. Indeed project its simultaneous zeros onto the complex two-plane perpendicular to \(d\). When the imaginary part of the projection is bounded and the imaginary longitudinal part becomes unbounded, divide the growing component by its plane modulus. For the spherical integral the resulting integrand is bounded and tends to zero except at a single pole, uniformly in the real part in this estimate. With the whole imaginary part bounded both spherical integrals tend to zero at real infinity, uniformly by compactness of the bounded imaginary shifts and decay for smooth spherical densities (or integrate over latitudes after rotation). Thus the whole preimage of any bounded set of imaginary transverse parts is bounded. The projection on the simultaneous zero set is proper and has finite fibers by one-variable isolation and the growing-plane bound. A two-dimensional irreducible analytic component would project onto the entire complex two-plane: a finite holomorphic map has analytic image of the same dimension, by the proper mapping and dimension theorems, or locally by Weierstrass preparation in the longitudinal variable. This contradicts boundedness over the whole real transverse plane. This proves the assertion including the markings.

### 3. A weight excluding all critical limits

Take the indicated plane \(E\). In its open two-sheeted domain retain just the points with the following properties:
\[
 \begin{gathered}
 U^+=U^-=0,\qquad
     D=U^+_u U^+_w(\nabla U^+\cdot\nabla U^+)\ne0,\\
           U^-\text{ vanishes on the local ambient graph }U^+=0.
 \end{gathered}                                                       \tag{5}
\]
The gradient in \(D\) is in the full ambient space. This set \(\mathcal S\) is a smooth complex curve, possibly disconnected, open and closed relative to the smooth sliced first-zero set with \(D\ne0\). In fact the graph is simple, and the ambient identity propagates in a connected implicit neighborhood. Both projections \(u,w\) are local coordinates. No part of the argument counts isolated coincidences of scalar zeros on the slice.

Use a parameter \(h>0\), fixed near one, and put
\[
       f=\min(f_1,f_2/h),\qquad f_1=\log(|u|/R),\qquad f_2=\log(|w|/R),
                    \qquad \mu_h=-\Delta f\ \text{ on }\mathcal S.
\]
The Laplacian times area on a Riemann surface is meant in conformal parameters. The measure \(\mu_h\) is positive since \(f\) is a minimum of harmonic functions, with density \(|\nabla(f_1-f_2/h)|\) along regular equal-value arcs, by the jump formula. Define
\[
 G=c_0 D \exp\big(-(\gamma u)^2-(\bar\gamma w)^2\big),\qquad
                 \chi_N=\max(0,1+N^{-1}\log|G|).
\]
For small fixed \(c_0>0\), \(|G|\le1\) on \(\mathcal S\) by (3)–(4). These subharmonic weights increase to one. For each fixed \(N\), the closure of their support in the closed slice is compact and \(D\) is bounded away from zero there, since \(|G|\ge e^{-N}\) on it. For \(f\ge t>0\) this support is compact **in** \(\mathcal S\) by the relative closedness in (5). Critical ends, no matter their multiplicity, are thus removed before passage to the edges.

For almost every small \(t>0\), Green's identity gives
\[
     \int_{\{f>t\}}\chi_N\,d\mu_h
          \ \le\ \int_{\{f=t\}}\chi_N|\nabla f|\,ds.                 \tag{6}
\]
For detail, apply the distributional Laplacian to \((f-t)_+\); on the strictly larger side it is \(-\mu_h\) and the boundary term is the positive derivative jump on the level. Test against \(\chi_N\) using a compact auxiliary cutoff identically one on the relevant support, and use \(\int(f-t)_+\Delta\chi_N\ge0\). One may approximate the maximum defining \(\chi_N\) by smooth convex nondecreasing functions of \(1+N^{-1}\log|G|\) zero below a small positive threshold, converging uniformly to the positive part. The formula for the level follows by integration on the pieces where either harmonic function gives the minimum. The level sets of each \(f_i\) are smooth; ties where the two arcs meet can be omitted for almost every \(t\). Indeed on a component where \(f_1=f_2/h\) identically one uses just one harmonic function, and elsewhere the equality set is locally a union of real analytic arcs and isolated critical points of a nonzero harmonic difference. Exclude critical values of the restrictions along these arcs and all constant arc values using countably many charts. Transverse arc intersections have zero length and the bounded gradients give no point terms. This also gives (6) by ordinary piecewise Green integration.

On \(f_1=t,\ f_2\ge ht\) the level measure is \(|d\arg u|\). On \(f_2=ht,\ f_1\ge t\) it is \(h^{-1}|d\arg w|\). We may count both for an upper bound. We will prove that **together** their integrals with the cutoff have upper limit at most \(4\pi\max(1,h^{-1})\) for almost every \(h\) on almost every plane, assuming the asserted analytic patch does not exist.

### 4. Joint limits and the two adjacent faces

Fix \(N\) and work in the closure of the weight support. On each level piece just described the number of points over any one value of its angular coordinate is uniformly bounded for small \(t\). Indeed in small closed product charts of \(\log u,\log w\) the partials in both variables are uniformly close to nonzero constants, by (3) and (5) with the cutoff. Integration along a segment with one coordinate fixed gives injectivity in the other for the first field, even up to the edges by continuity. Use a finite cover. The weighted level integral is at most the corresponding angular integral of this count, measurable by the local projections. It suffices for upper limits to count **distinct marked limits** over the fixed angle, by the same injectivity and compactness.

At \(u=R e^{i\theta},\ |w|>R\) we have frame
\[
     (n_\theta,v_\theta)=(\cos\theta\,e_1+\sin\theta\,e_2,
                                 -\sin\theta\,e_1+\cos\theta\,e_2)
\]
and parameter \((w e^{i\theta}-R)/2\) in (1). Thus there is at most one such ordinary exit at this frame by Section 2. At \(w=R e^{i\psi},\ |u|>R\) use the reversed frame \((n_{-\psi},-v_{-\psi})\). These are the two circles of frames in the plane.

At a joint limit write \(u=R e^{i\theta},\ w=R e^{i\psi}\) and use
\[
  \theta=\phi+\alpha,\quad \psi=\phi-\alpha,\quad \omega=n_\alpha,
       \qquad \zeta=-\frac{u U^+_u}{w U^+_w}.
\]
Increments in the log coordinates to a neighboring zero satisfy
\[
                     \delta_2=\zeta\delta_1+o(|\delta_1|).            \tag{7}
\]
Indeed the first order expansion with error \(o(|\delta_1|+|\delta_2|)\) is uniform up to the corner by (3) and integration on segments in the log chart. First bound \(|\delta_2|\le C|\delta_1|\) and then substitute. Thus a first-piece limit at fixed \(\theta\) requires \(\Re\zeta\ge h\). A second-piece limit at fixed \(\psi\) requires \(\Re(1/\zeta)\ge 1/h\).

Here and below null sets of frames are with respect to smooth three-dimensional measure, equivalently for almost every plane and almost every frame angle in it. Sets of \(\mathcal H^2\) measure zero on the marked rotated sphere can be discarded. After adjoining the circle of choices of plane through \(\omega\) their images in either frame space are null, by local smooth parametrizations and the product covering estimate (a ball of radius \(r\) times a bounded interval requires \(O(1/r)\) balls of comparable size). Thus we discard zeros where the real differential of the pair has rank at least two, since such zeros are locally contained in smooth curves by the implicit function theorem, using countably many charts. Rank zero is impossible since the angular directions together with \(i\omega\) span complex three-space and the gradient is nonzero. At rank one take \(c\ne0\) to make the real differential of \(cU^+\) on that sphere real, giving \(cN=T+i a\omega\) as in the statement. Put \(b=T\cdot v_\alpha\). At the point
\[
   c\,u U^+_u=iR(a-b)/2,\qquad c\,w U^+_w=iR(a+b)/2,\qquad
                      \zeta=(b-a)/(b+a).
\]
The inequalities for either limit therefore require \(|b|>|a|\), and the point belongs to \(J\). The marked joint zeros considered from now on have this strict inequality in their incident plane. They are covered by countably many smooth two-dimensional charts containing the zero set locally, obtained by imposing just \(\Re(cU^+)=0\) on the marked rotated sphere and using a constant \(c\) in each chart chosen as above at its center. At an actual rank-one zero the tangent plane of the chart is the kernel of the full restricted differential.

We can also discard joint zeros shared with the other marking. At such a point the two entire averages of Section 2 vanish. Their common complex zero set has dimension at most one. It intersects a smooth real surface in the marked rotated sphere in area zero. In fact the latter surface is totally real since the ambient real three-manifold has complex independent tangent generators. At points on a smooth complex curve of the analytic set the two tangent planes cannot coincide, so the intersection is locally contained in a smooth real curve by one defining differential. The singular and isolated parts are locally discrete for the reduced analytic set by the local structure of complex curves. Finally discard the choices \(v_\alpha\parallel T\), finite in the plane fiber at each of our zeros and hence null by Fubini and the smooth maps to frames. These exclusions allow projection in either direction on the remaining joint charts, as made explicit next.

### 5. A joint graph and its nearby ordinary contacts

We explain the local ambient geometry, retaining joint zeros which are approached on the common graph in (5). Near such a point the implicit graph for \(U^+\) in the open domain is connected locally on its interior side and is common. To see this use complex coordinates
\[
                Z=R e^{i\tau}\Omega(z_1,z_2)
\]
with the given marking, where \(\Omega\) complexifies a real sphere chart with orthonormal coordinate vectors at the center and first vector parallel to \(T\). The rotated sphere in these coordinates is the real locus. Since \(\Omega^2=1\), the open domain of Section 1 is exactly
\[
                 -\Im\tau>\operatorname{arsinh}|\Im\Omega|.           \tag{9}
\]
Both functions admit local \(C^1\) extensions with the indicated complex differentials up to this face. Indeed the first derivatives have continuous limits by (3). A Lipschitz epigraph such as (9) has interior connecting paths of length at most a constant times the separation locally, by moving above the two points by a fixed multiple of that separation. Thus the first order Whitney remainder follows by integration and passage to limits, and the \(C^1\) extension theorem applies.

Solve for \(z_1=B(\tau,z_2)\) by the implicit function theorem on an extension, shrinking throughout. At the base the complex derivatives are \(B_\tau=a/|T|,\ B_{z_2}=0\). The right side of (9) restricted to this graph varies at speed bounded strictly below one under motion in \(-\Im\tau\), by the strict inequality \(|a|<|T|\) and the norm Lipschitz estimate. Consequently the graph in (9) is locally a connected strict epigraph, using boxes with the base coordinates small enough and the upper height fixed a little larger. There it is a holomorphic graph, and the common identity holds on it by arrival and analytic uniqueness. The same local description holds throughout a smaller neighborhood for nearby joint limits. In particular any nearby regular graph portion in (9) so obtained is common.

Let \(\Sigma\) be the real surface \(\Re(cU^+)=0\) in the rotated sphere, as in Section 4. On it write
\[
                              m=\Im(cU^+).
\]
If \(m\) vanishes on any open piece near the joint limit, that piece gives the analytic patch of the theorem. Indeed on it \(B\) is real for the open real base parameters \((\tau,z_2)\), by the construction and the nonzero derivative in the \(z_1\) direction. The graph then lies in the closure of (9) and the second function vanishes there. Its real differential on the rotated sphere kills the surface tangents, so the rank is one and timelikeness persists after shrinking. For analyticity, restrict \(B\) to complex lines in the base from real centers with real directions \((1,\sigma)\) for \(\sigma\) in a small real interval about zero. The lower half disks of fixed small radius map strictly into (9) by the same strict speed estimate, uniformly on a smaller piece. Schwarz reflection gives bounded holomorphic disks. On the real base \(B\) is smooth by the real implicit equation on the rotated sphere. Cauchy estimates on the lines bound its \(j\)-th directional derivatives by \(C^{j+1}j!\). The coefficients of this polynomial of degree at most \(j\) in \(\sigma\) obey bounds of the same type after increasing \(C\). For instance interpolate at \(j+1\) equally spaced points of a fixed interval of length \(l\), with denominators \((l/j)^j i!(j-i)!\) in absolute value and numerators of coefficient norm bounded exponentially. This bounds all mixed derivatives and proves real analyticity by Taylor's theorem. Its complexification gives the original common graph on the adjacent side by the same line reflections and holomorphic identity (even the direction \((1,0)\) followed by uniqueness in \(z_2\) suffices).

Assume henceforth that the conclusion about a patch fails. The nonzero set of \(m\) is then open dense on every sufficiently small such chart. In the three-dimensional incidence space adjoining to \((\omega,\phi)\in\Sigma\) a unit tangent \(v\) at \(\omega\), use the two projections
\[
   P(\omega,\phi,v)=\mathcal G_\phi(\omega,v),\qquad
   Q(\omega,\phi,v)=\mathcal G_\phi(\omega,-v),
 \qquad
 \mathcal G_\phi(\omega,v)
    =(\cos\phi\,\omega+\sin\phi\,v,-\sin\phi\,\omega+\cos\phi\,v).
\]
These are precisely the two frames in Section 4, with \(v=v_\alpha\). Both maps preserve the underlying unoriented plane and are local diffeomorphisms: at fixed plane the tangent to the real surface equation satisfies \(b\,d\alpha-a\,d\phi=0\). Hence \(\theta=\phi+\alpha,\ \psi=\phi-\alpha\) are both good coordinates on this curve and
\[
                          d\psi/d\theta=\zeta>0                     \tag{10}
\]
at a joint zero. For the plane parametrization, before imposing the one real equation use local coordinates consisting of the oriented plane, \(\alpha,\phi\), and then solve for \(\alpha\) using \(b\ne0\). Work throughout on small injective charts.

For one sign of \(m\) the frame \(P\) carries an ordinary contact of Section 2 nearby, and for the other sign the frame \(Q\) does. More precisely keep \(u=R e^{i\theta}\) and solve for the increment of \(\log w\) from \(w=R e^{i\psi}\) using the \(C^1\) extension. The increment is
\[
                 -2m/(R(a+b))+o(|m|)
\]
as the incidence approaches its base, with \(a,b\) fixed at that base. This follows from the residual \(im\) and the derivative computed in Section 4, using the uniformly invertible real derivative. With \(w\) fixed instead, the increment of \(\log u\) is \(-2m/(R(a-b))+o(|m|)\). These have opposite real signs. The positive increment gives an ordinary zero with the other modulus exactly \(R\), simple and nonisotropic, approached by a common ambient graph by (9) and transversality at that ordinary point. The entire sign choice is uniform on the chart. In particular in either frame neighborhood the open subset with its corresponding sign is saturated locally by the curves varying \(v\) and keeping \((\omega,\phi)\) fixed. This claim about signs uses the exact residual on \(\Sigma\), including when it is flat.

### 6. Assigning a joint limit to one of its frames

Take a joint incidence as above as an edge with its two endpoint frames \(P,Q\), in the full manifold of frames. Use one such edge for each marked target and underlying plane, independent of the order of the endpoints. Keep only those meeting the regularity and arrival conditions above, excluding the null sets in Section 4. In particular distinct edges at a frame have different target positions, since the only possible duplicate other than the same marked incidence would use both markings. Ordinary contacts are regarded as occupying their individual frames. At any common frame the target neighborhoods of finitely many distinct incidences or ordinary contacts there may be chosen disjoint. By Section 2 their open ordinary occupancies are pairwise disjoint in a small neighborhood of that frame.

At an endpoint call the edge available there if the corresponding open ordinary sign subset has the frame in its closure. This is intrinsic locally: in the fixed log variable the nearby first zero is unique by the implicit function theorem, and the ordinary sign is exactly its lying on the allowed open face. Each edge is available at one or both endpoints by density and the diffeomorphisms. If it is available at just one, assign it to that endpoint. Its ordinary sign then holds on a dense open subset of a neighborhood there, so no other edge is available there and no ordinary contact occupies that frame. An ordinary contact also prevents availability of any edge at its frame by its own openness.

It remains to assign edges available at both endpoints. The following fact uses the third frame variable in an essential way.

**There is no path of three such edges with consecutive edges distinct.** Suppose there is a path \(e_1,e_2,e_3\), with vertices \(x\) between the first two and \(y\) between the last two. Use \(P,Q\) on the middle incidence ordered from \(x\) to \(y\), and put \(L=Q P^{-1}\) locally. At \(x\) denote by \(X_1,X_2\) smooth nonzero vector fields tangent to the respective sign fibers of the first two edges. At \(y\) use \(Y_2,Y_3\) for those of the last two. The fibers are the curves varying \(v\) just described, using each edge's own chart.

At a frame \((n,v')\) put \(\alpha_0=v'\cdot dn\), a one-form on the frame manifold. The two lines at either shared vertex span the plane \(\ker\alpha_0\). Indeed each is in this plane, and in the components perpendicular to \(\operatorname{span}(n,v')\) of the variations of \(n,v'\) the line has coordinates proportional to \((\sin\phi,\cos\phi)\) by the geodesic formula. Equal lines would give the same \(\phi\) modulo \(\pi\), hence the same target, since the inverse rotation recovers \(\omega\) up to the simultaneous sign change. Also
\[
                  P^*\alpha_0=v\cdot d\omega+d\phi,\qquad
                  Q^*\alpha_0=-v\cdot d\omega+d\phi .
\]
These are independent on the incidence tangent space. In fact its surface tangent equation is \(T\cdot d\omega-a\,d\phi=0\), and \(v\) is not parallel to \(T\) by the null set exclusion. Thus \(dL\) does not carry the first plane into the second one, although it carries the line of \(X_2\) to that of \(Y_2\).

Here are the closure details. Write \(O_1,O_2\) for the ordinary sign subsets near \(x\), \(O'_2,O'_3\) for those near \(y\). All inclusions below are local near the vertices and the flows are for small times, shrinking neighborhoods with margins. Since \(O_1\) is open and disjoint from \(O_2\), and the opposite sign is dense off the closure of \(O_2\), we have
\[
                L(O_1)\subset\overline{O'_2}.
\]
The closure on the right is invariant locally along \(Y_2\) by saturation. The closure of \(O_1\) contains a short \(X_1\) curve through \(x\) by availability. Therefore for all sufficiently small \(s,t\),
\[
        \exp(tY_2)L(\exp(sX_1)x)\ \in\ \overline{O'_2}.
\]
The open \(O'_3\) is disjoint from this closure and invariant along \(Y_3\). It thus misses the images of all the displayed points under the additional flow \(\exp(rY_3)\). But the differential of this three-parameter map at zero has columns \(dL(X_1),Y_2,Y_3\), which are independent by the plane calculation. Its image contains a neighborhood of \(y\), contradicting availability there. This proves the fact.

The graph made up of these remaining edges is simple (for fixed endpoint frames in a plane the joint target is fixed, and duplicate markings have been excluded), with endpoints on opposite circles of frames. Every edge has at least one endpoint of degree one, since otherwise it would be the middle of a forbidden path. Assign it to an endpoint of degree one, breaking a tie by a fixed ordering of the circles on each plane. These assignments and the previous ones together never use the same frame twice, including frames occupied by ordinary exits.

For clarity the count can be performed measurably. Use the joint zeros that are limits of (5) in their own plane, with nonzero \(D\), timelike inequalities, exclusions as above and positive slope. These conditions use countably many charts. Arrival in a given plane can be tested by distance to the closure of its open curve (5) in the marked slice. Alternatively the ambient connected graph condition in Section 5 suffices throughout, since it gives a sliced arrival by (7) and positivity of \(\zeta\), using the implicit graph on an extension and small positive real first log increments. At fixed plane all the joint incidences form Borel subsets of the described countably many local diffeomorphism charts. The sign closures are taken in the full frame neighborhoods, then restricted to the plane. To see that these charts can be chosen countably, take neighborhoods carrying the conclusions of Sections 4–5 around each eligible incidence and a countable subcover in the second countable parameter manifold. At nearby rank-one joint zeros the same real scalar equation defines the smooth surface, and the two sign subsets have the same intrinsic meaning by the local uniqueness above. Partition the charts to avoid duplicates, fixing one ordering of each plane for listing. Both endpoint maps are Borel isomorphisms onto their images piece by piece, being restrictions of diffeomorphisms. Degrees of the graph are therefore measurable by countable sums. The ordinary occupied sets for the regular common graphs of Section 2 are open.

### 7. The resulting level bound

Take a plane avoiding the frame null sets in the sense of Section 4. We may discard all the excluded incidences in angular integrals. Choose \(h>0\) near one avoiding equality \(\zeta=h\) on a positive length set in any joint chart, possible for almost every \(h\) by (10) and countability. In taking upper limits of the two level counts at fixed angles, each joint incidence can then occur on at most one side up to null sets. More explicitly, on the first piece it requires \(\zeta>h\), and on the second \(\zeta<h\). The corresponding weighted angular measure on the set of joint incidences is bounded by
\[
                      \min(|d\theta|,h^{-1}|d\psi|) ,
\]
by (10) and the ordinary one-dimensional change of variables on measurable subsets of each chart. This measure costs at most \(\max(1,h^{-1})\) times the angular measure of whichever endpoint was assigned to it, even if the cluster occurred at the other endpoint. Ordinary exits have the same bound at their own frames. Thus the sum of the two integrals of the pointwise upper counts, with their level factors, is at most \(4\pi\max(1,h^{-1})\) by the assignment and the two frame circles of length \(2\pi\). The finite chart bound at each fixed \(N\) allows upper dominated convergence along any sequence of regular levels decreasing to zero. In particular we need no uniform bound on counts near vanishing \(D\) when removing the cutoff.

Use (6), let the levels decrease to zero and then let \(N\to\infty\) monotonically. This gives \(\mu_h(\mathcal S)\le4\pi\max(1,h^{-1})\). Let \(h\to1\) through admissible values. The potentials converge locally uniformly, hence the positive measures converge on smooth compactly supported tests. Exhaustion by such tests bounded by one yields on almost every plane
\[
           \mu(\mathcal S)\le 4\pi,\qquad
                   \mu=-\Delta\min(f_1,f_2).                          \tag{8}
\]

### 8. Real wall cost and the contradiction

Consider two distinct original walls. They cannot be tangent at a meeting point. Both lie in the closed real exterior of the ball where \(U\) is smooth up to its boundary, and both have zero trace. Take a smooth extension for Taylor calculations. By the finite-order lemma in Appendix B a nontrivial real quadrature of the total has finite first nonzero degree at the point, with leading homogeneous harmonic polynomial \(P\) vanishing on the tangent plane. Flatten the first graph by subtracting its height in orthonormal tangent coordinates \((x',s)\). The extended quadrature is \(s W(x',s)\) for smooth \(W\) and \(\partial_sP(x',0)\not\equiv0\) by harmonic Cauchy uniqueness. For a second tangent graph \(s=h(x')=O(|x'|^2)\), \(W(x',h(x'))\) has that nonzero leading polynomial. Yet it vanishes on each open set where \(h\ne0\). If such points accumulate at the contact, all derivatives of this smooth function vanish at the contact by continuity, impossible. Hence tangent meetings force local equality. The set of tangent meetings is both closed and open on the first wall, and both walls are compact connected embedded surfaces, so any such meeting would give the same wall and bounded material. This proves the assertion.

Each wall contains the sphere's open ball on its material side, so every meeting with the sphere is tangent to the sphere. Its set of contact directions is closed with empty interior: an open sphere patch of the wall would have zero Dirichlet trace and yield analytic continuation by analytic boundary regularity for the Helmholtz equation on the analytic sphere. Equivalently one can use local analytic Dirichlet regularity in a flattened sphere chart. The two contact sets are disjoint by the preceding tangency argument. Their complement contains a nonempty open spherical patch.

The real conormal of either wall is nonzero almost everywhere in area. Otherwise at a density point of its zero set all tangential derivatives of each component vanish, since a first nonzero homogeneous Taylor term would be nonzero in a cone of positive density. The zero Dirichlet trace and the equation solved successively for higher normal jets then give infinite order, contradicting Appendix B. The two walls meet transversely if at all, and those meetings have zero area. For almost every plane through zero both wall sections are transverse smooth closed curves (finite unions are allowed), with only a length-null subset from the conormal zeros and wall meetings. In detail the incidence set \((x,m_0)\) of a wall point and a unit plane normal with \(m_0\cdot x=0\) is a smooth circle bundle since \(|x|\ge R\); apply Sard to its projection to \(m_0\) and the coarea formula for the null subsets. Thus the plane can be chosen satisfying these assertions, (8), the nonzero projection of \(d\), and meeting the open patch of missed contact directions in an open arc. The last condition holds in an open set of planes.

On each section, off the sphere contacts and the discarded length-null sets, the projected gradient of \(U^+\) on the real plane is a complex nonzero multiple of a real nonzero normal to the section. Its full gradient has nonzero bilinear square. Thus both \(U^+_u,U^+_w\ne0\). A real quadrature with nonzero derivative gives analyticity of the local zero surface by the implicit function theorem and the actual zero trace, and the real identity extends to an ambient common holomorphic graph. Therefore these arcs on the physical lift lie in \(\mathcal S\). In the local coordinate \(u\), the holomorphic graph \(w=w(u)\) takes the value \(\bar u\) along the real arc. The differential of \(u\mapsto\overline{w(u)}\) is reflection across the arc tangent, since it is conformal with reversed orientation and fixes the arc. Hence with \(g(u)=\log(|u|/R)\), and \(\nu\) the outward section normal, the two normal derivatives of \(f_1,f_2\) are \(\partial_\nu g,-\partial_\nu g\). These arcs cost at least \(2|\partial_\nu g|\,ds\) by the regular density of \(\mu\) wherever this is nonzero.

For the full section of each bounded material the signed integral of \(\partial_\nu g\) is \(2\pi\), by the divergence theorem excluding a disk about zero; any extra curves cost no negative net flux beyond this signed formula. On the contact set with the sphere the section normal is outward radial, so the signed portion there is just the angular length \(a_i\) of that contact set on the circle. This length formula applies to closed contact subsets by arclength on the common circle. Thus the two walls together, without double counting any positive-length arc, give
\[
             \mu(\mathcal S)\ \ge\ 2(2\pi-a_1)+2(2\pi-a_2)>4\pi .
\]
Indeed the contact subsets are disjoint and miss an open arc. This contradicts (8) under the assumption of no analytic patch and establishes the claimed necessity of a patch.


### 9. An analytically prescribed ordinary graph forces continuation

We have proved that if there are two realizers then there is a real analytic timelike surface patch in \(J\) whose complexification is a common graph on the interior side. We first give a second consequence of the estimates of Appendix A.

Suppose at one ordinary point (1) on a specified lift there is a holomorphic hypersurface extending across the face, transverse to the generator, on whose local interior part the two fields vanish. Both entries then continue across every ordinary point at that frame on both lifts. In fact this conclusion holds on an open set of frames. The latter follows from the former, since the simple intersection of the prescribed holomorphic hypersurface with each nearby generator persists by the implicit function theorem with the ordinary inequality still strict. Vanishing holds on the needed side locally near such points by the hypothesis. No simplicity of the fields themselves is needed here.

Here are details proving the first assertion. Use the notation, change of coordinates and estimates within Appendix A, with just one sending point (the given one) and any receiving point. The same conformal parameter is chosen to make their transformed parameters have positive real parts. In the transformed chart the holomorphic hypersurface has the form \(b=B(a,z)\), with \(B\) varying also with the real direction used for the local coordinates. This is uniform for a small interval about that direction, by transversality. Its values stay inside a fixed circle \(\gamma\) in the right \(b\) half-plane. For \(a=it,\ t,z\) small real we now have the **vector** identity in place of Appendix A (3),
\[
                \frac1{2\pi i}\int_\gamma
                \frac{Y(t,z;b)}{b-B(it,z)}\,db=0 ,                   \tag{11a}
\]
where \(Y\) is the signed transformed pair. Indeed for \(\Re a>0\) and real \(z\) the targets are on the open side and the identity follows from Cauchy's formula and vanishing on the prescribed graph. Take smooth limits.

For precision, Sections 2–5 of Appendix A are unchanged, including (S2) with one tail. In its Section 6 write \(Y=H+T\). In (11a) the analytic term is \(H/(b-B)\) and the only other terms have one tail with analytic coefficients, multiplied by \(1/(b-B)\). The sup norms of the coefficients for that tail are summable uniformly in the cutoff \(N\) on a fixed small complex neighborhood, since the contour stays separated. Their Taylor bounds in the two periodic variables are thus \(K^2 D_N^s\) as there. Use the same two boxes, cutoff and integration by parts to replace the local identity by the coefficient estimate at \((L,0)\). This uses just the case \(j=1\) of the replacement proof, with no truncation in \(j\) needed. Under (7), summing (S2) for \(s\ge1\) gives the \(C A\beta D_N\) term of (14), with the same weight and power of \(1+L\). The \(s=0\) positive-order terms in (11) have the same extra \(P^{-1}\). The \(s=0\) harmonic term now has matrix
\[
             \frac{1}{2\pi i}\int_\gamma
                      \frac{I}{b-B(0,0)}\,db=I
\]
times the same scalar \(-\omega/(8\pi^2P)\) acting on \(C(Pv)\). Thus the bootstrap in Section 6 applies with this identity matrix and no quadratic term. It gives the same exponential bounds; Section 7 gives the stated continuation. In particular the hypothesis on ordinary singularities forbids every such transverse analytically prescribed graph.

### 10. Null tangencies exclude a timelike patch

Fix any point of the patch obtained under the two-realizer assumption. Its complexification \(M\) is a smooth holomorphic hypersurface. In the chart of Section 5 it agrees on an interior neighborhood with the common graph. More precisely after shrinking, **all** its points in (9) sufficiently near the joint point have the common identity. Indeed its graph has the same derivative there, so the strict epigraph and connectedness argument of Section 5 applies to this analytic graph itself. The real tangent plane of the patch complexifies to the full tangent plane of \(M\), since the rotated sphere is totally real. In particular \(dU^+\) at the joint point annihilates that complex plane and is nonzero.

Choose a center plane through \(\omega\) with \(v_\alpha\) satisfying
\[
                             T\cdot v_\alpha=-a .
\]
There are two choices since \(|T|>|a|\). Write the log angles now as complex coordinates
\[
                      u=R e^{i\theta},\qquad w=R e^{i\psi}.
\]
In the chosen plane the open side is \(\Im\theta,\Im\psi<0\), and the real angles parametrize the marked joint boundary locally. At the chosen point \(M\) is tangent to the complex line varying \(\psi\), by the formula for \(w U^+_w\). This includes \(a=0\), when the whole plane is tangent. We deal with this degeneracy separately.

First take a point with \(a\ne0\). The other derivative \(u U^+_u\) is nonzero. Thus in the plane \(M\) is given by \(\theta=H(\psi)\), holomorphic with real values on the real interval by the real patch and its transverse intersection with the real angle plane. Equivalently the real implicit equation on that plane has nonzero \(\theta\)-derivative and its solution complexifies to this graph. Here \(H'(\psi_0)=0\).

If this germ is nonconstant, there are arbitrarily close parameters with \(\Im\psi<0,\ H(\psi)\) real and \(H'(\psi)\ne0\). Indeed by extracting a real analytic root of a nonvanishing factor we can write \(H-H(\psi_0)=c_1 L(\psi)^m\), \(c_1\) real nonzero, \(m\ge2\), \(L(\psi_0)=0,\ L'(\psi_0)=1\), and take \(L=r e^{-i\pi/m}\) with small \(r>0\). At each such point \(|u|=R,\ |w|>R\), so this is an ordinary contact, and varying \(w\) is precisely the generator direction. The nonzero derivative of \(H\) makes \(M\) transverse there. The graph vanishes for both fields on its interior side as established above. This contradicts Section 9.

If \(H\) is constant, a short piece with fixed \(u\) and \(|w|>R\) lies on \(M\) at the ordinary boundary. The fields vanish there by continuity from \(M\) in (9), since the connected epigraph description in the full ambient chart allows interior approximations. The same conclusion holds whenever the holomorphic graph contains this piece of the line. For fixed \(u\) on the edge the fields are holomorphic in \(w\) on the cover of \(|w|>R\), by locally uniform limits from \(|u|>R\). The cover with marking \(\sqrt{uw}\) is connected. Both entries therefore vanish on it identically.

This is impossible if \(d\) has nonzero projection on this plane. In fact take \(w\to\infty\) with the argument making \(|\Im(\bar\gamma w)|=|\gamma w|\), using Section 1. One of the incident moduli grows exponentially at rate \(k|\gamma|>0\) in \(|w|\), whereas the scattered corrections in (2) on this edge cost at most \(C\exp(C\sqrt{|w|})\). Indeed the squared distances are \(O(1+|w|)\) uniformly on the ball since \(u\) is fixed, and (3) and flatness handle the inverse distance.

Consequently every point of a relatively open part with \(a\ne0\) must have \(\omega\cdot d=0\). This is itself impossible: on an open equatorial surface \(\omega\cdot d=0\) in the rotated sphere the phase direction is tangent, requiring \(a=0\). Hence the analytic patch necessarily has \(a=0\) throughout, independently of the scaling of the normal.

If \(a=0\) throughout, the real phase vector is tangent throughout. Its integral curves on a smaller patch give a real interval of phases at a fixed \(\omega\). By analytic identity their complexifications lie on \(M\). Thus the values at \(Z=l\omega\), marked by \(r_0=l\), vanish for \(l\) in an open portion of \(|l|>R\) near the patch. They are holomorphic functions of \(l\) throughout this connected exterior, since the minimum circle radius from zero is \(|l|\). They would vanish at all large positive real \(l\), contradicting the unit incident plane and decaying scattered correction. This eliminates the last case and proves uniqueness.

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

## Appendix A. The ordinary ruling theorem and proof, with independent notation

# Two independent contact roots anywhere outside the focal disk of a smooth spherical core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0,d\in S^2\) and one attainable full complex column. Suppose the total at the real end has a Helmholtz continuation to \(|x|>R\), for some \(R>0\), smooth up to the sphere from outside. An arbitrary center can be used after translating the coordinates and adjusting the constant phase. There is **no** Dirichlet assumption on this auxiliary sphere. Denote this field and its reflected conjugate together by \(Y=(U,\bar U)^t\) on real points.

For \(Z=P+iV\), its real characteristic circle is the circle of center \(P\), radius \(|V|\) in the plane normal to \(V\), a singleton if \(V=0\). Use the continuation on the domain where this circle misses the closed ball and is outside it, with either consistent lift defined below. Fix any \(y=R n,\ |n|=1\), and any real unit \(v\perp n\). On the ruling
\[
                Z=y+\lambda(n+iv)
\]
take any two finite marked parameters satisfying
\[
                |R+2\lambda_i|>R,
                 \qquad\text{equivalently}\qquad
                \Re(1/\lambda_i)>-1/R .                              \tag{1}
\]
Suppose at each point the corresponding pair has a common zero on its one-sided limits, with a simple regular common graph on the adjacent open side. That is, a scalar component simple in the ruling parameter defines there a hypersurface of zeros of both entries, reaching the given root. Require the two vectors of derivatives in \(\lambda\) to be linearly independent over \(\mathbb C\). The lifts may be chosen separately at the two contacts.

Then **both entries extend holomorphically through every point of this ruling satisfying (1), on both lifts**. In particular at a ruling with even one nonextendible ordinary point, two such common graphs must have proportional derivative vectors. The result uses neither an additional illumination nor a restriction on the topology of a realizer. It is a conditional analytic continuation criterion. Points with equality in (1) are excluded.

The proof includes an analytic multiplier estimate on supported harmonic exponential integrals. It allows us to move two contacts into one supporting half-plane even if their original ruling parameters have negative real parts. At the end we include the supporting-plane Fourier estimates used in the proof, independently of any archived verdict.

## Proof

### 1. Spherical representation and the change of coordinates

The scattered field has a representation by one smooth outgoing single layer on the sphere and finitely many outgoing multipoles based at zero. For the conjugate use the conjugate densities and incoming kernels. Here is a construction. In the smooth spherical harmonic trace of the scattered field remove the finitely many degrees \(l\) with \(j_l(kR)=0\) by subtracting the corresponding radiating multipoles with radial factors \(h_l^{(1)}(k|x|)/h_l^{(1)}(kR)\), with \(j_l\) the regular spherical Bessel function. Finiteness follows from the fixed-argument series \(j_l(t)=t^l/(2l+1)!!\,(1+O(1/l))\) for \(t\) in a fixed bounded positive range; the Hankel denominator is nonzero by the Wronskian. The remaining trace admits a smooth interior Helmholtz extension by the Dirichlet Fredholm alternative: its pairing with every normal derivative of a Dirichlet eigenfunction vanishes by separation of variables in the ball. Equivalently use the factors \(j_l(kr)/j_l(kR)\) for the remaining harmonics. The continuous glued field has only the single surface source from the jump of its normal derivative. The single layer formula follows by whole-space radiation uniqueness. Choose the density sign so we write plane and multipoles **minus** the layer with kernel \(\exp(\pm ik\sqrt Q)/(4\pi\sqrt Q)\), \(Q=(Z-x)^2\), using bilinear squares.

When the real circle is outside the closed ball, \(Q\ne0\) for every source in the ball. The two simultaneous choices of roots are specified by the sign of \(\sqrt{Z^2}\) at the center and continuation within the contractible ball. They are locally holomorphic in \(Z\); the multipoles, obtained by source derivatives of the fundamental solution or the finite Hankel formula, have the same marking. This defines the two lifts. Changing the lift negates the cosine part of the kernel. The sine divided by \(\sqrt Q\) is entire in \(Q\). All multipoles are holomorphic locally where \(Z^2\ne0\).

For a ruling point as in the statement parametrize circle displacements from \(y\) by \(p\). They satisfy
\[
          n\cdot p=\tfrac12\Re(1/\lambda)|p|^2,\qquad
          |y+p|^2-R^2=(1+R\Re(1/\lambda))|p|^2 .
\]
Indeed \(P-y\) lies in \(V^\perp\), \(p\cdot(P-y)=|p|^2/2\), and the projection of \(n\) into that plane is \(\Re(1/\lambda)(P-y)\). Thus (1) gives just one contact with strictly positive second variation. Also \(Z^2=R(R+2\lambda)\ne0\). The adjacent open side has smooth defining function given by the minimum real exterior signed distance over the circle, by the nondegenerate minimum and separation elsewhere. Its differential at contact is \(\Re((n+iv)\cdot dZ)\). This follows by differentiating \((Z-y_{\rm touch})^2=0\) with the minimizing circle point varying. In particular the ruling directions are complex tangential there.

Fix also a third parameter obeying (1), the proposed continuation point. In coordinates relative to \(y\) write the old position as \(x\), and use new relative coordinates \(Z'\) via
\[
 Z'=\frac{x-\tau x^2 n}{1-2\tau n\cdot x+\tau^2 x^2},\qquad
 x=\frac{Z'+\tau (Z')^2 n}{s(Z')},\qquad
 s(Z')=1+2\tau n\cdot Z'+\tau^2(Z')^2 .
\]
Choose \(-1/(2R)<\tau<0\) sufficiently close to the left endpoint that \(\Re(1/\lambda_i)>2\tau\) at all three parameters. The real ball is mapped smoothly to the ball tangent at zero with center \(-R' n\) and radius \(R'=R/(1+2R\tau)\), by substituting in \(2R n\cdot x+x^2\le0\). The parameters change to \(\lambda_i'=\lambda_i/(1-2\tau\lambda_i)\) with positive real parts. The identity
\[
                (x_1-x_2)^2=\frac{(Z'_1-Z'_2)^2}{s(Z'_1)s(Z'_2)}
\]
shows that the open sides correspond locally since \(s\ne0\) at these points, including on the source ball. A zero quadratic distance to the closed real ball is exactly a circle intersection with that ball. The center choices therefore correspond to the two local determinations.

From now on omit primes in the transformed chart and use \(X,T\) along \(n\) and the real tangent plane. Multiply the pair by the local common factor \(s(Z)^{-1/2}\), with either determination fixed locally. On each of the three patches, the result equals a holomorphic vector plus a fixed sign times the vector
\[
 -\int_{\Gamma}\frac{\cos\sqrt{k^2 (Z-Y)^2/(s(Z)s(Y))}}
                         {4\pi\sqrt{(Z-Y)^2}}\ q(Y)\,dS_Y,              \tag{2}
\]
where \(\Gamma\) is the transformed sphere and \(q\) is the original vector density pulled back times \(s(Y)^{-3/2}\). Indeed the surface Jacobian is \(s(Y)^{-2}\). The transformed root in (2) is the supporting-side determination specified below and the relative sign is constant over the whole source sphere by connectedness. This argument also treats both lifts. Multiply each pair separately by its corresponding sign so that its layer is exactly (2). Signs and Kelvin factors are common to both entries, so zero graphs and independence are preserved, including the nonzero derivative from the change of parameter.

Let \(u=n\times v\), and use \(a=X+i v\cdot T,\ b=X-i v\cdot T,\ z=u\cdot T\). The positions now considered have \(a=z=0,\ \Re b>0\). For \(\Re a,\Re b>0,\ z\) real the source square root is the supporting-side one, continued from the positive square root in the real exterior. Indeed \(A=a-a_Y\), \(B'=b-b_Y\) have positive real parts and
\[
         \sqrt{(Z-Y)^2}=\sqrt{B'}\,\sqrt{A+(z-z_Y)^2/B'}
\]
with right half-plane roots. One-sided smoothness also on the full nearby ordinary boundary follows by integration by parts: the derivative of \((Z-Y)^2\) in a real source coordinate along \(v\) at contact is \(-i b\), with nonzero imaginary part. Transfer differentiations of the scalar radical kernel to this coordinate by dividing by its nonzero derivative, with the other analytic factors differentiated in the usual way. Use a local cutoff. After any fixed number of differentiations the remaining singularity is bounded by a constant times \(|\Im (Z-Y)^2|^{-1/2}\), uniformly integrable by that same source coordinate change. Away from its zero slice passage to the limit is continuous, and the remainder of the sphere is separated. This gives the asserted smooth jets on smooth boundary charts.

Use one constant invertible component basis making the first component simple at both roots, and write \(Y_i\) for the respective signed transformed pairs in this basis (the subscript \(i\) now labels the patch). Let \(\gamma_i\) be small fixed positive circles in the right \(b\)-half-plane about these roots. For \(a=it,\ z\) real near zero and for \(v\) on a small interval about its initial direction we have
\[
            \frac{1}{2\pi i}\int_{\gamma_i} Y_{i,2}/Y_{i,1}\,db=0.     \tag{3}
\]
To see this, the simple graph on the open side is parametrized locally by \(a,z\); the defining differential of the contact face on it is a nonzero multiple of \(d\Re a\) at the base (or directly use the transformed ball). Hence it has a connected one-sided neighborhood by the smooth implicit function theorem on extensions of the smooth jets. The common identity propagates on that side by analytic uniqueness. For nearby frames and \(\Re a>0,\ z\) real the unique simple first zero inside the circle is on the same graph, since the entire parameter box there is on the supporting side and the graphs are locally unique. Equivalently first continue on a small interior box and then throughout the adjacent connected parameter patch. The boundary limit gives (3); denominators on the circles stay uniformly separated from zero. No equation for the pair off these two charts has been assumed.


### 2. Analytic multipliers from derivatives of a single spectrum

At the fixed support write \(Y=(X,T)\) and
\[
 E_p(Y)=e^{r X+i p\cdot T},\quad r=|p|,\qquad
 C_A(p)=\int_\Gamma E_p(Y) A(Y) q(Y)\,dS_Y,\quad C=C_1.               \tag{4}
\]
In this proof \(A\) ranges over functions bounded by one and holomorphic on a fixed complex neighborhood of the sphere, which can be decreased a fixed amount. The norm and constants can absorb any fixed change of field basis. We claim that for \(r\) sufficiently large and any fixed sufficiently small \(\delta>0\), \(N=\lfloor\delta r\rfloor\), there are coefficients with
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
choosing the patch and then \(\delta\) sufficiently small. Here \(\sum r^{-a} b_a=A\) exactly on the patch. Off that patch \(X\le-c'<0\). The polynomial and \(A\) there cost at most \(C_5^{N+1}\) by the same Taylor bounds and \(a!/r^a\le1\), absorbed by the support gap after decreasing \(\delta\). Integrate after multiplying by \(E_p q\) and use \(c_\gamma=\sum_{j\le N-|\gamma|}r^{-j}b_{j\gamma}\); the geometric bound in (5) follows at once. This proves (5).

### 3. Passing a saturated exponential estimate to every multiplier

Let \(F\) be nonnegative, smooth on the unit circle and extended homogeneously of degree one, with \(F(0)=0\). Its support in angle will be small. For \(B>0\) put
\[
 G_B(p)=B F(p)/(B+F(p)),\qquad W(p)=\exp(\varepsilon G_B(p)).
\]
Fix \(d_0\ge 5\). For a small number \(0<A_*<1\) and a large integer \(N_0\), suppose
\[
           |C(p)|\le A_*(1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/8.    \tag{7}
\]
All constants in the following bound are independent of \(A_*,N_0,B,\varepsilon\), provided \(N_0\) is sufficiently large depending on \(A_*\) and \(0\le\varepsilon\le\beta^2\) for sufficiently small \(\beta\):
\[
          |C_A(p)|\le C_6 A_* (1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/4 .
                                                                         \tag{8}
\]
Uniformly for all \(A\) there is arbitrary real rapid decrease, also for each fixed number of derivatives, by the strict support gap and integration by parts in direction \(p/r\) on the graph. For complex \(p'\) with \(|p'-p|\le c r\) the same argument gives
\[
    |C_A(p')|\le C_M(1+r)^{-M}\exp(C|\Im p'|^2/r).                   \tag{9}
\]
Indeed \(\Re\sqrt{p'\cdot p'}\ge c' r\) and \(X\le-c''|T|^2\); complete the square, retaining a strict gap outside the graph. The full phase derivative on the graph in the real frequency direction has modulus bounded below by \(c' r\), and higher derivatives cost \(O_j(r)\). The same bounds apply to \(C\).

For \(m\ge1,\ m\le\delta r\) put \(\alpha=\max(\beta,\sqrt{m/r})\). We may take \(\beta>0\). The estimate (7) implies
\[
       |\partial_p^\gamma C(p)|\le C A_* (1+r)^{-d_0}
                          W(p)^{-1}(C\alpha)^m,\qquad |\gamma|=m.     \tag{10}
\]
Here are details of the complex interpolation. We have \(|\nabla G_B|\le C\), \(|\nabla^2 G_B|\le C/r\) uniformly away from zero, by the chain rule and \(|\nabla F|^2\le C F/r\), the latter by the nonnegative smooth angular function and Taylor's inequality. At any real center near \(p\) restrict the spectrum to a complex line of real unit direction. Multiply by the exponential of the real affine tangent of \(\varepsilon G_B\) minus \(C\varepsilon\zeta^2/r\) in line displacement \(\zeta\). On the diameter of a disk of radius \(c\alpha r\) the result divided by \(C A_*(1+r)^{-d_0}\) is bounded by one by (7). On the semicircle the log modulus is at most \(C\alpha^2 r\) by (9), increasing the lower bound on \(N_0\) depending on \(A_*\). Both halves of the disk have harmonic measure of their circular arc bounded by \(C|\Im\zeta|/(\alpha r)\) in the inner half disk, by odd reflection from the diameter and scaling. The subharmonic bound at imaginary displacements at most \(c' m/\alpha\) is thus \(Cm\) for a small fixed \(c'\). At real shifts of this size the log weight costs \(O(\varepsilon m/\alpha)=O(m)\). Taking real centers at the real parts of the proposed complex displacements gives the bound on a complex polydisk of radii \(c''m/\alpha\). Cauchy's estimate gives (10). The diameter ranges stay above \(N_0/8\) by the choice of small constants.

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
For positive real parts of \(A',B'\) and real \(z'\), integrate first the Gaussian to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+H B'/(4\lambda))\). On expanding the last exponential in \(H\) use, with \(s_0=Q/B'\),
\[
 \int_{\lambda_0}^\infty \lambda^{-1/2-j}e^{-\lambda s_0}\,d\lambda
 =\Gamma(1/2-j)s_0^{j-1/2}
   -\sum_{l\ge0}\frac{(-s_0)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian integral at \(j=0\). The half-integer denominators give normally convergent remainder series, holomorphic for bounded \(H\), \(\Re B'>0\), all \(A',z'\). The identity \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives \(\cos\sqrt{HQ}/(4\pi\sqrt Q)\) for the other terms with the required branch. Substitute \(H=k^2/(s(Z)s(Y))\). At order zero in \(\exp(B'H/(4\lambda))\) the source exponent is
\((\lambda+\theta)X_Y+i((\lambda-\theta)v-\xi u)\cdot T_Y\);
the real frequency has length \(\lambda+\theta\). At positive order \(h\) take the source multiplier \((b-b_Y)^h/s(Y)^h\), normalized in its fixed analytic neighborhood, and the target factor \(s(Z)^{-h}\) with the scalar constants. This proves (11) with the stated coefficients. Absolute convergence first on the strict side, then uniform rapid decrease by (9), justifies the smooth limits. The formulas on complex target neighborhoods used for remainders concern the analytic factors only, until decay of the main spectra is established.

Here are details of the sampling used below. For \(1\le\omega\le2\), large integer \(N_0\), and small fixed \(c_*>0\), replace each continuous integral modulo an analytic function near the origin by the smooth series
\[
 T_{A,h}=\omega\sum_{\substack{l\ge N_0,\ j\in\mathbb Z\\
                              |j|\le c_*\omega l}}
           D_{A,h}(\omega l,j;b)e^{-i\omega l t+i j z}.              \tag{12}
\]
Its real absolute coefficient sum tends uniformly to zero as \(N_0\to\infty\); it is analytic off the torus origin. The local remainders and the analytic bounds off any fixed neighborhood of the origin are uniform for fixed \(N_0\) in all these parameters including \(A,h\).

For the proof, on complex shifts of \(\lambda,\xi\) of size at most \(\eta\lambda\), with real initial \(\lambda\ge\lambda_0\), the symbol in (11) has bound
\[
                    C\exp(C\eta^2\lambda-c_2\xi^2/\lambda).            \tag{13}
\]
In fact the argument of \(C_A\) moves by \(O(\eta(\lambda+\xi^2/\lambda))\) and its analytic square root remains \(\lambda+\theta\) in the shifted variables. Use (9) and absorb the \(\eta^2\xi^2/\lambda\) loss and the change \(O(\eta(\xi^2/\lambda+|\xi|+\eta\lambda))\) of the Gaussian exponent into the displayed bounds. The factor \(\lambda^{-h}\) has modulus at most one on these complex neighborhoods. The same exponential estimate with polynomial prefactors holds for any fixed derivatives by Cauchy on small disks. At shifts of size at most \(M\log\lambda\) with any fixed \(M\) we still have arbitrary polynomial decrease for \(|\xi|\le C\lambda\) by (9) and the Gaussian, also for fixed derivatives.

For detail on localization, smooth the lower end of the \(\lambda\) cutoff on a fixed compact interval. This changes the integral by an analytic function because of Gaussian decay in \(\xi\). The resulting spectrum is Schwartz on the real plane. Its inverse integral is analytic off the origin and on \(|(t,z)|\ge r_0>0\) extends to complex balls of a fixed radius there with bound \(C_{r_0}(1+|(t,z)|)^{-4}\). To see this first multiply by \((1+t^2+z^2)^2\) by integrating by parts on the spectrum. The compact \(\lambda\)-transition is bounded on fixed small strips. Above that transition, for center \(w=(t,-z)\), deform the two frequency coordinates by the imaginary vector \(-i\eta\lambda w/|w|\). The damping from the phase is \(e^{-\eta\lambda|w|}\), which dominates (13) for \(\eta\) small depending on \(r_0\), even with small complex changes of \(w\), using the remaining Gaussian for the \(\xi\) term. The finite lower edge swept out by the deformation has bounded integral by the same Gaussian and nonpositive real phase at the center. The deformation is justified on truncated rectangles by Stokes for the holomorphic two-form. On the moving end at \(\lambda\to\infty\) for intermediate shift size \(\eta'\lambda\), the near-zero shift portion \(\eta'\lambda\le M\log\lambda\) admits arbitrary polynomial decay by the same integration by parts on the source chart for \(|\xi|\le C\lambda\), since the imaginary part of the phase derivative remains comparable with \(|p|\), and (13) away from this range is Gaussian. On the rest take \(M\) large and use the phase damping. The \(\xi\)-ends go to zero by the Gaussian at each fixed finite \(\lambda\) truncation. First prove equality at real centers, then use the deformed representation for the local holomorphic extension. Division by \((1+t^2+z^2)^2\) gives the asserted bound.

Periodize this inverse integral with periods \(2\pi/\omega,2\pi\). All noncentral copies sum analytically near zero by the bound just obtained. Fourier integration of the periodization gives the sampled coefficients with factor \(\omega\) in (12), by ordinary Fourier inversion. Removing any remaining finite lower band of longitudinal indices changes it by an analytic function. Removing the indicated off-cone terms changes it by another analytic function by the real Gaussian bound. This proves all assertions, including uniform smallness by real rapid decrease.

### 5. A torus product estimate

For clarity we give the nonlinear Fourier argument explicitly, adapting the supporting-plane calculation of the native investigation (Propositions 265–267). The labels S1–S4 below are local to this section. Temporarily write \(N=N_0\), \(A=A_*\), and \(n\) in Fourier indices for an integer, unrelated to the support normal. Use any of the scalar tails in (12), with either component, any normalized source multiplier and any \(h\ge0\). We write \(C_{\rm src}\) for the corresponding scalar spectrum in (11). By (8)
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
for real part comparable to \(l\) and \(|\Im p|\) a sufficiently small fraction of \(l\), by increasing the lower bound on \(N\). Indeed integration by parts on the wall chart along the real tangential frequency still has denominator comparable to \(l\), the derivatives of the exponent are \(O_j(l)\), and the modulus has the completed-square bound. Use more than \(d_0\) integrations, with the off-chart strict gap retained. This avoids any interpolation loss in polynomial factors.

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

Choose \(A>0\) sufficiently small that (14)'s quadratic cost after inversion and multiplication by \((1+P)^{d_0} W(Pv)\) is at most \(A/8\). Choose \(N\) sufficiently large for all the estimates above and so that the unweighted supremum \((1+r)^{d_0}|C(p)|\) at \(r\ge N/8\) is below \(A/8\). Choose \(\beta\) sufficiently small as above so the other part of (14) costs at most \(A/8\), then the truncation and localization constants. For each large \(r\) choose an integer \(L\) with \(r=P=\omega L,\ 1\le\omega\le2\). The positive-\(h\) cost is at most \(A/8\) for sufficiently large \(r\). The localization errors are exponentially small with constants now fixed independently of \(\varepsilon,B\); since \(G_B\le C r\), we can take \(0\le\varepsilon\le\varepsilon_0\le\beta^2\) so that these errors after inversion and weighting also cost at most \(A/8\) at all sufficiently large \(r\). Outside the angular interval the weight is one. On the remaining bounded range decrease \(\varepsilon_0>0\) again so that the weighted supremum stays below \(A/2\) there, uniformly in \(B\).

We have improved the bound (7) to \(A/2\). At \(\varepsilon=0\) the strict starting bound holds. For each fixed \(B\) the weighted supremum is continuous in \(\varepsilon\) since \(G_B\le B\). It therefore stays below \(A\) up to \(\varepsilon_0\) for every \(B\). Let \(B\to\infty\); (7) and (8) now give exponential decay on a smaller angular interval of \(C\) and **all** the required \(C_{\rm src}\), uniformly in the unit multiplier class.

### 7. Continuation

Use (11) at the third transformed point, on compact \(b\)-neighborhoods in \(\Re b>0\). The third patch and its coefficient sizes were fixed before the estimates. For \(|\xi|\le c'\lambda\) with small \(c'>0\), the frequency direction stays in the interval of exponential decay. For \(|\xi|>c'\lambda\), the Gaussian gives exponential decay in \(\lambda+|\xi|\). All the integrals therefore converge holomorphically on a full complex neighborhood of \(a=z=0\), using synthesis \(e^{-\lambda a+i\xi z}\); the analytic coefficients are summable there. The remainder is holomorphic there already. Equality with the true fields on the open side follows from their representation for \(\Re a>0,\ z\) real and holomorphic uniqueness. Changing the lift only changes the sign of the singular kernel and analytic terms, so both lifts extend. Invert the analytic coordinates and Kelvin factors. As the third point was arbitrary subject to (1), this proves the statement.


