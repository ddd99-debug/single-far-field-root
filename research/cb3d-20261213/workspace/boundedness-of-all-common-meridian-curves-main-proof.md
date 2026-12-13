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

