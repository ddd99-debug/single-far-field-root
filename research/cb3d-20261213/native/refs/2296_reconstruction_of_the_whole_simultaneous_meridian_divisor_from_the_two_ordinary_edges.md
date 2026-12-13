# Reconstruction of all common meridian curves from ordinary contacts by Green reciprocity

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\) and the prescribed direction \(d=e_3\) in coordinates about the incident axis, normalizing the constant incident phase. Assume an attainable column has axially invariant end total and a single-valued real spatial Helmholtz continuation, smooth to the edge, outside a smooth rotational core \(C\) meeting that axis. The core has all the topology and regularity properties of an original solid and is natural: no real analytic Helmholtz germ through any of its boundary points agrees with the continuation nearby on the exterior side. No Dirichlet condition on the core is assumed.

Let \(K\) be the closed signed disk section in \(a=r+iz_{\rm ax}\), with signed radius and axial height, and \(\Phi\) the exterior conformal map of \(\mathbb C\setminus K\) to \(|w|>1\) fixing infinity with positive leading Laurent coefficient. Continue the total and its real-space conjugate from the physical diagonal to the product in independent \(a,b=r-iz_{\rm ax}\) on the double cover of the appendix. Use **disk** coordinates
\[
            x=1/\Phi(a),\qquad y=1/\overline{\Phi(\bar b)} .
\]
For \(x=\zeta\) on the unit circle record the opposite coordinate \(y=B(\zeta)\) of a simultaneous zero with \(0<|y|<1\), on either determination. Likewise at \(y=\eta\) on the circle record \(x=A(\eta)\) with \(0<|x|<1\). These ordinary contacts use smooth one-sided limits. Each is unique including its determination almost everywhere when present. Use partial functions, with integrals only over their respective sets of existence. They refer to the same information by conjugation and interchange. Write \(dm\) for normalized angle and
\[
     g(z,t)=\log\left|\frac{1-\bar t z}{z-t}\right|,\qquad
     p_z(\zeta)=\frac{1-|z|^2}{|z-\zeta|^2}\quad (|\zeta|=1).
\]

Then these ordinary data determine the **entire reduced union of common complex curves projected to the open product** (forgetting the square-root markings). More precisely there is \(r_0>0\) such that for almost every \(z\) in the unit disk and **all** \(|w|<r_0\),
\[
 \boxed{\displaystyle
 \sum_{y:\,(z,y)\ {\rm on\ the\ curves}} g(w,y)
    =\int p_z(\zeta)g(w,B(\zeta))\,dm(\zeta)
      -\int g(z,A(\eta))p_w(\eta)\,dm(\eta).}                        \tag{W1}
\]
Count each inverse point on the normalization of the reduced union, with projection multiplicity. Isolated zeros are not part of that union. The sum converges. Both integrals agree for **all** \(|z|,|w|<r_0\). No information on joint contacts is used in the right side, even in the presence of persistent joint arcs. In particular the right side at \(w=0\) is the sum of the log depths \(\log(1/|y|)\) over the entire fiber, not just a bound for the contribution from real walls.

Every actual realizer has its signed oval in the recovered real diagonal set together with \(\partial K\). This is an inverse statement for a conditional meridian problem. It does not infer that only one oval in that set can occur. It is not a general identification assertion for the original solids.

## Proof

### 1. Facts at the ordinary edges

Use the full no-escape theorem in the appendix and its included edge and geometry proofs. They show that the common curves stay in \(|x|,|y|\ge 4r_0\) for some small \(r_0>0\), on both sheets. Both projections are nonconstant on every component. The reduced union on the cover has a locally proper finite normalization; denote its normalized surface by \(\mathcal S\). Its image in the open bidisk is closed, since on compact subsets it avoids both missing coordinates and is the image under a finite cover. The nonidentity with one coordinate fixed, the ordinary uniqueness including sheets and simplicity for almost every edge angle, and the uniform finite count for the opposite coordinate in compact ranges are established in the included ordinary edge and weighted projection proofs. At almost every ordinary contact which is present, a common graph actually reaches the contact. In detail, at simple contacts the implicit graph for the selected entry is smooth to the edge and holomorphic in the interior, and the other entry vanishes along the graph if it vanishes there on a positive-length set of edge angles. This is the one-variable boundary uniqueness argument in the appendix, applied on countably many charts; charts with only null sets of such contacts can be discarded. In particular the ordinary values satisfy \(|A|,|B|\ge4r_0\) almost everywhere. The partial functions are measurable by compact projection and countable exhaustion as in the appendix.

For clarity, all uniform finite counts used below concern only a coordinate confined to a compact subannulus of the disk. For a fixed other edge value, cover that compact subannulus on the cover by finitely many coordinate disks with boundaries free of zeros of an entry nonidentical in that coordinate. The argument principle and smooth dependence to the edge bound the number locally, then uniformly by compactness. The same argument works for the other variable in the interior. Each inverse branch costs at least its projection degree, by analytic divisibility or approximation by regular values. The coordinate near zero is irrelevant by the no-escape bound.

### 2. A positive truncation

Fix \(|w|<r_0\). For \(s>0\) use
\[
                    F_s(z)=\sum_{x=z}(g(w,y)-s)_+
\]
on \(\mathcal S\). This is bounded for fixed \(s\), continuous, subharmonic and identically zero on \(|z|<4r_0\). Indeed \(g(w,y)\) is positive harmonic on the relevant annulus, vanishes at the circle and has its pole away from the curves. The finite counts and continuity with multiplicities over each local branched map give these conclusions. At almost every radial boundary point the trace is
\[
                      f_s(\zeta)=(g(w,B(\zeta))-s)_+
\]
or zero at absence. This follows from compactness where the summands are active and the unique simple graph just described. The limiting trace is zero also where the weight passes through zero.

Write \(\nu_s=(2\pi)^{-1}\Delta F_s\) in the disk. For levels chosen regular for \(g(w,y)\) on \(\mathcal S\), this positive measure is the projection by \(x\) of
\[
          \frac1{2\pi}|\nabla g(w,y)|\,d\ell
                       \quad\hbox{on }g(w,y)=s
\]
in conformal coordinates on the surface. This is integration by parts with a lifted compact test, using the jump formula for the positive part. The relevant region stays compact because of the test and the \(y\) cutoff. Critical values to omit are at most countable since the inverse points of \(y\) are nonconstant holomorphic branches and the disk Green function has no critical point away from its pole. Equivalently project the level to the \(y\) disk, where its measure is normalized angle under
\[
                   y\longmapsto T_w(y)=(y-w)/(1-\bar w y)
\]
on the circle \(|T_w(y)|=e^{-s}\), counted over all inverse points.

Thus as \(s\downarrow0\) through regular levels, vaguely in the open disk,
\[
                          \nu_s\ \longrightarrow\
                  \nu_w=A_*(p_w(\eta)\,dm(\eta)).                    \tag{W2}
\]
Indeed for a continuous compactly supported test the relevant \(x\)'s are in a compact annulus, their count uniformly bounded. For almost every limiting angle the sum converges by the same unique simple contact assertion and compactness; the target approaches on a smooth arc via \(T_w^{-1}\). The angle change on the boundary is exactly \(p_w(\eta)\). This proves (W2) by dominated convergence.

### 3. Why no mass disappears at a joint edge

The disk representation gives
\[
        F_s(z)=\int p_z f_s\,dm-\int g(z,t)\,d\nu_s(t).                \tag{W3}
\]
Indeed first take smaller concentric disks, use the Green formula for the continuous subharmonic function there and let their radii tend to one. Boundedness for fixed \(s\) and the almost-everywhere radial limits handle the Poisson integral, and the Green kernels increase. In particular below the lower radius, for every \(|z|<r_0\), the left side is zero. Using (W2) on compact parts and positivity, and letting \(s\downarrow0\), gives
\[
       \int g(z,A(\eta))p_w(\eta)\,dm(\eta)
                  \le \int p_z(\zeta)g(w,B(\zeta))\,dm(\zeta)
                         \qquad (|z|,|w|<r_0).                       \tag{W4}
\]
Interchange the two coordinates and the test points. The same proof gives the reverse inequality. This is exactly the asserted identity near the two disk centers.

In particular for \(z=0\) the measures \(g(0,t)\nu_s(dt)\) have total masses tending to the mass of \(g(0,t)\nu_w(dt)\), by (W3) and equality in (W4). Since all are supported off \(|t|<4r_0\), this and vague convergence give tightness of the weighted measures as \(s\downarrow0\). No bound on the unweighted count at the joint edge has been assumed.

For fixed \(w\) we may now pass to the limit in (W3) distributionally on the whole disk. For any smooth compact test \(\chi\), the map
\[
                    t\longmapsto \int \chi(z)g(z,t)\,dA(z)
\]
is continuous in the open disk by local log integrability, and \(O_\chi(g(0,t))\) at the edge by the formula for the kernel. This handles the Green term by (W2) and weighted tightness. The Poisson term converges locally uniformly by dominated convergence, since \(g(w,B)\) is bounded on the ordinary range. Moreover \(0\le F_s\le\sup g(w,B)\) by (W3), using zero as bound if there are no ordinary contacts. Consequently monotone convergence on the fibers and bounded convergence in the disk prove (W1) for almost every \(z\). No statement about continuity of the infinite sum in the base coordinate is required.

Take a countable dense set of \(w\)'s including zero, discarding just one null set of \(z\)'s. The sum at zero is finite. Thus the left side converges locally uniformly in \(w\) near zero by comparability of \(g(w,y)\) with \(g(0,y)\) on the indicated annulus, for example by Harnack. Both right side integrals are continuous in \(w\) there, since the second integral is finite at zero for the retained \(z\)'s and the Poisson kernels are locally uniformly bounded. This gives the simultaneous assertion for every \(|w|<r_0\).

### 4. Recovery

For each retained \(z\) the left side of (W1) defines a harmonic function of \(w\) on the unit disk off the discrete fiber. On compact subsets the tail converges locally uniformly by the same Green bound, since its points approach the unit circle and \(\sum\log(1/|y|)<\infty\). At any inverse value it has a logarithmic pole with coefficient equal to its multiplicity. The harmonic germ at zero therefore determines that multiset: any two possible lists give equal harmonic functions on the connected complement of both discrete lists, and comparison at their poles forces equality with multiplicities. This is uniqueness of recovery without a stability assertion.

The union over the full-measure set of recovered base values has closure in the open bidisk equal to the whole projected reduced union, by closedness and openness of the nonconstant local projections on the normalization. This also gives the same determination if comparing two possible curve sets having the same partial maps almost everywhere, by taking the smaller of the two radii and a common full-measure set. Thus the radius need not be independently supplied. The actual realizer assertion follows from the real jump proof of the appendix: off the core every regular nonpolar wall arc lifts to a common branch on the physical determination. The remaining points off the core follow by closure, since the axial poles and isolated critical points in open meridian charts do not contain arcs. The diagonal in disk coordinates is \(y=\bar x\). No marking of an arbitrary recovered branch has been used to declare it a physical wall.

## Appendix. No escape, ordinary edge estimates and real meridian geometry



