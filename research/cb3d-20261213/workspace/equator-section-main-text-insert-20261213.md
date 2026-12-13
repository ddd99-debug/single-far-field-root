# Equatorial rigidity for a single prescribed plane without symmetry of the continuation core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0,\ |d|=1\) and any attainable column. Suppose the total from the real end has a Helmholtz continuation \(U\) to the own exterior of an auxiliary original smooth solid \(C\), smooth to its wall from outside. No boundary condition is imposed on this continuation. Suppose there is a closed ball containing \(\overline C\) whose sphere meets it in exactly a whole great circle \(L\). At each point of \(L\) the normal curvature of the wall in the tangent direction perpendicular to the circle is strictly larger than the reciprocal radius, with positive curvature for the sphere and the outward normal convention. Neither a rotation nor a reflection symmetry is required.

Continue \(F=U,\ G=\overline U\) holomorphically from real space. The following singularity assumption concerns this one pair. Write \(y\in\partial C,\ n=\nu_C(y)\), and let \(v\) be a real unit tangent. Call a target \(Z=y+\lambda(n+i v)\), \(0\ne\lambda\in\mathbb C\), ordinary when its real circle \(\mathcal C_Z=\{x:(Z-x)^2=0\}\) misses \(\overline C\) except at \(y\), with strictly positive second derivative of signed exterior distance on the circle in arclength there. Use bilinear squares and dot products. Take determinations reached from the real exterior along targets with circles missing \(\overline C\), using the same distance determinations in both kernels. Assume there is **no nonempty open set of frames** \((y,v)\) on which both entries at every frame extend holomorphically through every ordinary point of this generator on every such determination.

Then, for two distinct original realizers, **one of their boundaries must contain the whole circle \(L\)**. In particular if the trace of \(U\) is nonzero anywhere on \(L\), the prescribed column has exactly one original realizer. No regularity of the intersections of the actual walls with the particular plane of \(L\), or nonvanishing of their conormals there, is assumed. The result gives a conditional test and a necessary alternative. The core hypotheses have not been deduced for general columns.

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

<!-- insert ordinary argument -->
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


