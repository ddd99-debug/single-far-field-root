# Proposition 344. Weighted finite boundary measure for the whole physical projection, including arbitrary contact sets

## statement

Take an original physical reference \(A\), the paired fields \(F=U_A^+\), \(G=U_A^-\) of Proposition 256 and the free determinations reached from the real end. A target \(Z\) is free here when its real characteristic circle misses the closed material. Fix a real unit \(w\) with \(d\cdot w\ne0\), real orthonormal coordinates in its perpendicular plane and write
\[
      Z=b+\lambda w,\qquad b\in\mathbb C^2,\quad \lambda\in\mathbb C.
\]
Mark by the value \(r_c=\sqrt{(Z-c)^2}\) at a fixed \(c\in A\). Take the open part \(\mathcal D\) of the common hypersurfaces where the following holomorphic weight is nonzero:
\[
 P=F_\lambda G_\lambda\,(\nabla F\cdot\nabla F)(\nabla G\cdot\nabla G).
\]
In particular each such point has an ordinary implicit graph \(\lambda(b)\) and \(G\) vanishes on the graph. Count separate markings and count once per graph, with no isolated simultaneous roots included. All base integrations on this set use ordinary \(d^4 b\) with multiplicities. Put \(s=\operatorname{dist}(\mathcal C_Z,\bar A)\).

There is a canonical locally finite complex two-component measure \(\sigma\) on the finite marked closure, given by the following limit against continuous compactly supported functions. For a smooth nondecreasing \(\chi\) zero on \((-\infty,1]\) and one on \([2,\infty)\), use
\[
       \int \varphi\,d\sigma
        =\lim_{\epsilon\downarrow0}
               \int_{\mathcal D}\varphi P^{20}
                         \bar\partial_b\big[\chi(s/\epsilon)\big]\,d^4b .     \tag{344.1}
\]
The derivative acts along each implicit graph. The limit is independent of \(\chi\). The measure is carried by true nonreal terminals \(s=0,\ |\Im Z|>0,\ P\ne0\); it has finite total variation over every tube \(|\Im b|\le M\). Fixed derivatives of both fields have coherent continuous values on the bounded marked closure. No smoothness, uniqueness of the minimizing contact, finite-order contact, or finite number of roots per fiber at the cuts is assumed. The small-marker and small-radius contributions to the total variations of the approximating measures go to zero uniformly on each tube.

## proof

**Bounds and coherence.** Extend the scattered field smoothly through the real wall with a cutoff deeper in the material and represent by its compact volume source, flat at the wall, as in Proposition 333. Use the conjugate density and incoming kernel for the other component. This gives exactly the two actual continuations on free paths by equality at the end. The sign at \(c\) determines all interior source signs by connectedness. The modulus of the squared distance polynomial at a source of depth \(t\) is at least \(t^2\) by the circle factorization of Proposition 333. This controls the denominators of any fixed number of derivatives against the flat density.

For clarity, on a fixed tube all common zeros under consideration are bounded. If \(T=|Z|\to\infty\) and \(|Z^2|\ge c_1 T^2\), the source roots are a common sign of \(\sqrt{Z^2}\) plus \(O(1)\) uniformly, by connectedness and expansion of the square. The product of the two scattered bounds is \(O(T^{-2})\), since the leading exponential moduli cancel. The incident product is one. Thus on any escape \(Z^2=o(T^2)\), giving \(|\Im Z|\sim T/\sqrt2\), and the tube forces \(|d\cdot\Im Z|\ge c_2 T\). All source roots now have size \(o(T)\), so the flat volume bound gives at most \(C\exp(o(T))\) for both scattered terms. This cannot cancel the larger incident phase. The argument also bounds the finite limits on slightly smaller tubes.

We record the uniform two-point estimates needed below. On bounded sets use small ordinary coordinate boxes with a fixed sign chart for \(r_c\). Between any two free targets at distance \(l\) in one such chart, the field jets have Taylor estimates of every fixed finite order with uniform constants, using the holomorphic derivatives. To see this, for the sources of depth \(t>B\sqrt l\), \(B\) sufficiently large, the squared distance along the straight segment changes by at most \(t^2/2\). Continue their roots on the segment. They agree with the prescribed determination at the second endpoint: these deeper sources are connected and contain \(c\) for small \(l\), by the smooth collar of the compact connected material (one can retract the shell of lesser depths inwards along normals). The two choices agree at \(c\), hence throughout. The segment need not be free of shallower sources. Integrate the ordinary Taylor estimates on these deeper sources using flatness. The shallow sources at both endpoints contribute \(O(l^N)\) for every fixed \(N\), also for every fixed number of derivatives. This proves the estimates and continuous marked limits. In the interior of a free target chart the continued values are holomorphic.

