# Open coincidence at almost every equatorial point for a single prescribed plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0,\ |d|=1\) and any attainable column. Suppose the total from the real end has a Helmholtz continuation \(U\) to the own exterior of an auxiliary original smooth solid \(C\), smooth to its wall from outside. No boundary condition is imposed on this continuation. Suppose there is a closed ball containing \(\overline C\) whose sphere meets it in exactly a whole great circle \(L\). At each point of \(L\) the normal curvature of the wall in the tangent direction perpendicular to the circle is strictly larger than the reciprocal radius, with positive curvature for the sphere and the outward normal convention. Neither a rotation nor a reflection symmetry is required.

Continue \(F=U,\ G=\overline U\) holomorphically from real space. The following singularity assumption concerns this one pair. Write \(y\in\partial C,\ n=\nu_C(y)\), and let \(v\) be a real unit tangent. Call a target \(Z=y+\lambda(n+i v)\), \(0\ne\lambda\in\mathbb C\), ordinary when its real circle \(\mathcal C_Z=\{x:(Z-x)^2=0\}\) misses \(\overline C\) except at \(y\), with strictly positive second derivative of signed exterior distance on the circle in arclength there. Use bilinear squares and dot products. Take determinations reached from the real exterior along targets with circles missing \(\overline C\), using the same distance determinations in both kernels. Assume there is **no nonempty open set of frames** \((y,v)\) on which both entries at every frame extend holomorphically through every ordinary point of this generator on every such determination.

Then, for two distinct original realizers, **one of their boundaries must contain the whole circle \(L\)**. Moreover this boundary coincides with the core wall in a neighborhood of each point in an open subset of \(L\) of full angular length. Consequently the column has exactly one original realizer whenever the equatorial points having no two-dimensional core-wall neighborhood of zero trace form a set of positive length. This includes nonzero trace anywhere on the equator as well as many cases of zero trace on the entire equator. No regularity of the intersections of the actual walls with the particular plane of \(L\), or nonvanishing of their conormals there, is assumed. The result gives a conditional test and a necessary alternative. The core hypotheses have not been deduced for general columns.

## Proof

Use rigid coordinates, phase normalization and a rescaling to make the ball the unit ball, \(L\) its horizontal equator. The frequency in the proof is the corresponding positive scaled frequency. Denote the vertical unit vector by \(e\). The equatorial normal is horizontal radial, and the tangent to \(L\) is a principal direction of curvature one, by differentiation of this normal. Write \(\kappa>1\) for the other principal curvature, allowed to vary.

### 1. Continuations

A target is free if its circle misses \(\overline C\). For a nonreal target \(P+iV\), the circle has center \(P\), radius \(|V|\), and plane perpendicular to \(V\). For a real target it is a singleton. Extend the scattered part smoothly through the closed solid in the real variables. Its negative Helmholtz operator is a smooth compact density \(g\) supported in the closed solid and flat on the boundary. By whole-space radiation uniqueness the two fields are
\[
 F_\pm(Z)= e^{\pm ikd\cdot Z}
       +\int_C g_\pm(y)\frac{\exp(\pm ik r_y)}{4\pi r_y}\,dy,\qquad
 r_y^2=(Z-y)^2,\quad g_+=g,\quad g_-=\bar g ,
\]
with \(F_+=F,\ F_-=G\). Start at positive real distances. On free paths the continued signs vary continuously with the source. There are at most two markings by connectedness. When the whole closed ball is missed one can mark by the sign at its center and extend to all sources through the ball. Both markings are reached as also verified below. The sum over opposite markings is entire, by the entire sine quotient. For \(F\) the sum is nontrivial by real large-distance decay of the two scattered parts.

For an interior source of depth \(\delta\), one has on free targets
\[
                  |(Z-y)^2|\ge \operatorname{dist}(y,\mathcal C_Z)^2\ge\delta^2.
\]
Indeed the squared modulus factors into the two squared distances from \(y\) to the endpoints of the diameter along its projection in the circle plane relative to the center. The assertion includes the center and real degeneracies by continuity. All fixed kernel derivatives on bounded sets are controlled by powers of \(1+\delta^{-1}\). By flatness and dominated convergence the fields have continuous limiting derivatives of all orders up to finite smooth faces and transverse corners on connected local free sides. Each interior source has a local nonsingular root at the limit. In such real charts one has smooth extensions of the one-sided jets by ordinary smooth extension across coordinate faces. Along a closed parameter product with connected interior neighborhoods on the given marking the same argument gives limiting ambient derivatives even at a real contact, with chain rules in parameter coordinates.

At a strict contact the nearby signed minimum along the circle is smooth by the second derivative test. Its differential is \(\Re(w\cdot dZ)\), \(w=n+i v\), by differentiating the null equation at the moving minimizing point. Thus near finitely many such contacts with independent differentials the open side is given by the strict inequalities for these minima. Separation from the rest follows by compactness.

There is no real extension through any point of the core wall. Indeed if there were one, the smooth extension for the volume potential could agree with it on a smaller patch across the wall by a cutoff. All ordinary circles based on this patch stay separated from the new density support, giving the forbidden open set. Hence every realizer contains \(C\). Otherwise regular openness gives a point of \(C\) in its fluid. Along a path to infinity in that fluid, take the last point on the closed core. Exterior equality at infinity by Rellich and continuation along the tail give equality in a connected small core exterior half-chart there. The realizer field would extend the continuation. By inclusion and connectedness, on the whole own exterior of each realizer the total is \(U\), with zero boundary values by limits.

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


### 3. An estimate at infinity for common hypersurfaces