# No escape to infinity of any common zero curve in an axial meridian product

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take any fixed \(k>0\) and \(d=e_3\), in coordinates about an axis parallel to the incidence, normalizing the constant incident phase. Suppose an attainable column has a rotationally invariant end total with single-valued real spatial Helmholtz continuation \(U\) in the exterior of a smooth rotational core \(C\), smooth to the edge. This core has the topology and regularity hypotheses of an original solid, and meets the axis. It need not be natural (nonextendible), analytic or a Dirichlet wall. For instance the theorem applies with **any** original rotational solid meeting its incident axis as the core of its own datum.

Let \(K\) be the closed signed disk section of \(C\), in \(a=r+iz\) with signed radius \(r\) and axial height \(z\), and \(E=\mathbb C\setminus K\). Use the continuation of \((U,\bar U)\) from the real exterior into independent \((a,b)=(r+iz,r-iz)\in E\times\bar E\) on the two-sheeted cover of the appendix. A bar on the plane set means its complex conjugate. There is a **single finite constant** such that
\[
                               |a|+|b|\le C_*                          \tag{T1}
\]
on the reduced union of all the one-dimensional components of the simultaneous zero set, including both determinations. Isolated common zeros are not included in the assertion.

In particular on a smooth natural core as in Appendix I the ordinary-contact measure of that appendix has bounded plane support. Thus the sum of excess volumes in its volume test always has a finite upper bound given by that integral, without any a priori hypothesis on contacts. This is a conditional result on a single prescribed column. It does not exclude several realizers in general.

## Proof

### 1. Geometry and the two estimates on the covering

Write \(s_+,s_-\) on a chosen determination for the two entries after subtracting their respective incident planes
\[
                         p_\pm=\exp(\pm k(a-b)/2).
\]
Use \(g(\zeta)=\log|\Phi(\zeta)|\) for the exterior Green function of \(K\), with \(\Phi\) the conformal map to \(|w|>1\) fixing infinity, and \(\widehat\Phi(b)=\overline{\Phi(\bar b)}\). The signed disk geometry follows by the rotational quotient argument of Appendix II, Section 1 applied to the core itself. We use the continuation, smooth limits and estimates in Section 2 of Appendix II (the joint incidence proof appended in full at the end of Appendix I). There the letters are \(\alpha,\beta\) for \(a,b\). Only smooth continuation up to the edge is used for these facts: extend the outgoing part smoothly by rotational extension, represent by its compact source flat on the edge, and transport the angular integrals. Neither naturalness nor zero trace is needed in that section. Here are the particular estimates we use.

* For \(|a|\) large and \(b\) in any fixed bounded range up to the edge, on either determination,
\[
                          |s_\pm(a,b)|\le C e^{C\sqrt{|a|}} .         \tag{T2}
\]
The arbitrary argument version is in the proof of (6) there. The same estimate holds with the roles reversed.
* At comparable sufficiently large moduli, on either determination, \(|s_+s_-|=O(1/|ab|)\), with the constant allowed to depend on comparability. Indeed the same square root in the two opposite radiation factors differs from a common \(\sqrt{ab}\) by a bounded amount. In particular on simultaneous zeros with \(|a|\to\infty,\ |b|\le |a|\), uniformly \(|b|=o(|a|)\) and \(|\Re a|=o(|a|)\) by (6)–(7) there. For bounded \(b\) the latter bound improves to \(C\sqrt{|a|}\) directly from (T2) and the two opposite planes.

Both projections on each normalized common curve are nonconstant, by continuation in the other variable to the growing-plane end. We work on the normalization \(\mathcal S\) of the reduced common curves, with locally proper finite normalization map. All counts over regular projection values count distinct inverse points on this surface. At a critical point the local projection degree is used.

### 2. Projecting to the large coordinate

For \(|a|\) sufficiently large define
\[
                         P(a)=\sum_{|b|<|a|}g(\bar b)
\]
on the fiber of \(\mathcal S\). On this portion the cut separating the two coordinates stays in a region with no zeros. We claim that \(P\) is nonnegative with the bound
\[
                              P(a)\le C\sqrt{|a|}.                   \tag{T3}
\]
To see summability take, for fixed \(a\), the holomorphic function of \(b\)
\[
                        D_a(b)=\prod_{\rm sheets}(1-s_+s_-)
\]
on the exterior. This is single valued by taking both determinations. On the circle \(|\widehat\Phi(b)|=|a|\) and an annulus of fixed relative width about it the function differs from one by \(O(|a|^{-2})\). Its log modulus there has constant circular mean in the conformal variable, by a single-valued logarithm and its Laurent expansion. At \(0<\log|\widehat\Phi(b)|<1\) the upper bound for the log modulus is \(C\sqrt{|a|}\) by (T2). The circular mean as a function of log radius is convex and its distributional second derivative counts zeros by their log radii with multiplicity, by the one-variable Jensen formula on annuli. Hence for small \(t>0\) the sum of \(g(\bar b)-t\) at zeros between levels \(t\) and \(\log|a|\) is at most \(C\sqrt{|a|}+O(1)\), by integrating from the outer constant mean. Every common branch in our sum is below this upper level by the comparability exclusion. It costs at least its projection multiplicity in the divisor of \(D_a\): on a sheet its reduced defining equation divides \(1-s_+s_-\) by analytic divisibility, and intersection with the fixed fiber counts that branch degree. Equivalently use Weierstrass factorization and count nearby regular inverse points. Letting \(t\) decrease gives the upper bound.

For fixed \(t>0\) replace the summands by \((g(\bar b)-t)_+\). Locally only finitely many charts are needed, since the relevant \(b\)'s are confined to a compact part of their exterior and the fixed fiber is discrete. Each sum over a local finite map is continuous subharmonic, by subharmonicity off the branch values and continuity with multiplicities there. Denote these continuous subharmonic truncations by \(P_t\), bounded above by the same right side as (T3). No continuity of their increasing limit is needed.


For every \(n>0\) we have \(P(a)=O_n(|a|^{-n})\). Indeed sufficiently far out the support of \(P_t\) lies within two arbitrarily narrow sectors about the imaginary semiaxes, independently of \(t\). On a sector with central argument \(\theta_0\) and small half-angle \(\delta\), put \(\rho=|a|,\ \theta=\arg a-\theta_0\). For \(l>\max(n,1)\) take \(\delta\) small enough that \(\cos(l\theta)\ge 1/2\) on the sector and take its boundary rays strictly outside the support. Compare on truncated sectors with the positive harmonic function
\[
                         (C_l\rho^{-l}+\epsilon\rho^l)\cos(l\theta).
\]
The first term dominates at a fixed sufficiently large inner radius by (T3), the second at arbitrarily large outer radii. Let the outer radius increase, then let \(\epsilon\downarrow0\), and take the increasing limit of \(P_t\). This proves the claim.

In particular all the \(b\)'s in the sum are now bounded and approach their edge uniformly. Thus \(|\Re a|\le C\sqrt{|a|}\) there. In each of the two sectors change variables to \(\zeta=\sqrt{\mp i a}\) with positive real part, choosing the sign according to the semiaxis. The support for \(\Re\zeta\) large lies in \(|\Im\zeta|<C_1\). On the strip of width \(2(C_1+1)\) compare \(P_t(\pm i\zeta^2)\) with
\[
                 (C_2 e^{-\gamma\Re\zeta}
                      +\epsilon e^{\gamma\Re\zeta})\cos(\gamma\Im\zeta)
\]
with small enough fixed \(\gamma>0\) that the cosine is at least \(1/2\). The same comparison gives constants \(c,C>0\) with
\[
             g(\bar b)\le P(a)\le C e^{-c\sqrt{|a|}}\qquad
                       (|a|\ \text{large},\ |b|<|a|) .                \tag{T4}
\]
This proof used only the two estimates of Section 1.

### 3. The angular size of the opposite projection

