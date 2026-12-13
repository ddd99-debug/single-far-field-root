# Rigidity and a locally finite spectrum for the exterior continuation radii of a real-zero surface

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be such a solid which is a bounded component of \(P(x,1)\ne0\), for a real homogeneous polynomial \(P(X,T)\) hyperbolic in a direction \((o,1)\) with \(o\in A\). Suppose the **affine complex** surface \(P(x,1)=0\) is smooth with nonvanishing gradient there, and \(P(X,0)\) is not identically zero on the spatial null cone \(X^2=0\). These hypotheses do not require smoothness of the curve of characteristic tangencies. Write \(R_e(c)\) for the infimum radius about \(c\) admitting single-valued real continuation of the scattered solution on the strict exterior, measured from a single experiment \(e=(k,d)\).

* On \(\bar A\) all experiments have the **same** profile \(R_e\) except possibly a set finite on \(0<k\le L\) for every \(L<\infty\), counting all frequency-direction pairs together. The common profile is the pointwise maximum. If the only compact connected component of \(P(x,1)=0\) in real space is \(\partial A\), there is **no exception**, at any frequency or direction. In particular the latter conclusion holds in degrees two and three under these hypotheses.
* More precisely, on the real exterior of \(A\) set \(U_e^+=U_A\). Write \(U_e^-\) for the plane plus the scattered part obtained by reversing the distance square root in the exterior layer of \(A\). This changes \(e^{ikr}/r\) to \(-e^{-ikr}/r\) and uses the same density. Define \(J_e\) to be the set of all pairs of another compact connected real component and a sign on which the corresponding total vanishes identically. Then
\[
               J_e\subseteq J_f\quad\Longrightarrow\quad
               R_e(c)\ge R_f(c)\qquad (c\in\bar A).
\]
Every such component is a complete smooth nested wall enclosing \(A\). A positive sign gives an actual CB collision at that experiment. A negative sign is a separate necessary alternative which does not by itself give a physical collision.

The distinction between a compact component and just an extra local real branch is important. In the proof, every additional root carrying a zero is forced out to a real wall. Loss to complex infinity is impossible for the prescribed plane. The conclusions concern profiles restricted to centers in the given solid and say nothing about identifying all possible smooth competitors from those profiles.

## Proof

### Two exterior determinations

For a smooth density \(\psi\) solving the exterior combined equation on the true wall use
\[
 s^+=(D_k-iS_k)\psi,\qquad s^-=-(D_{-k}-iS_{-k})\psi,\qquad
 (\tfrac12 I+K_k-iV_k)\psi=-p|_{\partial A},\qquad p=e^{ikd\cdot x}.
\]
Here \(D\) uses the derivative at the source along the outward normal, \(S\) is the single layer, \(K,V\) are the corresponding principal or continuous boundary operators. We use the classical layer jump formulas and smooth boundary potential theory, see e.g. Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, §§2.5–2.6, https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf . The two volume potentials in this display are evaluated in the fluid. Put \(U^\pm=p+s^\pm\). In particular \(s^\pm=O(|x|^{-1})\) at real infinity. A useful identity is that
\[
                              s^++s^-
\]
is entire in space. Indeed the difference of the kernels is proportional to \(\sin(kr)/r\), entire in \(r^2\), and similarly for its source derivative.

Use the appended exterior arguments of Propositions 386–389. At a real point exterior to a limiting ball, the negative determination of the scattered solution from the spherical representation is its entire sum with the positive determination minus that positive determination. The entire sum is the same as for the true layer above. To check the latter equality, choose a real point sufficiently far out and use a loop changing the distance square root. In a real orthonormal two-plane use the coordinates \(a,b\) below, both initially equal to a large positive number \(M\). Keep \(a=M\) and wind \(b=M\exp(i t)\) once for \(0\le t\le 2\pi\). The minimum distance of the characteristic circle from \(c\) is \(M\), beyond both the wall and the representing sphere. Both representations agree initially as holomorphic germs, and both distance roots change sign since the squared distance at \(c\) is \(ab\). Thus the sums agree as entire functions by identity. This proves independence from the choice of valid layer. At any real exterior point accessible from infinity in the physical fluid outside the limiting ball, both determinations are consequently the indicated \(U^\pm\), including their analytic germs.

### Real branches

By the hyperbolicity cone theorem as used in the appended proof, \(A\) is convex and every real line through any \(c\in A\) meets the complex affine surface only at real affine points, when the line is complexified. Every intersection with a real radial line is simple. Indeed at a multiple zero along the line, some transverse derivative of the polynomial is nonzero by affine smoothness. Perturb the line direction keeping \(c\) fixed, using that the root is away from \(c\). If its multiplicity is \(l\ge2\), a small real perturbation of signed size \(\pm\epsilon^l\) with line variable displaced by \(\epsilon z\), after dividing by \(\epsilon^l\), has limit \(Cz^l\pm C'\) with \(CC'\ne0\) real. One sign gives a simple nonreal zero and hence nonreal zeros nearby, a contradiction.

Every real component other than the wall is in the physical exterior, since the wall is open and closed on the smooth real surface. Radial projection from \(c\) on any compact component is a local diffeomorphism and thus a covering of the sphere. On a connected component this is a diffeomorphism by simple connectivity. The corresponding radial graphs are strictly nested and each additional one encloses \(\bar A\). They bound admissible star-shaped materials. There are only finitely many since each meets each line through \(c\) twice. A noncompact component is unbounded by closedness, and neither sign vanishes identically there by the real far-field bound. Vanishing on any open real patch propagates throughout its connected real component by analyticity in the exterior.

### Comparing two experiments at a contact

Suppose instead that \(R_e<R_f\) somewhere on \(\bar A\). By continuity we can use almost every \(c\) on a nonempty open subset of \(A\) with strict inequality. Write \(R=R_f(c)>0\). The appended proof for a single reference gives a real failure \(y=c+Rn\) strictly inside \(A\) and a forbidden direction \(m=n+i v\), with \(n,v\) real orthonormal, for experiment \(f\). Indeed the intersection of the limiting balls is compactly inside the material by its analytic wall and convexity. Use Proposition 389, discarding also the locally discrete parameters of Proposition 390 on its countable contact charts. We can discard the finitely many projective null directions with \(P(m,0)=0\). No noncharacteristic-component problem occurs here. One can use the connected complex surface component containing the real wall, which is noncharacteristic there. If necessary use the affine irreducible factor containing the wall. It is real up to scale by smoothness, has nonzero top coefficient at the retained directions, and no other factor meets it at a finite point. The proof below only transports germs on that component.

On the complexified plane through \(c\) use
\[
 Z=c+\tfrac12(a\bar m+b m),\qquad a=(Z-c)\cdot m,\qquad b=(Z-c)\cdot\bar m .
\]
For this entire plane, a point of \(P=0\) with \(|a|=|b|\) is real. In fact the displacement is a complex multiple of a real vector and we have the line property above. This use of the line property also **outside** the material will matter. On the plane the minimum characteristic-circle radius is \(\min(|a|,|b|)\), as in Proposition 387.

Start on the real wall on the ray \(n\), at \(a=b=h>R\). Continue the root just as in the appended planar argument towards \(a=R\) with \(|b|>|a|>R\) and only finite detours in the \(a\)-plane. For clarity, the starting root is simple and the selected irreducible plane factor occurs once. Its discriminant and intersections with the remaining factors need only finitely many detours. There are no roots at infinity over finite \(a\) since the top coefficient in \(b\) is a nonzero constant. The real segment \(R\le a<h\) is in the material section, so the initial inequality cannot reverse. At the endpoint the branch has a finite limit \(b_0\) with \(|b_0|>R\). The zero trace continues for **both** experiments on the same lift of the plane path, since the exterior for \(f\) here is contained in that for \(e\). It is a zero trace on open germs of the full complex surface, starting by the analytic wall identity and continuing by overlapping surface charts.

