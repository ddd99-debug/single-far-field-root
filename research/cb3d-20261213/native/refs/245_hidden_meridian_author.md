# Exclusion of the two smooth crossing housings at every size and incidence

Fix any prescribed \(k>0\), \(d\in S^2\) and the coefficient-one plane \(p=e^{ikd\cdot x}\). For **every** common length scale \(\ell>0\), the two quadratic shears of ellipsoids in resume-hidden-aperture-02.md have different actual sound-soft far fields. Their joint geometry includes an open overlap of the two materials, a transverse exposed circle of angle \(\pi/2\), and a bounded common-fluid pocket. The conclusion here compares the true Dirichlet fields on the full original walls, for arbitrary \(k\ell\). The proof uses only an accessible analytic meridian arc on the upper member, and allows arbitrary continuation inside the hidden pocket.

## A support restriction from one exposed meridian

Let \(A\) be any original smooth body. Let \(n,e\) be perpendicular unit vectors, let \(q\in\partial A\) be a support point with \(\overline A\subset\{x:n\cdot(x-q)\le0\}\), and suppose its true wall contains the two-sided arc
\[
       q+t e+\bigl(H(t^2)-H(0)\bigr)n,\qquad |t|<\epsilon .
\]
Here \(H\) is a real analytic germ at zero that continues as a real analytic function throughout the real interval \((-\infty,0]\). Assume \(T(s)=H(-s^2)-H(0)\) satisfies \(\liminf_{s\to\infty}T(s)/s>1\). Define the closed ray \(R_q=\{q+un:u\ge0\}\), and in the plane through \(q\) perpendicular to \(e\) define the circles
\[
   C_s=\{y: (y-q)\cdot e=0,\quad |y-q-T(s)n|=s\},\qquad s\ge0.
\]
Every compact support \(K\) of a distribution whose outgoing free-space potential supplies the measured scattered far field of \(A\) meets
\[
                      R_q\ \cup\ \bigcup_{s\ge0} C_s.                \tag{1}
\]
In particular (1) holds for the complete wall of any original competitor with the same column, irrespective of its size, shape, topology, or bounded components of the common fluid. No rotation symmetry of \(A\), of the competitor or of the incidence is assumed. In terms of heights, every such support has
\[
             \max_{y\in K} n\cdot(y-q)\ \ge\ \inf_{s\ge0}(T(s)-s).  \tag{2}
\]
The right side is finite and at most zero. The geometric condition in (1) also specifies the vertical plane and the allowed lateral positions, which the height test alone omits.

To prove (1), suppose \(K\) misses this union. The ray has positive clearance to \(K\) by compactness and leads from infinity to the true fluid near \(q\), since its positive part lies strictly above the supporting plane. The outgoing potential of the proposed source agrees with \(s_A\) at infinity by Rellich. Continue it down the open ray and on the connected exterior side of a small smooth-wall chart about \(q\) missing \(K\). Its total field therefore vanishes on the given real arc for sufficiently small \(|t|\), by continuity from that true side. This is also valid for a compact source distribution since its outgoing potential is analytic off \(K\).

Choose the sign of \(e\) so \(d\cdot e\le0\), which leaves the arc and all \(C_s\) unchanged. Complexify the real arc along
\[
                         Z(s)=q+is e+T(s)n,\qquad s\ge0.
\]
At every finite \(s\) its real characteristic circle consists exactly of those \(y\) with \((Z(s)-y)\cdot(Z(s)-y)=0\), where the product is bilinear. These are precisely \(C_s\), including \(\{q\}\) at \(s=0\). The assumed disjointness permits continuation of all kernel square roots along each compact initial segment starting with the ordinary positive real roots. Explicitly, compactness of the segment and \(K\) gives a uniform nonvanishing neighborhood of \(K\) for the squared distances. A finite subdivision in \(s\) transports local holomorphic roots by continuity, smoothly in the real source variable. The analytic zero identity on the real arc thereby continues along \(Z(s)\), by one-variable local complexification of the real analytic parameter \(s\). This uses \(t=is\) near zero. It requires no continuation through a real obstacle wall other than reading the initial zero trace from its exterior.