In fact the set of angles \(\psi=\arg\widehat\Phi(b)\) occurring on these points with \(R\le |a|\le2R\) has length at most \(C e^{-c'\sqrt R}\) for some \(c'>0\). A narrow collar alone would not give this assertion.

Choose a smooth nonnegative cutoff \(\chi(a/R)\), equal to one on \(R\le |a|\le 2R\), supported in \(R/2<|a|<4R\). Project in the **opposite** direction now, using the disk variable \(\xi=1/\widehat\Phi(b)\). Sum this cutoff on the fiber of \(\mathcal S\) with \(|b|<|a|\) to get \(F(\xi)\). This is a continuous nonnegative function, zero off \(1-|\xi|\le\eta=C e^{-c_0\sqrt R}\) by (T4). Continuity inside the disk uses the finite local projection on the compact cutoff, with branch multiplicities and no terms near the separating cut. In particular \(F\) is defined as zero about the disk center. Its distributional Laplacian is a signed measure satisfying
\[
           \int_{|\xi|<1}(1-|\xi|)\,d|\Delta F|(\xi)
              \le \frac{C}{R^2}\int_{R/2<|a|<4R} P(a)\,dA(a)
              \le C\eta ,                                            \tag{T5}
\]
adjusting constants and decreasing \(c_0\) as needed. Indeed the Laplacian is the pushforward of the Laplacian on the normalization applied to the cutoff. Pair against a compactly supported smooth test in the disk, pull back by \(\xi\), integrate by parts on the surface and then project in \(a\). The region used is compact after intersecting the two supports and \(1-|\xi|\le g(\bar b)\). The argument is conformally invariant also at critical points by the area formula and smooth pullback. This avoids assuming any bound on the unweighted number of \(b\)'s.

We explain the weak maximal estimate needed for (T5). On any subdisk of radius \(\rho\) close to one, say \(3/4<\rho<1\), the circle mean of \(F\) on its boundary is at most \(C\eta\) by Jensen applied to the signed Laplacian with \(F(0)=0\), since \(\log(\rho/|\xi|)\le C(1-|\xi|)\) on the relevant support. Rescale the subdisk to the unit disk and use its boundary Poisson integral plus the positive Green potential of the absolute Laplacian, with the usual \(1/(2\pi)\) factor. This bounds the rescaled \(F\) above. One can carry this out first for smooth convolutions on a neighborhood of the closed subdisk. Their weighted bounds on the subdisk, with weight \(1-|\xi|/\rho\), have upper limit at most \(C\eta\), by (T5) and continuity of the weight extended by zero. They vanish near the center for small convolution radii and converge uniformly there and on the whole closed subdisk.

For any nonnegative boundary measure of mass \(m\) the angular measure where its Poisson integral ever exceeds a fixed positive constant along a radius is \(O(m)\), by the Hardy–Littlewood maximal inequality on the circle (sum the kernel on doubling arcs). The analogous bound holds for the positive Green potential of a measure \(\nu\), with \(m=\int (1-|w|)\,d\nu(w)\) when the source is confined to \(|w|\ge1/2\). To see this, write \(z=r e^{i\theta},\ w=t e^{i\phi},\ s=1-r,\ u=1-t\) and \(l\) for the circular angle distance. The kernel is
\[
                 \tfrac12\log\!\left(1+
                    \frac{(1-r^2)(1-t^2)}{|z-w|^2}\right).
\]
For \(r<1/4\) it is \(O(u)\). For \(r\ge1/4\), except when \(s/2<u<2s,\ l<u\), it is bounded by \(C u s/(s^2+l^2)\) by the distance formula. The corresponding integrals are controlled by the angular maximal function of the projection of \(u\,d\nu\). The exceptional part is at most \(C{\bf1}_{l<u}\log(Cu/l)\), independent of \(r\) and of angular integral \(O(u)\). Integrate in \(w\) and use Markov's inequality. This proves the stated bound for the supremum of the Green potential.

The estimates applied to the convolutions, with a threshold smaller than one, show that the angular measure on which \(F\) reaches one inside the subdisk is \(O(\eta)\), uniformly in \(\rho\). Increase \(\rho\) to one. Since every point under consideration gives a value at least one and the disk coordinate merely reverses the angle, the claimed angular estimate follows.


### 4. A common limiting boundary trace on very long paths

Suppose (T1) fails. By interchanging the two entries and conjugating and interchanging coordinates if needed, take points with \(|a|\to\infty,\ |b|<|a|\). Fix \(R_0\) sufficiently large. Each such point is joined in \(\mathcal S\) to \(|a|<2R_0\) by a path in \(|a|>R_0,\ |b|<|a|\). Otherwise the positive harmonic \(g(\bar b)\) on its open connected component would attain a positive maximum in the interior. Indeed any positive superlevel is compact there by (T4), local properness, the gap at the separating cut and the presumed distance from the inner boundary. The function cannot be constant, since the projection is nonconstant. Open connected components of the Riemann surface are path connected.

After a subsequence the large endpoints have \(a\) tending up a fixed imaginary semiaxis \(i\tau\mathbb R^+\) with \(\tau=\pm1\), and \(b\to b_0\) on the edge. Write \(t=\tau\Im a\) on the paths. For each fixed large \(R\), on the portion from the large endpoint down to the first \(t=R/2\), we have
\[
       |\Re a|\le C\sqrt t,\qquad
                         |b-b_0|\le C e^{-c_3\sqrt R}                \tag{T6}
\]
for all sufficiently far members of the subsequence, depending on \(R\). Indeed the first bound follows from Section 2. On the whole portion \(|a|\ge R/2\); the angles of the \(b\)'s range over a connected set, hence its diameter is bounded by the sum of the Section 3 bounds on all dyadic shells starting with \(R/2\), at most \(C e^{-c_3\sqrt R}\) after adjustment. Use also (T4), smoothness of the inverse conformal map to the edge, and convergence of the endpoint to within that tolerance for each fixed \(R\). The sign of the determination in the product of a narrow sector at large \(a\) and a small edge chart about \(b_0\) can be taken fixed by subsequence: these sets are simply connected and all the indicated path portions lie there once \(R\) is sufficiently large. No convergence of the paths is required.

On this determination put
\[
 f_\pm(a)=s_\pm(a,b_0),\qquad
 \Lambda=\lim_{\delta\downarrow0}\limsup_{\substack{|a|\to\infty\\
         |\arg(a/(i\tau))|<\delta}}
       |a|^{-1/2}\log\max(1,|f_+(a)|,|f_-(a)|).
\]
Both are holomorphic sectorial traces with \(0\le\Lambda<\infty\) by (T2). For every \(\epsilon>0\) there is a small fixed \(\delta>0\) such that for large \(R\) on \(|a-i\tau R|\le 10\delta R\),
\[
    |f_\pm|\le e^{(\Lambda+\epsilon)\sqrt R},\qquad
    |s_\pm(a,b)-f_\pm(a)|
          \le e^{(\Lambda+2\epsilon-c_3)\sqrt R}
          \quad\text{if } |b-b_0|\le C e^{-c_3\sqrt R}.              \tag{T7}
\]
The second estimate with the **same** leading rate is important. For the first take a narrow sector containing this disk, using the definition of \(\Lambda\) with \(\epsilon/4\) and taking \(\delta\) small enough to absorb the radius ratio. We have the same bound on a path from a fixed \(a_*\) well out on the central ray to each point, first along that ray and then horizontally at the final height, allowing a fixed bounded initial interval. Take \(\delta<1/40\).

For the second use the meridian equation for \(Z=\sqrt{(a+b)/2}\,s_\pm\):
\[
                  Z_{ab}=-\tfrac14(k^2+(a+b)^{-2})Z .
\]
It follows by differentiation from the rotational Helmholtz equation also for the individual scattered parts, since the planes solve it. On the paths the coefficient is bounded. Join \(b_0\) to \(b\) by a path in the closed side of length \(O(e^{-c_3\sqrt R})\), possible in the smooth chart. Integrate the equation over the product of path prefixes. The supremum of \(|Z|\) there is bounded by \(C\sqrt R\,e^{(\Lambda+\epsilon)\sqrt R}\) plus \(O(R e^{-c_3\sqrt R})\) times that same supremum, using smooth bounded traces at \(a_*\). After absorption the difference \(Z(a,b)-Z(a,b_0)\) is bounded by the difference at \(a_*\), of order \(O(e^{-c_3\sqrt R})\), plus the product of the path lengths, coefficient bound and the obtained supremum bound. Dividing by the square root at the endpoint, including the variation of that factor, proves (T7) after absorbing polynomial factors.

### 5. A strip of small logarithmic derivative

We recall the elementary disk estimate used next. On a disk of radius \(4D\) about \(a_c\), assume a holomorphic \(F\) satisfies
\[
                  \log|F|\le U_*,\qquad \log|F(a_c)|\ge U_*-M,
                       \qquad M\ge1 .
\]
In \(|a-a_c|\le D\) there are estimates using at most \(C M\) points \(a_j\) in the disk of radius \(3D\):
\[
 \begin{split}
 \log|F(a)| &\ge U_*-CM-\sum_j\log^+\frac{C D}{|a-a_j|},\\
 |F'(a)/F(a)| &\le CM/D+\sum_j |a-a_j|^{-1}.                         \tag{T8}
 \end{split}
\]
Indeed Jensen bounds the number of zeros with multiplicities in the \(3D\) disk by \(CM\). Divide out their disk Blaschke factors using an intermediate radius between \(5D/2\) and \(3D\) avoiding zeros and only the zeros inside it. The log modulus of the quotient is harmonic, bounded above by \(U_*\) by boundary values, and its deficit at the center is at most \(M\). Harnack and the interior derivative estimate give the requisite bounds for the quotient on the inner disk. Each removed factor has modulus at least \(|a-a_j|/(CD)\) there and logarithmic derivative at most \(1/|a-a_j|+C/D\), proving (T8).

We will use an entire horizontal strip of fixed **height** \(H=2\pi/k\), within the region \(|\Re a|\le C\sqrt R\) of (T6), increasing \(C\) for \(t\) close to \(R\). Its lower height in the \(t\) coordinate will be \(t_0\) in an interval \(I\) centered at \(R\) of length comparable to \(D\), where \(D\) is a fixed small positive fraction of \(R\). The rectangles \(t_0\le t\le t_0+H\) lie in the inner disk of (T8) in each application below. We detail the selection for one or two lists of zeros with total count \(O(\sqrt R)\). Exclude \(t_0\) within \(H+2\) of any projected height \(\tau\Im a_j\); this removes length \(O_H(\sqrt R)\). On the remainder the average in \(t_0\) of the upper bound for the inverse-distance sum, uniformly throughout the rectangle, is \(O(\sqrt R\log R/D)=o(1)\), by one-dimensional integration of \(1/(|t_0-\tau\Im a_j|-H)\) when the distance exceeds \(H+2\). For the log sum the corresponding average is at most a constant times the number of points, by integrating the log singularity on scale \(D\). This constant is absolute for the fixed ratios \(|I|/D\) used below. Thus there are choices with uniform logarithmic derivative \(o(1)\) when \(M=O(\sqrt R)\), and with the indicated log sum at most a fixed multiple of the number of zeros. This follows by Markov's inequality, keeping a fixed positive proportion for the log bound and losing only a vanishing proportion for the derivative bound.


### 6. The plane cannot follow the trace

Suppose first \(\Lambda>0\). Choose \(\epsilon>0\) small compared with \(\Lambda,c_3\) and the absolute disk constants below, then choose \(\delta\) for (T7). There are arbitrarily large \(R\) and points \(a_c=i\tau R+o(R)\) for which one of \(F=f_+,f_-\) has
\(\log |F(a_c)|\ge(\Lambda-\epsilon)\sqrt R\),
by the definition of \(\Lambda\) and taking points approaching the central angle. Apply (T8) with \(D=\delta R\), \(U_*=(\Lambda+\epsilon)\sqrt R\) and \(M=2\epsilon\sqrt R\). Use \(|I|=D/2\), so the rectangles lie in the inner disk for large \(R\). Section 5 gives on one such rectangle
\[
                 |F'/F|=o(1),\qquad
                 \log|F|\ge(\Lambda-C_4\epsilon)\sqrt R
\]
with absolute \(C_4\) independent of \(\epsilon,\delta\). Take \((C_4+3)\epsilon<c_3\) and \(C_4\epsilon<\Lambda/2\). On a path from Section 4 at this scale the corresponding scattered entry on this rectangle must therefore be \(F(a)(1+o(1))\), uniformly, by (T7).

If \(\Lambda=0\), fix \(\epsilon<c_3/4\). The errors in (T7) tend to zero absolutely. On the disk \(|a-i\tau R|\le \delta R/8\) discard a sign if its \(\sup |f_\pm|\) there is less than \(1/4\). For each retained sign choose a center there of modulus value at least \(1/4\). Use (T8) for both retained signs with \(D=\delta R\), \(U_*=\epsilon\sqrt R,\ M=U_*+\log4+1\), and the same interval of length \(D/2\) about \(R\). The rectangles are contained in both inner disks, and we obtain a common rectangle of logarithmic derivative \(o(1)\). For the discard test we need the rectangle also in the smaller disk. To ensure this, in this zero-rate case take instead \(|I|=D/8\) throughout the selection for the retained signs. The same estimates hold, and even the closed rectangle lies in the smaller disk for large \(R\). This selection is arbitrary if both signs are discarded.

At each such scale use a path satisfying (T6). It has a subpath crossing from \(t=t_0\) to \(t=t_0+H\) within the closed rectangle, by continuity and the bound on the real part, reversing the path if necessary. For \(\Lambda>0\) keep the sign selected above. For \(\Lambda=0\) choose at its first point a sign for which \(|p_\pm|\ge1\), possible since their product is one. The sign is retained and \(|F|\ge 3/4\) there for large \(R\), since \(s_\pm=-p_\pm\) on the path and (T7) holds.

We justify comparison along the crossing even if the path has very large length. Between its initial point \(a_1\) and any point \(a\) of the subpath, use a straight segment **in the rectangle** for \(F\), giving
\[
       \left|\log|F(a)|-\log|F(a_1)|\right|\le o(1)|a-a_1|.
\]
In the zero-rate case restrict first up to the first point with \(|F|=1/2\), if any. In either case the selected scattered entry on this part is \(F(1+o(1))\) at all path points. Comparing to the corresponding plane, and using (T6), gives
\[
                \frac{k}{2}|\Re(a-a_1)|\le o(1)|a-a_1|+o(1).
\]
Since the height change is bounded by \(H\), this implies \(\Re(a-a_1)=o(1)\) uniformly. The log modulus change is \(o(1)\), so the stopping value in the zero-rate case cannot occur. Thus the comparison holds on the entire crossing. At its other end \(a_2\), integrating the complex logarithmic derivative on the straight segment gives \(F(a_2)/F(a_1)=1+o(1)\). But for the corresponding plane the endpoint ratio tends to \(\exp(\pm i\tau kH/2)=-1\). This contradicts exact cancellation at both ends. It proves (T1).

### 7. Consequence for the ordinary-contact measure

Under the additional smooth natural-core hypothesis, Section 3 of Appendix II proves more than the count used in Appendix I. A positive angular measure of one-coordinate contacts in a prescribed open range of the other variable supplies a common curve germ with interior points in that range. Indeed one restricts to positive measure on one of the countably many simple graph charts there and uses one-variable boundary uniqueness on the graph. Consequently for \(\lambda\) in Appendix I no positive mass can lie beyond (T1). The support in the plane is bounded. Its mass is at most \(2\pi\), and \(J(g)\) from that appendix is bounded there after continuous extension to the edge, giving the finite bound claimed.

## Appendix I. The ordinary projection and its test for all realizers



# Ordinary contacts alone bound the sum of the volumes of all realizers outside a natural axial core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\) and \(d=e_3\), choosing Euclidean coordinates about an axis parallel to the incident direction and normalizing the constant incident phase. Suppose one attainable column has rotationally invariant end total and a single-valued real spatial Helmholtz continuation \(U\) in the exterior of a smooth rotational core \(C\), smooth up to that core from the fluid side. The core has all the topology and regularity hypotheses on original solids, meets the axis, and no real analytic Helmholtz germ through any point of its wall agrees with this continuation nearby on the exterior side. No zero trace is assumed there.

Let \(K\) be the closed signed disk section of \(C\), in \(\alpha=r+iz\) with signed radius \(r\) and axial height \(z\), and \(E=\mathbb C\setminus K\). Use the continuation of \((U,\bar U)\) from the real exterior into independent \((\alpha,\beta)\in E\times\bar E\) on the two-sheeted cover in the appendix, with \(\bar E\) denoting the conjugated open set. Put
\[
 g=\log|\Phi|,\qquad \Phi:E\longrightarrow\{|w|>1\},
\]
using the exterior conformal map normalized at infinity. We use boundary values and derivatives from the open side. Write \(\beta(\psi)\) on \(\partial\bar E\) in angle \(\psi=\arg\overline{\Phi(\bar\beta)}\).

For each \(\psi\) consider all zeros of the pair with \(\beta=\beta(\psi)\) and \(\alpha\in E\) on either determination, using the smooth edge values. There is **at most one** counting sheets for almost every angle. Write \(P(\psi)=\alpha\) there if present. Let \(\lambda\) be the image by \(P\) of \(d\psi\) restricted to this set of existence, ignoring the exceptional null set. Its mass is at most \(2\pi\). In particular this measure uses **only** contacts at which the first coordinate stays in the open exterior.

Every original realizer \(H\) contains \(C\) and has a signed meridian oval \(\Gamma_H\). The following estimates hold for every finite set of distinct realizers of the given column, with no restriction on trace contacts or the number and dynamics of simultaneous approaches to both edges.

1. For every continuous nonnegative subharmonic function \(q\) in \(E\), continuous with value zero at \(\partial K\) and of at most polynomial growth at infinity,
\[
         2\sum_H\int_{\Gamma_H\setminus\partial K}
                       q(\alpha)|\partial_n g|\,ds
                             \ \le\ \int_E q\,d\lambda ,              \tag{S1}
\]
where \(n\) points out of the oval. In particular if \(\lambda\) has bounded support in the plane, every entire section lies in the filled hull of \(K\cup\operatorname{supp}\lambda\), i.e. the compact set with all bounded complementary components filled in.

2. Define, for \(s\ge0\),
\[
  M(s)=\max_{0\le g(\alpha)\le s}
                \frac{\pi|\Re\alpha|}{|\nabla g(\alpha)|^2},\qquad
  J(\rho)=\int_0^\rho M(s)\,ds,\qquad
                         B=\tfrac12\int_E J(g)\,d\lambda .
\]
The maximum includes the edge of the exterior. Then
\[
                          \sum_H |H\setminus C|\le B .                \tag{S2}
\]
The integrals on the right in (S1) and (S2) may take the value \(+\infty\). If \(B<\infty\), the number of original realizers is at most
\[
                    1+\left\lfloor B/V_k\right\rfloor,\qquad
                  V_k=\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3 .
\]
In particular \(B<V_k\) gives uniqueness at this single experiment, even when many joint contacts occur. If \(\lambda=0\) the realizer has to be the core.

The axial natural-core assumption and the quantitative test on the ordinary contacts have not been established for general data.

## Proof

### 1. Geometry and choice of the test

We include the earlier unweighted proof as an appendix for the analytic continuation and local geometry. In Sections 1–3 there, every realizer is rotational and contains \(C\), the actual \(U\) agrees with each of its totals on the whole own exterior, and the two-sheeted meridian pair has smooth one-coordinate edge limits. The ordinary contact result in Section 3, with the coordinates interchanged, gives the asserted almost-everywhere count. In addition, almost everywhere a contact is simple in the open coordinate for one of the entries. The contact relation over compact parts of the open coordinate is closed on the cover. Exhaust by compact sets, using countably many local charts. Existence and the inverse images of open sets on the unique-contact part are measurable by compact projection and countable union. The same procedure for two distinct points separated by a positive distance on compact parts gives measurability of the multiple-contact set.

On the normalization \(\mathcal S\) of the reduced union of common curves on this cover set
\[
          u=g(\alpha),\qquad v=g(\bar\beta),\qquad
          f=\min(u,v),\qquad \mu=-\Delta f\ge0.
\]
Both \(u,v\) are positive harmonic by Section 2 of the appendix, with nonconstant projections. We use Laplacian times area in conformal parameters. Section 7 there gives, along each realizer off the core, density \(2|\partial_n g|\) for the jump measure in the \(\alpha\) coordinate wherever the normal derivative is nonzero, apart from a length-null set. Distinct ovals cannot count the same positive length. Thus to prove (S1) it suffices to show \(\int_{\mathcal S}q(\alpha)\,d\mu\le\int_E q\,d\lambda\).

The estimate at infinity (Section 2, proof of (7)) says that at simultaneous zeros escaping in modulus the smaller coordinate modulus is little-oh of the larger and the real part of the larger coordinate is little-oh of its modulus. Choose a positive integer \(l\) with \(4l\) larger than the polynomial growth exponent of \(q\). Then the harmonic function on \(\mathcal S\)
\[
                  L=C_0+\Re(\alpha^{4l}+\beta^{4l})
\]
is at least one for a suitable constant \(C_0\), and is asymptotic to the larger modulus to the power \(4l\) at infinity. Use the weight
\[
                       Q_\epsilon=(q(\alpha)-\epsilon L)_+
\]
with \(\epsilon>0\). This is continuous nonnegative subharmonic on \(\mathcal S\). Its support is confined to bounded coordinates and, crucially, to the first coordinate in a compact subset of \(E\), because \(q\) tends to zero at the edge and \(L\ge1\). The same bounds hold in limits on its support. This subtraction avoids a product of subharmonic cutoffs and removes simultaneous boundary approaches without a valence estimate.

### 2. Integrating the weighted jump

For all sufficiently small regular \(t>0\), on the support of \(Q_\epsilon\) the set \(f=t\) is just \(v=t\) and \(u>t\). Indeed \(u\) is bounded below there. Choose \(t\) avoiding the countably many critical values of \(v\). We have
\[
          \int_{\{f>t\}}Q_\epsilon\,d\mu
               \le \int_{\{v=t\}}Q_\epsilon|\nabla v|\,ds .          \tag{S3}
\]
To verify this use the distributional Laplacian of \((f-t)_+\), which on a neighborhood of the weight support equals \(-{\bf1}_{\{f>t\}}\mu\) plus the positive jump of density \(|\nabla v|\) at \(v=t\). This follows by the usual harmonic level computation there and locality elsewhere. Pairing with the weight equals the integral of \((f-t)_+\) against \(\Delta Q_\epsilon\), hence gives a nonnegative value. For rigor the intersection of the two closed supports is compact, by properness on compact parts of the open product. Insert a smooth compact cutoff one near the intersection on \((f-t)_+\). Its derivatives introduce no terms on the weight support. A continuous function with measure Laplacian and compact support can be approximated uniformly here with weakly convergent measure Laplacians of uniformly bounded variation: decompose with a smooth partition in conformal charts and convolve there. The cutoff function times \((f-t)_+\) is locally Lipschitz so the partition terms have measure Laplacians as well. This proves the symmetric integration by parts with the continuous subharmonic weight.

Project the right hand side of (S3) to the smooth level \(g(\bar\beta)=t\), with exterior angle \(\psi\). The element \(|\nabla v|\,ds\) pulls back \(d\psi\) in absolute value at a regular level by conformality. Count each normalized inverse point separately. Only a fixed compact range of the open coordinate \(\alpha\) enters the nonzero integrand. These counts are uniformly bounded for fixed \(\epsilon\) as \(t\downarrow0\). Indeed near a fixed boundary target cover this compact range on both sheets by finitely many coordinate disks in \(\alpha\) with boundaries free of zeros of the relevant entry at the limit. Nonidentity in that coordinate at every target and smooth edge limits are proved in Section 2 of the appendix. The argument principle bounds the total count there for nearby targets; at a regular level every distinct normalized inverse point costs at least one order in the entry, since the distinct local graph factors all divide it. A finite target cover gives the uniform bound.

At almost every limiting angle the contact is absent or unique and simple. In the latter case at most one inverse point in this compact range can contribute in the limit, by the implicit function theorem and compactness. Its upper limiting weight is bounded by \(q(P(\psi))\). In the former case the count in this range eventually vanishes. Dominated upper convergence therefore bounds the upper limit of the right hand side by \(\int q\,d\lambda\). Let \(t\downarrow0\) and then \(\epsilon\downarrow0\) on the left by monotone convergence. This proves (S1).

If the measure has bounded support, take the compact plane union of its closed support with \(K\), including any limit points on \(K\). For any point outside its filled hull, a polynomial \(P_0\) has modulus greater than one at that point and less than one on the union (the one-variable polynomial hull theorem, or Runge approximation on the filled hull plus the point). Use \(q=(|P_0|-1)_+\). No open arc of a realizer in the positive set can have \(\partial_n g\) identically zero. Indeed on such a connected arc the conformal angle would be constant by the Cauchy–Riemann equations. The complex branch there with a constant ratio of the two conformal coordinates would extend along the whole graph of that ratio by holomorphic identity on the cover, impossible at comparable infinity by Section 2 of the appendix. Explicitly, if \(\arg\Phi(\alpha)=\theta\) along that arc then \(\widehat\Phi(\beta)=e^{-2i\theta}\Phi(\alpha)\) there, and this graph on \(E\) lifts along every path out to large modulus on the two-sheeted cover. Use a smaller regular subarc to begin. Therefore (S1) confines each oval to the hull and hence also its enclosed section.

### 3. From logarithmic area to volume

The map \(\Phi\) extends smoothly with nonvanishing derivative to the smooth edge, as follows locally by harmonic boundary regularity and the Hopf lemma for \(g\), with its harmonic conjugate. Near infinity \(g=\log|\alpha|+O(1)\) and \(|\nabla g|\sim 1/|\alpha|\). Hence \(M\) is finite continuous nondecreasing (maximize a continuous function over the closed cylinder in log-polar coordinates) and \(M(s)=O(e^{3s})\). Consequently \(J(g)\) is nonnegative continuous subharmonic, zero at the edge, and of at most polynomial growth.

Write \(D_H\) for the open signed section enclosed by \(\Gamma_H\). By divergence and \(J(0)=0\),
\[
 \begin{split}
  \int_{\Gamma_H}J(g)\partial_n g\,ds
       &=\int_{D_H\setminus K} M(g)|\nabla g|^2\,dA\\
       &\ge \int_{D_H\setminus K}\pi|\Re\alpha|\,dA= |H\setminus C|.
 \end{split}
\]
Indeed extend \(J(g)\nabla g\) by zero in \(K\). It is locally Lipschitz with no boundary jump, so arbitrary smooth tangencies to the core require no boundary regularity of the difference set. The last equality uses both signs of the radius. Inserting this test in (S1) proves (S2).

For distinct realizers \(H,H'\) at least one of \(H\setminus\overline{H'}\), \(H'\setminus\bar H\) is nonempty by regular openness. In the first case \(U\) solves Helmholtz there, is nonzero somewhere, and vanishes continuously on its frontier because it agrees with both exterior totals up to their walls and the whole region is outside the core. Nontriviality also follows from the true \(H'\) exterior. On this bounded open set it belongs to \(H^1_0\): truncate by the Lipschitz small-modulus cutoff \((1-\delta/|U|)_+U\), set to zero at zeros. The truncations are compactly supported there, with gradients bounded by a constant times \(|\nabla U|\), and converge in \(H^1\) by dominated convergence and smoothness to the core (the zero set in the region has measure zero). Testing yields Rayleigh quotient \(k^2\). Faber–Krahn and the first ball eigenvalue \(\pi^2/R^2\) give volume at least \(V_k\). Hence \(|H\setminus C|\ge V_k\), or the same holds with the roles reversed. At most one realizer can have excess volume below \(V_k\). Applying (S2) to arbitrary finite lists proves the count, the uniqueness test and the zero-measure conclusion by regular openness.

