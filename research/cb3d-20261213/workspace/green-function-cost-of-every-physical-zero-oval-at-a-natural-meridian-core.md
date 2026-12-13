# The Green function cost of a complete real zero oval on a meridian continuation

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k>0\) and \(d\in S^2\). Choose coordinates with \(d=e_3\), writing \(r\) for signed meridian radius and \(z\) for axial height. Consider one attainable full complex column whose end total is invariant under rotations about the \(z\)-axis. Suppose its total has a single real Helmholtz continuation \(U\) to the exterior of a smooth rotational core \(C\), smooth up to the core from outside. The core has the topology and regularity assumptions of an original solid, meets the axis, and no real analytic Helmholtz germ through any point of its boundary agrees with this continued total nearby on the exterior side. No Dirichlet condition is required on the core.

Let \(K\) be its closed disk section in the signed meridian \(\alpha=r+iz\), \(E=\mathbb C\setminus K\). Using independent \(\alpha,\beta=r-iz\), take the two-component analytic continuation of \((U,\bar U)\) from the physical diagonal on the two-sheeted cover of \(E\times\bar E\) specified below. Here a bar on a plane set means complex conjugation. Consider the set \(J\subset\partial K\) of first coordinates of accumulation pairs on \(\partial K\times\partial\bar K\) of simultaneous zeros on either sheet; the approaching points have both coordinates in the open product. Include in \(J\) also every point of the signed core boundary with zero real-side trace of the complex total. This compact set may be fixed from the continued field. Assume it is logarithmically polar, using as explicit condition that a finite positive measure \(\lambda\) on \(\partial K\) satisfies
\[
                   \int\log\frac1{|a-t|}\,d\lambda(t)=+\infty
                             \quad(a\in J).
\]
The condition includes empty and countable \(J\).

Then the column determines the original material uniquely against every original competitor. In particular two different realizers of a column having the stated smooth natural core require a joint boundary set that cannot be so covered, even if both real walls lie strictly outside the core and are analytic. The argument charges a flux of at least \(4\pi\) for each distinct real wall and bounds the total available flux by \(4\pi\). It uses no sign hypothesis on the conormal and no assumption that the physical oval is star shaped. The core and contact hypotheses have not been established for arbitrary data.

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

### 4. Bounding the flux on all common curves

Take the reduced union of the one-dimensional components of the simultaneous zero set on the cover and its normalization \(\mathcal S\), possibly disconnected. These analytic components are locally finite and normalization locally proper with finite fibers. There are no vertical or horizontal components. Write \(g\) for the exterior Green function of \(K\) with pole at infinity, zero on the section boundary, with \(g(\alpha)=\log|\alpha|+O(1)\) at infinity. It is smooth to the edge with positive derivative toward the exterior by smooth boundary regularity and Hopf's lemma, and
\[
                   \int_{\{g=t\}}|\nabla g|\,ds=2\pi
\]
on every small positive level by the logarithmic pole and the divergence theorem. Put on \(\mathcal S\)
\[
                u=g(\alpha),\qquad v=g(\bar\beta),\qquad f=\min(u,v).
\]
These first two functions are positive harmonic. The last is superharmonic and \(\mu=-\Delta f\) is a nonnegative measure, with Laplacian times area in local conformal parameters. On regular portions of \(u=v\) this measure has density \(|\nabla(u-v)|\) with respect to length, by integration on the two sides. These conventions are conformally invariant.

There is a positive harmonic function on \(\mathcal S\) tending uniformly to infinity as the coordinates escape or both approach their section boundaries in a bounded region. Indeed take
\[
 L=C_0-\Re(\alpha^2+\beta^2)+
                         \int\log\frac1{|\alpha-t|}\,d\lambda(t) .
\]
At infinity this follows from (7) and the at most logarithmic negative part of the potential. At a finite joint approach every cluster point of the first coordinate belongs to \(J\), so lower semicontinuity and the measure condition give divergence. Elsewhere on bounded sets there is a common lower bound, so choose \(C_0\) large. For \(N>0\) use a smooth convex nonincreasing cutoff \(\chi_N=\chi(L/N)\) with \(0\le\chi\le1\) on \([0,\infty)\), \(\chi(0)=1\), \(\chi=0\) for arguments at least 1. For example normalize the second primitive from 1 of a positive smooth bump supported on \([0,1]\). Then \(\Delta\chi_N\ge0\). Its support intersected with \(f\ge t\) is compact for every \(t>0\), by the preceding escape bounds and local properness. Also for all small \(t>0\), on its support near \(f=t\) only one of \(u,v\) can be small, the other coordinate staying in a fixed compact subset of its open fluid depending on \(N\). Otherwise there would be a joint approach. In particular \(f\) is harmonic there. Use small regular values of \(t\) for both functions, avoiding the countable critical values on the normalization. Green's identity gives
\[
     \int_{\{f>t\}}\chi_N\,d\mu
       =\int_{\{f=t\}}\chi_N |\nabla f|\,ds
                  -\int_{\{f>t\}}(f-t)\Delta\chi_N
       \ \le\ \int_{\{f=t\}}\chi_N |\nabla f|\,ds .                  \tag{9}
\]
For the weak identity one may apply the distributional Laplacian to \((f-t)_+\) with a compact auxiliary cutoff equal to one near the indicated compact support, since only the smooth level boundary in that support produces a positive jump. Components on which \(u=v\) identically do not alter the formula.