At \(Z_0=c+(R\bar m+b_0m)/2\) the surface is tangent to the line, else Proposition 387 contradicts the choice for \(f\). Proposition 389 supplies the family of contacts and Proposition 390 applies. In particular in the coordinates there the surface is given locally by roots in the line coordinate, and if all conjugate roots of the reached germ carry zero trace for \(f\) on its **same** determination, that determination extends holomorphically through \(Z_0\), impossible. The initial trace hypothesis there follows by taking the side (386.1) in the adapted coordinates. To see the correspondence directly, on the final approach the displacement from the contact is \((a-R)\bar m/2+(b-b_0)m/2\). In the coordinates of Proposition 390 this has parameter \(s=0\) and positive adapted first coordinate \(2(a-R)\). The full surface trace holds in neighborhoods of these points.

For \(e\) the sphere formula already gives an ambient holomorphic germ at \(Z_0\), because \(R_e(c)<R\). The surface is smooth there. On this lift the trace for \(e\) is zero on the **whole** surface germ by identity. Thus on the old side near \(Z_0\) there is another local root of the surface with zero trace for \(e\) and without identically zero trace for \(f\). We next use a point on this root. It is enough that the trace for \(f\) is not the zero **germ on the surface**. No nonvanishing of its restriction to the particular plane is needed.

### Following the additional root

In the coordinates \(\Psi\) of Proposition 390 the fixed plane is \(s=0\), locally, by invertibility and the affine expression there. The other root exists over \(s=0\) and all sufficiently small positive adapted first coordinates on the chosen lift. The discriminant after removing the power of the adapted first coordinate is nonzero there, so this point is simple in \(b\) for the plane polynomial. Still \(|b|>|a|>R\). Even if \(U_f\) vanishes identically on this one plane curve, its full surface trace germ at the point is nonzero as a germ, by identity on the connected side of the root graph. We may shift slightly in the complex \(a\)-plane on this root to avoid any finite set of radii and angles.

Choose the ray \(a=t\exp(i\theta)\), \(t\ge t_0>R\), through such a shifted point. Avoid all nonzero critical values in the base of the chosen plane factor and its intersections with other factors, by the choice of angle. This is a finite exclusion, since the factor has a simple point in the fiber, hence occurs just once, and the leading coefficient is constant. Follow the root outwards as long as \(|b|>|a|\). All along it the two fields are defined on the matching lifts, the first trace is identically zero and the second is nonzero as a germ by analytic continuation on the smooth surface. At any finite first equality a real point is reached. Both fields are still holomorphic there by \(t>R\). The real point is outside the material or on its wall, and is accessible along the increasing real radial ray from that point because \(c\in A\) and \(A\) is convex. The initial wall cannot be the positive determination there since both positive traces vanish on that wall.

To keep the terminal point off the initial wall even on the negative determination, we specify a preliminary part of the path before using the generic increasing ray. The additional root can be taken with \(a>R\) real and close to \(R\). Reverse the original path for the first root in the \(a\)-plane starting there, making the same small detours to \(h\). For the additional root the continuation exists up to \(h\) with \(|b|>|a|\) before the endpoint because the base remains in the real section of the material. Avoid **all** exceptional values of both selected factors along this common path, taking the factors without repetition and avoiding their intersections with the other factors. This is possible already in selecting the original path by avoiding all exceptional values of the square-free plane polynomial. Near \(a=R\) use the same final real segment. The reached extra root is distinct in this plane fiber by the discriminant assertion of Proposition 390 (if several labelings coincide, take a distinct root carrying the missing trace). It stays distinct along the reversed path. At \(h\) the unique real point over \(a=h\) has simple root \(b=h\), already taken by the first root. Consequently the other one cannot tend there. If an exceptional value for the additional root occurs over \(h\), stop just short of it and detour in a small disk. All possible roots there in the continuing cluster of the additional root are strictly outside \(|b|=|a|\), by finiteness and simplicity of the excluded root. This gives a new starting point just beyond \(h\) with \(|b|>|a|\), and with \(a\) in the exterior of the closed real section. Perturb its angle generically as above and use the increasing ray **from this new point**. By convexity the base ray thereafter is outside the initial closed material. Thus only a different real component can be reached. This argument does not use any separate exclusion of a negative-sheet zero on the initial wall.

It remains to rule out a ray never meeting equality. Since the leading coefficient is constant, continuation over finite subintervals is possible, and as \(a\) goes to infinity, \(b/a\) stays bounded by a polynomial root bound after dividing by \(a^{\deg P}\). It stays bounded away from zero by \(|b|>|a|\). At infinity the branch has a convergent Puiseux expansion, or equivalently a meromorphic parametrization on a disk with local coordinate \(z\), \(a=z^{-l}\) up to a constant. Thus \(b/a\) has a nonzero finite limit and \(\rho^2=ab\) has a meromorphic square root on that disk matching the chosen one. On the whole sufficiently small punctured disk both moduli tend uniformly to infinity. The zero trace for \(e\) therefore continues there by identity. For a fixed enclosing sphere about \(c\) the distance root to each integration point \(x\) is
\[
     \rho\left(1-2(Z-c)\cdot(x-c)/\rho^2+(x-c)^2/\rho^2\right)^{1/2}
             =\rho+O(1).
\]
Here \(Z/\rho\) stays bounded, the square root in parentheses is near 1, and the source derivatives of the distance are bounded. The layer representation at frequency \(k_e\) gives
\[
                   |\exp(i k_e(d_e\cdot Z-\rho))|=O(1/|\rho|).
\]
The exponent is meromorphic at zero. In the removable case the exponential tends to a nonzero value, and in the pole case it is unbounded along some ray. Both contradict this bound.

Hence a separate real component is reached. Its trace for \(e\) vanishes identically on the corresponding sign, while that of \(f\) cannot vanish on an open piece there, by the nonzero full surface germ and maximal total reality. The component is compact by the estimate at real infinity. This proves \(J_e\not\subseteq J_f\), as desired.

### The exceptional experiments on fixed outer components

Write \(B\) for the bounded material enclosed by one of the finitely many other compact components. For the positive sign the shell \(B\setminus\bar A\) carries a Dirichlet eigenfunction with eigenvalue \(k^2\). For distinct directions at the same frequency the restrictions are linearly independent. Indeed a relation continues on the connected exterior of \(A\), where the scattered part decays, while distinct planes are independent modulo decay. For the latter fact restrict to a generic ray and take the limiting mean square of the trigonometric polynomial there. Compact resolvent and finite multiplicity prove the finiteness on the claimed band. The positive sign gives the stated collision by exterior uniqueness.

We give the negative-sign argument even for arbitrary fixed smooth strictly nested bodies in the original class. The exterior combined trace operator used at the start is invertible on \(C(\partial A)\) for each \(k\ge0\). For details, both integral operators there are compact by the weak \(O(|x-y|^{-1})\) bound on the smooth two-dimensional wall, cutting off the diagonal and using uniform integrability. They depend holomorphically in operator norm on \(k\), by the same bounds locally on complex frequency disks. A homogeneous density is smooth by the standard order-minus-one smoothing of these smooth-wall layer operators and bootstrapping from \(L^2\). The exterior field vanishes by exterior uniqueness, using decay at zero. The interior field has trace \(-\psi\) and normal derivative \(i\) times its trace by the jumps, forcing zero trace by the imaginary part of Green's identity. This proves invertibility by Fredholm theory. Consequently on a connected complex neighborhood of the nonnegative real axis the inversion, and hence the map
\[
            T(k):g\in C(\partial A)\longmapsto s^-|_{\partial B}
\]
with equation right side \(-g\), is holomorphic. The latter map is compact by separation of the walls. At zero, \(s^-=-s^+\) and \(s^-\) is the decaying harmonic extension of \(g\) to the exterior of \(A\).