## Appendix II. Analytic continuation, edge regularity, ordinary uniqueness and the real jump calculation



# Joint incidence cost on a smooth natural axial core without a polar-set hypothesis

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k>0\) and \(d\in S^2\). Choose coordinates with \(d=e_3\), writing \(r\) for signed meridian radius and \(z\) for axial height. Consider one attainable full complex column whose end total is invariant under rotations about the \(z\)-axis. Suppose its total has a single real Helmholtz continuation \(U\) to the exterior of a smooth rotational core \(C\), smooth up to the core from outside. The core has the topology and regularity assumptions of an original solid, meets the axis, and no real analytic Helmholtz germ through any point of its boundary agrees with this continued total nearby on the exterior side. No Dirichlet condition is required on the core.

Let \(K\) be its closed disk section in the signed meridian \(\alpha=r+iz\), \(E=\mathbb C\setminus K\). Using independent \(\alpha,\beta=r-iz\), take the two-component analytic continuation of \((U,\bar U)\) from the physical diagonal on the two-sheeted cover of \(E\times\bar E\) specified below. Here a bar on a plane set means complex conjugation.

Let \(\Phi:E\to\{|w|>1\}\) be the exterior conformal map normalized at infinity, with \(\Phi(\infty)=\infty\), and \(\widehat\Phi(\beta)=\overline{\Phi(\bar\beta)}\). Use angles \(\theta=\arg\Phi(\alpha)\), \(\psi=\arg\widehat\Phi(\beta)\) on the respective boundaries. Set
\[
 e_0=\int_{\partial K}{\bf1}_{\{\text{physical real trace of }U=0\}}\,|d\theta|
                         \qquad (0\le e_0\le2\pi).
\]
The same unit \(2\pi\) of angular measure is used on each boundary.