We give the angular annulus argument needed for the poles of the sections. At simultaneous germs having a common complex hypersurface and with circles missing the closed unit ball, there is a uniform estimate
\[
                |Z^2|\le C_0 |Z| \qquad (|Z|\ \text{large}).
\]
More precisely, on any sequence escaping to infinity,
\[
               \limsup |Z^2|/|Z|\le \sqrt2 .                         \tag{1}
\]
Here and below a norm of a complex vector uses absolute squares. Write \(Z=r n,\ n^2=1,\ N=|n|\), using the marked square root at the center, which is nonzero. A bounded \(N\) on an escaping subsequence is impossible, since uniformly \(r_y=r+O(1)\) there, and the product of the two scattered bounds is \(O(|r|^{-2})\) whereas the plane product is one. When \(N\to\infty\), the maximum of \(2|n\cdot y|/N\) over the unit ball tends to \(\sqrt2\) since the real and imaginary parts of \(n\) are orthogonal and asymptotically of lengths \(N/\sqrt2\).

Suppose \(|r|>(1+\delta)BN\) on a subsequence for fixed \(B>\sqrt2,\ \delta>0\). For each such point use \(N\) fixed and construct an angular disk \(n(\zeta)\) on \(|\zeta|\le L=1+\eta\), \(0<\eta<\delta\) fixed sufficiently small, with
\[
 n(1)=n,\text{ or } n(\zeta_*)=n\ (|\zeta_*|\le1),\quad
 n(\zeta)^2=1,\quad
 2\max_{|y|\le1}|n(\zeta)\cdot y|\le (B-\epsilon)N,\qquad
 d\cdot n(\zeta)-1=T\zeta,\quad \sqrt N\le|T|\le2N .
\]
Take coordinates with third direction \(d\), and write \(u=n_1+i n_2,\ v=n_1-i n_2,\ l=n_3\), interchanging \(u,v\) to have \(|u|\ge|v|\), thus \(|u|\gtrsim N\) by \(uv=1-l^2\). When \(|l-1|\ge\sqrt N\) take \(T=l-1\) and new coordinates \((\zeta u,-(2+T\zeta)T/u,1+T\zeta)\), giving \(\zeta n+O(1)\) in vector notation. Otherwise take \(T=\sqrt N\), keep \(u\) fixed, set \(l'=1+T\zeta,\ v'=(1-(l')^2)/u\), giving \(n+O(\sqrt N)\). These choices give the uniform margin claimed.

On this disk and for variable radii \(|r|\ge BN\) there is a neighborhood margin in the formula
\[
 r_y=r\left(1-2n(\zeta)\cdot y/r+y^2/r^2\right)^{1/2}
\]
with the square root near one. It agrees at the original point, and \(|r_y|\asymp|r|,\ |r_y-r|\le C N\). At simultaneous zeros, removing the two exponentials with distances \(r\) gives, for a fixed \(K\ge1\),
\[
     |\Im g_0|\le K N,\qquad |r|\le e^{KN},\qquad g_0=r T\zeta .
\]
Indeed \(k|\Im g_0|+\log|r|\le C N\) by the opposite signs. The original common hypersurface yields a curve in these variables, since an equation of the hypersurface pulls back with a zero but cannot vanish identically by radial continuation and the last bound. Use the union of curve components of the simultaneous zero set, locally analytic also at branch points. It has no constant-\(\zeta\) component by the same radial argument.

On these curves in \(a_0\le|\zeta|\le L,\ |r|\ge BN\), set \(a_0=e^{-(K+3)N},\ D_0=(2K+2)N\). Compare each of the harmonic functions
\[
       2\Re\exp\big((LBN|T|\pm g_0)/D_0\big)
               \quad\text{with}\quad
       \log(L/|\zeta|)/\log(L/a_0).
\]
Both functions on the left are positive, each at least one on \(|r|=BN\) and \(|\zeta|=a_0\), and the comparator is zero on the outer circle. Thus each dominates it throughout. Indeed a negative minimum on the compact portion would propagate by harmonicity on local branch parametrizations to the boundary, since a positive-dimensional complex curve cannot be compact without boundary. At \(|\zeta|=1\) the comparator is at least \(c/N\), giving
\[
       |\Re g_0|\le LBN|T|+O(N\log N),\qquad
       |r|\le LBN+O(N\log N/|T|)=LBN+o(N).
\]
The same radial bound holds over the unit disk by the maximum principle on the curves, using the inner radial boundary and compactness. This contradicts the initial point, proving (1). Also at these zeros
\[
                        |d\cdot\Im Z|=O(\sqrt{|Z|})                    \tag{2}
\]
since now \(|r_y|=O(\sqrt{|Z|})\) and the flat density controls the inverse distances. The larger of the two incident moduli gives (2).

### 4. A family fixing just one equator

Write \(Z_\pm=Z_1\pm iZ_2,\ Q=Z^2\). Use \(A,B\) in the open unit disks and a real parameter \(t\), putting \(c=\cosh t,\ h=\sinh t\). Define
\[
 D=(1+c)AB+1-c,\quad
 Z_+=2B/D,\quad Z_-=2A/D,\quad Z_3=h(1-AB)/(iD),\qquad
 Q=(1+c+(1-c)AB)/D.                                                   \tag{3}
\]
Omit \(D=0\). For \(t=0\) these are the plane coordinates \(Z_+=1/A,\ Z_-=1/B,\ Z_3=0\). In homogeneous coordinates with auxiliary entries \(p=(1+Q)/2,\ q=(Q-1)/(2i)\) the formula is the hyperbolic rotation of \((Z_3,q)\) by the matrix with diagonal \(c\) and off-diagonal \(h\), followed by normalizing \(p-iq=1\). This can equally be checked directly with the numerators in (3), so the transformation is regular as a projective map through \(A=0\) or \(B=0\). In particular \(Q\ne1\) when \(AB\ne1\) and
\[
        2i Z_3/(Q-1)=\tanh t,\qquad
        \frac{Z_+}{1+Q}=\frac{B}{1+AB},\quad
        \frac{Z_-}{1+Q}=\frac{A}{1+AB}.
\]
For local invertibility in \((A,B,t)\) also at \(AB=-1\), recover \(t\) by the first identity and recover \(D\) from \((1+Q)+(Q-1)/c=4/D\), then \(A,B\). These are holomorphic coordinates locally, allowing complex \(t\).

The minimum squared distance from zero on the circle is
\[
             |Z|^2-\sqrt{|Z|^4-|Q|^2}.
\]
The two identities
\[
 (1+|Q|^2-2|Z|^2)|D|^2=4(1-|A|^2)(1-|B|^2),\qquad
 (|Q|^2-1)|D|^2=4c(1-|AB|^2)
\]
give strict avoidance of the closed ball. We use both markings \(\xi^2=Q\). To see accessibility throughout the ball-avoiding region write \(Z=e^{i\phi}(a\omega+i b\eta)\) with real orthonormal \(\omega,\eta,\ a>b\ge0,\ \xi=e^{i\phi}\sqrt{a^2-b^2}\). This follows by taking out the phase of the marked root. The minimum distance is \(a-b>1\). Decrease \(b\) to zero and then move the phase to zero.

On \(|A|=1\) the point \(y\in L\) with \(y_+=1/A\) belongs to the circle. The generator has
\[
 \lambda=(Q-1)/2=c(1-AB)/D,\qquad
        v=c^{-1}e_\theta(y)-\tanh t\,e,\qquad e_\theta(y)=e\times y .
\]
Indeed \(Z-y=\lambda(y+i v)\). The \(B\)-face uses \(y_-=1/B\) and \(-c^{-1}e_\theta(y)-\tanh t\,e\). At either face away from \(AB=1\), the varying opposite coordinate parametrizes the generator with nonzero derivative. For one coordinate on its boundary and the other interior, \(y\) is the unique closest point to the origin on the nondegenerate circle, a strict quadratic minimum of squared distance since it varies sinusoidally with circle angle and is nonconstant. Thus this is an ordinary contact. When both coordinates are on their boundaries and \(AB\ne1\), the entire circle is on the unit sphere. Its only contacts with the core are the two distinct indicated points: its plane intersects the horizontal plane along their chord, with a nonhorizontal tangent to the circle at either point by the formula for \(v\). The second variation of signed distance is \((\kappa-1)c^{-2}>0\) at each, by subtracting the sphere curvature from the wall curvature along that tangent. On \(AB=1\) the target is a real equator point.

At each nonreal contact, the first clearance differential within the slice is a positive multiple of \(-d\log|A|\), the second of \(-d\log|B|\) when present. Indeed varying the opposite coordinate is along the ruling. The ambient complex conormal \(w\cdot dZ\) is nonzero on the remaining slice direction: in the formula for \(Z-y\) one can hold \(A\) fixed also while varying \(t\), so the image for this fixed \(A\) lies on the complex cone \((Z-y)^2=0\), with \(w\cdot dZ=0\) on both those coordinates. Local invertibility gives the assertion, with sign by the free side. The argument for \(B\) is identical. Thus the two clearances at a joint contact are independent. The limiting jets with both marks and the local free sides are as in Section 1.

### 5. Escape on a fixed section and stationary germs

Fix \(0<t<t_0\) for a sufficiently small \(t_0\). At infinity on common hypersurfaces in (3) we have
\[
                         |d\cdot Z|\ge c_t |Z|,\qquad c_t>0 .          \tag{4}
\]
Indeed every limiting unit vector \(w=\lim Z/|Z|\) is null by (1). For \(d\) with nonzero horizontal component its scalar product has modulus bounded below on the horizontal unit null vectors. By (1) and (3), \(|w_3|\le \tanh(t)/\sqrt2\), proving the assertion by compactness for small \(t_0\). For vertical \(d\) use \(|Q|^2>2|Z|^2-1\) and \(2iZ_3=(Q-1)\tanh t\), so again (4) holds at each fixed positive \(t\). Consequently
\[
                    E(Z)=\exp(-(d\cdot Z)^2)
\]
decays at least as \(\exp(-c'_t|Z|^2)\) on escape by (2). This absorbs any fixed product of ambient and section derivatives of the two entries. Indeed flatness bounds the denominator powers in the kernels after integration, the exponentials cost at most \(\exp(C(1+|Z|))\), and section derivatives introduce at most polynomial losses since \(4/D=(1+Q)+(Q-1)/c\). At \(D=0\) in the closed bidisk the numerator of \(Q\) is nonzero, so escape is automatic on approach. At \(A=B=0\) the target has length \(\coth(t/2)\) and \(Q=-\coth^2(t/2)\). Even simultaneous zeros are impossible there for small \(t_0\): all the roots are \(\xi+O(1)\) uniformly on the ball, and the product estimate from Section 3 applies.

We show that a regular common hypersurface germ at a real fluid zero wall outside the unit ball cannot be invariant under the vector field \(\partial_t\) of (3), provided it is transverse to the horizontal section at a point of that section, with nonzero slice derivatives \(F_A,F_B\) and nonisotropic gradient there. We will also need the analogous assertion for a smooth analytic wall germ there when the gradient of \(F\) vanishes along the section. We prove the stronger local exclusion below.

On a fixed positive small section keep the locus
\[
 F=0,\qquad W=F_A F_B(\nabla F\cdot\nabla F)\ne0
\]
where \(G=0\) and \(F_t=0\) **identically on the local ambient first-entry graph**. Here and below \(\nabla\) is in Cartesian coordinates. This is a smooth curve and the two germ tests are open and relatively closed on the indicated regular locus by identity in implicit charts. We claim it is empty.

Suppose otherwise. A finite limit with exactly one coordinate on the unit circle and \(W\ne0\) is impossible. At this ordinary point the graph and tangency properties persist to an open piece of the face by the connected implicit graph argument of Section 2. The holomorphic vector of the transformation, up to a nonzero fixed factor, is
\[
                    V(Z)=(Z^2-1)e-2 Z_3 Z .
\]
This follows by differentiating the projective transformation. It satisfies \(w\cdot V(y+\lambda w)=w\cdot V(y)\) for \(w^2=0\). On any open frame patch one can choose \(w\cdot V(y)\ne0\): otherwise \(V(y)\) is perpendicular to the normal and to an arc of unit tangents for every foot in an open set, yet its real zeros are precisely the equator. Thus some complex multiple of the holomorphic vector is transverse to the free face while tangent to the graph inside. Flow for a fixed short positive time with the sign pointing inwards. The boundary point flows to the interior graph by continuity from nearby interior points, which stay on the graph by tangency. Applying the inverse holomorphic flow to a small open interior graph now extends the graph holomorphically through the selected ordinary point, since the nearby graph on the open side flows into that interior neighborhood. This contradicts Section 2.

In fact the kept curve can have **no finite ordinary limit**, including \(W=0\). To see this, suppose \(|B|=1,\ |A|<1\) at such a limit. On the ruling disk with \(B\) fixed both functions are holomorphic in \(A\) near this point by uniform limits. Both cannot be identically zero along the ruling: the disk minus its pole is connected on each local continuation, and one can approach \(A=(c-1)/((1+c)B)\) along a path there. The parameter \(\lambda\) has a simple pole. If \(d\cdot(y+i v)\ne0\), choose an approach with \(|\Im(d\cdot Z)|\gtrsim |Z|\). The larger incident modulus dominates since \(Q=1+2\lambda\) and the scattered terms have bounds \(C\exp(C\sqrt{1+|Z|})\) by depth control. If \(d\cdot(y+i v)=0\), use instead the following observation: for all but a discrete set of \(t>0\) no equatorial frame in either of the two families of Section 4 has this degeneracy. Indeed a direction \(d\) perpendicular to \(y,v\) must have \(|d\cdot e|=1/c\). We exclude such \(t\) from the start of the stationary argument and the subsequent generic sections, decreasing \(t_0\) if necessary.

Choose a small closed \(A\)-disk with no zeros on its circumference for one nonidentically zero entry. The side stays free of simultaneous zeros also for \(B\) in a small closed neighborhood of the limiting \(B_0\) on the inside. Use a small circular cap \(|B-B_0|\le r,\ |B|\le1\). The factor \((1+B\bar B_0)/2\) has modulus one at the center and uniformly less than one on the artificial cap boundary. Multiply \(W\) by a sufficiently high power of this factor to have modulus at a kept point near the limit strictly above its supremum on the artificial boundary, using boundedness of \(W\) here. If necessary multiply by a small affine perturbation of one in \(B\) so the product is nonconstant on the component through that point (the projection is locally invertible). Its maximum on the compact closure of that component in the box is positive. Interior limits with \(W\ne0\) stay in the curve by the implicit graph and germ tests. Thus the maximum forces an ordinary limit with \(W\ne0\), already excluded. The other face is identical.

Nor can \(A\) tend to zero on the kept curve. A limiting \(B\) on the unit circle has just been excluded. For an interior limiting \(B_*\), keep \(A,B\) fixed along each member of the sequence and decrease \(t\) to any fixed \(t'\in(0,t)\). For all sufficiently late members the whole segment avoids \(D=0\), and stays in the free interior. A local common hypersurface persists under this flow. Indeed it is initially independent of the flow variable in these coordinates by tangency. For a small neighborhood of the initial point in this graph the trajectories stay in the free domain for the entire segment by compactness. The two identities continue on each trajectory by the one-variable identity theorem with the continued marking. The flow is locally biholomorphic. Consequently, along a diagonal sequence with \(t'\downarrow0\) there are common hypersurface points arbitrarily close to (3) with \(A=0,B=B_*\) at the chosen \(t'\). At those limiting targets
\[
     Z_+=2B_* /(1-\cosh t'),\qquad Z_-=0,\qquad
     Q=-(1+\cosh t')/(\cosh t'-1),\qquad |Z_3|=\coth(t'/2).
\]
Thus \(|Z|\to\infty\) and \(|Z^2|/|Z|\to\sqrt2/|B_*|>\sqrt2\), with infinite limit for \(B_*=0\). This contradicts (1).

Finally, \(|A|\) now has a positive lower bound on the kept curve. The holomorphic product \(W E A^{-m}\) tends to zero on all escapes for fixed integer \(m\), and on \(|A|=1\) its limiting modulus is bounded independently of \(m\). Choose \(m\) so that the modulus at one curve point exceeds this bound. Use a small affine perturbation of one in \(A\) as an extra factor if needed. Maximization on the closure of the component gives an ordinary limit with \(W\ne0\), by compactness in the marked bidisk away from the suppressed poles and relative closedness. This final contradiction proves the claim.

Now consider any smooth analytic real wall patch of zeros outside the ball crossing or touching the horizontal plane at a point with horizontal position of length \(>1\). Use only patches whose complexification \(M\) contains a nonconstant real arc in the plane, and for which \(F\) is simple on a dense open subset of the real patch. It is enough that the arc be local. In (3) at \(t=0\), \(M\) is a smooth complex hypersurface germ. If invariant under \(\partial_t\), it is a product of a smooth curve in \(A,B\) and the parameter in local coordinates. Both projections of that curve are nonconstant by the real arc. Nonisotropic gradient holds generically for \(F\) by real simplicity. Thus the product contains points on arbitrarily small positive real sections with \(W\ne0\), by holomorphic identity, contradicting the claim. This excludes invariance, even when the original plane arc is critical.

### 6. Angular cost on the perturbed sections

For fixed \(0<t<t_0\) put
\[
                J=A B F_A F_B F_t(\nabla F\cdot\nabla F).
\]
Use the smooth curve \(\mathcal S_t\) where \(F=0,\ J\ne0\) kept only if \(G\) vanishes identically on the corresponding **ambient** hypersurface germ. This last test is again open and relatively closed on the indicated locus. Count its finite ordinary and joint limits with \(J\ne0\), using both markings. A limit on \(AB=1\) is excluded since the target there is independent of \(t\). At an ordinary point the ruling derivative is nonzero by the opposite-coordinate derivative. At a given angle on that face there is at most one marked ordinary limit by Section 2.

At a joint limit let \(h_1,h_2\) denote the two minimum clearances of Section 4. Their differentials on the full complex first-entry graph are independent as real covectors. Every section variation can be corrected by a complex multiple of the \(t\)-direction to lie in \(\ker dF\), since \(F_t\ne0\), and that direction is killed by both complex clearance conormals. Thus in a smooth extension the graph has a transverse corner. Its part in the free region is connected locally in corner coordinates, holomorphic, and common by the approaching germs and identity. Markings are continued in this local side.

Parameterize the first face of this extended graph by its full three-dimensional frame \((y,v)\) near the first contact. Solve \(F(y+\lambda(n+i v))=0\) for \(\lambda\) on the extension by the nonzero ruling derivative. These targets have \(h_1=0\) because the foot is still a strict local minimum. Conversely the minimizing foot and the null representation recover the frame smoothly. Thus
\[
                  H(y,v)=h_2(y+\lambda(n+i v))
\]
has nonzero differential at the joint limit. On \(H>0\) one obtains genuine ordinary common graphs, because the nearby free corner is connected and the identity on its opened graph persists. Simplicity and nonisotropy persist.

The frames of Section 4 on this first face as angle and real \(t\) vary form a smooth two-dimensional surface in frame space: the foot supplies the angle and the vertical tangent component is \(-\tanh t\). The restricted zero set of \(H\) where its restricted differential is nonzero has two-dimensional measure zero. Countably many charts suffice by second countability of the configurations including the marking and by the local uniqueness of each implicit root. Hence, by Fubini, for almost every \(t\) this exception has angular length zero. The same is true from the second foot. Elsewhere the full differential is nonzero and annihilates that two-dimensional surface. Fix any smooth transverse frame direction locally, for instance a displacement of the foot out of the equator with the tangent parallel transported. One of the two small signs of this perturbation gives a genuine ordinary graph with that perturbed frame.

At a given such frame an ordinary limit cannot coexist with a joint limit, since the ordinary one persists under both signs. Three distinct joint limits cannot occur: two would give different ordinary graphs with the same sign of perturbation. Distinct positions or markings stay distinct locally. Both assertions follow from Section 2. Thus for almost every fixed \(t\), at almost every angle of each side there is one ordinary limit at most, or at most two joint limits.

Use local logs \(a=-\log A,\ b=-\log B\) with angles \(\theta=\Im a,\ \psi=\Im b\). At a joint limit write \(b=B_0(a)\) on a smooth extension of the slice graph, with complex derivative \(s\ne0\) by the one-sided jets. Joint points with \(\Im s\ne0\) are isolated locally in this chart by the derivative of \(\Re B_0(i\theta)\), hence negligible in both angular projections. For \(s>0\) real the angular relation on the joint set is the restriction of a local increasing smooth diffeomorphism with derivative \(s\). Angular null exceptions therefore transfer between endpoints.

The case \(s=1\) has zero length. Otherwise take a positive-length subset in one chart. There is a connected open side near such a point given by \(\Re a>0,\ \Re B_0(a)>0\), a Lipschitz epigraph in the horizontal direction by the positive derivative. Here \(B_0\) is holomorphic, with bounded derivative. Its derivative minus one has zero boundary values on positive length, hence vanishes identically. For this boundary uniqueness use a smaller rectifiable Jordan region retaining a positive length of the set. Arclength and harmonic measure on a rectifiable Jordan boundary are mutually absolutely continuous by the F. and M. Riesz theorem. After a disk map, Jensen's inequality and Fatou's lemma applied to the negative log modulus of a bounded holomorphic function give the assertion, taking the center at a nonzero point if there is one. Thus \(B=\zeta A\) with \(|\zeta|=1\). The two zeros continue along this line in the open bidisk all the way to \(A=B=0\), avoiding the finitely many poles on the way and lifting the marking. This contradicts Section 5. The same reasoning rules out an open equality \(|A|=|B|\) in \(\mathcal S_t\), by the constant unimodular quotient.

Let \(M_0\) be the ordinary angles on the disjoint union of the two circles. Count each marked positive joint incidence once from the first side. Then
\[
           |M_0|+\int\sum_{s>0}\min(1,s)\,d\theta\le 4\pi .             \tag{5}
\]
Indeed \(\min(1,s)\le(1+s)/2\) and the change of angle makes the joint term at most half the sum of joint degrees integrated over both circles. These degrees are at most two almost everywhere and zero almost everywhere on \(M_0\). Measurability follows by taking the closure of the curve with \(J\ne0\) imposed after closure, using countably many simple implicit charts and exhausting by compact pieces in the angular projection charts, disjointifying the incidences. The joint projections for positive slopes are locally one-to-one there.

On \(\mathcal S_t\) define
\[
       u=-\log|A|,\qquad v=-\log|B|,\qquad
                  f=\min(u,v),\qquad \mu_t=-\Delta f .
\]
The Laplacian here includes area in conformal coordinates. This is a positive measure with density \(|\nabla(u-v)|\) times arclength on regular equality arcs by the jump formula, with no atoms at isolated critical points by bounded first derivatives and excision. Choose \(c_*>0\) small for this section so \(|c_* J E|\le1\) throughout, possible by (4) and the bounds on finite closures. Use the continuous subharmonic cutoffs
\[
                    \chi_N=\max(0,1+N^{-1}\log |c_* J E|).
\]
They increase to one. For each fixed \(N\) the support closure in the closed product avoids \(D=0\), has \(|J|\) bounded below and lies in a compact set of marked targets. Its part with \(f\ge l>0\) is compact in \(\mathcal S_t\) by the implicit charts and germ test.

For almost all \(l>0\),
\[
           \int_{\{f>l\}}\chi_N\,d\mu_t
                        \le\int_{\{f=l\}}\chi_N|\nabla f|\,d\sigma .    \tag{6}
\]
Indeed test \(\Delta(f-l)_+\) against \(\chi_N\). The interior measure is \(-\mu_t\) and the boundary term is the positive normal derivative jump on the level. This follows on the two harmonic pieces by integration, excluding critical values on the equality arcs and their isolated critical points, with constant values on any constant arcs discarded. Only countably many exceptional values are needed by local real analyticity. Equivalently use smooth convex approximations to the positive part from the right and coarea. One can approximate the maximum defining the cutoff by smooth convex nondecreasing functions vanishing below a small positive threshold. The pairing with \(\Delta\chi_N\) is nonnegative since \((f-l)_+\ge0\), with compact auxiliary cutoffs inserted near the intersection of the supports. This gives (6).

On \(u=l,\ v\ge l\) the level density is \(|d\theta|\), and the other piece uses \(|d\psi|\). For fixed \(N\) the angular counts in the support are uniformly bounded as \(l\downarrow0\) by finitely many implicit charts covering the compact closure, simple for both projections. At a fixed angle any subsequential limits are ordinary or joint with \(J\ne0\). Distinct points of a simultaneous count cannot coalesce by local uniqueness. For a joint limit in the first count, \(a=l+i\theta,\ \Re B_0(a)\ge l\) gives \(\Re s\ge1\). Thus only \(s>1\) matters almost everywhere, and in the other count only \(0<s<1\) by the reciprocal test. By change of angle the two upper counts together integrate to at most the joint term of (5), plus \(|M_0|\) for ordinary limits. Use reverse Fatou with the uniform bound along good levels tending to zero in (6), then let \(N\uparrow\infty\). We obtain
\[
                         \mu_t(\mathcal S_t)\le4\pi                   \tag{7}
\]
for almost every sufficiently small positive \(t\).

### 7. Real traces, with multiplicities restored by the section parameter

Suppose \(H,H'\) are distinct realizers. On the open exterior of the core their walls are real analytic locally. The zero set of a nontrivial real component of \(U\) has dimension two at such a point, since it contains the wall and has no interior. Apply Malgrange's theorem on a smooth submanifold in a real analytic set of the same dimension (Malgrange, *Ideals of Differentiable Functions*, VI, Proposition 3.11, also recalled by [Lebl](https://arxiv.org/pdf/0710.3801)). A real component is nontrivial by the incident plane in the connected exterior. The gradient of \(F\) cannot vanish identically on an open wall patch by zero extension and unique continuation. The complexified smooth wall is a holomorphic hypersurface on which both entries vanish, by real analytic identity.

Two distinct walls cannot meet tangentially. Both are zeros of the same field on the closed exterior of the core, with smooth one-sided values there. At a tangency extend the common real component smoothly locally for Taylor expansions if necessary. It has finite nonzero leading homogeneous term by analyticity off the core, and on the core by Appendix B applied to the actual physical solution on the own exterior (its jets are those of the chosen extension by agreement on that open side). This leading term is harmonic by the Helmholtz equation. Use common tangent graph coordinates and subtract the first graph height, preserving the orthonormal linear part. In tangential and height variables \(x',s\) the real component is \(s W(x',s)\) by smooth division. The first nonzero homogeneous term of \(W(x',0)\) is the normal derivative of that harmonic polynomial on the tangent plane, nonzero by harmonic Cauchy uniqueness since the polynomial vanishes on the plane. Thus \(W(x',h(x'))\) has the same nonzero leading term for the second graph \(s=h(x')=O(|x'|^2)\). If unequal graph values accumulated at the center, this last function would vanish on open sets accumulating there by the second wall equation. All its jets at the center would be zero, impossible. Tangencies give local coincidence, and their locus is therefore open and closed on the first wall. By connectedness of both walls and boundedness of the material side, this would give equality.

For \(H\) write \(e_H\) for the angular length of its contact set on the equator. These compact sets for the two walls are disjoint, since at a common point both walls must be tangent to the core by inclusion. For any angle outside the contact set the horizontal outward ray starting at that equatorial point starts in \(H\) and must meet \(\partial H\) at radius \(>1\). Similarly for \(H'\). We show
\[
                      2(4\pi-e_H-e_{H'})\le4\pi .                     \tag{8}
\]
This step does not require the plane to cut either wall transversely.

At each such ray meeting, work near the physical mark with
\[
              a=\rho+i\theta,\qquad b=\rho-i\theta,\qquad
         A=e^{-a},\qquad B=e^{-b}.
\]
For \(t=0\) the real ray uses real \(\rho>0,\theta\). The complexified wall \(M\) has a smooth holomorphic defining equation \(P(\rho,\theta,t)=0\) in these coordinates. Its restriction to the central ray \(t=0,\theta=\theta_0\) is not identically zero. Otherwise \(U\) vanishes along an open interval on that ray and hence, by continuation through radii \(>1\), all the way to infinity, contrary to the plane. In particular the analytic section is finite over \((\theta,t)\) locally in a small \(\rho\)-disk with no roots on the circumference, by Weierstrass preparation or the argument principle. Retain a neighborhood where the two entries vanish on the entire indicated local wall and the marking is unambiguous.

For almost every original ray angle under consideration a meeting can be chosen on a real analytic arc in the plane on which the angle varies. Here is a direct justification. Choose countably many such finite charts covering the real intersections. At \(t=0\) use the monic polynomial in \(\rho\) of this preparation, with real zeros corresponding locally to real wall points (the complexification at \(t=0\) is of a real analytic defining equation). Off a discrete set of angles its distinct roots are locally holomorphic, even if the polynomial has persistent multiplicities: take the square-free part over the one-variable meromorphic field and exclude poles and zeros of its discriminant. A real root there remains real for nearby real angles by conjugation and local uniqueness as a distinct value. This gives the required arcs. All charts may be shrunk about real points to use disks invariant under conjugation on the real section.

At any such arc the following holomorphic functions on the connected smooth wall germ \(M\) are not identically zero:
\[
                 P_\rho,\qquad F_A,\quad F_B,\quad F_t,\quad
                              \nabla F\cdot\nabla F .
\]
For \(P_\rho\) an identity would give tangency to radial translation in the coordinates throughout the germ, contradicting the isolated central ray zero. The gradient-square assertion follows by simplicity on a real open subset and the real normal direction there. If \(F_A\) or \(F_B\) vanished identically, the corresponding coordinate vector would be tangent to \(M\) on the simple open part and hence throughout. At \(t=0\) this would give open coordinate segments through an arc having both coordinates nonconstant. This forces the entire plane germ into the wall, impossible by the ray test. For \(F_t\) the same tangency consequence was excluded in Section 5.

Consequently for almost every pair of real parameters \((\theta,t)\) in a small rectangle about the meeting, the disk contains a wall root at which all the listed functions are nonzero. Indeed it always contains a root and the bad points on the smooth complex wall lie on proper analytic subsets of dimension at most one. Their projections meet the real parameter plane in a planar null set. To see the latter claim, use countably many local analytic curve parametrizations and isolated points. A nonconstant projection is locally an immersed holomorphic curve except at isolated critical parameters. In charts where one projected component is a coordinate, the image meets the real plane only over the real line of that coordinate and is locally a graph, hence has zero two-dimensional real area in that plane. Constant projections contribute points. This also allows a root of arbitrary multiplicity at the original meeting. Where both walls have a meeting at exactly the same position, their distinct smooth complexifications intersect in a subset of complex dimension at most one by transversality, so its projection can likewise be discarded.

At any retained root of a perturbed section the complex curve is a graph over \(\theta\), with \(J\ne0\), and belongs to \(\mathcal S_t\) by the ambient identity. Here, in a complex \(\theta\)-chart on this curve,
\[
                      f=\Re\rho(\theta)-|\Im\theta|.
\]
Thus its measure is **exactly** \(2|d\theta|\) along the real angle interval, regardless of whether \(\rho\) is real. No limiting derivative estimate for multiple roots is needed. The local logarithm ambiguities can be removed by using the angle circle modulo \(2\pi\): on a fixed section the ratio \(B/A=e^{2i\theta}\) determines the real angle only modulo \(\pi\), but we use only points near real positive radii, with \(|\Im\rho|<\pi/4\). Since \(AB=e^{-2\rho}\), this fixes \(\rho\) uniquely there, then \(A\) fixes \(\theta\) modulo \(2\pi\). This makes the angle count single-valued on the selected band.

For precision, take compact subsets of angles for each wall omitting the contact set and exceptional null set, with lengths arbitrarily near \(2\pi-e_H,2\pi-e_{H'}\). Use finite subcovers of the above intervals and corresponding root disks, shrinking the positive range of \(t\) uniformly. Charts may be chosen on genuine complexifications of the embedded walls so that the two choices of wall cannot give the same selected root except on the null projections just described. More explicitly, on the compact real meeting regions use finite small coordinate balls about real points. Near a common real meeting use simultaneous defining equations with independent differentials, and off the intersection use balls avoiding the other real wall. The local defining hypersurfaces of one wall agree as germs at its real points on overlaps by analytic identity. After shrinking to a neighborhood of the compact real pieces, intersections of the two complexified walls there are transverse wherever present: otherwise convergent real basepoints at a common meeting would contradict independence in its chart. The selected disks and rectangles may always be taken within these neighborhoods. Fubini gives the asserted existence and separation for almost every angle of the corresponding compact sets for almost every small positive \(t\). Change of variable along the real-angle arcs with multiplicities, using countably many simple graph charts disjointified in the incidence space, now gives at least twice the sum of those lengths in \(\mu_t\). Applying (7) and taking the length suprema proves (8).

Thus \(e_H+e_{H'}\ge2\pi\). The two closed disjoint sets cover the equator since an open gap would have positive length. Its connectedness implies one is the whole equator. The common field vanishes there from outside by agreement with the corresponding realizer. This proves the assertion.


### 8. A short common graph at the edge of coincidence

We first give a local fact that needs **no special geometry of the core**. Take any smooth core as in Section 1 under the singularity hypothesis, and an original realizer \(H\). Suppose \(y_*\in\partial C\cap\partial H\) and that \(\partial C\) has points outside \(\partial H\) arbitrarily close to \(y_*\). Then over \(y_*\) there is no regular ordinary graph of Section 2 at any frame, with any allowed marking.

Use smooth coordinates \(x\in\mathbb R^2\) on the core wall, \(x=0\) at \(y_*\), with position \(y(x)\) and normal \(n(x)\). By containment the realizer has the same tangent there and is locally
\[
         p(x)=y(x)+s(x)n(x),\qquad s\ge0,\quad s(0)=0,\quad ds(0)=0.
\]
Write \(q(x)=n(x)\cdot\nabla F(p(x))\), using real values of the argument and the actual exterior jets. Some derivative of \(q\) at zero has finite order \(m\ge0\) and is nonzero. Otherwise by the zero trace and the equation solved for the second transverse derivative in the coordinates \(p(x)+u n(x)\), all jets of \(F\) would vanish. This contradicts Appendix B. We do not assume nonvanishing of \(q\) along a prescribed curve or at the contact.

Choose points \(x_j\to0\) with \(s_j=s(x_j)>0\). On disks \(|x-x_j|\le r_j=c\sqrt{s_j}\) for a fixed sufficiently small \(c>0\), one has \(s_j/2\le s\le2s_j\). Indeed a local uniform Hessian bound and nonnegativity give \(|ds(x_j)|\le C\sqrt{s_j}\) by testing a step of length \(\sqrt{s_j}\) down the gradient. Taylor's estimate gives the assertion. Put \(M_j=\sup_{|x-x_j|\le r_j}|q(x)|\). Uniformly on these disks
\[
              M_j\ge c_1 r_j^m,\qquad
        |\partial^\alpha q|\le C M_j r_j^{-|\alpha|}\quad (|\alpha|\le m).
\]
For clarity, rescale to the unit disk and take the degree \(m\) Taylor polynomial at its center. A coefficient has size at least \(c_2 r_j^m\) by persistence of the selected derivative. The error in \(C^m\) is \(O(r_j^{m+1})\) by the smooth bounds. Equivalence of norms on polynomials of fixed degree proves both estimates. Choose a maximizing point in the disk and in the following paragraph evaluate all real-coordinate data there, writing \(y,n,p,s,q\) and \(r=r_j,\ M=M_j=|q|\).

For \(1\le l\le m+1\), the derivatives of \(F\) at \(p\) of order \(l\) are \(O(Mr^{1-l})\). In the above transverse coordinates the order-zero trace is zero and the first transverse trace is \(q\). The equation expresses the second transverse derivative as a smooth linear combination of derivatives of order at most two with at most one transverse differentiation. Repeated differentiation and induction on transverse order express each jet of total order \(l\) on the graph in derivatives of \(q\) of orders at most \(l-1\), with bounded coefficients locally. Changing back to Cartesian variables preserves the estimates. Also \(\nabla F(p)/q=n+o(1)\) since the gradient is normal to the graph and its normals converge to \(n(0)\).

For every real unit tangent \(v\) at the selected foot we obtain a regular ordinary common graph with a parameter tending to zero. Write \(w_\tau=n+i\tau v,\ 0\le\tau\le1\), and take the disk \(|\lambda-s|\le s/4\). Relative to \(y\), any point \(X\) of the characteristic circle of \(\lambda w_\tau\) satisfies
\[
        2 n\cdot X=\Re(1/\lambda)|X|^2+(1-\tau^2)\Re\lambda.
\]
This follows by dividing the null square by \(\lambda\) and taking real parts. The circles shrink to their feet and lie strictly outside the core for \(\tau<1\): the wall graph has a uniform quadratic height bound, whereas \(\Re(1/\lambda)\gtrsim 1/s\). For \(\tau=1\) there is just the strict ordinary contact at \(y\), by the same formula with the quadratic margin. The continuous marking reached by these paths starts with the physical value at \(\lambda=s,\tau=0\). One can travel first in the disk at \(\tau=0\) and then in \(\tau\), with total length \(O(s)\) in the target. For fixed \(\tau\) the field is holomorphic in the disk, also for \(\tau=1\) by uniform convergence. Slightly enlarged disks have the same properties.

Uniformly in these choices,
\[
 \begin{split}
 F(y+\lambda w_\tau)&=q\{\lambda-s+o(s)\},\\
 \nabla F(y+\lambda w_\tau)&=q\{n+o(1)\}.
 \end{split}                                                         \tag{9}
\]
Indeed Taylor expand from \(p\) through order \(m+1\), and for the gradient through order \(m\), along the stated paths. The integral Taylor remainder bound uses path length, by repeated integration of the holomorphic derivatives, uniformly bounded at order \(m+2\) by Section 1. The errors beyond the linear term in the first expansion, divided by \(sM\), are bounded by a fixed sum of positive powers of \(s/r\) and \(O(s^{m+1}/M)\), both tending to zero since \(s\asymp r^2\). The same estimates hold for the errors after the constant term in the gradient divided by \(M\). The linear term gives (9) by the gradient direction at \(p\).

By Rouché the first entry has one simple root in the disk, continuous with \(\tau\). At \(\tau=0\) it is exactly \(s\), a genuine wall point in the open core exterior. There the first gradient is nonzero. By the analytic implicit theorem on a real component the real wall is analytic there, and its complexification gives the common ambient graph. The common identity persists for every \(\tau<1\) along the simple roots by connectedness and overlapping implicit charts. At \(\tau=1\) the graph property at the strict ordinary point follows from Section 2, with nonisotropy by (9). All estimates were uniform in \(v\).

Any regular ordinary graph at \(y_*\) persists on an open set of frames with parameter bounded away from zero. Select the above feet with tangents converging to that frame. This gives two distinct ordinary graphs on the same frames for large \(j\), contradicting Section 2. Thus the local fact is proved.

### 9. The equatorial alternative

Let \(\partial H\) contain the equator and let \(H'\) be the other realizer. For all sufficiently small positive \(t\) outside a null set, the cost of Section 7 from \(H'\) alone is at least \(4\pi\). To justify a uniform range of parameters, at **each** horizontal angle select a radius \(>1\) where the ray changes side of \(H'\). Indeed it starts strictly in the material and ends outside, the wall intersections being isolated on compact subrays of radii \(>1\) by the analytic ray argument. There is a positive initial interval free of wall points. At a sign-changing meeting there is a nonconstant real intersection arc with the plane arbitrarily near, since opposite signs at close radii persist for nearby angles and the square-free argument in Section 7 applies. The meeting itself need not be a regular point of the reduced trace. The same nonidentity tests of Section 7 hold on its connected wall germ by using such a nearby arc in the chart. The finite root argument there covers an entire open angular interval about the selected angle up to the stated null projections. A finite subcover of the circle suffices. Hence (7) is an equality for almost every small positive \(t\).

In particular (5) is also an equality, and almost every angle on both circles has an ordinary limit. Indeed in the proof of (5) the inequality \(\min(1,s)<(1+s)/2\) is strict at every counted positive slope other than one, and the latter case had measure zero. Equality therefore makes the joint integral zero. Thus, fixing one such generic section, almost every equatorial foot has a regular ordinary graph of Section 2. By Section 8 the wall of \(H\) must coincide with the core wall near each such foot. The set of local coincidence on the equator is open and of full length. The trace vanishes on each of the corresponding **two-dimensional** neighborhoods on the core. This proves the strengthened assertion.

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


