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