The following count is made entirely on the continuation of the given column. A joint incidence consists of \(\alpha\in\partial K,\ \beta\in\partial\bar K\) and a choice of sheet of the cover, counting sheets separately. Count only points with \(\alpha+\beta\ne0\) where both entries vanish and the first entry \(\mathcal U_1\) satisfies, in local logarithms \(A=\log\Phi(\alpha),\ B=\log\widehat\Phi(\beta)\),
\[
      \mathcal U_{1,A}\mathcal U_{1,B}\ne0,\qquad
              b=-\mathcal U_{1,A}/\mathcal U_{1,B}\in(0,\infty).
\]
The values and derivatives are the smooth one-sided limits. We may and do restrict this count to accumulation points of the reduced common complex curves from the open product. Write \(n(\theta)\) for the number over the first angle and define the price
\[
             J_*=\int_0^{2\pi}\sum_{\text{incidences over }\theta}
                                          \min(1,b)\,d\theta .
\]
This is an unsigned integral, possibly infinite. There is **no smallness, countability or polarity hypothesis on the joint set**.

For any finite collection of \(N\ge1\) distinct original realizers of this column,
\[
                   4\pi N\ \le\ 4\pi+2e_0+J_* .                      \tag{I}
\]
Moreover for any finite integral of \(n\) that is positive,
\[
                   J_*<\int_0^{2\pi}n(\theta)\,d\theta.               \tag{II}
\]
In particular if \(e_0=0\), two distinct walls force
\(\int n>4\pi\), and a positive-length set of first boundary coordinates each has **at least three** joint incidences satisfying the displayed regularity and positive-slope tests. If \(e_0=0\) and there are at most two almost everywhere the column identifies the solid against arbitrary original competitors. More generally the same uniqueness follows when \(e_0<2\pi\) and \(2 e_0+\int n\le4\pi\). The assumption \(e_0=0\) in the first conclusions may instead be replaced by the assumption that the realizer ovals being compared meet the signed core boundary only in sets of zero length, since \(e_0\) in (I) can be replaced by the angular length of the union of these contacts.

The continuation core here need not be a ball, and no boundary condition is imposed on it. The existence of a smooth natural core of this type for arbitrary data is not asserted.

## Proof

### 1. The physical geometry

Any realizer has zero angular derivative on its whole fluid by continuation from the end. At a wall point where the rotational generator were transverse, the Cauchy data on a patch would vanish, impossible by zero extension across the patch and unique continuation. Hence the generator is tangent everywhere, its flow preserves the wall and the material is rotational. Every realizer contains \(C\). Otherwise regular openness gives a point of \(C\) outside the closed realizer, and a path from there to infinity in that realizer's fluid. The last contact with the closed core gives a continuation through the core wall: the realizer field agrees with the core continuation on the exterior side there by continuation along the tail and local connectedness of the exterior half-chart. This contradicts the hypothesis. Thus for every realizer the given continuation is the total on its whole fluid, including the one-sided limits. In particular the signed wall oval is a zero wherever off the core. At core contacts the continued total has zero boundary value by approach from the actual fluid.

The signed sections for \(C\) and all realizers are smooth closed Jordan disks. In fact the quotient wall by rotations is a connected compact one-manifold, with boundary at the poles by the invariant horizontal tangent plane and smooth local graph there. Since the material meets the axis there are poles and the quotient is an interval. Its positive arc and its signed reflection give the smooth Jordan curve. In particular \(-\bar K=K\). Set \(R=\max_K|\Re\alpha|\).

### 2. The continuation used and its growth

Write \(U=p+s\), with \(p=e^{ikz}\). Extend \(s\) smoothly into the core, invariantly (by smooth extension in boundary charts and averaging rotations). There is a smooth compact volume density supported in \(\overline C\), flat at the wall, whose outgoing potential gives that extension. In fact use \(-(\Delta+k^2)s\) for the extended function and whole-space outgoing uniqueness. In the signed source section its restriction is flat on \(\partial K\). Split the outgoing kernel into the cosine part \( \cos(k\sqrt Q)/(4\pi\sqrt Q)\) and the entire part \(i\sin(k\sqrt Q)/(4\pi\sqrt Q)\). For the reflected field \(\bar U\) use the conjugated density, opposite plane and opposite sign in the entire part, with the same cosine kernel. Denote the two-component field by \(\mathcal U\), and its entire part including the planes by \(\mathcal P\). All continuations are for this pair together. The two possible values will be \(\mathcal P+\mathcal C\) and \(\mathcal P-\mathcal C\), where \(\mathcal C\) comprises the two cosine potentials on a local determination.

For a source of radius \(u\ge0\) and height \(h\), and azimuth \(\phi\),
\[
 \begin{split}
 Q&=r^2+(z-h)^2+u^2-2ru\cos\phi=(1-t)A+tB,\quad t=(1-\cos\phi)/2,\\
 A&=(\alpha-u-ih)(\beta-u+ih),\qquad
 B=(\alpha+u-ih)(\beta+u+ih).
 \end{split}
\]
On the product with \(\alpha+\beta\ne0\), for \(u>0\) neither endpoint vanishes and \(A-B=-2u(\alpha+\beta)\ne0\). In the variable \(\zeta=e^{i\phi}\) the two roots of \(Q=0\) are distinct and in \(\mathbb C^*\). Along a compact path in this product transport the unit circle by deformations avoiding the roots and zero, carrying the square root along it. Subdivision and disk isotopies of two moving distinct points suffice. Locally one may fix the resulting contour to vary the target holomorphically. The same deformations work in an open source neighborhood by compactness along the path, and give continuation of the integral by a finite partition of unity in the source. At \(u=0\) the kernel has no angular dependence and the real contour works along any such fixed path for all small \(u\). These continuations agree on overlaps by uniqueness of continuation of the initial germ.

For a closed target loop based at a real exterior point, the terminal contour with its chosen square root is homotopic to the original one with possibly reversed square-root sign, uniformly as to sign over the sources. Indeed at that endpoint compare the transported lifted loop with the original lift and with its negative. Each homotopy class comparison is locally constant for \(u>0\), by local trivialization moving the two punctures, and the original real circle there always avoids the roots. For small \(u\) the claim holds with one sign by the preceding real-contour observation. The positive-radius source section is connected and reaches the axis in its closure. The comparisons thus hold throughout it. This proves the claimed sign monodromy, without assuming that a contour stays real along the loop. The product minus \(\alpha+\beta=0\) is path connected. One may work on the finite cover given by the physical square root for a single fixed axis source, which records this sign, or with the two local choices. The reflected pair at conjugate interchanged coordinates is obtained by conjugation and interchange of the components with the compatible sign.


We explain why the missing complex axis belongs to the same continuation. At \(\alpha+\beta=0\) one has \(Q=A=B\ne0\) at every source, uniformly for the fixed target. In a small ball about this target the real contour therefore works with a continuous choice of sign, holomorphically in the two target coordinates. To compare it with a determination reached off the axis, stop at a nearby point off the axis in the ball. There the transported loop is homotopic to this real loop on the root surface up to sign: just as for a loop based at a physical point, the comparison is locally constant in positive-radius sources, and for sources close enough to the axis the unchanged real contour works on the compact arrival path and at its endpoint. The argument is about that one path, so it does not require a uniform small-source neighborhood for all paths. The comparison sign is recorded by continuation for an axis source. More explicitly fix a point \((0,h_0)\) of the source section on the axis and take the cover
\[
                      \xi^2=(\alpha-ih_0)(\beta+ih_0)
\]
with positive root on the physical real diagonal. On a small ball the consistent real-contour square roots are specified by this sign because the source section is connected and at the central axis target the nonvanishing \(Q\) has a continuous root on the disk of sources (and then nearby uniformly on the real contour). The construction extends the pair holomorphically over the claimed product cover. This is an assertion about the original field, before any multiplication by \(\sqrt r\).