Work on \(C(\bar B)\). Denote by \(H_B\) the harmonic Dirichlet extension on \(B\), and by \(G_B^0\) the zero-boundary inverse of \(-\Delta\) there. The first is bounded by the maximum principle and the second compact by elliptic \(W^{2,p}\) estimates for finite \(p>3\) and compact embedding. A negative-sign zero on the outer wall implies that the actual plane restricted to \(\bar B\) belongs to the kernel of the analytic family
\[
             I-k^2G_B^0+H_B T(k)\operatorname{tr}_{\partial A}.
\]
Indeed \(-\Delta p=k^2p\) in \(B\) and its outer trace is \(-T(k)(p|_{\partial A})\). The family is identity plus compact. At zero its kernel is trivial. A kernel vector \(w\) is harmonic and has supremum norm bounded by \(\|T(0)g\|_\infty\) for \(g=w|_{\partial A}\). If \(g\ne0\), this is strictly less than \(\|g\|_\infty\) by decay, the strong maximum principle for the modulus and compactness of the outer wall in the connected exterior. If \(g=0\), directly \(w=0\). Analytic Fredholm theory now gives a discrete set of possible frequencies and a finite-dimensional kernel at each. Distinct plane restrictions are linearly independent. This proves finiteness for this sign too.

Outside the finite union of these locally finite sets \(J\) is empty. The proved ordering gives the common maximum profile, including boundary centers by continuity. If there is no additional compact component the argument applies without exclusions. The two-intersections count on a real line gives the degree-two and degree-three conclusions.

### Appended proofs

We use the geometric exterior, real-root and planar arguments of the appended comparison and Propositions 386–390. The degree and contact-curve reconstruction in that comparison are not hypotheses or conclusions required here.



# Identification by one plane for an open class of algebraic solids in every degree at least three

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any prescribed \(k>0,d\in S^2\). We consider real homogeneous polynomials \(P(X,T)\), \(X\in\mathbb C^3\), of degree \(r\ge2\) with the following conditions.

1. The material \(D\) is a nonempty bounded component of \(\{x:P(x,1)\ne0\}\) and \(P\) is hyperbolic with respect to \((o,1)\) for some \(o\in D\). This means \(P(o,1)\ne0\) and every polynomial \(t\mapsto P(Z+t(o,1))\) for real \(Z\in\mathbb R^4\) has only real zeros.
2. The complex projective surface \(P=0\) is smooth. At infinity \(P(X,0)=0\) is a smooth plane curve transverse to \(X\cdot X=0\). All complex dot products are bilinear.

Let \(A,B\) be two original solids of this type. Only for \(A\) require degree \(r\ge3\) and the following further condition, writing \(N=P_X\) for the three spatial partials of the polynomial of \(A\).
\[
           C_P=\{P=0,\quad N\cdot N=0\}\subset\mathbb P^3
     \quad\text{is a smooth complete intersection of the two equations}.      \tag{1}
\]
In particular smoothness here includes the Jacobian rank two condition. There is no requirement that \(B\) have the same degree, that (1) hold for \(B\), or that the two bodies be nested.

**If the complete complex far fields of these two solids agree for the one prescribed plane, the two polynomials are proportional and the solids agree.** The coefficient restrictions on the complex geometry, including (1), hold on a nonempty Zariski open set in every degree \(r\ge3\), and the hypotheses with the real solid hold on nonempty Euclidean open sets in all those degrees. This is a uniqueness result within the stated class, not against arbitrary smooth rivals.

The mechanism is that any common scattered field forces the two projective surfaces to have an entire common curve of tangent planes with null spatial normal. The parameter dependence of the planes recovers the poles of the points of contact. In higher degree this precludes motion of the point along a null ruling even when the map to the curve of planes is many to one.

## Proof

### Real geometry and the exterior determined by the data

