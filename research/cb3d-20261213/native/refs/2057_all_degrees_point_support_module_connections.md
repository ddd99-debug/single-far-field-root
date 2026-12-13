# A point convex support and one algebraic wall patch force a ball, in all degrees

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Write \(C_F\) for the convex scattering support, the intersection of the closed convex hulls of the supports of all compactly supported distribution sources whose outgoing Helmholtz waves have this scattered FF4. Work in dimension three. Suppose some relatively open nonempty portion of the wall lies in the regular real locus of an irreducible complex polynomial surface defined over the reals. There is no degree bound.

If the body is not a ball, **each** real centre \(o\) admits a positive radius \(\epsilon(H,o)\) depending on the geometry only, so that no compact distribution supported in \(B(o,\epsilon(H,o))\) can generate the measured scattered pattern, simultaneously for every \(k>0,d\in S^2\). In particular
\[
                         \inf_{k>0,\ d\in S^2}\operatorname{diam} C_F >0 .
\]
If \(C_F\) is a point, the body is the ball centred there. Conversely for a ball the support is its centre. In that case there is uniqueness against **all** original bodies at the one prescribed plane and frequency. No algebraic patch is imposed on a rival of the ball.

These conclusions are conditional on the stated patch or ball hypotheses. This is not general uniqueness.

## Proof

We include the source arguments below as modules with local notation. The only parts used from Modules I and II are their arbitrary-degree necessary tests and from Module III the quadratic-factorial characterization. Statements in the modules about the range of an individual test are local to that test.

Translate to the trial centre, so the incident plane has the constant prefactor \(p_c=e^{ikd\cdot o}\), \(|p_c|=1\). A smaller open patch avoiding the centre remains available. Suppose first that the body is not a ball. Modules I and II supply the leading-form, lower-weight and rational-square tests of Module IV for any degree. Module III supplies its angular type test. By IV, either there is already the asserted geometric forbidden ball, or we have a real lifted equation
\[
           F(z,r)=r^n+\sum r^p B_{ph}(z)=0,\qquad r^2=z\cdot z,
\]
on the positive lift of a patch. Here each \(B_{ph}\) present is a nonzero homogeneous harmonic of degree \(h\), \(m=\max h\ge1\), \(B_{0m}\ne0,\ B_{pm}=0\) for \(p>0\), and \(p+h\ge m,\ p+2h<n\). The factor in IV is prime on the cone. Indeed pullback to the vector pairs takes it to an irreducible polynomial, and its divisor has irreducible image closure. The order is one by the étale cover and the original smooth patch. In particular the lifted surface is reduced and irreducible, and has a regular point on the positive real patch, shrinking the patch if necessary. The lift of the defining polynomial factors into this factor and its distinct sign reversal. Over the regular locus off the branch set they cannot meet since the pulled back equation is regular there.

Use now the positive geometry-only radius of Module VI, including its growth estimate, for this lift. If there is an equivalent source inside this radius, then \(n=2m+1\), and the exterior scattered wave has single-valued continuation across all real points except possibly the centre. If \(m=1\), \(n=3\), the only lower terms possible are \(a r+b' r^2+L\cdot z\) with \(L\ne0\) real. On writing \(z=r\omega,\ e=-L/|L|\), division by \(r>0\) yields
\[
                e\cdot\omega=(r^2+b'r+a)/|L|.
\]
Module V directly excludes sources in a possibly smaller positive ball independent of the experiment.

For \(m\ge2\) check the analytic input to Modules VII and VIII. Take \(\gamma=n=2m+1\). The estimate in VI uses \(\beta=m/(n-2m)=m\), hence has exactly this \(\gamma=1+2\beta\). With \(H_\ell\) the scattered harmonic polynomials, the null disk norm in that proof obeys
\[
                         N_\ell R^\ell\le \exp(C R^\gamma)
\]
for all sufficiently large \(R\). For \(R=\ell^{1/\gamma}\), the reverse estimate on each compact set gives
\[
                 |H_\ell(z)|\le(C_K/\ell^{1/\gamma})^\ell,\qquad z\in K,\quad\ell\ge1 .
\]
Reflection in the real coordinates gives the same estimate with \(K\) replaced by its conjugate. The continuation from the patch in VI gives both actual equations (2) of the directional estimates on **every** punctured point of this lift. Reality of \(F\) and conjugation before evaluation are essential here. The symbols \(H=B_{0m}\) and \(H_\ell^\sigma\) in those estimates refer to different objects. The remaining hypotheses there are exactly the displayed weight and degree conditions. Module VII forces the polar alternative and Module VIII excludes that alternative. This contradiction requires no further decrease of the source radius. Thus for every centre we have the claimed radius, taking the minimum of the finitely many geometric restrictions actually used.

The true boundary layer provides a compact distributional source, so \(C_F\subset\operatorname{conv}\bar H\). The scattered FF4 is nonzero by Rellich and the plane trace. We recall why \(C_F\ne\varnothing\) and every open neighborhood of it admits an equivalent compact source. This is also the convex support property of Kusiak and Sylvester, *The Scattering Support*, Theorem 5, https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf. The two waves of any two compact convex supporting sets agree outside their union. That exterior is connected in three dimensions, since from any exterior point there is a ray avoiding both sets by strict separation from each and choosing a direction perpendicular to both separating normals. Rellich and continuation apply. Thus the waves glue to a Helmholtz wave outside the intersection. A smooth cutoff zero near the intersection and one off a prescribed neighborhood gives the source by application of the Helmholtz operator with the corresponding sign. An empty intersection would give an entire outgoing wave and hence zero pattern. Iterate for finitely many compact convex sets, using arbitrarily small closed convex neighborhoods of intermediate intersections. This suffices because a prescribed open neighborhood of a finite intersection contains the intersections of all sufficiently small closed enlargements of the sets, by compactness. Equivalently at each induction step first shrink the enlargement of the preceding intersection to make its intersection with the last set lie in the desired open set, then use the two-set argument. The finite intersection property inside the first compact set proves nonemptiness and the same compactness reduces any neighborhood of \(C_F\) to the finite case.

Cover \(\operatorname{conv}\bar H\) by finitely many balls of one quarter their forbidden radii. A diameter below the smallest such quarter radius would place \(C_F\) strictly inside a forbidden ball, giving a contradiction. Finally for a ball of radius \(a\) centred at \(o\), the separated series in III continues to every positive real radius (fixed argument Hankel growth cancels one of the two factorials), and cutoff gives sources in every ball about \(o\). Thus \(C_F=\{o\}\). By III any rival must be a ball centred there with radius determined by \(L_o=(ka)^2/4\). This completes the proof.

## Included proofs

Module numbers in this document are separate from equation labels in each proof. The final two modules have identical directional appendices, included once at the end. References to earlier independent checks in the source proofs do not replace arguments.