#### Boundary regularity, including near polar sources

Both branches are smooth up to a single characteristic boundary \(\alpha\in\partial K,\ \bar\beta\in E,\ \alpha+\beta\ne0\), with one-sided holomorphic jets. The analogous statement holds with coordinates interchanged. The estimates below also give growth bounds. For \(u>0\) let
\[
                  M_j=\langle Q^{j-1/2}\rangle
\]
denote the transported angular average with normalized \(d\phi\). The identities
\[
 M_{-1}=M_1/(AB),\qquad
 (2j+1)M_{j+1}=2j(A+B)M_j-(2j-1)AB M_{j-1}\quad(j\ge1)
\]
follow by integrating the derivative of \(\sin\phi\, Q^{j-1/2}\), with \(j=0\) giving the first. They hold by continuation from positive distances. Along a target path the pair \((M_0,M_1/A)\) satisfies a linear system with coefficient norm bounded by an absolute constant times
\[
          |dA/A|+|dB/B|+|d(A-B)/(A-B)|.
\]
Indeed writing \(D=A-B\), differentiation gives
\[
 2dM_1=M_1\,dD/D+M_0(dA-A\,dD/D),
 \qquad 2dM_0=-M_0\,dD/D+(M_1/A)(dD/D-dB/B).
\]
This bound has no negative power of the source radius.

For clarity, in a small target product chart ending at the boundary, take an interior base point on a normal collar at fixed small positive distance and use smooth short tangential paths there, then a straight inward approach to the boundary along the exterior normal coordinate at distance \(s>0\). Keep \(\beta\) in a compact chart disjoint from \(\bar K\) and \(\alpha+\beta=0\). Write \(\delta=\operatorname{dist}(u+ih,\partial K)\), also the distance for \(-u+ih\). Each factor \(|\alpha\mp u-ih|\) is at least \(s+\delta\), since any segment to the source crosses the wall. Other logarithmic derivatives are bounded on the path except for the same type if a second boundary is approached. On initial compact subsets uniform bounds follow from the contour construction. Gronwall's inequality gives bounds by a fixed power of \(1+1/\delta\) uniformly to the boundary. Each fixed number of target derivatives obeys such bounds by the rational differential system, which uses only logarithmic derivatives as above. The recurrence bounds \(M_j\) by
\[
 C (1+1/\delta)^N \,[C(1+|A|+|B|)]^j
\]
on compact charts, with fixed derivatives allowed after adjusting constants and powers (or differentiate the recurrence, increasing the geometric constant). The factorial series for the cosine and the entire sine quotient converge with these bounds. For each interior source the integrands continue locally to the edge, and flatness of the smooth density permits differentiation and passage to the boundary to every order. The same proof works at the simultaneous real corner \(\alpha=a,\ \beta=\bar a,\ a\in\partial K,\ \Re a\ne0\): use successive normal paths in both variables near that corner, keeping \(\alpha+\beta\ne0\). For the physical determination these corner values and derivatives are the physical ones on the real diagonal, by passage from the true fluid. This proves the asserted regularity and the needed corner version.

With \(\alpha\) bounded in the exterior or on its boundary, as \(\Re\beta\to+\infty\) with bounded imaginary part the two potential parts on either sheet are \(O(\exp(C\sqrt{1+|\beta|}))\), with \(C\) depending on the compact range for \(\alpha\). To see this, start at a fixed real \(\alpha_0>R+1\). Whenever both real parts exceed \(R\) the real angular contour has no zeros, since
\[
 Q=(\alpha-ih-u\cos\phi)(\beta+ih-u\cos\phi)+u^2\sin^2\phi
\]
and a product of two numbers with positive real parts cannot be nonpositive real. At the start for large \(\Re\beta\) as above, \(|Q|\) is uniformly comparable to \(|\beta|\), giving bounded \(M_0,M_1/A\). Continue \(\alpha\) on bounded paths from this base using a finite cover of the compact range and the preceding normal estimates. The integrated bounds for the differential system are unchanged up to constants and \(|A|+|B|=O(1+|\beta|)\). Summing the factorial series proves the estimate, also for the other sign. Hence the second component with plane \(e^{-k(\alpha-\beta)/2}\) is nonzero there for large \(\Re\beta\). In particular at any fixed boundary \(\alpha=a\) it is not identically zero as a holomorphic function of \(\beta\) in the half-plane \(\Re\beta>R\). This half-plane is connected, avoids \(-a\), and the branches extend along it by the same estimates.

#### Estimates at infinity

In the preceding fixed-boundary-coordinate conclusion, nonidentity of the second component in \(\beta\) holds locally **everywhere** in \(\bar E\) for either determination. Indeed for fixed \(\alpha\in\partial K\) one can continue the smooth edge values holomorphically along any path of the second coordinate in \(\bar E\), by the compact-chart estimates and uniqueness on overlaps from the fluid side. One never hits \(-\alpha\) because \(-\bar K=K\). Continue to large positive \(\beta\), where both signs obey the plane estimate. The interchanged version uses the other plane.

The following two bounds concern all simultaneous zeros over \(E\times\bar E\), on either sheet.

* Both moduli cannot tend to infinity with bounded ratio of larger to smaller. Indeed for both moduli sufficiently large, \(|Q|\) is uniformly comparable to \(|\alpha\beta|\) on the real angular contour. This contour supplies both determinations by the product of the two large-modulus regions, where \(Q/(\alpha\beta)\) stays close to 1. Merely bounding each potential by a common absolute exponential can lose the relevant cancellation. Instead the same root is used for the outgoing exponential in the first component and the incoming exponential in the second. Write \(q^2=\alpha\beta\), choosing sign to match that determination, and \(m=\min(|\alpha|,|\beta|)\). Then \(\sqrt Q=q+O(|q|/m)\) uniformly in the source. If the moduli are comparable, the product of the two potential bounds is \(O(1/|q|^2)\), contradicting the unit product of the opposite planes.
* We must also control disparate large moduli. In this case the product bound just given would allow an exponential of order \(\sqrt{\max(|\alpha|,|\beta|)/m}\). What we need, and what we will use in place of the first bound in this case, is decay of a separating weight. With \(M=\max(|\alpha|,|\beta|)\) one has at a simultaneous zero
\[
               |\Re(\alpha-\beta)|\le C\sqrt{Mm}+C                         \tag{6}
\]
for \(m\) sufficiently large, since both plane magnitudes are bounded by \(C\exp(C\sqrt{Mm})\) using the real contour. When \(m\) stays bounded the corresponding bound is \(C\sqrt{1+M}\). For this last assertion the estimate in the preceding paragraph works for arbitrary complex arguments of the large coordinate. Start with \(\alpha_0\) fixed positive and sufficiently large compared with all sources, if \(\beta\) is large. The real contour there has \(|Q|\asymp|\beta|\) uniformly and both signs are accounted for by the large-modulus chart just used. The continuation along bounded \(\alpha\)-paths and the normal estimates use only \(|\beta|\) large. Interchange variables for large \(\alpha\).

Thus along **any** escaping sequence of simultaneous zeros, \(m/M\to0\), since otherwise a comparable subsequence contradicts the first argument. The larger coordinate has real part \(o(M)\) by (6) and the bounded-\(m\) version. In particular
\[
                    \Re(\alpha^2+\beta^2)=-M^2+o(M^2).                      \tag{7}
\]
Only this last estimate is needed at infinity.


Two facts about simultaneous zeros are needed. First no one-dimensional component is vertical or horizontal. A fixed coordinate would give an identity in the other, contradicted by continuation along that plane to the large positive ray, where the growing plane dominates as just proved. For an interior fixed coordinate the possible missing point from the squared-radius division is bypassed, or use directly the regular complex axis. Secondly, a common curve cannot be present on both signs above the same base curve. Otherwise the entire part \(\mathcal P\) would vanish on this curve. The entire part is the pair of opposite planes plus spherical Fourier integrals of smooth densities by the spherical integral for \(\sin(k|x|)/|x|\). Its common zero set projects properly and with finite fibers onto its image in the complex \(r\)-plane. For bounded imaginary part of \(r\), if \(|\Im z|\to\infty\), divide the component with the growing plane by its modulus. Its integral tends to zero uniformly in real parts by dominated convergence, since only one angular point has full growth rate. With bounded imaginary parts both integrals decay uniformly at real infinity by spherical Fourier decay for smooth densities, uniform on the compact set of weights from bounded imaginary translations. The plane moduli stay bounded below. Thus the common zeros over bounded imaginary parts of \(r\) are bounded in both variables; the fibers are discrete by the growing-plane argument. Any complex curve of zeros would project onto the entire \(r\)-plane by properness and openness on curve branches, contrary to the bound for real \(r\).

### 3. At most one root at almost every one-coordinate boundary

Consider \(\alpha=a\in\partial K,\ \bar\beta\in E\) on either sheet. For arclength-almost every \(a\), there is **at most one** such pair counting sheets with simultaneous zero values. Moreover at such a contact the derivative in \(\beta\) of the second field entry is nonzero except over a set of arclength zero. The analogous statement holds for the second boundary by conjugating and interchanging.

To see this, the second field entry has finite order in \(\beta\) at every such zero by the preceding growth and continuation. At an order \(j\) zero apply the implicit function theorem to the \((j-1)\)-st derivative in \(\beta\). This gives a graph \(\beta=B(\alpha)\) smooth to the one-sided boundary and holomorphic inside by uniqueness, containing all nearby contacts of that order on the chosen sheet. Use smooth extension to apply the real implicit theorem, and countably many charts for each order. Simultaneous zero values on a set of positive edge length on such a graph imply an identity along the graph on an open fluid side by one-variable boundary uniqueness. This applies also to all lower \(\beta\) derivatives which vanish along the contacts. In detail, flatten the smooth arc conformally by a positive harmonic function zero on the arc with positive data elsewhere on a local smooth subdomain, its conjugate and the Hopf lemma. A bounded holomorphic function on a half-disk vanishing continuously on a positive-length edge set must vanish identically, by mapping to a disk and using Jensen's inequality with Fatou's lemma on the negative part of its log modulus. Work away from the two ends of the diameter. The graph cannot be constant by the exclusion of fixed-coordinate identities. If \(j>1\), the second component would have zero Cauchy data on a noncharacteristic part of this graph, impossible. Here we may work off the axis \(\alpha+\beta=0\), absent at the contact, and use the mixed meridian equation below. This proves the assertion on simple roots.