**Local graph counts.** All constants in what follows may depend on the tube. Use dyadic ranges \(\tau\le |P|\le2\tau\), with all bounded values above a fixed positive threshold treated as one range \(\tau=1\) with adjusted constants. On such a range \(|F_\lambda|,|\nabla F\cdot\nabla F|\ge c_3\tau\). In each marking chart two distinct roots over the same base have separation at least \(c_4\tau\) if the first is in the range, by the linear Taylor term and quadratic remainder of \(F\). Thus at most \(C\tau^{-2}\) marked roots in this range lie over any base by disk packing and a fixed finite chart cover. All local graphs are measurable with multiplicities by taking countably many disjointified charts. Along the graphs \(|D_b\lambda|+|D_b P|\le C/\tau\) on the range.

The essential estimate is
\[
 \int_{\mathcal D\cap\{0<s<h,\ \tau\le|P|\le2\tau,\ r\le|\Im Z|\le2r\}}
                   d^4b\ \le\ C r h\,\tau^{-12} .                    \tag{344.2}
\]
Here the tube is understood, \(h>0\) is small and \(r\) ranges over dyadic scales up to the tube bound, taking fixed large scales as one with \(r=1\) and changing constants. We prove it directly.

Cover the bounded target set by \(O(\tau^{-6})\) boxes of diameter at most \(c_5\tau\), with \(c_5\) small, using separate marking charts. On the roots in any such box the base projection is injective and for two points there
\[
 |\Delta Z|\le C\tau^{-1}|\Delta b|,\qquad
 |\Delta\lambda+F_b\Delta b/F_\lambda|
                                   \le C\tau^{-3}|\Delta b|^2 .       \tag{344.3}
\]
Indeed solve the linear Taylor equation with remainder \(O(|\Delta Z|^2)\), absorbing \(C|\Delta Z|^2/\tau\) in the first bound. No connected graph across the gap between the two points is required.

At a point in (344.2) choose any active minimum of the real circle distance. Its point \(p_0\) is in the normal collar. Vary the target and use a smooth choice of circle point through that minimum, parametrizing the perpendicular radius by a local orthonormal frame of the plane perpendicular to \(\Im Z\). On balls of radius \(c_6 r\) there is a choice with first derivatives bounded and second derivatives \(O(1/r)\) by rescaling the imaginary part and using a finite cover of its directions. This point's signed distance to the wall on a sufficiently small such ball is a smooth upper test for clearance at nearby free targets. Its differential at the chosen target is
\[
                         \Re(m\cdot dZ),\qquad m=n+i v,
\]
by the null equation and stationarity as in Proposition 302. Here \(n\) is the normal at the closest wall point to \(p_0\), and \(v\) a real unit tangent. This uses no positive second derivative at the minimum. For a second free root in the same box sufficiently close, (344.3) gives
\[
 s'\le s+\ell(\Delta b)+C r^{-1}\tau^{-3}|\Delta b|^2,\qquad
 \ell(\Delta b)=\Re\left[\left(m_\perp-(m\cdot w)F_b/F_\lambda\right)
                                             \cdot\Delta b\right].   \tag{344.4}
\]
One has \(|\ell|\ge c_7\tau\). Indeed the complex covector \(m-(m\cdot w)\nabla F/F_\lambda\) has this norm. If it is small then the null vector \(m\) is close to a multiple of \(\nabla F\) with multiplier bounded below, since \(|m|=\sqrt2\) and \(\nabla F\) is bounded. Squaring bilinearly gives \(|\nabla F\cdot\nabla F|\le C|\ell|\); for larger norms the lower bound is automatic.

