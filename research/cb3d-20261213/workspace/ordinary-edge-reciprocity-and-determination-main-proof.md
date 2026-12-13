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