If two contacts counting sheets occur over a positive-length set, choose two graph charts simultaneously valid on such a subset, omitting the two real poles. Their holomorphic graphs \(B,D\) cannot coincide identically, since equal graphs on distinct signs have just been excluded and for distinct values one can shrink to disjoint neighborhoods. Thus on a one-sided neighborhood there are two distinct, nonconstant common zero graphs. Choose a bounded smooth simply connected tube in the \(\beta\)-fluid joining their nearby values and avoiding \(-a\) (shrink the first chart about an edge density point). On that product use the first determination \(\psi=\sqrt r\,\mathcal U\), where \(\mathcal U\) is the field pair, taking one square root. The second determination has the same zeros as \(\psi-H_0\) with \(H_0=0\) or \(H_0=2\sqrt r\,\mathcal P\). This correction extends holomorphically through the edge. Both pairs solve
\[
            \psi_{\alpha\beta}=V(\alpha,\beta)\psi,\qquad
             V=-\tfrac14(k^2+(\alpha+\beta)^{-2})
\]
by the cylindrical Helmholtz equation for the axisymmetric continuation. They each have two independent scalar entries as germs by continuation back to the physical planes. Either sheet is so reached because one loop about the section changes the square-root sign. A nonzero scalar combination with zero Cauchy data on a nonconstant root graph would vanish by analytic Cauchy uniqueness, then contradict the independent planes at real infinity.

We give the needed two-root continuation calculation. Write \(Y(b)=\psi(\alpha,b)\) with a dot for differentiation in \(\alpha\), and
\[
 P=Y_b(B),\quad Q=(Y-H_0)_b(D),\quad
 L=\int_B^D V(\alpha,b)Y(b)\,db-H_{0,\alpha}(\alpha,D).
\]
Then
\[
 \begin{split}
 \dot Y(b)&=-P\dot B+\int_B^b V(\alpha,c)Y(c)\,dc,\qquad P\dot B-Q\dot D=L,\\
 \dot P&=Y_{bb}(B)\dot B,\qquad \dot Q=(Y-H_0)_{bb}(D)\dot D .
 \end{split}                                                        \tag{8}
\]
The last two equations use the vanishing mixed derivatives at the roots. Neither \(P\) nor \(Q\) has constant projective direction since a scalar combination would otherwise have zero Cauchy data there. We solve for the two velocities by formulas holomorphic in the unknowns away from finitely many nonidentically zero denominators.

If \(P,Q\) are generically independent, use (8). Otherwise their component ratios in a common projective chart \(\pi\) agree. Differentiating gives \(\dot D=h\dot B\) where
\[
               h=\frac{d\pi_P(Y_{bb}(B))}
                       {d\pi_Q((Y-H_0)_{bb}(D))}.
\]
Both numerator and denominator are nonidentically zero by projective variation. If \(P-hQ\) does not vanish identically, use one coordinate of (8). Otherwise \(L=0\) identically. Differentiate this using (8) to obtain
\[
 \begin{split}
 P\dot B\,J_0&=\int_B^D\left[V_\alpha Y+
                 V(\alpha,b)\int_B^b V(\alpha,c)Y(c)\,dc\right]db
                      -H_{0,\alpha\alpha}(\alpha,D),\\
 J_0&=-\frac{D-B}{4}\left(k^2+\frac1{(\alpha+B)(\alpha+D)}\right).
 \end{split}
\]
The moving endpoint at \(D\) cancels with \(H_{0,\alpha\beta}\dot D\). Unless \(J_0\equiv0\) this suffices. In that last case \(D=-\alpha-1/[k^2(\alpha+B)]\). Hence \((h-q)\dot B=q-1\), where \(q=1/[k^2(\alpha+B)^2]\). Either divide by a nonidentically zero function or \(q\equiv1\), forcing \(\dot B=-1\). This covers every case.

All denominators after clearing are holomorphic in the open side and smooth to the edge. By the same boundary uniqueness they are simultaneously nonzero at some edge point on the subarc. In a smaller tube with compact closure in the chosen tube and containing both roots, the formulas give a holomorphic ordinary differential equation in \((B,D,Y)\), with \(Y\) in the Banach space of continuous vector profiles holomorphic inside the closed smooth tube. Indeed primitives are bounded by uniform path lengths from a base point, and evaluations of all required derivatives at moving interior points are holomorphic by Cauchy's formula. The incoming solution has continuous limits there by Section 2. The holomorphic solution at the limiting state exists by local integral contraction and equals the incoming one by uniqueness along an inward normal interval and then holomorphic uniqueness. Thus the field extends across the first-coordinate boundary on that tube.

This implies real continuation at the same boundary point. We detail the transfer, since the second root is generally far from the real corner. Rebase the profile if necessary at a nearby regular edge point \(a\) off the poles. Its value at a fixed second coordinate has a holomorphic extension across \(a\). Transport this fact along any fixed second-coordinate path in the open fluid to a point \(\beta_1\) close to \(\bar a\), avoiding \(-a\). For a short step with starting value at \(b_*\), choose a fixed \(\alpha_1\) close to \(a\) on the fluid side, and solve
\[
 Z(\alpha,b)=Z(\alpha,b_*)+Z(\alpha_1,b)-Z(\alpha_1,b_*)
            +\int_{\alpha_1}^\alpha\int_{b_*}^b V(s,t)Z(s,t)\,dt\,ds .
\]
Take a small first disk through \(a\) containing \(\alpha_1\), and a second disk about the step. The first trace is extended, the second available from the open fluid. The bounded integral is a contraction after shrinking the first disk, and uniqueness on the overlap follows from the same Goursat equation as germs at the base point. Finitely many steps along a compact path suffice, choosing the first base anew. Near the real corner choose the physical determination, allowed since the alternative differs by sign and a holomorphic correction. By the same argument one may extend in the first coordinate on a disk about \(a\) for all second coordinates in the nearby open exterior half-chart: take the second domain a small smooth-sided half-neighborhood containing \(\beta_1\), using uniformly bounded integration paths there and a base first coordinate in the fluid. The second trace is bounded to its edge by Section 2 and \(\alpha+\beta\) stays nonzero. By reflection and interchange one now has both extended traces for a crossing of interior base points arbitrarily near \((a,\bar a)\). The same integral equation on full small disks gives a joint extension. Restriction to the real diagonal contradicts the stipulated noncontinuability. This proves the contact count.

### 4. Regularity at the joint boundary and the complex axis

We first strengthen the smooth edge estimates in Section 2. At two simultaneous boundary coordinates with \(\alpha+\beta\ne0\), the same normal paths in succession give smooth one-sided jets, whether or not \(\beta=\bar\alpha\). Near a boundary point of the complex axis \(\alpha+\beta=0\), we need only bounds on the two first derivatives on bounded target sets by some fixed power of \(1+1/|\alpha+\beta|\). We give details to avoid a uniformity assumption at overlapping corners.

Write \(a=\alpha,\ w=-\beta\), so \(a,w\in E\) by the signed symmetry. When both are near one boundary point and \(a\ne w\), flow both by the unit exterior normal in real planar collar coordinates for a common fixed short time. This increases each normal distance by the flow time \(s\), and keeps them distinct. The flow and its inverse have uniformly bounded derivatives there. The magnitude of \(d(a-w)/(a-w)\) per unit time is bounded by the Lipschitz constant of the normal velocity. The logarithmic derivatives of all endpoint factors in \(A,B\) of the kernel calculation are bounded by \(C/(s+\delta)\) with source depth \(\delta\) as in Section 2. Thus the differential system for the angular moments along this simultaneous flow costs only a fixed power of \(1+1/\delta\). At the displaced end both coordinates lie on a compact part of the open product, possibly close to its diagonal \(a=w\). There the real-contour determination up to sign is available near the diagonal with uniform bounds, as shown in Section 2 (at the diagonal the distances are separated from zero uniformly for the sources). The \(M_1/A\) term there is bounded as well. On compact sets away from the diagonal use the usual finite-chart bounds. This argument is uniform for positive source radius arbitrarily small: the logarithmic derivative of \(A-B\) uses \(d(a-w)/(a-w)\) without a factor inverse in source radius. Differentiating the rational moment formulas in target coordinates at the undisplaced end may now cost powers of \(1/|a-w|\) and \(1/\delta\), which suffice. The recurrence, factorial series and flatness of the compact density as in Section 2 give the claimed bound after integration. Finitely many such collar charts cover the diagonal boundary. On the interior diagonal itself the functions are holomorphic.

Thus for a fixed sufficiently large integer \(q\) the holomorphic test
\[
              D=(\alpha+\beta)^q\mathcal U_{1,\alpha}
                                            \mathcal U_{1,\beta}
\]
is bounded on bounded regions of the closed marked product and tends to zero at the diagonal \(\alpha+\beta=0\), including boundary approaches. Boundary regularity away from that locus uses smooth collar charts; all smooth implicit-function arguments there may use smooth local extensions in the real variables (or fixed finite-order extensions in quadrant coordinates).

The exterior Green function \(g=\log|\Phi|\) is smooth to the boundary, with positive normal derivative into \(E\), by smooth boundary regularity and Hopf's lemma. Locally its harmonic conjugate gives the angular coordinate, so the log charts are conformal with nonzero derivatives also at the edge. These coordinates give the same properties on the second side for \(\log\widehat\Phi\).

### 5. The angle correspondence and the exclusion of unit slope

At a joint point off \(\alpha+\beta=0\) with the two indicated first partials nonzero, the first zero has a smooth local implicit graph \(B=B(A)\) on the quadrant where defined. More precisely extend the first field smoothly in real variables and solve for \(B\) there. The graph is holomorphic wherever the two real parts are strictly positive, and its differential is complex linear also at the joint point, since all the first jets are one-sided holomorphic jets. On the boundary \(A=i\theta\) the second angle of the graph has derivative \(\Re b\). In particular about a counted incidence the angles are related by a smooth local real diffeomorphism, with positive derivative \(b\) on the joint set. These charts show measurability of the counts: the incidence conditions are Borel (including taking a relative closure for the accumulation condition), and the set can be split into countably many disjoint Borel pieces in such graphs. Changing variables from first to second angle on each piece gives
\[
           \int\sum b\,d\theta=\int \widehat n(\psi)\,d\psi           \tag{8}
\]
for the count over the other endpoint, with the same incidence tests.

We explain the symmetry of these integrals with some care. On the common curve the tangent slope for the second field entry agrees with that of the first when its corresponding derivatives do not vanish. On the joint set of any one chart, both derivatives of the second field can vanish only over an angle set of length zero. In fact, at a counted incidence with \(b>0\), the part \(\Re A>0,\ \Re B(A)>0\) of a small rectangle is on the right of a Lipschitz graph in \(\theta\): the second inequality is to the right of a smooth graph because \(\partial_{\Re A}\Re B>0\) at the contact. The two inequalities take the maximum of the two graph functions. A smaller region with this left edge and three straight sides is a rectifiable Jordan domain. The implicit graph carries common zeros there by the accumulation assumption and identity on the connected incoming side: in a small chart interior curve points of the common zero set lie on the unique regular first graph and give an open portion. Thus at the contact the second differential annihilates the same complex tangent by continuity.