We claim the limsup of the right side is at most \(4\pi\). On the part \(u=t\), project to \(\{g=t\}\) by \(\alpha\), counting points of the normalized curve with multiplicity of distinct inverse points. At regular levels the map is locally conformal, so \(|\nabla u|\,ds\) is exactly the pullback of \(|\nabla g|\,ds_\alpha\). We may bound the weight by one and count inverse points with \(\beta\) in the indicated fixed compact set. These counts are uniformly bounded as the target \(\alpha\) tends to any point of the section boundary. In fact the limiting second component in the \(\beta\)-plane is holomorphic and nonidentically zero on either local sheet. Cover the compact range by finitely many small disks on local sheets with no zero on their circumferences at the limit. The argument principle and Section 2 give local uniform finite bounds with orders counted. Each distinct normalized inverse point costs at least one order: at a crossing of several graphs over a regular projection point the vanishing second entry is divisible by each distinct graph factor and hence by their product. A further finite cover in the first boundary variable gives uniformity.

For almost every boundary target the upper limiting count of common inverse points is at most one. Indeed any limiting pair is a contact in Section 3, and there is at most one including sheets. If it exists the second entry has a simple root there, so the nearby common points must lie in a single implicit graph, with only one normalized branch if a curve is present. This proves the bound. The small levels of \(g\) are smooth graphs over the edge via the normal flow, with their flux elements converging smoothly to the edge flux. Dominated upper convergence now bounds the limsup for the \(u=t\) part by \(2\pi\). Apply the interchanged argument to \(v=t\). This proves the claim. Letting \(t\) decrease to zero and then \(N\) increase to infinity in (9) by monotone convergence yields
\[
                              \mu(\mathcal S)\le4\pi .              \tag{10}
\]

### 5. The real cost of one wall

Consider the complete signed meridian \(\Gamma\) of any original realizer. Points in \(\partial K\) belong to \(J\) by the real-side trace condition. This subset has zero length: the logarithmic kernel has uniformly bounded integrated positive part over the smooth section boundary as the pole varies there, so use Fubini. Off this subset and the two axial poles the corresponding real curve has locally an analytic complex zero branch except possibly at isolated critical points. Indeed a nontrivial real component of the total is real analytic in a meridian neighborhood, and at a critical zero its leading homogeneous term is a nonzero planar harmonic polynomial, with nonvanishing gradient away from the origin. Thus such critical zeros are locally isolated. At a regular point the implicit function theorem and analytic continuation give the common complex branch on the physical sheet. There the equation of that branch has \(\beta\) the Schwarz function of the real arc, with nonzero derivative, since it takes \(\alpha\) on the real arc to \(\bar\alpha\). On this branch \(u=v\) along the arc and the normal derivatives in the \(\alpha\)-chart satisfy
\[
               \partial_n u=\partial_n g,\qquad
               \partial_n v=-\partial_n g .
\]
Indeed the antiholomorphic map \(\alpha\mapsto\bar\beta\) fixes the arc pointwise and its real differential reflects the normal. Here \(n\) is the outward normal of the bounded oval. Where \(\partial_n g\ne0\) the regular density formula therefore gives \(2|\partial_n g|\). Discarding points where the bound is zero and the null subsets already described, the contribution of this wall is at least
\[
              2\int_\Gamma |\partial_n g|\,ds
                    \ \ge\ 2\int_\Gamma\partial_n g\,ds=4\pi .       \tag{11}
\]
For the last equality integrate between the oval enclosing \(K\) and a large circle. Smoothness to the edge suffices also when there are contacts, since the exterior of the oval lies entirely outside the core.

Two distinct realizer ovals cannot count the same positive length here. For completeness, consider any tangential meeting of two such ovals at positive radius. Both are contained in the closed exterior of the core, the continued total vanishes on both, and this total is smooth on the closed exterior. Extend it smoothly locally to perform Taylor expansions. A nontrivial real component has a finite leading order, also at wall contacts with the core by the finite boundary order lemma below on the actual exterior of either body. At positive radius its signed meridian leading term has the same finite order by rotational invariance and is planar harmonic by the cylindrical equation. Flatten one graph with orthonormal linear part. The extended real component is \(s W(x,s)\) in tangent and transversal coordinates, with smooth \(W\) and leading term \(P_m/s\), where \(P_m\) is harmonic and vanishes on the tangent line. The leading term of \(W(x,h(x))\) for the other tangent graph \(s=h(x)=O(x^2)\) is \(\partial_s P_m(x,0)\), a nonzero one-variable monomial by harmonic Cauchy uniqueness. Thus for all small \(x\ne0\), \(W(x,h(x))\ne0\) and the two graphs coincide. At an axis pole the same proof in full three-dimensional graph coordinates applies: \(\partial_s P_m(x,0)\) is a nonzero tangential polynomial; if unequal graph values accumulate then \(W(x,h(x))\) vanishes on open sets accumulating at the contact, so every derivative at it would vanish. The tangent at a common pole is necessarily the horizontal plane. It follows that the locus of tangential meetings is both open and closed on the first wall, and if nonempty the two whole walls coincide by connectedness. All remaining intersections for distinct signed ovals are transverse and isolated. Thus (11) for two different walls would contradict (10). This proves the theorem.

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