Write \(Q_y=(Z(s)-y)\cdot(Z(s)-y)\). For all large \(s\), uniformly for real \(y\) near the compact \(K\), \(\Re Q_y\ge cT(s)^2>0\) and \(|\Im Q_y|\le C s\). This follows from
\[
       \Re Q_y=|q+T(s)n-y|^2-s^2,\qquad \Im Q_y=2s(q-y)\cdot e .
\]
Either continuation of the square root has modulus comparable to \(T(s)\) and imaginary part bounded by \(C s/T(s)\). The outgoing kernel \(e^{ik\sqrt{Q_y}}/(4\pi\sqrt{Q_y})\) is therefore \(O(1/T(s))\). Each prescribed finite number of derivatives in real \(y\) obeys the same bound, since first derivatives of the root are \(O(1)\) and its \(j\)th derivatives for \(j\ge2\) are \(O(T(s)^{1-j})\) by differentiating the square of the root. A single compact cutoff about \(K\) suffices: shrink the source neighborhood on the finite initial segment; on the remaining tail the real part estimate is uniform and the prior signs are locally constant relative to the principal square root there. The finite-order seminorm of the compact distribution gives a scattered field tending to zero on this continued arc. However
\[
                     |p(Z(s))|=e^{-ks\,d\cdot e}\ge1 .
\]
This contradicts the continued zero of the total field, proving (1). The real ray and every real circle point meet the height restriction in (2). Every original competitor supplies its smooth single-layer compact wall source from the zero extension of its Dirichlet total field and outgoing uniqueness.

For a local parabolic meridian \(q+t e-a t^2 n\), \(a>0\), the set in (1) has an explicit form. With \(m\) either choice of unit vector perpendicular to \(n,e\), the union of the circles is the whole solid parabola within that vertical plane
\[
           \{q+\xi m+h n:\ h\ge -1/(4a)+a\xi^2\}.
\]
Indeed its circle equation is \(\xi^2+(h-a s^2)^2=s^2\). As a quadratic in \(s^2\) its discriminant is \(1+4ah-4a^2\xi^2\). If this is nonnegative, the roots have nonnegative sum and product and hence offer a nonnegative root. The ray is included. Thus even a single measured parabolic meridian at a supporting point forces every equivalent support to meet a specified two-dimensional set issuing from its focus, without a bound on the other transverse extent of that support.

## The two original crossing obstacles

For the reader, use dimensionless cylindrical coordinates \((r,t)\) about any axis \(n\), with \(t\) longitudinal, and scale all lengths by \(\ell>0\). Let
\[
  A_\pm=\{ r^2+[(t\mp h(r))/c_0]^2<1\},\qquad
  h(r)=a(1-r^2)+b,\quad a=15/4,\ b=9/5,\ c_0=21/4 .
\]
The shears are smooth global diffeomorphisms of ordinary solid ellipsoids, so both are legal original obstacles. The inner-face height from \(t=0\) is
\[
  g(r)=a(\sqrt{1-r^2}-3/5)(\sqrt{1-r^2}-4/5).
\]
The pocket \(\{r<3/5,\ |t|<g(r)\}\) is separated from the unbounded common fluid. Its seam has radius \(3/5\). The outer seam has radius \(4/5\) and is exposed through the exterior gap \(r>4/5\). Since \(g'(4/5)=1\), its two tangent planes are orthogonal. The materials overlap in the belt between the two seams, and their distinct axial poles give open differences on both sides.

It is enough to apply the meridian test in dimensionless spatial coordinates, replacing \(k\) by \(k\ell\); the physical incident remains \(e^{i(k\ell)d\cdot x}\) with coefficient one. The upper supporting pole of \(A_+\) has height \(t_0=a+b+c_0=54/5\). A real upper meridian through it is
\[
       t=b+a(1-r^2)+c_0\sqrt{1-r^2}.
\]
At \(r=is\) its height becomes \(t(s)=b+a(1+s^2)+c_0\sqrt{1+s^2}\), and the lowest height of its characteristic circles satisfies
\[
         t(s)-s\ \ge\ t_0+a s^2-s
                  \ \ge\ t_0-\frac{1}{4a}=\frac{161}{15}.
\]
The reflected obstacle \(A_-\) has largest height
\[
       \max_{0\le u\le1}\{-b-au^2+c_0u\} = \frac{3}{80},
       \qquad u=\sqrt{1-r^2},
\]
attained at \(u=7/10\). Its wall lies strictly below the entire set in (1), including the entrance ray. Hence its true original far field differs from that of \(A_+\) for every \(k\ell>0\) and every incidence. The proof also distinguishes \(A_+\) from every original material contained strictly below the physical height \(161\ell/15\) in this frame. Translating and rotating the pair preserve the result for all prescribed directions. A translation multiplies both compared far fields by the same unit phase dependent on the observation direction.

The continuation method is related to the characteristic-circle argument for Fermat bodies in fermat-source-core-v2.md. Here a single real meridian germ suffices. The explicit focus restriction and the comparison between these two actual crossing bodies use the displayed geometry. The aperture example in resume-hidden-aperture-02.md is a separate outgoing construction. No such auxiliary source is used in comparing the two true Dirichlet fields here. This is an author derivation for independent verification. General CB remains OPEN and NOT_LEAN_FORMALIZED.