A bounded holomorphic function on this Jordan region continuous up to the edge and vanishing on a positive-length subset of the edge is identically zero. Indeed use the conformal map from a disk, boundary correspondence and the F. and M. Riesz theorem on mutual absolute continuity of harmonic measure and arclength on rectifiable Jordan boundaries (see [Bishop and Jones, opening discussion](https://www.math.stonybrook.edu/~bishop/papers/HM_and_Arclength.pdf) and [Theorem 2.4](https://bimsa.net/doc/notes/31458.pdf#page=22)), then Jensen's inequality and Fatou's lemma on the disk. If both second-entry derivatives vanished over positive measure, apply this to their restrictions to the graph. The second field would then have zero Cauchy data on a noncharacteristic part of the graph for the mixed equation of Section 3 (the slope is nonzero), impossible by analytic Cauchy uniqueness and continuation back to the physical end. The boundedness used here holds in smaller charts by the edge estimates. Since the differential is proportional on the graph, failure of either of the two nonzero derivative conditions for the second entry implies failure of both. The same proof with the entries exchanged applies to the reversed convention for counting.

Conjugating while interchanging the two meridian coordinates and the two entries respects the cover and common curves, taking a positive slope to its reciprocal. Thus up to angle-null sets in these diffeomorphic charts the second count is the first count under angular conjugation. Equation (8) gives
\(\int\sum b\,d\theta=\int n\,d\theta\).
This also holds for infinite integrals.

Unit slope occurs over a length-null set. Otherwise apply the same Jordan-domain boundary uniqueness to the holomorphic derivative \(B'(A)-1\) on a smaller such chart. This derivative is bounded and continuous to the edge by implicit regularity. We get \(B=A+i\lambda\) there with a real constant \(\lambda\) by the zero real parts at the joint point. This relation extends a prescribed curve into the full open product:
\[
             \widehat\Phi(\beta)=e^{i\lambda}\Phi(\alpha).
\]
The right side defines a unique \(\beta\) in its open exterior for every \(\alpha\in E\). Continue along this curve to infinity, lifting any path starting in the graph to the given cover. By analytic identity both fields vanish there. But both coordinates now tend to infinity with comparable moduli since the conformal maps are normalized at infinity. This contradicts Section 2. Consequently, when \(\int n\) is finite and positive, (II) follows by comparing \(\min(1,b)\) with \((1+b)/2\) and using (8).

### 6. Charging both kinds of exits without either polar-set or finite-valence regularization

Take the normalization \(\mathcal S\) of the reduced common curve components in the open product on the cover. The components are locally finite, and the normalization locally proper with finite fibers. Set
\[
      u=g(\alpha),\quad v=g(\bar\beta),\quad
      f=\min(u,v),\qquad \mu=-\Delta f .
\]
Both \(u,v\) are positive harmonic on these Riemann surfaces; \(f\) is locally Lipschitz superharmonic, and \(\mu\) a nonnegative measure using Laplacian times area in conformal charts. On regular portions of \(u=v\) it has density \(|\nabla(u-v)|\) in length, by the jump formula. No component can have \(u=v\) identically, since constant unimodular ratio of the two conformal coordinates would give the forbidden graph going to comparable infinity as in Section 5. Neither projection is constant by Section 2.

By (7), \(L_0=C_0-\Re(\alpha^2+\beta^2)\) can be chosen positive on the common curves and tends to infinity at every escape. Choose a smooth convex nonincreasing cutoff \(\chi\) on \([0,\infty)\) with \(\chi(0)=1\) and zero from 1 onwards. For \(M>1\) fix \(C_M\) strictly larger than \(|D|\) wherever \(L_0<2M\) on these curves, possible by Section 4 and boundedness there. Use
\[
             \chi_{M,\epsilon}=\chi\!\left(
            L_0/M+\epsilon\log(C_M/|D|)\right),\qquad \epsilon>0
\]
on this region, zero at zeros of \(D\) and elsewhere. This is smooth subharmonic by convexity and harmonicity of the argument where used. Write \(\chi_*\) for this fixed cutoff. Its support on \(\{f\ge t\}\) is compact for \(t>0\). On the support \(|D|\) is bounded below by a positive constant depending on the cutoffs, so all bounded limiting terminal points relevant to it are off the complex axis and have nonzero first-entry derivatives in both coordinates.

For almost every \(t>0\) one has
\[
        \int_{\{f>t\}}\chi_*\,d\mu
                       \le \int_{\{f=t\}}\chi_*|\nabla f|\,ds.          \tag{9}
\]
Indeed use smooth convex approximations \(\phi(f)\) to \((f-t)_+\) whose second derivatives are nonnegative approximate identities just to the right of \(t\). Integration by parts gives
\(\int\chi_*\phi'(f)\,d\mu=\int\chi_*\phi''(f)|\nabla f|^2-\int\phi(f)\Delta\chi_*\).
This chain rule follows directly on the two harmonic regions and the regular tie arcs; the critical points of \(u-v\) are discrete, with no point terms by local boundedness of the gradients and excision on shrinking circles. An auxiliary compact cutoff identically one near the product support suffices for integration by parts. Coarea and differentiation of integrals give (9) at almost every level. Choose also regular levels for each projection in log radius; critical points are discrete. Ties on these levels have length zero for almost all levels by coarea on the surface since \(u=v\) has area zero.

On \(u=t,\ v\ge t\) the level integral is bounded above by the integral in first angle of the number of normalized points in the cutoff support, since \(|\nabla u|\,ds=|d\theta|\) in local log coordinates. Use the second angle for \(v=t,\ u\ge t\). For fixed cutoffs each of these counts is uniformly bounded near zero. In fact the compact closure of the relevant ranges is off the complex axis and covered by finitely many simple implicit graph charts of the first entry, in both projections. On an open product chart where this entry has a simple zero there can be only one local normalized common curve through that point. On a sufficiently small chart, fixing the projection value yields at most one such point by the implicit function theorem with parameters, including the smooth extensions in boundary charts. The log angles are used modulo \(2\pi\) with the level fixing the projected point.

Take any sequence of good levels decreasing to zero. At a fixed first angle every subsequential cluster counted on \(u=t\) is either an ordinary exit (second coordinate interior), or a joint limit; a single cluster point on its given sheet costs at most one in a pointwise upper count, again by a graph chart. More explicitly, take subsequences attaining the upper count and simultaneous limits of the bounded number of distinct points. No two of them can have the same limit on the cover. The ordinary exits give at most one for almost every first angle by Section 3. At a joint limit use a local implicit graph as in Section 5. A nonreal derivative \(-\mathcal U_{1,A}/\mathcal U_{1,B}\) is possible only on an angle-null set since the derivative of \(\Re B(i\theta)\) in \(\theta\) is then nonzero at its zero. Countably many charts suffice. For a real derivative \(b\), the limiting inequality \(v\ge t\) gives \(b\ge1\) by differentiation in \(u\) at fixed first angle. By Section 5 equality can be discarded. Thus the remaining first-angle upper count uses only joint incidences with \(b>1\). Interchanging the projections (still using the same first field) gives only \(0<b<1\) in the second-angle upper count, up to the corresponding null sets.

Apply upper dominated convergence using the fixed finite chart bound, then use (8) on the second counted portion. The total upper level cost in (9) is at most
\[
                4\pi+\int \sum_{b>1}1\,d\theta
                         +\int \sum_{0<b<1} b\,d\theta
                       =4\pi+J_* .
\]
Thus \(\int\chi_*\,d\mu\le4\pi+J_*\). Send \(\epsilon\) down to zero first, then \(M\) up to infinity. Monotone convergence gives
\[
                   \mu(\{D\ne0\})\le4\pi+J_* .                       \tag{10}
\]
Only the regular real contributions will be needed on the left.

### 7. Real cost and contacts with the core

Consider the complete signed meridian \(\Gamma\) of any original realizer. Write \(e_\Gamma\) for the angular length of \(\Gamma\cap\partial K\). Off this contact set and the two axial poles the corresponding real curve has locally an analytic complex zero branch except possibly at isolated critical points. Indeed a nontrivial real component of the total is real analytic in a meridian neighborhood, and at a critical zero its leading homogeneous term is a nonzero planar harmonic polynomial, with nonvanishing gradient away from the origin. Thus such critical zeros are locally isolated. At a regular point the implicit function theorem and analytic continuation give the common complex branch on the physical sheet. There the equation of that branch has \(\beta\) the Schwarz function of the real arc, with nonzero derivative, since it takes \(\alpha\) on the real arc to \(\bar\alpha\). On this branch \(u=v\) along the arc and the normal derivatives in the \(\alpha\)-chart satisfy
\[
               \partial_n u=\partial_n g,\qquad
               \partial_n v=-\partial_n g .
\]
Indeed the antiholomorphic map \(\alpha\mapsto\bar\beta\) fixes the arc pointwise and its real differential reflects the normal. Here \(n\) is the outward normal of the bounded oval. Where \(\partial_n g\ne0\) the regular density formula therefore gives \(2|\partial_n g|\). The points charged here have \(D\ne0\), since the gradient is a nonzero complex multiple of a real nonzero meridian normal and \(r\ne0\). Consequently this wall contributes at least
\[
 2\int_{\Gamma\setminus\partial K}|\partial_n g|\,ds
    \ \ge\ 2\int_\Gamma\partial_n g\,ds-2e_\Gamma
          =4\pi-2e_\Gamma .                                          \tag{11}
\]
Integrate on the exterior of the oval up to a large circle for the last equality. The Green function is smooth up to the edge from outside the core. Where the oval meets that edge it is tangent with the same outward normal by enclosure, giving \(\partial_n g\,ds=|d\theta|\) for the common portions (length restricted to the intersection is the same on both curves).

Two distinct realizer ovals cannot count the same positive length here. For completeness, consider any tangential meeting of two such ovals at positive radius. Both are contained in the closed exterior of the core, the continued total vanishes on both, and this total is smooth on the closed exterior. Extend it smoothly locally to perform Taylor expansions. A nontrivial real component has a finite leading order, also at wall contacts with the core by the finite boundary order lemma below on the actual exterior of either body. At positive radius its signed meridian leading term has the same finite order by rotational invariance and is planar harmonic by the cylindrical equation. Flatten one graph with orthonormal linear part. The extended real component is \(s W(x,s)\) in tangent and transversal coordinates, with smooth \(W\) and leading term \(P_m/s\), where \(P_m\) is harmonic and vanishes on the tangent line. The leading term of \(W(x,h(x))\) for the other tangent graph \(s=h(x)=O(x^2)\) is \(\partial_s P_m(x,0)\), a nonzero one-variable monomial by harmonic Cauchy uniqueness. Thus for all small \(x\ne0\), \(W(x,h(x))\ne0\) and the two graphs coincide. At an axis pole the same proof in full three-dimensional graph coordinates applies: \(\partial_s P_m(x,0)\) is a nonzero tangential polynomial; if unequal graph values accumulate then \(W(x,h(x))\) vanishes on open sets accumulating at the contact, so every derivative at it would vanish. The tangent at a common pole is necessarily the horizontal plane. It follows that the locus of tangential meetings is both open and closed on the first wall, and if nonempty the two whole walls coincide by connectedness. All remaining intersections for distinct signed ovals are transverse and isolated. In particular distinct ovals cannot meet at a contact with the core since both would then be tangent to it. Their angular contact lengths sum to the angular length of the union, bounded by \(e_0\) by the trace in Section 1. Summing (11) in (10) proves (I) and the version with the actual contact union. For \(N\ge2\) and \(e_0=0\) it follows that \(J_*\ge4\pi\), hence \(\int n>4\pi\) by (II) or infinitude. The more general uniqueness test follows in exactly the same way since \(4\pi-2e_0>0\) when \(e_0<2\pi\). This proves the theorem.

### Appendix. Finite boundary order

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