We use the hyperbolicity cone theorem of Gårding (for example Bauschke, Güler, Lewis and Sendov, *Hyperbolic Polynomials and Convex Analysis*, Fact 2.7, https://people.orie.cornell.edu/aslewis/publications/01-hyperbolic.pdf). The cone containing \((o,1)\) is convex and every point of it is a hyperbolicity direction. This is the component of nonvanishing there, since all characteristic roots stay strictly positive along paths starting there in that component. Its affine slice is exactly \(D\) by convexity and the component definition. Hence \(D\) is convex and for every \(c\in D\) and every real direction \(w\ne0\), every finite root of
\[
                              P(c+t w,1)=0                            \tag{2}
\]
is real. Indeed a nonzero root gives the reciprocal root along \((c,1)\) from \((w,0)\). We do not need strict hyperbolicity. Smoothness in condition 2 gives a real analytic wall since the affine spatial gradient never vanishes there, by Euler's identity.

The common scattered wave at infinity is fixed by Rellich. It is nonzero since the incident plane is nowhere zero. We use Propositions 386–389, included with their proofs below. For a real center \(c\) let \(R=\mathcal R(c)\) be the limiting exterior radius defined there. All real failures of continuation at this sphere lie in the intersection \(K\) of the closed limiting balls over all centers, by Proposition 388. At positive radius a failure exists, and at most one center has zero radius. Thus \(K\ne\varnothing\).

In fact \(K\) is strictly inside each solid. To see this, analytic boundary regularity for the homogeneous Dirichlet problem continues the true solution through the wall locally, for example by the analytic boundary shift theorem, Theorem 2.7.1 in https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf . Its hypotheses hold locally on the analytic wall for the constant-coefficient elliptic scalar Helmholtz equation with zero Dirichlet data. Local analytic extensions agree in a small collar, by uniqueness of the germs along the wall and compactness, using tubular charts over overlapping wall patches. The scattered solution thus exists on the exterior of a strictly inward parallel compact body. Every ball containing that smaller body gives a radius bound at its center. The intersection of all enclosing closed balls is its convex hull, since a strictly separating plane can be approximated on a bounded set by boundaries of enclosing balls. This hull is compact inside \(D\) by convexity. Apply the argument separately to both materials. In particular \(A\cap B\) is open and nonempty.

Use \(c\) in this intersection, with \(R>0\). By the appended results, for a real failure \(y=c+Rn\), \(|n|=1\), there is a real unit \(v\perp n\) such that on
\[
                     Z=y+\lambda m,\qquad m=n+i v,\qquad
                     |R+2\lambda|>R                                  \tag{3}
\]
no point on either determination admits the holomorphic transverse trace of Proposition 387. Take the total field, adding the known entire incident plane. We can work at almost every such center as in Proposition 389 for the two projective surfaces in their affine charts. These surfaces are irreducible, since two factors of positive degree must meet projectively and would cause a singularity. Neither is identically characteristic since the spatial gradient at a real wall point is nonzero and real.

We may discard any fixed finite set of projective null directions \([m]\). Indeed a fixed direction allows \(n\) only on one real great circle, and the Lipschitz parametrization \(c=Y(n)-Rn\) on bounded radius sets in Proposition 389 excludes these centers at zero volume cost, even for existential choices of \(v\). In particular we discard the finite set at which either top form \(P(m,0)\) vanishes, using transversality at infinity. As the centers vary outside the exceptional sets the chosen directions must take infinitely many projective values.

### Reaching a tangency by a planar algebraic continuation

For either body write its polynomial as \(P\) in this step. Take complex coordinates in the plane through \(c\) with axes \(n,v\),
\[
          a=(Z-c)\cdot(n+i v),\qquad b=(Z-c)\cdot(n-i v),\qquad
          Z=c+\tfrac12(a\bar m+b m).
\]
The exterior used in Proposition 387 here is precisely \(\min(|a|,|b|)>R\), since the squared minimum in its formula equals \(\min(|a|^2,|b|^2)\). For real plane points \(b=\bar a\). Denote the open real plane section of the solid by \(\Omega\) in the \(a\)-plane. We claim
\[
    a\in\Omega,\quad P(Z,1)=0\quad\Longrightarrow\quad |a|\ne|b|.       \tag{4}
\]
Indeed when the moduli are equal and nonzero \(Z-c\) is a complex scalar times a real vector in the plane. By (2) the point would be real, hence \(b=\bar a\) and that interior point would lie on \(P=0\). The zero-modulus case is also impossible.

The ray from \(c\) along \(n\) hits the boundary at \(a=b=h>R\) since \(y\) is in the open solid. The polynomial has a simple root in \(b\) there. In fact the real outward normal has strictly positive dot product with \(n\), by the supporting plane of the convex solid and the interior position of \(c\). If \(g=P_X(c+hn,1)\cdot m\), then \(\Re g\ne0\) and
\[
                        b'(h)=-\bar g/g,\qquad \Re b'(h)<1.
\]
Thus just to the left of \(h\) on the real \(a\)-axis the root has \(|b|>|a|\). The physical wall gives zero trace on its complex surface germ at the starting point. Indeed that point is reachable from infinity outside the radius-\(R\) ball in the true fluid up to the wall by the same ray. The local analytic Dirichlet continuation therefore agrees with the ball determination by the identity theorem, and the real analytic patch is maximally totally real in the surface.

Continue this root, starting just below \(h\), along a path arbitrarily close to the interval down to \(R\), with \(a\in\Omega,\ |a|>R\) and ending in a straight real approach \(a\downarrow R\). This is possible as follows. The planar polynomial in \(b\) has constant nonzero leading coefficient \(2^{-r}P(m,0)\) for degree \(r\). Its factor containing the simple starting root occurs once, and one need avoid only finitely many base points from its discriminant and its intersections with other factors. One may take the factor monic since the whole polynomial has constant leading coefficient. The open segment \(R<a<h\) is inside \(\Omega\), so finite detours are available. A possible exceptional point at \(R\) is approached without crossing it. By (4) the root always has \(|b|>|a|\). Thus the path stays on the lifted exterior, and the full two-complex-dimensional zero trace propagates on the smooth surface germs, by using successive implicit charts with nonzero \(b\) derivative. Only the determination reached along this path is asserted to vanish.

At \(a=R\) the root has a finite limit \(b_0\), by boundedness and the finite limiting root set (the cluster set of a continuous bounded branch at the end of an interval is connected). Here \(R\in\Omega\), so (4) gives \(|b_0|>R\). We have reached (3). If the line intersection were transverse the implicit graph, now also with the third coordinate free, would give a holomorphic zero trace on the exterior side. More explicitly, in the centered-at-\(y\) coordinates of Proposition 387 the side (386.1) for a sufficiently large constant lies in this exterior uniformly near \(b_0\). The connected side of the graph contains the terminating real approach in its base. The continued zero holds there by holomorphic identity, and is a trace of exactly the prohibited kind. This proves tangency. The argument works simultaneously for both bodies, possibly with different \(b_0\)'s and sheet determinations.

By Proposition 389 the reached tangency belongs to a family \(C(s),m(s)\) with \(m\cdot C'=0,\ C'\notin\mathbb C m\) and \(C(s)\) on the surface. Since the tangent plane at the point contains the independent vectors \(m,C'\), it is precisely \(m^\perp\) in spatial tangent coordinates. Thus its projective tangent covector is
\[
                       [m:-m\cdot y].                                \tag{5}
\]
In particular **the entire tangent plane**, including its offset, agrees for the two bodies whatever the two values of \(\lambda\).

### The common plane curve

For either polynomial write \(S_P\) for its projective surface, \(C_P\) for the locus in (1) even when not assumed smooth, and
\[
                 g_P=[P_X:P_T]\colon S_P\longrightarrow(\mathbb P^3)^*
\]
for its Gauss map. It has no base points. On \(C_P\) the spatial part \(P_X\) is nowhere zero, by Euler's identity at finite points and smoothness of the top plane curve at infinity. Also \(C_P\) is a projective curve, since the second equation is nonzero at the real wall and the surface is irreducible. For \(A\) the curve is irreducible. Indeed a smooth projective complete intersection curve is connected. Here the usual Koszul resolution
\[
  0\to\mathcal O(-r-2r+2)\to\mathcal O(-r)\oplus\mathcal O(-2r+2)
       \to\mathcal I_{C_P}\to0
\]
and vanishing of the intermediate cohomologies of line bundles on \(\mathbb P^3\) give \(H^0(C_P,\mathcal O)=\mathbb C\), whence connectedness, and smooth components would be disjoint. For the vanishing see https://stacks.math.columbia.edu/tag/01XS . Its degree is \(2r(r-1)\) by Bézout.

There are infinitely many common values (5) with infinitely many directions. Projective images are closed, so there are irreducible curve components on the two sides with a common image curve \(L\) under the respective Gauss maps, on which the spatial direction is nonconstant. Indeed distinct irreducible projective curves intersect in only finitely many points, and there are only finitely many components. Use the reduced curves for this step. The component on side \(A\) is all of \(C_P\) there.

Take a smooth connected projective curve \(H\) mapping finitely and surjectively onto both chosen components with the same plane map. For instance normalize a component dominating \(L\) of their fiber product over \(L\). Nonconstant maps of projective integral curves are finite, and a dominating component exists by surjectivity and finiteness of the number of components. Denote the two point maps by \([X_i:T_i]\) on \(H\), and their common tangent plane by \([m:p]\), with direction map \([m]\) to the spatial conic. The \(X_i,T_i\) are the coordinate sections of the respective pulled-back hyperplane bundles. The following calculation uses holomorphic local lifts with one nonzero component of \(m\) normalized to one.

### Recovering the points from the tangent planes

With prime denoting a local derivative on \(H\), incidence and tangency give
\[
                  m\cdot X_i+p T_i=0,\qquad
                  m'\cdot X_i+p' T_i=0.                              \tag{6}
\]
The second identity follows by differentiation since the point derivative lies in the projective tangent plane. Write \(\alpha\) for the minimum order of the entries of \(m'\) in this normalization at the point of \(H\). It is finite by nonconstancy. The leading derivative vector \(e\) is perpendicular to \(m\), by \(m^2=0\), and independent of \(m\) since the normalized entry has zero derivative. Hence the orthogonal complement of \(m,e\) is exactly \(\mathbb C m\).

Neither \(T_i\) vanishes identically. Indeed at an infinity point \(X_i\) cannot be proportional to \(m\), since that would put \(X_i\) on the isotropic conic with the same tangent as the corresponding top form, contrary to transversality. If the component were entirely at infinity (6) at an ordinary point would force that proportionality. At a zero of \(T_i\) the first identity in (6) gives \(m\cdot X_i=0\), so \(e\cdot X_i\ne0\). Therefore \(\operatorname{ord}(m'\cdot X_i)=\alpha\) there. At every finite point the second identity gives \(\operatorname{ord}p'\ge\alpha\). Consequently
\[
           \operatorname{ord} T_i=\max(0,\alpha-\operatorname{ord}p') .      \tag{7}
\]
Use order \(+\infty\) for an identically zero derivative. This formula compares the two point maps using the same local lifts of the plane and works also at ramification points of either map. Let \(D_\infty\) denote the common effective divisor of the two \(T_i\)'s and \(h=\deg D_\infty>0\), positive by nonconstancy of the point maps and projectivity.

Let \(M\) be the hyperplane bundle pulled back by the common direction map \([m]\) into \(\mathbb P^2\). For each side of degree \(r_i\) the spatial partial derivatives of degree \(r_i-1\) define this map without a base point on the corresponding component. Therefore
\[
                       \deg M=(r_i-1)h .                              \tag{8}
\]
In particular the two degrees are equal, hence both are \(r\ge3\).

The difference \(X_1/T_1-X_2/T_2\) has poles bounded by \(D_\infty\). It is perpendicular to \(m,m'\) by (6) at generic points, so is a vector along the null direction \(m\). Thus it is a holomorphic section of \(M^{-1}\otimes\mathcal O(D_\infty)\): the tautological direction line is \(M^{-1}\) in the trivial rank-three bundle, and the containment extends after pole removal by closedness. The degree of that bundle is \((2-r)h<0\), so the section is zero. This proves equality of the point maps, without assuming an injective Gauss map.

The polynomial of \(B\) now vanishes on the whole curve \(C_P\) of \(A\). Two distinct irreducible degree \(r\) surfaces could not contain this irreducible curve of degree \(2r(r-1)>r^2\), by Bézout. Thus the polynomials are proportional. The real components have common interior and must coincide.

### Nonempty families

For clarity we verify genericity of the complex conditions. In the space of homogeneous forms of degree \(r\ge3\), singular projective surfaces, singular top plane curves and failures of transversality to the fixed smooth conic at infinity are avoided on a nonempty Zariski open set. At a fixed projective point the value and the three first derivatives in a chart impose four independent linear conditions for singularity. For the top form this count is three on a plane. For nontransversality, value and derivative along the conic impose two conditions at a point of the one-dimensional conic. These counts suffice by incidence dimension and projectivity.

For (1) at a fixed affine point the value is zero and the nonzero spatial gradient is null, two conditions on the first jet. With this fixed gradient \(N\), failure of independence requires the spatial Hessian times \(N\) to be proportional to \(N\), two more independent conditions since symmetric matrices applied to a fixed nonzero vector span the vector space. The affine two-jet is free, giving total codimension four over a three-dimensional base. At infinity write \(P_0(X)=P(X,0)\). At a point with \(P_0=0\) and nonzero null gradient \(N\), transversality already ensures \(N\notin\mathbb C X\). The value-zero and null-gradient constraints impose at least two conditions. In fact after fixing value zero the gradient ranges over \(X^\perp\), whose quadratic form is not identically zero. The vector \(N\) gives a nonzero projective tangent to the top curve because \(N^2=0\). Failure of rank two for the two full equations requires
\[
                         N^t P_0''(X)N=0 .
\]
This is another independent condition by varying the second jet in the indicated nonzero projective direction with the first jet fixed. Thus there are at least three conditions over a plane. The bad incidences have smaller dimension than the parameter space, so their algebraic closures can be avoided. All these tests are defined over the reals.

Finally take a product of the homogeneous quadrics \(R_j^2 T^2-X^2\) for distinct positive radii, times \(T\) if the prescribed degree is odd. It is hyperbolic with respect to \((0,1)\). For each real unit \(w\) the polynomial in \(t\) at \((w,t)\) has all roots simple, real and uniformly separated, including the extra root zero in odd degree. This persists under small real coefficient perturbations by compactness and preserves hyperbolicity by shifting and scaling. The innermost wall persists as a smooth radial graph enclosing a bounded component at the origin, by the simple radial root and uniform nonvanishing inside away from that wall. This gives original solids, and the complex open conditions hold for a dense open subset of this real neighborhood since a proper algebraic subset has empty real interior. This finishes the proof.

### Included proofs of the exterior continuation and incidence results

The following proof components retain their local notation and numbering. The minimum-distance symbol in the exterior argument is unrelated to the later projective direction coordinate.



# Proposition 386. One holomorphic trace across a complex null ruling suffices for ambient continuation

## statement

In complex Cartesian coordinates \(a=x_1+i x_2,\ b=x_1-i x_2,\ z=x_3\) allow arbitrary translations. Suppose \(U\) satisfies
\[
                      4U_{ab}+U_{zz}+k^2U=0
\]
holomorphically near \(a=z=0,\ b=b_0\) on the side
\[
                  \Re a>C\big((\Im a)^2+|z|^2\big),                  \tag{386.1}
\]
with a fixed open \(b\)-disk and fixed small coordinate bounds. There are **no bounds** assumed towards the edge. If \(\beta(a,z)\) and \(f(a,z)\) are holomorphic germs at zero with \(\beta(0,0)=b_0\) and
\[
                    U(a,\beta(a,z),z)=f(a,z)
\]
on the indicated side, then \(U\) extends holomorphically across \((0,b_0,0)\). In particular the trace can be identically zero. Neither a transverse conormal derivative of \(U\) nor a second independent zero is required. The transversality here is of the prescribed analytic graph to the null line.

## proof

Write \(\xi=b-\beta(a,z)\), \(W(a,\xi,z)=U(a,\xi+\beta(a,z),z)\), \(v=W_\xi\). Write \(I v=\int_0^\xi v(a,\eta,z)\,d\eta\), so \(W=f+I v\). The equation becomes
\[
 v_a=(\beta_a-\beta_z^2/4)v_\xi
       +\tfrac12\beta_z v_z+\tfrac14\beta_{zz}v
       -\tfrac14(\partial_z^2+k^2)I v
       -\tfrac14(f_{zz}+k^2 f).                                    \tag{386.2}
\]
This is an evolution in \(a\) with all coefficients analytic on a fixed polydisk, including the prescribed term.

Center at \(a=\delta>0\), sufficiently small, and put \(t=a-\delta\). There is a fixed \(c>0\) such that the initial data \(v(\delta,\xi,z)\) are holomorphic on \(|\xi|,|z|\le2r,\ r=c\sqrt\delta\), by (386.1). Their bounds may depend arbitrarily on \(\delta\). We show the time radius of the Taylor solution is at least \(r/K\) at \(\xi=z=0\) with a fixed \(K\).

Use coefficientwise majorants, replacing each coefficient by its modulus. With \(s=\xi+z\), the initial data are majorized by \(M/(1-s/r)\) for some \(M=M(\delta)\ge1\) by Cauchy estimates. For a positive-coefficient series \(V(t,s)\) majorizing \(v\), the two first derivatives in \(\xi,z\) are majorized by \(V_s\). Crucially, \(I\partial_z^2 v\) is majorized by \(V_s\) as well, since
\[
          \int_0^\xi V_{ss}(t,\eta+z)\,d\eta
                           =V_s(t,\xi+z)-V_s(t,z).
\]
The series \(I V\) is bounded coefficientwise by \(sV\). Thus a majorant for the right side of (386.2) is
\[
                \frac{C_1}{1-(t+s)/r_0}(1+V+V_s)
\]
for fixed \(C_1,r_0>0\), by shrinking the fixed coefficient polydisk and enlarging \(C_1\) for the factor \(s\).

Take \(V=M/(1-(K t+s)/r)\) with \(K\ge1\) and \(r<\min(1,r_0/2)\). Then \(1,V\) are each bounded coefficientwise by \(V_s\). Multiplying \(V_s\) by the displayed geometric factor without \(C_1\) costs a factor at most two: replace \(t+s\) by \(K t+s\) and use \(\sum_{j\ge0}(r/r_0)^j\le2\) in the single variable. Choosing \(K\ge6 C_1\) gives \(V_t=K V_s\) dominating the full right side. Induction on the powers of \(t\) in (386.2) proves convergence for \(K|t|+|\xi|+|z|<r\). This radius does not depend on \(M\).

The convergent Taylor solution is the old one near the initial point by the differential recurrence. For small \(\delta\), \(K\delta<r/2\). The new region contains the endpoint and a neighborhood, and agrees with the old solution along the intervening positive real \(a\)-segment. In the shifted coordinates the overlap with (386.1) in sufficiently small coordinate bounds is connected, by convexity after using a uniform small \(\xi\)-disk. Recover \(W=f+Iv\) and undo the change. This proves the assertion.

# Proposition 387. Exact recovery of real continuation from traces on the complex rulings of a sphere

## statement

Let \(s\) be an outgoing Helmholtz germ at infinity, continued as a single-valued solution on \(|x-c|>R\), \(R>0\). One can add any entire Helmholtz field, in particular the prescribed plane, and denote the result by \(U\). Fix \(y=c+Rn\), \(n\) real unit. For \(v\) any real unit vector perpendicular to \(n\), consider the full portion of a complex line
\[
                  Z=y+\tfrac b2(n+i v),\qquad |R+b|>R.                \tag{387.1}
\]
Write \(a=(Z-y)\cdot(n+i v),\ b=(Z-y)\cdot(n-i v)\), and \(z\) for the third orthogonal coordinate relative to \(y\). The two determinations on the adjoining outside are marked by \(\rho^2=(Z-c)^2\), as specified in the proof.

The following are equivalent.

1. \(U\) continues analytically as a real-space Helmholtz solution through \(y\).
2. For each \(v\), at some point of (387.1) on at least one determination, there is a graph \(b=\beta(a,z)\) holomorphic across \((a,z)=(0,0)\) on which the trace of \(U\) from the adjoining outside is holomorphic through zero.
3. \(U\) on **both** determinations continues as an ambient holomorphic field through **every** point of (387.1), for every \(v\).

Thus at a real obstruction there is a direction \(v\) where even one analytic Dirichlet trace transverse to this line, anywhere on its entire indicated part, is impossible.

## proof

Translate to \(c=0\). Let \(m(Z)\) be the minimum distance to the origin on the real characteristic circle
\(\{x\in\mathbb R^3:(Z-x)^2=0\}\), using the singleton for real \(Z\). Direct minimization in the plane perpendicular to \(\Im Z\) gives
\[
           m(Z)^2=|Z|^2-\sqrt{|Z|^4-|Z^2|^2}.
\]
For \(m(Z)>R\) use any concentric sphere of radius \(R'\) strictly between these numbers to represent the outgoing part by the real exterior Green formula. Each kernel distance root is specified by its value \(\rho\) at the origin and continuation in the whole real ball of radius \(R'\), which is simply connected and free of zeros. This gives a holomorphic germ in \(Z\) because the ball is compact, and the integral is independent of the chosen intermediate sphere by Green's identity in the intervening annulus. At a real exterior point the positive choice gives the original \(U\). No growth or boundary values at the radius \(R\) are needed.

On \(z=0\), \(m=\min(|R+a|,|R+b|)\). Along any compact path of (387.1), the smaller value at \(a=0\) is strictly separated. The formula for \(m^2\) then gives \(m\ge |R+a|-C_0|z|^2\) nearby, since the two squared quantities in it have no linear term in the third coordinate. This gives a common neighborhood of the form (386.1) for the exterior determinations. Proposition 386 gives local ambient continuation at the point supplied in condition 2.

We give the propagation along (387.1) explicitly, following the characteristic integration argument in the earlier native record 39-postcut. On a compact lifted path of \(b\)'s there is a fixed disk size in \(b\) and \(h>0\) such that the old fields at \(a=\delta>0\) are holomorphic in those disks for \(|z|\le2h\sqrt\delta\) for all sufficiently small \(\delta\). If continuation is known at \(b_0\), choose \(\delta\) so small that the data there extend to \(|a-\delta|\le2\delta,\ |z|\le 2h\sqrt\delta\). Write
\[
 G=U(\delta,b,z)+U(a,b_0,z)-U(\delta,b_0,z),\qquad
 {\cal T}=-(\partial_z^2+k^2)/4 .
\]
With \(I_a,I_b\) integrations from \(\delta,b_0\), respectively, the series
\[
               \sum_{j\ge0}{\cal T}^j I_a^j I_b^j G
\]
solves the equation with these data. In fact, for \(r=h\sqrt\delta\) and \(|z|\le r\), Cauchy estimates for \({\cal T}^j\) on the \(2r\)-disk cost at most
\(4^{-j}(2j)!\, r^{-2j}(1+k^2r^2)^j\).
Integration contributes \((|a-\delta||b-b_0|)^j/(j!)^2\). Hence the series converges on \(|a-\delta|<2\delta\) for a fixed sufficiently small step in \(b\) independent of \(\delta\). Uniqueness by the integrated Taylor recurrence gives agreement near the initial data and then on the old side. A finite chain of these steps, allowing smaller \(\delta\) at each one, transports continuation along the path. The lifted \(b\)-region is connected: \(\rho^2=R(R+b)\) and \(|\rho|>R\) parametrize it. Thus continuation at one point on one determination suffices for this \(v\) on both determinations.

If condition 1 holds, all directions have ambient continuation near \(b=0\) at small positive \(b\) on the original determination by complexification at \(y\), with agreement from the outside by identity. This gives condition 2, and the preceding argument proves 2 implies 3.

To prove the converse use coordinates \((x_1,x')\) along and perpendicular to \(n\), with \(y=(R,0)\). Fix \(\lambda>0\). For \(|\omega'|\le1\), the complex points
\[
                      (R+\lambda,i\lambda\omega')
\]
have \(m=R+\lambda-\lambda|\omega'|\). The interior of the disk is on the known exterior determination and the rim is covered by condition 3 with \(b=2\lambda\). The extension germs agree with the disk from that side. They give uniform neighborhoods of evaluation for values and first derivatives over the closed disk by compactness. Equivalently one may take finitely many small charts and a partition on the parameter disk, choosing the branches reached from the interior. At every chart the determination agrees for a sufficiently small positive outward displacement of the disk.

For real \(x=(x_1,x')\) close to \(y\) with \(x_1>R\), consider in three real auxiliary variables \(p=(p',p_3)\) the wave
\[
               W(t,p)=e^{ikp_3}U(x_1+\lambda-t,x'+i p').
\]
It satisfies \(W_{tt}=\Delta_p W\) on the backward cone of \((\lambda,0)\) from \(t=0\), since \(|p'|\le\lambda-t\) there and every corresponding characteristic circle has first coordinate at least \(x_1\). The determination is obtained by increasing the imaginary part continuously from zero. If \({\rm Av}\) denotes normalized sphere average, the spherical mean formula gives
\[
 \begin{split}
 U(x)={\rm Av}_{|\omega|=1}\, e^{ik\lambda\omega_3}
 \big[&(1+ik\lambda\omega_3)U
            +i\lambda\omega'\cdot\nabla' U-\lambda\partial_1 U\big]
                      (x_1+\lambda,x'+i\lambda\omega').             \tag{387.2}
 \end{split}
\]
Indeed the radius times the spherical average solves the one-dimensional wave equation by the divergence theorem and has odd extension in radius. The one-dimensional formula differentiated at radius zero gives the average of \(W(0,\lambda\omega)+\lambda\omega\cdot\nabla_pW(0,\lambda\omega)+\lambda W_t(0,\lambda\omega)\), as displayed. The right side is holomorphic in \(x\) near \(y\) by the uniform neighborhoods just established, and equals the real field on an exterior open set. This proves 1.

# Proposition 388. A data-determined family of forbidden traces for all original realizers, with a converse test

## statement

For the one prescribed FF4 let \(\mathcal R(c)\) be the infimum over \(r>0\) such that the measured outgoing germ has a single-valued Helmholtz continuation on the entire real exterior of \(\bar B(c,r)\). The following assertions hold without compact-source assumptions beyond the original experiment.

* The infimum gives a solution on the strict exterior of the limiting ball. The function is 1-Lipschitz, positive except possibly at one center, and
\[
           \mathcal R(c)\le\max_{x\in\partial D}|x-c|
\]
for every realizer \(D\). If \(\mathcal R(c)>0\), the sphere has at least one real failure of continuation.
* At **each** such real failure \(y=c+\mathcal R(c)n\), the entire lifted portion (387.1) for some \(v\) admits no single holomorphic transverse trace of the measured total. For the reflected conjugate the conclusion holds with \(-v\). This excludes a transverse analytic extension of any zero sheet along which the measured total on the specified side vanishes. It also excludes traces of nonzero holomorphic functions. Conversely if at each point on the sphere and for every \(v\) any one such trace is available, the measured field continues to an exterior with strictly smaller radius.
* For almost every center there is exactly one real failure \(y\), and its location is given by
\[
                    y=c-\mathcal R(c)\nabla\mathcal R(c).
\]
In fact this formula holds at every point of differentiability with \(\mathcal R(c)>0\).

Only equations on the actual exterior determination or its specified continuation are being tested. At a real point outside the ball, a realizer gives this determination whenever the point is accessible from infinity through its own fluid outside that ball. No access is inferred in a hidden joint component.

## proof

The outgoing germ is fixed by the FF4 by Rellich. Solutions on concentric strict exteriors agree by continuation on their overlap. This glues them on the strict exterior of the limiting ball. Enclosing a realizing body gives the upper bound. Ball inclusion gives \(\mathcal R(c')\le\mathcal R(c)+|c'-c|\), and then the Lipschitz assertion by symmetry.

In fact the intersection of the exteriors of any two closed balls in three dimensions is connected. From any of its points take a ray perpendicular to both center displacements, increasing both squared distances, to join a large exterior. Thus the two measured solutions for these balls agree everywhere in the intersection. The same argument holds for radius zero. If two distinct centers have radius zero, the solutions on the respective punctured spaces glue to a global outgoing solution. The latter vanishes by whole-space uniqueness, impossible since the original incident wave is nowhere zero on the nonempty hard wall.

If the sphere of positive limiting radius admitted real continuation at all points, compactness would give a full collar of continuation. To see the gluing explicitly, take small real balls at the spherical points, retaining on each the exterior germ. By a finite subcover and shrinking, there is a uniform radius \(r_0>0\) for which every point on the sphere has a continuation in a ball of radius \(4r_0\) centered there, agreeing with the germ on nearby points immediately outside. Such agreement holds on the entire exterior part of this small ball by connectivity. When balls of radius \(r_0\) overlap the larger balls have a connected convex intersection containing an exterior open set near one center, so their solutions agree. The resulting collar contradicts minimality. Apply Proposition 387 to each failure, adding the prescribed plane, which is entire, and conjugate the coordinates for the other sign. The collar argument gives the converse as well.

Finally, fix a real failure \(y\). Every closed limiting ball at another center \(c'\) contains \(y\), since otherwise agreement on the joint ball exterior supplies continuation through \(y\). Hence \(\mathcal R(c')\ge |c'-y|\), with equality at \(c\). At a differentiability point the two gradients there are identical, giving the formula. The almost-everywhere assertion follows from the almost-everywhere differentiability of Lipschitz functions on Euclidean space.


# Proposition 389. Tangencies that can persist as the center varies

## statement

Take any **countable** family of reduced complex analytic surface charts \(S\) in three-space with no identically characteristic component. Thus on each component some regular point has a conormal with nonzero bilinear square. Use the real failures of Proposition 388, for the actual one-column data. For almost every center \(c\) with \(R=\mathcal R(c)>0\), simultaneously for every failure \(y=c+Rn\), every \(v\perp n\) real unit, and every
\[
            Z=y+\lambda m\in S,\qquad m=n+i v,\qquad |R+2\lambda|>R,
                                                                        \tag{389.1}
\]
the line meets \(S\) properly at \(Z\). Moreover either it meets the regular locus transversely, or the marked point and line are in a holomorphic family
\[
               Z=C(s),\qquad [m]=[m(s)],\quad m(s)^2=0,\qquad
      m(s)\cdot C'(s)=0,\qquad C'(s)\notin\mathbb C m(s).            \tag{389.2}
\]
Here \(C(s)\in S\) throughout and \(s\) is one complex parameter. Within the latter families any locally discrete exceptional parameters can be discarded, for any countable collection of such exceptional sets specified on a countable chart cover. The family of tangencies in (389.2) can be taken from countably many charts depending only on the given surfaces.

In particular the assertion controls the direction of Proposition 388 even if that direction is the only one at a real failure. It does not assert that the unknown wall has an analytic continuation to the point in (389.1).

## proof

Let \(K\) be the intersection of the closed limiting balls at all centers. Each real failure belongs to \(K\) by Proposition 388. For a fixed normal \(n\) there is only one possible contact \(y=Y(n)\) since the ball of radius \(R\) gives
\[
                n\cdot(x-y)\le -|x-y|^2/(2R),\qquad x\in K .        \tag{389.3}
\]
For a positive integer \(M\) restrict first to normals with such contact for \(R\le M\). One may enlarge their set to the compact set of normals with a point \(Y(n)\in K\) satisfying (389.3) with \(M\) in place of \(R\). Interchanging two such points gives
\[
 (n'-n)\cdot (Y(n')-Y(n))\ge |Y(n')-Y(n)|^2/M .
\]
In particular \(Y\) is Lipschitz there. Work in sphere charts, extending Lipschitzly in the chart, for instance by extending each scalar coordinate by the infimum of its Lipschitz cones. At almost every normal in this set we have a density point and a derivative \(D\) of the extension, by Lebesgue differentiation and the differentiability theorem for Lipschitz maps. For **each actual** \(R\) at such a normal,
\[
          D u\perp n,\qquad u\cdot D u\ \ge\ |D u|^2/R
                                   \quad(u\perp n).                \tag{389.4}
\]
For the second inequality it is useful to make the density-point choices simultaneously for the compact sets just defined with **all positive rational bounds** in place of \(M\), using the same extension on the subsets with smaller bound. Approach every tangent direction within each such subset containing \(n\), apply the last two-point estimate there, then decrease the rational bound to \(R\). Use the next larger integer for the initial extension if necessary. The first assertion follows also from (389.3) in the two directions, which bound the normal displacement by \(O(|n-n'|^2)\). A null set of normals loses only a null set of centers by the Lipschitz formula \(c=Y(n)-Rn\) on bounded radii times these charts. Thus we can work with normals.

The complex manifold of affine null lines has dimension three: locally choose a projective null direction and a position modulo that direction. Consider first any incidence chart of pairs \((Z,[m])\) whose map to this line space has constant rank and locally a smooth complex image \(J\). Suppose at an incidence there is a complex covector, written as a vector \(N\) by the bilinear dot product, annihilating the \(Z\)-derivatives of the chart and \(m\), with
\[
                N=A m+B e,\qquad e=n\times v,\qquad B\ne0.
\]
For a line based at \(y\) the functional on its variation given by \(N\cdot(\delta y+\lambda\delta m)\) annihilates \(T J\). Indeed the additional displacement from varying the line parameter is a multiple of \(m\), killed by \(N\). This expression is well defined at the indicated line in any local choice of representative and base point. A complex linear combination of local defining functions of \(J\) has this differential there.

Vary \(n,v\) by
\[
       \delta n=\alpha v+\beta e,\quad
       \delta v=-\alpha n+\gamma e,\quad
       \delta m=-i\alpha m+(\beta+i\gamma)e .
\]
The rotation \(\gamma\) is free at fixed \(n\). If \(D\delta n=P v+Q e\), the differential in question becomes
\[
                     iA P+B\big(Q+\lambda(\beta+i\gamma)\big).      \tag{389.5}
\]
It has real rank two. One may choose \(\beta=1\) and \(P=0\) by varying \(\alpha\). If the coefficient of \(\alpha\) in \(P\) is zero, (389.4) first gives \(Dv=0\) and then \(v\cdot De=0\) by considering \(v+t e\) for both signs of small \(t\), so the choice still exists. With \(P=0,\ \beta=1\) we have \(0\le Q\le R\) by (389.4). Now \(Q+\lambda\) and \(i\lambda\) are real independent, because
\(1+Q\Re(1/\lambda)>0\) by (389.1).

For precision on the projection in \(v\), take countable local defining systems for the images \(J\). Some scalar equation in a system has real rank two after this pullback, with nonzero derivative in the circle variable, by (389.5) and complex linearity. Indeed if each individual complex coordinate equation does not have that rank, use a countable dense set of complex linear combinations, since both rank conditions are open on the differential. Eliminate the circle variable by one real component using the smooth implicit function theorem with \(y,n\) treated independently. After substituting \(y=Y(n)\), the remaining real component is Lipschitz with nonzero differential at the point under consideration. Its zero set at such points has area zero by the density theorem: a differentiable function with nonzero derivative cannot vanish on a set of density one there. All local implicit charts can be chosen in a countable cover, so these incidences cost only a null set of normals. This argument eliminates an existentially chosen \(v\), not just almost every \(v\).

Here is the enumeration of the required incidence charts. On the regular noncharacteristic part of \(S\) a tangent null direction has the preceding \(B\ne0\) with \(N\) the conormal. The singular locus together with the regular characteristic locus is contained in an analytic set of complex dimension at most one by reducedness and the noncharacteristic hypothesis. Use its smooth curve pieces and points. At a point stratum choose \(N=e\). For a curve with tangent \(T\), if \(T\cdot m\ne0\), take \(N=e-(e\cdot T)m/(m\cdot T)\). If \(T\) is parallel to \(m\), take \(N=e\), working on the incidence chart over this curve. The only cases left have \(T\cdot m=0,\ T\notin\mathbb C m\). Then \(T\) is non-null since the radical of \(m^\perp\) is \(\mathbb C m\) and the quotient is one-dimensional nondegenerate. There are just two local holomorphic choices of projective null direction perpendicular to \(T\), giving (389.2).

The chart operations above require only countably many smooth pieces of analytic sets, each with constant rank for the indicated maps. For example one can first separate the regular part and its lower dimensional singular set, then on each smooth piece take the maximal-rank open sets for the line map and repeat on the lower dimensional locus of vanishing minors, working locally on irreducible components. Local finiteness of components and second countability give countable covers. In the curve case the map can first be taken on the whole product of the curve and the directions, since only annihilation of its position derivatives is needed when such an \(N\) exists.

A line locally contained in the surface and having any regular noncharacteristic point in the indicated open portion has already been excluded by tangency there. A line locally contained entirely in the exceptional analytic curve set is one of countably many lines, by its curve components. Each fixed projective null direction allows \(n\) only on one real great circle, the real plane of its real and imaginary parts. Thus these lines, and likewise locally discrete special parameters in the countably many remaining families, are removed at null cost. This proves the assertions.



# Proposition 390. Finite branching of the actual field at a persistent analytic contact

## statement

Use the family (389.2) near a contact (389.1), moving its parameter origin to that contact. Outside locally discrete parameter exceptions, suppose \(U\) of Proposition 387 on one exterior determination vanishes on a local branch of \(S\) reaching the line contact. More precisely, use the side (386.1) in the coordinates below and require vanishing on one of the root graphs there, or on a nonempty open part of that graph. No regularity of \(U\) is required at the contact. Then \(U\) continues to the contact as a holomorphic function on a finite branched cover with branch surface the characteristic ruled surface of (389.2). If the trace vanishes on **all** local determinations of this same root, the ambient field extends holomorphically without branching. Consequently the latter case is impossible on a singular line of Proposition 388.

## proof

Write \(m_0=n+i v\), take \(p=\overline{m_0}/4\), and use the local holomorphic representative \(m(s)\) with \(2m(s)\cdot p=1\). Use coordinates
\[
            \Psi(a,b,s)=C(s)+b m(s)+a p .
\]
Then \(\Psi(0,0,0)=Z\). Choose a local holomorphic \(E(s)\) perpendicular to \(m(s),p\), with \(E^2=1\). By (389.2),
\[
              C'(s)+b m'(s)=\kappa(s)m(s)+\eta(b,s) E(s),
                   \qquad \eta(0,0)\ne0 .
\]
Indeed \(m'\) is perpendicular to both \(m,p\). This proves local invertibility. The function \(m(Z)\) denoting minimum distance in Proposition 387, here calculated about \(c\), has differential \(\Re(m_0\cdot dZ)\) at each point of the nearby original line, by the strict gap \(|R+2\lambda|>R\). Thus on \(a=s=0\) the differential in these new coordinates is \(\Re(da)/2\), with zero transverse \(s\)-term, uniformly on a small \(b\)-disk. Taylor expansion gives a side (386.1) with \(s\) replacing \(z\).

The metric in these coordinates is
\[
                 da\,db+\kappa\,da\,ds+\eta^2 ds^2 .
\]
In the Laplacian the terms with an \(a\)-derivative are exactly \(4\partial_a\partial_b+2\eta_b\partial_a/\eta\), by inversion of the metric and the volume factor proportional to \(\eta\). Thus
\[
        Y=\sqrt{\eta}\,(U\circ\Psi),\qquad
        4Y_{ab}={\cal D}(b,s,\partial_b,\partial_s)Y                 \tag{390.1}
\]
with a linear differential operator of order at most two, with holomorphic coefficients. This conjugation removes the first \(a\)-derivative and requires only a fixed local square root.

The line intersection is isolated by Proposition 389. Use a monic Weierstrass polynomial in \(b\) for the reduced surface. Its discriminant is not identically zero by reducedness in characteristic zero. Locally factor it as \(a^j D_0(a,s)\) with \(D_0(0,s)\) not identically zero. At parameters with \(D_0(0,s)\ne0\), shrinking about that contact gives simple roots off \(a=0\). One may apply the argument on countably many charts along the family, separating the cluster at \(b=0\) if necessary. The discarded parameters are locally discrete in each such chart. On a cover \(a=t^q\) all these roots are holomorphic \(b=\beta(t,s)\): continuation off \(a=0\) only permutes finitely many roots around the puncture, and boundedness gives removal at \(t=0\) by the Laurent expansion in \(t\). Take a root carrying the assumed vanishing, with the determination chosen for \(t>0\) at small real positive \(a\). The old side can be chosen connected and simply connected, so the graph identity propagates on it.

We prove that \(Y(t^q,b,s)\) is holomorphic through \(t=0\), rather than just a formal solution in fractional powers. Use
\[
   t=\tau T,\qquad s=l\tau^{q/2}S_1,\qquad b=\beta(t,s)+h X ,
\]
where \(\tau,l,h\) are positive. Use \(W\) for the pullback of \(Y\), \(w=W_X\), and \(I_X w=\int_0^X w(T,\xi,S_1)\,d\xi\). The zero trace gives \(W=I_X w\). At \(T=1\) the old solution exists for \(|S_1|,|X|\le 2\) if \(l\) is chosen small for the side inequality, \(h\) small for the \(b\)-disk, then \(\tau\) sufficiently small. It is holomorphic also near these initial data.

After the substitution (390.1) becomes
\[
 w_T=\frac{\tau\beta_t}{h}w_X
      +\frac{q\tau^q T^{q-1} h}{4}
       {\cal D}\left(b,s,h^{-1}\partial_X,
          (l\tau^{q/2})^{-1}\partial_{S_1}
                      -h^{-1}\beta_s\partial_X\right) I_X w .       \tag{390.2}
\]
The differential substitutions include differentiation of coefficients, in particular the term containing \(\beta_{ss}\). All coefficient functions after expanding are holomorphic on \(|T-1|\le 4,\ |X|,|S_1|\le2\), and can be made uniformly as small as desired there. In fact for fixed \(l\) they are bounded by a constant times
\[
              \tau/h+\tau^q/h+\tau^{q/2}/l+h/l^2 .
\]
For the last term choose \(h\) small first, then choose \(\tau\) small. Derivatives of \(\beta\) in its original coordinates are bounded on a fixed smaller bidisk. The only second derivative not canceled by \(I_X\) is \(I_X w_{S_1 S_1}\).

Here is a convergent majorant for this longer time interval. In the variable \(t'=T-1\), use
\[
          V=M_0/(1-H),\qquad H=t'/2+2(X+S_1),
\]
with \(M_0\) chosen for the initial data, of unrestricted size. As in Proposition 386, \(I_X\partial_{S_1}^2 w\) is bounded coefficientwise by \(V_X\) under this majorization. All other terms before coefficient multiplication are bounded by a fixed multiple of \(V_X\), by integration of positive series and \(V_{S_1}=V_X\). Each coefficient with polydisk bound \(\epsilon\) is majorized by
\(\epsilon/(1-t'/4-(X+S_1)/2)\), dominated by \(\epsilon/(1-H/2)\). This last multiplier costs at most \(2\epsilon\) times \(V_X\) on \(V_X\). Since \(V_{t'}=V_X/4\), choosing \(\epsilon\) sufficiently small proves convergence by induction on time powers. In particular the solution crosses \(T=0\) at small \(X,S_1\). Recovering \(W\) by integration gives continuation of the old solution along the positive segment by uniqueness of its Taylor recurrence and then by identity. Undoing the changes yields the asserted holomorphic germ in \(t,b,s\).

Write it as \(\sum_{j\ge0}t^j Y_j(b,s)\). If \(j\) is the least index not divisible by \(q\) with \(Y_j\ne0\), then \(\partial_bY_j=0\) by (390.1) in the variable \(t\), since the right side of \(4Y_{tb}=q t^{q-1}{\cal D}Y\) uses only index \(j-q\). If all conjugate root graphs carry zero trace on the original determination, then
\[
       \frac1q\sum_{\omega^q=1}Y(t^q,\beta(\omega t,s),s)=0
\]
where \(Y(t^q,\cdot,\cdot)\) denotes the same continued germ on the chosen \(t\)-sheet throughout the sum. Terms of index less than \(j\) have only powers divisible by \(q\) after averaging. The coefficient at \(j\) is exactly \(Y_j(s)\), a contradiction. Consequently only integral powers of \(a\) occur and the ambient solution extends. This last step explicitly requires the other root traces on the same field determination.