Within each target box divide the base into real four-cubes of side \(\rho=c_8 r\tau^5\). Only \(O(r^2/\rho^4)\) cubes are used since \(|\Im b|\le2r\). The first bound of (344.3) puts any two points over one cube within the required ball for (344.4). Split by the choice of one of the four real base coordinates and a sign such that an active \(\ell\) has that signed component at least \(c_9\tau\). These eight closed-inequality tests with existence of a minimizing point are measurable by compactness of the angle fiber and continuity on charts. On a line parallel to the chosen coordinate, take two such base points and apply (344.4) in the direction of negative linear term. By decreasing \(c_8\) the remainder costs at most half the linear term. Since both clearances lie between zero and \(h\), the separation along this line is at most \(C h/\tau\). Fubini bounds each such subset of a cube by \(C\rho^3 h/\tau\). Multiplying by the cube and target-box counts gives \(C r^2 h/(\rho\tau^7)=C' r h\tau^{-12}\), proving (344.2).

**Construction of the measure.** Clearance is Lipschitz in the ambient target, since a change in imaginary part changes the circle in Hausdorff distance by at most a constant times that change (use the shorter rotation and the smaller radius). Along the graph its Lipschitz derivative is bounded by \(C/\tau\). Thus (344.2) bounds the absolute integral in (344.1) per range and shell for \(|\varphi|\le1\) by
\[
                              C r\,\tau^{20-13}.
\]
The real locus of the graph has projected four-volume zero. The displayed estimates are summable with both indicated uniform tail properties.

For a smooth test on the marked charts, integrate by parts in the base on each graph. Initially insert a cutoff \(\chi(|P|/\eta)\) as well. Both cutoffs together ensure local finite properness of the graphs on the support, since a finite free limit with nonzero marker still has a common graph by simplicity and holomorphic identity. Use partitions of unity and the ordinary graph derivative; derivatives of the partition cancel. The term differentiating the marker cutoff tends to zero by the fiber bound \(O(\eta^{-2})\), the graph derivative bound \(O(\eta^{-1})\), the cutoff derivative \(O(\eta^{-1})\) and the twentieth power. The derivative of \(P^{20}\) in \(\bar b\) vanishes. Let first \(\eta\downarrow0\), then \(\epsilon\downarrow0\). The limit for smooth tests is
\[
                -\int_{\mathcal D}P^{20}\,
                     \bar\partial_b^{\,\mathrm{graph}}\varphi\,d^4 b ,
\]
where the derivative of a smooth ambient test along the graphs costs at most \(C/\tau\). The fiber estimate gives absolute convergence. Uniform total variation and approximation by smooth tests prove (344.1) for continuous tests and existence of the measure, with no dependence on the cutoff. Support at \(s=0\) follows immediately from the original bands. The two summable tails give zero variation on the sets \(|\Im Z|=0\) and \(P=0\), using continuous local cutoffs. Continuity up to the marked closure applies to \(P\) itself. This proves all assertions.

The boundary measure is defined from the actual common graphs arriving on the free side. It is not defined by taking every simultaneous zero of the two boundary values.

# Proposition 345. Reconstruction of the marked common graphs from their projected terminal measures

## statement

Use Proposition 344. For \(j,m\ge0\) and \(l=0,1\), let the data for this statement be the projected vector measures on the complex base
\[
       B_{jml}=\pi_*(P^j\lambda^m r_c^l\,\sigma),
                       \qquad \pi(Z)=b .                              \tag{345.1}
\]
Then this list determines every free marked point of \(\mathcal D\), including its longitudinal coordinate and marker \(P\), once the reference and its free marking space are specified. There is no finite degree assumption, no unbounded-component restriction on the location of a longitudinal root relative to the cuts, and no analytic continuation through a cut. The reconstruction also applies to a relatively open and closed selection of the indicated common graphs in the free nonzero-marker locus, using its own terminal measures.

In particular, an open regular real zero sheet of the actual field on which \(w\) is transverse is detected on the physical sign, locally and separately from the opposite sign. Such a sheet is impossible if all measures (345.1) vanish. These are boundary measures of a common analytic set, not additional measured illuminations.

## proof

The use of projected moments is related to the method of Harvey and Lawson, *Boundaries of Varieties in Projective Manifolds*, paper_id and arXiv id math/0512490v1, Sections 7, 9 and 10. There the projective boundary problem involves a compact maximally complex boundary and a good projection, with a holomorphic ambiguity in the projected equations. We use no theorem about bounding such a chain. The boundary estimate here came from the actual fields, and the support and moment arguments below are given directly.

First form the locally bounded, measurable functions
\[
           T_{jml}(b)=\sum_{\mathcal D_b} P^{20+j}\lambda^m r_c^l .    \tag{345.2}
\]
The subscript denotes the marked fiber. The estimates on each tube in Proposition 344 prove absolute convergence, even uniformly after excluding arbitrarily small marker values in the sense of a uniform tail bound. The functions vanish for \(|\Re b|\) sufficiently large on each tube \(|\Im b|\le M\). The integration by parts at the end of Proposition 344 gives, componentwise in distributions,
\[
                           \bar\partial_b T_{jml}=B_{jml}.             \tag{345.3}
\]
Indeed the multiplying functions of the graph variables are holomorphic along the graphs. They need only be continuous up to the marked terminal for passage in (344.1), and may be cut off beyond the tube bound for any fixed compact base test.

These equations have at most one solution with this support property among locally integrable functions for each right side. A difference is holomorphic in distributions on \(\mathbb C^2\); convolution with compact smooth mollifiers gives entire holomorphic functions still zero at sufficiently large real coordinates on every bounded imaginary strip. Such a function is identically zero by holomorphic uniqueness, and letting the mollifiers shrink proves the claim. Thus (345.1) determines all functions (345.2) on a single common full-measure set of complex bases. The support property is important: arbitrary solutions of the projected equations cannot be used.

Fix such a base. Nonzero values of the marker in the fiber have finite multiplicity and their only possible accumulation is at zero, by the packing bound. For each \(m,l\) the Taylor series at zero of
\[
                  \sum_{j\ge0} T_{jml}(b)t^j
               =\sum_{\mathcal D_b}
                   \frac{P^{20}\lambda^m r_c^l}{1-tP}                \tag{345.4}
\]
defines a meromorphic function on the entire finite \(t\)-plane by the right side. The sum converges normally on compact sets off the locally finite possible poles: sufficiently small markers give denominators uniformly bounded away from zero there, and the remaining terms are finite in number. Hence its germ determines all residues by uniqueness. For \(m=l=0\) the pole at \(1/P_0\) for a nonzero marker value has residue \(-P_0^{19}\) times its strictly positive integer multiplicity. No cancellation can hide such a pole. For all \(m,l\) divide its residue by \(-P_0^{19}\) to obtain
\[
                    \sum_{P=P_0}\lambda^m r_c^l ,
\]
taking zero if removable. In particular the finitely many \(\lambda\)'s for this marker, with repetitions, are determined by the \(l=0\) power sums. For example the series of these sums divided by \(z^{m+1}\) gives their rational Cauchy transform at infinity, whose poles and residues are exactly the values and multiplicities. For each distinct \(\lambda\) the sums for \(l=1\) recover the sum of \(r_c\) at that \(\lambda\) by the same finite partial fractions. Its two possible values are opposite nonzero numbers, since the target is free. Together with the multiplicity this separates the markings. This use of the second moment variable avoids any polynomial density assumption on a longitudinal fiber with holes.

To pass from almost all bases to individual points retain the triples of marked targets and nonzero marker values, take closure locally in the free covering with nonzero marker coordinate, and discard the rest. Every point of \(\mathcal D\) is obtained because it is on an open implicit graph. Conversely a free limit with nonzero marker has a unique first-field implicit graph on the selected marking, and the second field vanishes on it by holomorphic identity from the nearby open graph pieces. The marker is continuous there. For a relatively open and closed selection the same argument applies using closedness at such points. The proof of Proposition 344 used only local graph membership and this persistence, so applies equally to the selection.

At a regular open real wall of zeros in the free region the first gradient is a nonzero complex multiple of the real normal. The two complexified fields vanish on its local analytic graph: rotate the first field by a constant phase to make the real component regular, use its real analytic implicit graph, and extend the identities in the graph coordinates. Transversality makes \(P\ne0\). On the original real marking \(r_c>0\), so this contribution is recovered with the correct sign. If the measures all vanish then all the sums in (345.2) vanish almost everywhere and the pole test precludes any such graph.
