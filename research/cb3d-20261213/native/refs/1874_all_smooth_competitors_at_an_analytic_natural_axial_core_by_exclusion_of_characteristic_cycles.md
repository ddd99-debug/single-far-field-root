# Uniqueness among all original solids at a natural analytic axial continuation core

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

**Theorem.** If the core meridian \(\partial K\) is real analytic, the given column has exactly one original realizer. Neither the realizer nor a competitor needs any imposed symmetry, topology beyond the original conditions, or analyticity. In particular no Dirichlet data on the core itself or zero set hypothesis on the product boundary is required.

Here is a slightly more general version for smooth \(\partial K\). The following count is made entirely on the continuation of the given column. A joint incidence consists of \(\alpha\in\partial K,\ \beta\in\partial\bar K\) and a choice of sheet of the cover, counting sheets separately. Count only points with \(\alpha+\beta\ne0\) where both entries vanish and the first entry \(\mathcal U_1\) satisfies, in local logarithms \(A=\log\Phi(\alpha),\ B=\log\widehat\Phi(\beta)\),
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

A counted incidence is persistent if a nearby regular common graph carries a whole open arc through it from one boundary to the other. More precisely in the coordinates above it is a point on a local common graph \(B=B(A)\), smooth up to the first boundary from the right half, with \(\Re B(i\theta)=0\) on an open interval containing the given angle and positive real derivative there. The graph on that interval is real analytic in these log coordinates by Schwarz reflection. Assume only that at each persistent incidence the corresponding graph in the physical characteristic coordinates \(\alpha,\beta\) extends as a holomorphic germ through that boundary point. Its derivative is nonzero by the incidence test. The same uniqueness conclusion holds. The extra condition in this second version follows in the real analytic case: flatten the two analytic arcs by local biholomorphic coordinates and use Schwarz reflection. An analytic change of the boundary angles alone need not give this for a smooth core.

These are sufficient conditions on a continuation of the column. No existence of a smooth natural axial core for an arbitrary physical experiment is claimed.

## Proof

The ordinary exit estimate is in Section 3. We use it together with transport along analytic arcs (Appendix C), interval dynamics (Appendix B), and an exclusion of identity cycles by projection of the entire configuration (Section 5b). Sections 6 and 7 compare the resulting exit measure with the cost of real walls. Section 8 excludes saturation of the real contact term.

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
The right side defines a unique \(\beta\) in its open exterior for every \(\alpha\in E\). Continue along this curve to infinity, lifting any path starting in the graph to the given cover. By analytic identity both fields vanish there. But both coordinates now tend to infinity with comparable moduli since the conformal maps are normalized at infinity. This contradicts Section 2. Consequently, when \(\int n\) is finite and positive, \(J_*<\int n\) follows by comparing \(\min(1,b)\) with \((1+b)/2\) and using (8).


### 5a. Joint use of the two angle circles

Call a regular ordinary exit one in the closure of the common curves, on one boundary and with the other coordinate strictly in its open exterior, with both first-entry derivatives nonzero. Let \(M_0\) be its set of boundary angles on the disjoint union \(X\) of the two angle circles. This is open. Indeed at such a point the simple implicit first root is smooth to the edge and holomorphic on the entire open side in a small chart. The second field vanishes along it by accumulation of common curves and the identity theorem, and the strict interior and derivative conditions persist. By Section 3 almost every angle carries at most one ordinary exit. We claim
\[
                     |M_0|+J_*\ \le\ 4\pi .                       \tag{8a}
\]

In a small chart about one such incidence denote by \(B=F(A)\) the smoothly extended graph used in Section 5, a real diffeomorphism on open neighborhoods with real parts of both the forward and inverse derivatives in the horizontal direction strictly positive. Define the smooth increasing angle change
\[
        T(\theta)=\Im F(i\theta),\qquad s(\theta)=\Re F(i\theta).
\]
On the zero set of \(s\) the graph lies on the two boundaries, and \(T'=b\) at the counted incidences. On any interval where \(s\equiv0\), its vanishing forces the derivative of the holomorphic graph from the incoming side to be real positive throughout, by the Cauchy-Riemann equations and shrinking the chart. All these points are persistent: as in Section 5 the connected incoming side carries the common graph, with every such point in its closure. These open intervals give the analytic alternatives in the interval lemma.

If \(s>0\), the first angle gives an ordinary exit. If \(s<0\), the second angle \(T(\theta)\) gives an ordinary exit: hold that second angle fixed and move the horizontal coordinate of the output from \(s\) to zero. The inverse first real part increases from zero to a strictly positive value. At this new boundary point both fields vanish by closure from the connected incoming side. The entire construction is local on one sheet, with charts small enough that the short horizontal segments stay inside the inverse chart. This proves the two complementary open choices needed in Appendix B.

We give the localization details, since different joint graphs can project to the same angular sets. Split all the counted incidences into countably many disjoint Borel pieces in these charts as in Section 5. Take finitely many pieces and compact subsets in each, using inner regularity in the projected angle and the continuous chart parametrization on the subset. Their compact incidence images are disjoint on the cover, so choose pairwise disjoint open neighborhoods there. Also take a compact subset of \(M_0\). There is an open neighborhood \(M\subset M_0\) of this compact subset whose angles each have a regular ordinary exit with the other log radius bounded below by a common positive constant, by a finite subcover (take \(M=\varnothing\) for an empty subset). Shrink the joint chart domains about the compact pieces so that their two kinds of ordinary exits lie in their respective disjoint incidence neighborhoods and have other log radius smaller than that constant. This is possible by continuity at \(s=0\). Within each chart use a finite union of open subintervals in the first angle containing its compact set with these properties, taking connected components and restricting the compact set accordingly. These restrictions are compact since the components form a finite relatively clopen partition there. The second-angle intervals in a single chart are disjoint by injectivity.

Use these subintervals as the types in Appendix B, with the positive choice \(s>0\) on the first end and the image of the negative choice \(s<0\) on the second. The resulting open choice sets are pairwise disjoint and avoid \(M\). Indeed any overlap between different chart pieces, or with \(M\), would give two distinct ordinary exits throughout an open interval, excluded by Section 3. Within one chart the interval restrictions prevent same-end overlap, and the two circles are disjoint. The two choices for one type pulled back to the first end are disjoint. The open ties in Appendix B are exactly the interiors of the zero sets of \(s\). In restricting the chart domains above, take them small enough that the ties too have their full incidences in the respective disjoint neighborhoods. This is possible by the same continuity.

On a tie arc the map between angles is real analytic by Schwarz reflection in log coordinates. On that arc we have also an analytic edge in the physical coordinates by the hypothesis, and it takes fluid side to fluid side by the positive derivative in log coordinates. The common graph identity holds there from the fluid side by Section 5. Thus a tie word fixing a point has derivative one by Appendix C, Section 3: the derivative at a fixed point is unchanged by taking the real boundary coordinate instead. Every marked point of Appendix B has a regular ordinary graph, and the endpoint theorem of Appendix C shows that a reduced word of ties joining marks must be an identity on an interval. The hypotheses of Appendix C hold here by Sections 1–4 above and the explanation there. In particular we use actual pairs of determinations with both entries vanishing on the incoming graphs. We now show that there is no nonempty reduced identity word of ties. This verifies the remaining two hypotheses of Appendix B. Its bound then gives (8a) by taking suprema over the selected compact sets and finite families.

### 5b. An identity cycle cannot stop on just part of the boundary

Suppose a shortest nonempty reduced identity word exists on an interval of open ties in this finite system. It is cyclically reduced by deleting inverse end letters and changing the starting point, and has even length \(m\) since the two circles alternate. Its successive vertices are analytic germs of the starting coordinate along this interval. Apart from the return, no two on the same copy agree identically on a subinterval by minimality, since the intervening word would already be an identity on an open interval. We can choose a point and shrink to have all such vertices distinct. Also \(m\ne2\): two inverse germs as correspondences would give a common complex curve over the same graph, hence on the same sheet by Section 2. This would be the very same incidence with opposite traversal, allowed for two labels only if they are inverse by the disjoint neighborhoods and interval restrictions. Thus \(m\ge4\).

Take independent vertex variables \(z_0,\ldots,z_{m-1}\), alternating between \(E\) and \(\bar E\) (start on \(E\)), with indices cyclic. Over this product use the finite covering with a separate marking from Section 2 for every consecutive pair, ordered with the \(E\) coordinate first. Consider the analytic equations that each such pair is a simultaneous zero on its marked sheet. There is an open complex curve germ of solutions with all coordinates interior and all same-copy coordinates distinct. Indeed the tie edges are analytic across their boundary arcs, compose to the identity by analytic identity, and can be followed on an open neighborhood on the fluid side, with the stipulated common zero identities. Each derivative used in \(D\) is nonzero at the initial regular contacts and remains so on shrinking. For the remainder of this section \(D\) is the weight of Section 4 evaluated with the appropriate edge marking. Put
\[
 \mathcal D=\prod_{j=0}^{m-1}D_{\{j,j+1\}}
        \prod_{\substack{0\le i<j<m\\ i\equiv j\ (2)}}(z_i-z_j).
\]
This holomorphic function has continuous limits at finite boundary configurations, interpreted as zero at an edge on the exceptional sum locus by Section 4. On the locus \(\mathcal D\ne0\) the equations have local dimension at most one. The first entries on a spanning path of \(m-1\) edges solve successively for the other coordinates as functions of a chosen vertex by simple implicit roots. Hence a point on the one-dimensional part there has a unique local curve, parametrized by any one vertex, and that part is relatively closed on this locus, by the remaining analytic equations on the implicit graph.

Fix an interior point \(z^*\) of the obtained germ with \(\mathcal D\ne0\). For a polynomial \(P\) let
\[
                      W(z)=\exp\Big(\sum_j z_j^2\Big)P(z_0).
\]
By (7), \(|W|\) tends to zero at every escape of solutions. Indeed twice the real part of the sum of squares is the sum over consecutive pairs of the real parts in (7). Each summand is bounded above on its pairwise common zeros and at least one contributes a negative term of order the square of the largest modulus at an escape. By polynomial approximation on the closed Jordan disk \(K\) and one exterior point \(z_0^*\) (connected complement), take \(P(z_0^*)=1\) and \(\sup_K|P|\) small enough that
\[
         \max_{\text{all vertices on their boundaries}} |W|
                                < c < |W(z^*)|
\]
for some \(c>0\). Thus the solution region \(|W|\ge c\) is bounded, and there \(\mathcal D\) is bounded by Section 4. On this region take
\[
                        L(z)=\mathcal D(z) W(z)^N .
\]
For large \(N\), its modulus at \(z^*\) exceeds a number \(d_0>0\) strictly greater than \(c^N\) times a uniform bound for \(|\mathcal D|\) on the entire solution region \(|W|\ge c\), including its limits. We can ensure that \(L\) is nonconstant on the chosen curve by multiplying it if necessary by \(1+\epsilon(z_0-z_0^*)\) with small \(\epsilon\), retaining the strict bound there. Below use \(L\) including this multiplier. This two-stage restriction avoids any growth assumption for derivatives at infinity.

Use the image under \(L\) of the nonconstant curve components in \(|W|>c,\ \mathcal D\ne0\), intersected with \(\{|L|>d_0\}\). This image is nonempty, open by the open mapping theorem, and bounded. Its relative boundary there projects by argument onto a set containing an open interval: start with a small disk in the image and go outward along its rays. At each such relative boundary value take a converging sequence in the image, and pass to a limit of its configurations including the finite sheet markings. These limits have \(|W|>c,\ \mathcal D\ne0\) by construction, so the coordinates are distinct on each copy, and all edges have nonzero first partials of the first entry and avoid the exceptional locus. At least one vertex is on its boundary. Otherwise the implicit interior curve description gives a nonconstant curve through the limit, so its value would be interior to the image. Not all vertices can be on their boundaries by the bound on \(W\). All field values at the edges vanish by continuity.

We justify obtaining a whole boundary interval with this behavior. Use the relatively open solution curves just considered with \(|L|>d_0\), and their closure in the bounded product with markings. Its points with \(|L|>d_0\) and some vertex on its boundary have the same regularity and partial boundary property, whether or not their values are relative boundary values in the image. Split them by the nonempty proper subset \(S\) of boundary vertices. Each stratum is a countable union of compact sets by the strict inequalities and closed equalities in a locally compact second countable space. At every such point choose one vertex \(i\in S\). On a small chart, a spanning path of simple first equations gives every coordinate as a smooth function of \(z_i\), using smooth extensions in real variables through the sides. One can use a spanning tree starting at \(i\), successively taking first-entry roots in the next vertex. The nonzero complex derivatives give nonsingular real implicit equations. On this chart all the limit configurations in the stratum are thus graphs over subsets of one smooth boundary arc. Use countably many compact pieces inside these charts, with argument branches for \(L\).

If every projected compact set on its boundary arc had empty interior, the image of each by the smooth one-variable argument function would be meager. Indeed its critical values have length zero by the one-dimensional Sard theorem, and the compact critical part has closed image. On the regular part cover by countably many compact subintervals of local diffeomorphism, each carrying a compact nowhere dense subset to a nowhere dense set. This cannot cover the interval of arguments already obtained. Thus on some open arc of \(z_i\) the whole configuration occurs as limits from the interior for every parameter, with exactly the same \(S\).

Shrink about an interior point of this arc. For each other vertex the smooth implicit coordinate as a function of \(z_i\) has nonzero complex-linear differential at every point of the arc, by the chain of first equations with nonzero complex partials, smooth up to the edges. If the vertex belongs to \(S\), its boundary-to-boundary map must carry inward variations into its open exterior: in boundary distance coordinates the derivative across the arc is nonzero, and the wrong sign would preclude the interior approximations throughout a neighborhood of the chosen point. For vertices outside \(S\) the strict conditions persist. Thus on a whole small open side all these maps are holomorphic, since the first equations along the spanning tree there are genuinely interior holomorphic equations. All remaining equations hold there as well by boundary uniqueness along the arc (or identity on the accumulating interior curve germs). The consecutive edges between boundary vertices are therefore persistent, with positive real slope in log coordinates. An edge from a boundary to an interior vertex gives a regular ordinary common graph. In these statements one can parametrize by any boundary vertex by the local inverse function theorem, as its map has nonzero differential and takes a one-sided collar to a one-sided neighborhood.

Choose a maximal consecutive run of vertices of \(S\) in the cycle. If it consists of one vertex, the two neighboring interior vertices are distinct by the same-copy factors of \(\mathcal D\), giving two ordinary exits on a whole arc, contrary to Section 3. Otherwise both ends of the run carry ordinary common graphs and all its internal edges are persistent, hence analytic in physical coordinates by hypothesis. Appendix C forces the two ends to be on the same copy with identical coordinates. The same-copy separation again gives a contradiction. This excludes the identity word and proves (8a).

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

Apply upper dominated convergence with the finite chart bound. The ordinary limits counted here belong to \(M_0\) by the derivative cutoff and accumulation condition. Thus by (8), (8a) the total upper level cost in (9) is at most
\[
                |M_0|+\int \sum_{b>1}1\,d\theta
                         +\int \sum_{0<b<1} b\,d\theta
                       \le 4\pi.
\]
Thus \(\int\chi_*\,d\mu\le4\pi\). Send \(\epsilon\) down to zero first, then \(M\) up to infinity. Monotone convergence gives
\[
                   \mu(\{D\ne0\})\le4\pi.                  \tag{10}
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

Two distinct realizer ovals cannot count the same positive length here. For completeness, consider any tangential meeting of two such ovals at positive radius. Both are contained in the closed exterior of the core, the continued total vanishes on both, and this total is smooth on the closed exterior. Extend it smoothly locally to perform Taylor expansions. A nontrivial real component has a finite leading order, also at wall contacts with the core by the finite boundary order lemma below on the actual exterior of either body. At positive radius its signed meridian leading term has the same finite order by rotational invariance and is planar harmonic by the cylindrical equation. Flatten one graph with orthonormal linear part. The extended real component is \(s W(x,s)\) in tangent and transversal coordinates, with smooth \(W\) and leading term \(P_m/s\), where \(P_m\) is harmonic and vanishes on the tangent line. The leading term of \(W(x,h(x))\) for the other tangent graph \(s=h(x)=O(x^2)\) is \(\partial_s P_m(x,0)\), a nonzero one-variable monomial by harmonic Cauchy uniqueness. Thus for all small \(x\ne0\), \(W(x,h(x))\ne0\) and the two graphs coincide. At an axis pole the same proof in full three-dimensional graph coordinates applies: \(\partial_s P_m(x,0)\) is a nonzero tangential polynomial; if unequal graph values accumulate then \(W(x,h(x))\) vanishes on open sets accumulating at the contact, so every derivative at it would vanish. The tangent at a common pole is necessarily the horizontal plane. It follows that the locus of tangential meetings is both open and closed on the first wall, and if nonempty the two whole walls coincide by connectedness. All remaining intersections for distinct signed ovals are transverse and isolated. In particular distinct ovals cannot meet at a contact with the core since both would then be tangent to it. Their angular contact lengths sum to the angular length of the union, bounded by \(e_0\) by the trace in Section 1. Summing (11) in (10) yields \(4\pi N\le4\pi+2e\), where \(e\le2\pi\) is the angular length of the contact union for any \(N\) distinct realizers. Thus two realizers require \(e=2\pi\).

### 8. Saturation of the real contacts

If \(e=2\pi\), the finitely many closed contact sets cover the core boundary. They are disjoint by Section 7, so one is the whole connected circle. Its oval is the core oval and \(C\) itself is a realizer. If there were another one, its whole signed oval would be strictly off the core and would give a common divisor germ in the open product by Section 7. We show this forces a real analytic wall patch on the core. Such a patch would contradict noncontinuability by analytic boundary regularity for the homogeneous Dirichlet Helmholtz problem on an analytic noncharacteristic boundary (the usual analytic elliptic boundary regularity theorem, with analytic coefficients, analytic zero trace and smooth solution on the closed side).

We include the required two-root argument. Within the remainder of Section 8 the letters for the graphs, weights and profiles and the equation numbers are local. The symbols \(\mathcal U,\mathcal P\) denote the field pair and its entire part, respectively, as in Section 2. Use (7) above on the common zero set.
Suppose there is a common divisor germ at a point above \((\alpha_0,\beta_0)\). The simultaneous zero set has dimension at most one, since the fields cannot vanish on an open set by the plane estimates and continuation. For the cover's connectivity one can also loop just \(\alpha\) around \(K\), changing the square-root sign. The common germ thus contains a curve branch. Choose polynomials \(P,Q_0\) of one variable with \(P(\alpha_0)=Q_0(\beta_0)=1\) and both arbitrarily small on \(K,\bar K\) respectively. This is the one-variable Runge polynomial approximation theorem on the union of a closed Jordan disk and one exterior point, whose complement is connected, followed by normalization. Hence a holomorphic weight
\[
                 W=e^{\alpha^2+\beta^2} P(\alpha)Q_0(\beta)
\]
can be made strictly larger in modulus at the germ than throughout \(K\times\bar K\), and nonconstant along the curve branch. For the latter, if necessary multiply by \(1+\epsilon(\alpha-\alpha_0)\) or its second-coordinate counterpart for a nonconstant coordinate, with small nonzero \(\epsilon\). Choose \(c>0\) strictly between the two modulus bounds. By (7), all simultaneous zeros with \(|W|\ge c\) have bounded coordinates.

On the finite cover take all one-dimensional irreducible components of the simultaneous zero set on which \(W\) is nonconstant. The union is relatively closed by local finiteness of analytic components. Its projection by \(W\), intersected with \(\{|w|>c\}\), is nonempty, bounded, and relatively open by the open mapping theorem on analytic curves (local parametrization suffices). The relative boundary in \(\{|w|>c\}\) has positive one-dimensional Hausdorff measure: a small disk in the projection supplies a positive interval of arguments, and rays in those directions meet the relative boundary farther out. At every such boundary point take a converging sequence of projected values. Boundedness and closedness on the finite cover imply, after extraction, that one coordinate reaches its physical boundary. Both cannot, by the choice of \(c\). Up to interchange and conjugation, a set of images of positive length comes from \(\alpha=a\in\partial K,\ \beta\in\bar E\), with both limiting values zero by Section 2. When using reflected contacts the projecting function becomes \(\overline{W(\bar\beta,\bar\alpha)}\), which has the same local smoothness. Positive length here can be read as positive outer measure.

The second component has finite order \(m_0\ge1\) as a function of \(\beta\) there. At every such point the \((m_0-1)\)-st \(\beta\) derivative of that component has a simple root. The smooth one-sided implicit function theorem gives a graph \(\beta=D(\alpha)\), holomorphic on the fluid side, smooth to the edge. One may use a smooth local extension for the real implicit theorem and holomorphic uniqueness on the open side. Take countably many such charts for each order, with bounded graph derivatives after shrinking. On contacts of the same order in a chart the projected value \(W(a,D(a))\) (or its reflected counterpart) is locally Lipschitz along the smooth edge. The two poles contribute at most countably many images. Therefore on some chart off the axis a set of positive arclength on the physical edge gives simultaneous zeros on this graph. It follows that
\[
                        \mathcal U(\alpha,D(\alpha))=0                      \tag{1}
\]
on a whole one-sided neighborhood on the selected determination. Indeed the two compositions are holomorphic there and smooth to the edge. For boundary uniqueness one can map a half-disk smoothly and conformally to such a chart. A local flattening is supplied by a positive harmonic function with zero values on the arc and positive data away on a smooth local subdomain, using its harmonic conjugate, boundary regularity and the Hopf lemma. A bounded holomorphic function on the half-disk vanishing continuously on a boundary subset of positive length vanishes identically, by mapping to a disk away from the two corners and applying Jensen's inequality to its logarithm (the negative part would have unbounded integral by Fatou if the function were nonzero). This proves (1).

#### 8a. Coupling the two roots at the real corner

In a neighborhood of a fixed point \(a\) of this arc start at the real corner \((a,\bar a)\) with the physical pair. Connect \(\bar a\) in the \(\beta\)-plane to \(D(a)\) by a simple smooth path entering \(\bar E\) (the conjugated fluid), meeting the boundary only at its start, and avoiding \(-a\). This is possible since \(\Re a\ne0\). Use a narrow simply connected bounded tube \(T\) about the path, having a short smooth initial boundary arc on \(\partial\bar K\), containing a disk about \(D(a)\) and with closure avoiding \(-a\). It may be chosen smooth, with uniformly bounded lengths of interior paths from a fixed point and standard smooth collar charts. Shrink the first-coordinate neighborhood as needed. Sections 1 and 2 give the continuation from the physical corner on the product of the one-sided neighborhood with \(T\), smooth to its relevant edges, with no singularity from \(\alpha+\beta=0\).

For the meridian equation \(U_{rr}+r^{-1}U_r+U_{zz}+k^2U=0\) put \(\psi=\sqrt r\,\mathcal U\) on this product, with either fixed determination of the square root. Thus
\[
 \psi_{\alpha\beta}=V(\alpha,\beta)\psi,\qquad
                 V(\alpha,\beta)=-\frac14\left(k^2+\frac1{(\alpha+\beta)^2}\right).
\]
The real zero is \(\psi(a,\bar a)=0\) along the real edge. Equation (1) says the second zero on the product belongs either to \(\psi\) or to \(\psi-H\) where \(H=2\sqrt r\,\mathcal P\). Indeed switching the sign of the cosine part sends \(\mathcal U\) to \(2\mathcal P-\mathcal U\). In either case write \(H\) for the correction required, taking \(H=0\) in the first case. It is holomorphic on a full neighborhood and satisfies \(H_{\alpha\beta}=VH\). All sign choices are fixed on a smaller chart.

Let \(A(t)\) parametrize the real edge by the inverse of the conformal flattening used in Section 3, with the upper half-disk mapping to \(E\), so \(A'(t)\ne0\). From now on \(A,B,D\) denote functions of this parameter, with \(B(t)=\overline{A(\bar t)}\) holomorphic in the lower half-disk and smooth up to the interval, and \(D(t)\) denoting \(D(A(t))\) holomorphic on the upper side. On the interval put
\[
 Y(t,\beta)=\psi(A(t),\beta),\qquad
       P=Y_\beta(t,B),\quad Q_*=(Y-H(A,\cdot))_\beta(t,D).
\]
We have \(Y(t,B)=0,\ Y(t,D)=H(A,D)\). In all profiles \(\beta\in T\). Differentiation and the differential equation give, on the real interval,
\[
 \begin{split}
 \dot Y(t,\beta)&=-\dot B P+\dot A\int_B^\beta V(A,b)Y(t,b)\,db,       \tag{2}\\
       L\dot A+Q_*\dot D &=P\dot B,\\
              L&=\int_B^D V(A,b)Y(t,b)\,db-H_\alpha(A,D).              \tag{3}
 \end{split}
\]
A dot means derivative in \(t\). In particular (2) is an equation for the **whole** analytic profile, with a known lower-side input \(B(t)\). Neither \(Y\) nor \(A\) is assumed extendible across the real edge.

Shrink to an interval where \(P\ne0\) and \(\det(P,\dot P)\ne0\), the determinant being over the two components. This can always be done inside any open interval. The vector \(P\) on the real edge is a common nonzero scalar times the two conormals \(q,\bar q\), because the tangential derivatives vanish and the coordinate derivatives are complex linear combinations of the real derivatives. The actual conormal cannot vanish on an open arc by zero extension and Cauchy uniqueness. Nor can its phase modulo \(\pi\) be constant there, since that would give zero Cauchy data for a fixed real quadrature of the true field, impossible from the axial plane at infinity. The derivative of the projective ratio therefore does not vanish identically on any regular interval.

We now solve for \(\dot A,\dot D\) by formulas involving only \(A,D,Y\) and the known \(B,\dot B\). All formulas used will have nonvanishing denominators after shrinking to an open subinterval.

* If \(\det(L,Q_*)\ne0\) somewhere, use (3) directly.
* Otherwise \(P,L,Q_*\) are collinear by (3) and \(\dot B\ne0\). If \(Q_*\) is not identically zero, choose an interval on which it is nonzero. Write \(\pi\) for a common affine projective coordinate for \(P,Q_*\), a quotient of components with nonzero denominator. By (2), (3) and vanishing of the fields at the two roots,
\[
             \dot P=Y_{\beta\beta}(B)\dot B,\qquad
             \dot Q_*=(Y-H)_{\beta\beta}(D)\dot D.
\]
For the second identity the mixed derivative at \(D\) is \(V(A,D)(Y(D)-H(A,D))=0\). Differentiating \(\pi(P)=\pi(Q_*)\) gives
\[
       \dot D=
       \frac{d\pi_P(Y_{\beta\beta}(B))\dot B}
            {d\pi_{Q_*}((Y-H)_{\beta\beta}(D))}.                     \tag{4}
\]
The numerator is nonzero by the projective variation, hence so is the denominator. If instead \(Q_*\equiv0\) on the interval, take the least order \(j\ge2\) of the second component of \(Y-H\) in \(\beta\) along these roots, shrinking so that its \(j\)-th derivative is nonzero. The finite order follows from Section 2 since \(Y-H\) equals the selected pair times a nonvanishing scalar and possibly a minus sign. All lower derivatives of that component vanish along the interval. Differentiating its \((j-1)\)-st derivative gives \(\dot D=0\), because \(\partial_\alpha\partial_\beta^{j-1}(\psi-H)=\partial_\beta^{j-2}(V(\psi-H))\) has zero second component there.
* With \(\dot D\) now known in the collinear case, if \(L\ne0\) somewhere use a nonzero coordinate of (3). Otherwise \(L=0\) on the interval. Differentiate this identity by (2). The endpoint terms at \(D\) cancel against \(H_{\alpha\beta}(A,D)\dot D\), and the one at \(B\) vanishes. The result is
\[
 \begin{split}
      N\dot A &= P\dot B\,J,\\
      N &=\int_B^D\left[V_\alpha(A,b)Y(b)
                +V(A,b)\int_B^b V(A,c)Y(c)\,dc\right]db-H_{\alpha\alpha}(A,D),\\
      J &=\int_B^D V(A,b)\,db
            =-\frac{D-B}{4}\left(k^2+\frac1{(A+B)(A+D)}\right).
 \end{split}                                                        \tag{5}
\]
If \(J\ne0\) somewhere, a nonzero coordinate of \(N\) gives \(\dot A\). Finally if \(J\equiv0\), then \(D\ne B\) since one is in the fluid and one on its boundary, so differentiate \((A+B)(A+D)=-1/k^2\). The coefficient \(2A+B+D\) of \(\dot A\) either is nonzero somewhere or vanishes on the interval. In the latter case simply differentiate \(2A+B+D=0\). Both give \(\dot A\). This covers negative as well as positive signed radii.

#### 8b. Actual continuation from the profile equation

On the chosen interval use the specific formulas just obtained, retaining only the selected scalar equations needed to solve for the two velocities. Together with (2) they give an ordinary differential equation for \((A,D,Y)\) in
\[
       \mathbb C^2\times\{Y\in C^4(\overline T;\mathbb C^2):
                                      Y\text{ holomorphic in }T\}.
\]
This is a complex Banach space in the usual norm. The real-edge solution is smooth in \(t\) with values in this space. Every operation on the right is holomorphic in the unknowns near the selected data, including evaluation of the profile jets at the moving **interior** \(D\) by Cauchy's formula. Integration in the tube is bounded as a primitive with fixed interior base point in the indicated norm, by bounded path lengths and differentiation of the primitive. Subtracting its value at \(B\) supplies a moving lower endpoint. The evaluations at \(B\) up to order two are bounded linear functionals, continuous in operator norm to the edge by the spare derivatives and the smooth chart. Their dependence on \(t\) is holomorphic on the open lower half-disk, since \(B(t)\) is then interior to the tube after shrinking. The same holds for the known \(\dot B\). Hence the right-hand side is continuous up to the interval, holomorphic in the lower half-disk and uniformly bounded and Lipschitz in a small ball of the unknowns there, by the explicit operations and nonzero denominators.

Center the parameter at a chosen interior point of the interval. With the actual initial values there, successive integral iteration along straight segments from zero in the closed lower half-disk is a contraction on a sufficiently small disk in the space of continuous functions holomorphic inside, in a small closed ball about the constant initial vector. Integration preserves that space, by primitives in the interior and continuity to the edge. On the real interval uniqueness of the ordinary integral equation gives exactly the original solution. Thus \(A(t)\), already holomorphic above, has a matching holomorphic extension below and is holomorphic across by Morera. Its derivative is nonzero. This gives a real analytic arc on the actual meridian and therefore an open real analytic physical wall patch. This excludes saturation for two or more realizers and completes the proof.

### Appendix A. Finite boundary order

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







### Appendix B. Mixed interval cost


Let \(X\) be a finite disjoint union of finite circles with length \(dx\). An edge type \(i\) is an increasing \(C^2\) diffeomorphism \(T_i\) between open arcs. Use letters \(i,\bar i\), with inverse letter corresponding to the inverse map. There are finitely many types. Write \(D_a\) for the open source arc of letter \(a\). There is a compact set \(K_i\subset D_i\) of edges to charge and \(K_{\bar i}=T_i K_i\). There is no assumption of invariance of these compact sets.

Suppose there are pairwise disjoint open sets \(O_a\subset D_a\) for all letters, with \(O_i\) and \(T_i^{-1} O_{\bar i}\) disjoint. For a step \(a\) these alternatives at the source are called initial and final respectively. There is also an open set \(M\) disjoint from all \(O_a\). Call points of \(M\) or any \(O_a\) marked. Call the remaining **open** alternative for a step a tie:
\[
        P_a=D_a\setminus\overline{O_a\cup T_a^{-1}O_{\bar a}} .
\]
It is taken to \(P_{\bar a}\) by \(T_a\). Use chronological words where a step and its immediate inverse cancel. Consider words consisting entirely of ties, with all their intermediate steps taken on the indicated open tie arcs, not restricted to the compact sets. Assume:

1. The maps on the open tie arcs are real analytic. Any word of ties fixing a point has derivative one there.
2. No nonempty freely reduced word of ties is the identity on a nonempty open interval.
3. No nonempty freely reduced word of ties joins two marked points.

Then
\[
                    |M|+\sum_i\int_{K_i}\min(1,T_i')\,dx\le |X|,    \tag{1}
\]
where the sum counts each type once. These assumptions and the bound also work for countably many types by finite restriction. No measure-zero assumption on the sets where no open alternative holds is needed.

#### Proof

A word is defined along compact sets if each letter is used at a point of its \(K_a\); it is then defined on an open neighborhood in the original arc domains. Reduction preserves the map and leaves intermediate steps taken from the original trajectories. We treat words also as formal elements in the free group on the types.

#### 1. Propagation of a marked direction

For any finite set of words defined on an interval, a dense open set of points there has one of the three open alternatives at every step. This follows by pulling back open dense sets by intermediate diffeomorphisms. A nonempty reduced word cannot take a point of \(M\) to \(M\). If so one could arrange all steps to have open alternatives since these endpoint conditions are open. An all-tie path is excluded. A first strict step after ties must be final: otherwise it is initial at a marked point reached from \(M\), or initial at the very start in \(M\). Between consecutive strict steps a final then an initial is impossible: for a nonempty tie segment it joins two marks, and for an empty one it violates disjointness or reduction. A last final sign cannot end in \(M\), even after a tie segment.

Define \(Q\) to be the open set from which a marked point can be reached by a reduced tie path, including the empty path. That path is unique as a formal word. Otherwise reverse one and follow the other; free reduction would leave a nonempty tie path between marks. At a point of \(Q\) designate a preferred letter: the first step of its nonempty path, or, for an already marked point in \(O_a\), the letter \(a\). A point of \(M\) has no preferred letter. Each of these alternatives on \(Q\) is open, including the particular path and final mark.

Starting in an interval in \(Q\), when the first letter is not preferred there, a reduced word propagates a preferred direction back toward the start. Precisely, at all points where the three alternatives suffice, its final point is in \(Q\) with preferred letter inverse to the last letter used. For a single step it cannot be initial. A final step gives the claim directly, and for a tie prepend the reverse step to the unique path to the mark, which is reduced because the step was not preferred. Iteration proves the assertion. Thus for two such reduced words of the same length with different formal values their images of this interval are disjoint. Cancel a common suffix by injectivity. The two images up to the last different letter have different preferred letters on dense open subsets, so cannot overlap on any open interval.

#### 2. Local analytic maps with no hyperbolic returns

We need a fact about analytic ties. Suppose \(G,H\) are increasing real analytic maps given together with their inverses on \((-r,r)\), by words using ties only there, and their absolute displacements are less than \(10^{-7}r\) and absolute log derivatives less than \(10^{-7}\). Then they cannot be formally noncommuting under assumptions 1 and 2. Here a composite need only be defined where all intermediate points lie in its domains.

First we prove a growth fact. For any finite collection of maps with inverses, obtained by such tie words and restricted to compact subsets of open tie domains, derivatives of all length \(n\) trajectories obey
\[
                      |\log T_w'|=o(n)\quad\text{uniformly}.          \tag{2}
\]
Use inverse restrictions paired by taking the compact image. If (2) fails, reversal gives trajectories with average log derivative bounded above by a negative constant. Regard the trajectories as paths of point and letter in a compact space. Give the system an additional identity step everywhere to extend finite paths to bi-infinite ones. The bi-infinite path space is closed, since each allowed transition is on a compact set. The time averages of point masses along the bad segments have a weak limit along a subsequence invariant under shift, of negative mean for the continuous log derivative observable. Birkhoff's theorem and Poincaré recurrence give a forward trajectory with negative limiting average and with arbitrarily close returns of its starting point. Recurrence here follows by using a countable base. The identity step has zero log derivative.

The derivatives \(d_j\) of its prefixes, including \(d_0=1\), now have finite sum. In fixed collars of the compact domains the log derivatives of the individual maps are uniformly Lipschitz. A sufficiently small interval of radius \(\delta\) about the start follows all steps in these open collars with prefix derivatives at most \(2d_j\). Indeed inductively the variation of a prefix log derivative from the central value is at most \(2C\delta\sum_j d_j<\log 2\), and all image radii fit in the collars. At a sufficiently close late return this gives a strict contraction of the closed starting interval into itself, with a fixed point and derivative less than one. Every intermediate step is on its open tie domain, contradicting assumption 1. This proves (2).

For such a compact restriction take a positive Borel density
\[
                  R_\epsilon(x)=\sup_w e^{-\epsilon |w|}T_w'(x),
\]
over all admissible paths starting there, including the empty one. It is finite and uniformly bounded for fixed \(\epsilon>0\) by (2). For each allowed step
\[
        e^{-\epsilon} R_\epsilon(x)
       \le T_a'(x) R_\epsilon(T_a x)
       \le e^{\epsilon} R_\epsilon(x) .                              \tag{3}
\]
This follows by prepending the step and by using its inverse. Thus on each allowed interval the mass of its image is within factors \(e^{\pm\epsilon}\) of the original mass. No bound on \(R_\epsilon\) uniform in \(\epsilon\) is assumed.

Here is the local consequence we need, also valid for other words with the same local estimates. At a center \(x\) suppose the largest of the two forward absolute displacements of \(G,H\) is \(D>0\), their maps and inverses are defined on the interval of radius \(100D\) and have absolute log derivatives below \(10^{-5}\) there. On the interval of radius \(80D\) each displacement is below \(2D\) by the mean value theorem (for inverses first use inversion at the center), and a largest forward map, inverted if necessary, gives a map \(F\) moving every point to the right by between \(D/2\) and \(2D\). Apply (3) to compact restrictions on the interval of radius \(80D\) and inverse restrictions, using only smaller intervals when necessary. Normalize \(R_\epsilon\,dx\) to a measure \(\mu_\epsilon\) giving \([x,Fx]\) mass one. The interval of radius \(40D\) has bounded mass as \(\epsilon\downarrow0\): consecutive translates of this fundamental interval by \(F,F^{-1}\) cover it with a bounded number of steps staying in the restrictions.

For \(A=G,H\) and their inverses, the signed lengths
\(\mu_\epsilon([y,Ay])\) differ from the corresponding central signed length by \(o(1)\) uniformly for \(|y-x|<30D\). Subtract the signed lengths at \(x\) and at \(y\), then compare the mass from \(x\) to \(y\) with its image using (3). For inverse letters the central lengths are opposite up to \(o(1)\). Consequently for the commutator \(W=[G,H]\) and \(G W G^{-1}\) the signed displacements in this measure tend uniformly to zero within \(4D\) of \(x\), by adding signed lengths along the words. These two maps must have a common fixed point on \([x,Fx]\). If not, near each point of this compact interval one of the maps has nonzero displacement. That point lies inside a slightly shifted interval from \(y\) to the chosen image of \(y\), with \(|y-x|<4D\), by continuity. A finite such cover would have mass tending to zero. This contradicts the normalization.

Apply this consequence first at the center of \((-r,r)\) (or at a point within \(r/10\) with a nonzero displacement, since otherwise the maps are locally the identity). Suppose the two words were formally noncommuting. They freely generate on this pair. For completeness, the subgroup acts freely on the ambient word tree by left multiplication, so is free by the graph quotient and a spanning tree. Its rank is at most two by abelianization and exactly two by noncommutation. A surjection of the free group of rank two onto itself is injective: the group is residually finite by extending the partial permutations along a finite simple path spelling a given nonempty reduced word to permutations of its vertices, one per generator. Reduction ensures consistency and the endpoints differ. Precomposition with a surjection permutes the finite set of homomorphisms to each fixed finite group, so its kernel dies in every finite quotient.

The words \(W\) and \(G W G^{-1}\) are formally noncommuting. For example use \([G,H]=GHG^{-1}H^{-1}\); the two product orders have different reduced forms in this free pair. At their common fixed point both derivatives are one. Their commutator is analytic and cannot agree identically with the identity near the point by assumption 2. It therefore has no fixed point on a sufficiently short punctured interval. Apply the local consequence again with \(W,G W G^{-1}\) as the two maps and a center on this punctured interval arbitrarily near the common fixed point. Their maximum displacement is positive and is little-oh of distance to the fixed point, and all log derivatives tend to zero, including for the local inverses. Thus the required \(100D\) interval fits strictly in the punctured interval and all the word domains. The new commutator must have a fixed point there, a contradiction. This proves the local analytic fact.

#### 3. Slow derivative growth permits few reduced words

Fix \(0<\delta<1\). At any starting point \(x\) count the reduced words of length at most \(n\) defined along compact sets and satisfying
\[
               |\log T_v'(x)|\le\delta n
                         \quad\text{for every prefix }v .
\]
We claim the count is at most
\[
                         C(1+n)^3 e^{7\delta n}                     \tag{4}
\]
for sufficiently large \(n\), uniformly in \(x\) for fixed \(\delta\) and system.

On the interval of radius \(r_n=e^{-3\delta n}\) about \(x\), these words are defined in their open charts. All prefix log derivatives differ from their central values by \(O(n e^{-2\delta n})\). Indeed work with fixed collars of the compact sets inside their letter charts and a uniform Lipschitz bound for the log derivatives there. Inductively all image radii are at most \(2 e^{\delta n}r_n\); summing the log derivative errors of the previous steps gives the stated estimate, which in turn gives the radius bound by integration.

Group the words by endpoint circle and location in bins of length \(e^{-5\delta n}\), and by their log derivative at the start in bins of width \(e^{-\delta n}\). For a representative \(w_0\) in each bin the formal returns \(w w_0^{-1}\) and their inverses are defined throughout the interval of radius \(r_n/2\) about \(x\). Indeed the two endpoint maps have comparable derivatives, with center separation at most \(e^{-5\delta n}\), whereas the images of the full interval have room on each side of order at least \(e^{-\delta n}r_n\). The returns have log derivative \(O(e^{-\delta n})\) and displacement \(O(e^{-\delta n}r_n)\), by the inverse derivative bound and integration. Within each such return any intermediate log derivative varies by \(O(n e^{-2\delta n})\) there: for the reversed portion use the difference of the corresponding prefix and full log derivatives evaluated at the return image. Reduction preserves these controls.

We prove that any two returns \(g,h\) in a bin commute formally. Otherwise they freely generate as above. Work also with the three free generators
\[
                      u=g^2,\qquad v=h,\qquad w=g h g^{-1}.
\]
They form a basis of the subgroup of even \(g\)-parity in the free pair, as seen from its two-vertex covering graph with \(h\)-loops at both vertices and two directed \(g\)-edges interchanging the vertices, using one \(g\)-edge as spanning tree. New letters include the inverses. Their ambient word lengths are at most \(R=6n\).

We give details to ensure that a branch in the formal tree is accessible within the small interval. The ambient geodesics from the identity to the values of two reduced new words with different first new letters have common initial length at most
\[
                              B=(6(R+1)+1)^2 .
\]
Indeed any common vertex occurs along both expanded paths in the ambient tree, possibly after backtracking. Take the first visit along each path to each such vertex; these visits occur in order outward along the common geodesic since every path to a farther vertex must pass the nearer ones. Choose for each such visit a new-letter prefix followed by an offset inside one expanded new letter (allow empty offset at the end). For a fixed pair of offsets, including the two letter names, the quotient of the two prefix values is fixed: if \(p_1 s_1=p_2 s_2\) then \(p_1^{-1}p_2=s_1s_2^{-1}\). Because the new letters freely generate and the words start differently, the new length of that quotient equals the sum of the two new prefix lengths. Both prefix lengths are nondecreasing along the first visits (use the offset zero at letter starts). Hence repetition of a pair of offsets would keep both prefix lengths fixed, giving the very same vertex. Thus each pair of offsets accounts for at most one vertex.


In particular at a reduced new-letter concatenation the amount of ambient cancellation is at most \(B\), by applying the bound to the reversed inverse of the first block and the second block. Take the three words \(u^L,u^{-L},v^L\) with \(L=4B+10\). Their ambient lengths are at least \(L\) by cyclic reduction of a nonidentity power. The tripod center \(p\) of their three vertices lies within \(B\) of the ambient identity and on at least one of the three geodesics from it. Indeed it is a longest pairwise common-prefix vertex. The first directions from \(p\) to the three vertices are different and remain so when any of the three words is extended in reduced new letters, since cancellation eats at most \(B\) from the original end.

The map for \(p\) is available as a prefix after reduction of an expanded power. On \(|z-x|<r_n/3\) each of these polynomially long initial powers stays in the open charts: after every completed return the displacement from its initial point is at most \(O(L e^{-\delta n} r_n)=o(r_n)\), and the log derivative of each completed sequence is \(O(L e^{-\delta n})=o(1)\). This concerns the completed return steps, not their interiors, for which the original chart controls apply. In particular \(P=T_p\) has log derivative variation \(o(1)\) on this interval, by the intermediate variation estimate even if the prefix ends within a return. Put \(d=P'(x)\), \(x_*=P(x)\). The image contains the interval of radius \(d r_n/4\) about \(x_*\) in a length chart, with \(d r_n=o(1)\) by the prefix derivative bounds (intermediate derivatives are bounded by \(O(e^{\delta n})\) using the return endpoint and the corresponding original prefix). Use radius
\[
                            r_*=d r_n/100 .
\]

If the interval of radius \(r_*\) at \(x_*\) misses \(Q\), consider the returns \(p^{-1}g p,p^{-1}h p\) and their inverses. These are defined in a neighborhood of the interval of radius \(r_*/2\) there, have displacement \(o(r_*)\) and absolute log derivative \(o(1)\) by conjugation and the variation of \(P'\) in logarithms. Their endpoints still miss \(Q\). On reducing these words every step must be a tie throughout that smaller open interval. Indeed generically all steps have open alternatives. A first strict step could not be initial since the preceding tie path would put the start in \(Q\). A last strict step could not be final for the same reason at the end, and final followed by initial with only ties between is impossible by Section 1. Thus no strict step occurs on the dense open set, hence none anywhere by openness. Since every intermediate image is open, every step is then a tie. Section 2 gives a contradiction for large \(n\), because the two conjugates are formally noncommuting.

Otherwise choose an open subinterval there in \(Q\) with constant preferred choice (possibly none). Among the three initial powers select one whose initial direction from \(p\) is not preferred. Start from a point \(z_*\) in that subinterval, apply \(p^{-1}\) and this power, and then extend by arbitrarily many reduced new letters. The chosen power ends within \(r_n/20\) of \(x\), as \(P^{-1}(z_*)\) is within \(2r_n/100\) and the power has displacement \(o(r_n)\). For the next \(m\) steps choose new letters keeping the center image within \(r_n/10\) of \(x\), by moving left or fixing it when at or to the right of \(x\), and the opposite when to its left. Each of three inverse pairs has such a choice by monotonicity and inversion. The movements are less than \(r_n/100\), and avoiding the inverse of the previous letter leaves at least two choices. Each new letter has absolute log derivative below \(1/100\) on the interval of radius \(r_n/5\) at \(x\), for large \(n\).

For this fixed large \(n\), take a sufficiently small constant \(\rho>0\). The starting interval of radius \(\rho e^{-m/100}\) about \(z_*\) remains in the chosen subinterval, and all selected words are defined on it. Indeed \(p^{-1}\) and the initial power have bounded derivatives on a fixed smaller closed neighborhood and their composite has derivative bounded below by a positive constant there. During the extension the radius about the center trajectory increases by at most \(e^{m/100}\) times the radius after the initial part. Taking \(\rho\) small ensures the required chart room. Each final image has length at least \(c_n e^{-2m/100}\) with \(c_n>0\) independent of \(m\).

There are at least \(2^m\) distinct reduced ambient words from \(p\), since the new words are distinct and one prepends \(p^{-1}\). Their lengths are at most \(B+R(L+m)\), and their first letters are the chosen nonpreferred direction by the tripod argument. Keep those of one common length, losing at most the length bound plus one as a factor. Their images are disjoint by Section 1, contradicting finite length as \(m\to\infty\). This excludes noncommutation also in this case.

All returns in a bin thus commute formally. There are at most \(4n+1\) of them: if one is nontrivial, commuting elements preserve its unique translation axis in the ambient word tree and act by translations there. The axis comes from repeating the cyclic reduction in both directions and translating back, and is exactly the locus of minimal displacement since distance off it adds twice that distance. Translation determines the element by freeness on vertices; its signed length has modulus at most \(2n\). If all returns are trivial there is only one. The number of endpoint bins is \(O(e^{5\delta n})\) and of log derivative bins \(O((1+n)e^{\delta n})\). This proves (4).
#### 4. A reversible walk on the labels

Set \(w_a(x)={\bf1}_{K_a}(x)\min(1,T_a'(x))\), extended by zero. The measure \(w_a(x)\,dx\) is carried to \(w_{\bar a}(y)\,dy\) by \(y=T_a x\). At each \(x\) take step \(a\) with probability \(\lambda w_a(x)\), with a fixed sufficiently small \(\lambda>0\) giving total move probability at most \(1/2\), and stay otherwise, using a separate empty label. The walk preserves \(dx/|X|\), and its Markov operator \(P\) on that probability space is a positive semidefinite self-adjoint contraction: \(2P-I\) is itself a reversible Markov operator. We retain the labels, even when the point alone would not distinguish them.

Start at stationarity. Let \(Z_j\) be the log derivative of step \(j\), zero on a stay. These bounded variables are antisymmetric on reversing the labeled step. Put \(f(x)\) equal to the conditional mean of the outgoing log derivative. The incoming conditional mean at the same point is \(-f(x)\). Hence for \(l\ge1\)
\[
                  \mathbb E[Z_j Z_{j+l}]=-\langle f,P^{l-1}f\rangle\le0 .
\]
This follows by conditioning at the end of step \(j\) and using the Markov property. Every partial sum through \(j\le n\) has second moment at most \(n\|Z_1\|_\infty^2\). The probability that any such sum exceeds \(\epsilon n\) in absolute value tends to zero. Indeed check a fixed sufficiently fine subdivision of \([0,n]\) using the second moment estimate with threshold \(\epsilon n/2\), then use the bounded increments, rounding to integer times. This works for every fixed \(\epsilon>0\).

Write \(\nu_x^n\) for the distribution of the ambient reduced word after \(n\) steps starting at \(x\), deleting stays. All its prefixes on a path have derivatives given by partial sums in logarithms along the original path, since at each erased subwalk the map cancels identically. Consequently the mean entropy
\[
           H_n=\int_X H(\nu_x^n)\frac{dx}{|X|},\qquad
           H(\nu)=-\sum_v \nu(v)\log\nu(v)
\]
satisfies \(H_n=o(n)\). For the paths with all partial sums within the bound, (4) with \(\delta=\epsilon\) gives conditional entropy at most \(7\epsilon n+O(\log(n+1))\) at each start. All other paths have entropy at most \(n\log(1+\#\{\text{letters}\})\) conditionally and have vanishing mean probability. Split by the event at a further cost at most \(\log 2\), then let \(\epsilon\) tend to zero. These are finite distributions with measurable coefficients.

For a letter \(a\) let \(a\nu\) mean prepend \(a\) and freely reduce, a permutation of the free group. Conditional on the first step, the distributions mixing to \(\nu_x^{n+1}\) are \(a\nu_{T_a x}^n\) and, for a stay, \(\nu_x^n\). Their mean entropies integrated over the starts give \(H_n\) by stationarity. Thus \(H_{n+1}-H_n\) equals the integrated probability-weighted relative entropy of each component with respect to the mixture, by expanding the finite sums. This is nonnegative and bounds from below a quarter of the corresponding mean squared \(\ell^1\) difference: for probabilities \(p,q\) the relative entropy is at least \(2(1-\sum\sqrt{p q})=\sum(\sqrt p-\sqrt q)^2\) by \(-\log t\ge1-t\) applied to \(\sqrt{q/p}\), and use Cauchy-Schwarz. Along a subsequence the increments tend to zero by sublinear growth. Since stays have probability at least \(1/2\), the triangle inequality through the mixture gives
\[
        \sum_a\int w_a(x)\|\nu_x^n-a\nu_{T_a x}^n\|_1\,dx\longrightarrow0      \tag{5}
\]
on that subsequence. All expressions for a step of weight zero can be taken as zero after weighting.

#### 5. Paying each edge once

Let \(Y\) be the union of the compact-edge orbits meeting \(M\), a Borel set by the countable words and the chart domains. On \(Y\) each point has exactly one reduced word leading along compact edges to \(M\), allowing the empty word. Existence follows by reduction and uniqueness by reversing one word and following another, using Section 1. Allocate to the first letter of that word a unit at that point if the word is nonempty, allocating nothing on \(M\). The allocations \(p_a(x)\) are measurable. For each edge in \(Y\), exactly one of its two ends allocates to it, since prepending the edge to the return word at the other end and reducing gives the unique return word here.

On \(X\setminus Y\) let \(p_a(x)\) be the \(\nu_x^n\)-probability that the reduced word starts with \(a\). Then \(\sum_a p_a\le1\). The probability of starting with \(a\) under \(a\nu_{T_a x}^n\) is exactly \(1-p_{\bar a}(T_a x)\), since prepending cancels only against \(\bar a\) and the remaining reduced suffix then cannot start with \(a\). Thus in both regions
\[
   \sum_i\int w_i(x)\,|1-p_i(x)-p_{\bar i}(T_i x)|\,dx=o(1)
\]
by (5), summing once per type. Change variables at the second end. The cost on the left of (1) excluding \(|M|\) equals \(\int \sum_a w_a p_a\,dx+o(1)\), which is at most \(|X|-|M|+o(1)\). This proves (1).


### Appendix C. Transport and endpoint rigidity

In this appendix the notation, including equation and section numbers, is local. Its physical setting is the one in the main statement, with the continuation and growth proved in main Sections 1–4. References below to the physical appendix mean precisely those sections, including the trace continuation argument in Section 3.


Use two copies \(E_1,E_2\) of plane exterior domains of smooth closed disks, in coordinates \(a,b\) respectively, and fix \(k>0\). We state the local result by specifying exactly the hypotheses on the continued field. Use a two-component holomorphic field with local determinations \(\mathcal U\) on \(E_1\times E_2\) off \(a+b=0\), smooth up to the closed sides and their corners off that locus. We use the following properties.

* At fixed first boundary point, in the other open variable, one can continue the determinations along paths avoiding the exceptional sum, with smooth limits in the first coordinate from its open side. More precisely use small product charts up to the side along any compact such path. The analogous property holds on interchanging coordinates. Alternative determinations on an overlap differ by multiplication by a constant sign and addition of a pair holomorphic through the edge, with the same property at corners.
* On any chart with fixed square root,
\[
       Z=\sqrt{(a+b)/2}\,\mathcal U,\qquad
       Z_{ab}= V(a,b)Z,\qquad V(a,b)=-\tfrac14(k^2+(a+b)^{-2}).
\]
* The boundary points used are natural in this precise sense: no trace of the pair in one coordinate with the opposite coordinate fixed in its open exterior has a holomorphic extension across the boundary point. Require this throughout the small arcs under consideration. All statements about extension are joint for the two components.

An edge is a germ of biholomorphic correspondence \(y=h(x)\) between neighborhoods of two boundary points on opposite copies, taking boundary to boundary and open side to open side. The sum of the two coordinates is nonzero at the edge. On the open side both fields vanish on this graph on a specified determination. We allow either direction of travel. Such analytic edges arise in particular at persistent regular contacts between real analytic boundary arcs: in local holomorphic flattenings the boundary graph is real and extends by Schwarz reflection, with nonzero derivative by regularity. The requirement of an analytic edge between neighborhoods in the physical complex coordinates is explicit; analyticity in exterior conformal angles alone on general smooth boundaries is not being used for this inference.

Take a finite closed path of edges, returning to its initial point, with the corresponding local composition \(H\). Then
\[
                        H'=1\quad\text{at that point}.              \tag{1}
\]
If \(H\) is the identity germ, write the successive coordinates as \(x_j(t)\), \(0\le j<m\), in cyclic order, \(x_0(t)=x_0(0)+t\), \(x_m=x_0\). Then identically as a holomorphic germ
\[
  \sum_{j=0}^{m-1} x_j'(t)\left[
    k^2(x_{j+1}(t)-x_{j-1}(t))
     +\frac1{x_j(t)+x_{j-1}(t)}-\frac1{x_j(t)+x_{j+1}(t)}
                            \right]=0.                              \tag{2}
\]
In fact the total linear Volterra operator on a characteristic trace, defined in the proof, must be exactly the identity, to all kernel orders.

There is a further test for any finite path between boundary points, whether closed or not. At either endpoint suppose there is an ordinary common zero graph \(y=D(x)\) in the other **open** exterior, off the exceptional sum, holomorphic on the open side, smooth to the boundary, with nonzero vector \(\partial_y\mathcal U(x,D(x))\) at the endpoint. Here \(x\) is the local coordinate at that end and \(y\) the opposite coordinate. Then the two endpoint vectors must be proportional over \(\mathbb C\), and likewise along the corresponding nearby arcs. For a path of length zero this is the usual independent two-root obstruction. The path can transport it between different boundary points and different copies.

The endpoint test uses the additional hypothesis that the two entries on each chart of the field have no nontrivial constant linear relation as germs. Under this hypothesis the conclusion is stronger. With the left moving vertex coordinate \(x\) and opposite ordinary root \(y\), the right vertex and root coordinates are respectively
\[
                         c x+C,\qquad c y-C,\qquad c\in\{1,-1\},
\]
with a constant \(C\), as germs. The fields weighted by the square root agree under this change up to constant sign on the chosen determinations near the roots.

For the natural axial continuation setting specified in the physical appendix these hypotheses hold. In that setting a path with ordinary common graphs at both ends has **even** length, the vertex correspondence is the identity, and the ordinary roots have the same coordinate and sheet. In particular a single persistent analytic edge cannot join two ordinary outlets.

The hypotheses concern local analytic continuation and actual common zeros. No additional incident waves are used. We explain the naturality condition for the physical signed meridian setting at the end.

#### Proof

#### 1. Characteristic traces

Use the common parameter \(t\) starting in an open one-sided neighborhood of zero, with zero at the chosen boundary point. All coordinates \(x_j(t)\) are holomorphic through zero with nonzero derivatives and carry this one-sided neighborhood to their respective open sides. For an edge \(j,j+1\), let the two vertex traces be values of the same weighted pair \(Z\) on the edge chart with the neighbor fixed at its center value, the moving coordinate being \(x_j(t)\) or \(x_{j+1}(t)\). Both traces vanish at zero. We will also change the fixed neighbor at a vertex, possibly changing determination and square root.

We use operators on these trace germs of the form
\[
           f(t)\mapsto \sigma\left(f(t)+\int_0^t K(t,s) f(s)\,ds\right)+A(t),
           \qquad \sigma=\pm1,                                     \tag{3}
\]
where \(K\) is scalar holomorphic through \((0,0)\), and \(A\) is a holomorphic vector through zero. Integrate on the open side up to the initial endpoint, using smooth one-sided limits. One can use a small simply connected smooth half-chart with paths from zero of length \(O(|t|)\) staying within \(O(|t|)\) of zero, by flattening the smooth boundary in real coordinates. All formulas are independent of paths within a sufficiently small such domain by primitives and continuity. An integral of an analytic input extends through zero. The normalized linear parts \(I+K\) (writing the kernel for its integral operator) multiply by adding the two kernels and the convolution \(\int_s^t K_1(t,u)K_2(u,s)\,du\). Hence their **diagonal kernels add**. The inverse is of the same kind with negative diagonal kernel: the \(n\)-fold kernel product on a small complex disk is bounded by \(C^n|t-s|^{n-1}/(n-1)!\) by straight-segment integration. These formulas hold on the one-sided domain as well by using an ordered path and analytic continuation of the inner kernel integrals. Signs multiply separately.

#### 2. Two transport formulas

On an edge use independent parameters \(t,u\) at \(x_i,x_j\), in that order. The mixed equation becomes \(Z_{tu}=W(t,u)Z\), with
\[
       W(t,u)=x_i'(t)x_j'(u)V(x_i(t),x_j(u)).
\]
Write \(f(t)=Z(t,0),\ g(u)=Z(0,u)\) in this notation. Then
\[
              Z(t,u)=f(t)+g(u)+\int_0^t\int_0^u W(v,w)Z(v,w)\,dw\,dv .
\]
On the diagonal \(t=u\) the left side vanishes. The right side there is
\[
                        (I+K_i)f+(I+K_j)g ,
\]
with analytic kernels of diagonals
\[
 K_i(t,t)=\int_0^t W(t,w)\,dw,\qquad
 K_j(t,t)=\int_0^t W(v,t)\,dv .
\]
Indeed iterate the double primitive. In the part acting on \(f\), the innermost first variable is \(s\), the other \(n-1\) first variables are ordered from \(s\) to \(t\), and the \(n\) second variables are ordered from zero to \(u\). After integrating over these latter variables and the \(n-1\) former ones we have a kernel holomorphic across the corner bounded on complex segments by \(C^n |t-s|^{n-1}|u|^n/((n-1)!n!)\). Only \(n=1\) contributes to the diagonal. The computation with \(g\) interchanges the roles. Iteration indeed represents the given solution by the identical factorial remainder bound using lengths of the one-sided paths and boundedness of the solution. Thus passing across the edge has form (3) with sign \(-1\) and diagonal \(K_i(t,t)-K_j(t,t)\).

At a single vertex with coordinate \(x(t)\), change the fixed opposite coordinate from \(b_0\) to \(b_1\). These may be the neighbor centers on two different edges, or one may be an interior reference coordinate. Join them by a fixed finite-length path with interior in the open side avoiding \(-x(0)\); one can take short normal pieces at boundary ends and a compact interior path. Use a continuation along it and shrink the \(t\) chart. For the weighted pair continued along this path write \(f(t)=Z(x(t),b_0)\). The same double primitive uses the inputs \(f(t)\) and \(Z(x(0),b)-Z(x(0),b_0)\), and mixed coefficient \(x'(t)V(x(t),b)\). At fixed \(b_1\) the latter input contributes a function analytic in \(t\) through zero: the second-coordinate paths are fixed, and the analytic coefficient is bounded on a full \(t\)-disk uniformly along them. Iteration as above with the fixed length in place of \(|u|\) proves (3), with diagonal
\[
                       x'(t)\int_{b_0}^{b_1}V(x(t),b)\,db .           \tag{4}
\]
The formula is valid along a path of charts by integration of the mixed derivative along the path, with the one-sided endpoints obtained by limits. The integral in (4) is path independent since the potential has a rational primitive in \(b\). Changing determination or square root afterward only changes the overall sign and analytic additive term. If \(b_1\) is interior the kernels and analytic terms may also be taken holomorphic in \(b_1\) near its selected value, by appending a short variable complex segment to a fixed path. This argument works on either copy by symmetry of \(V\).

In particular a trace with a boundary neighbor is nonextendible through any nearby vertex under the naturality hypothesis: otherwise changing to a fixed interior neighbor gives an extension by (3), also at nearby vertices by rebasing the integral there. Rebasing adds a holomorphic term from integration up to the new base. Multiplication by the nonzero analytic square root and the local coordinate change preserve this conclusion.

#### 3. Closed paths

For a closed path start with a trace at the first vertex with a fixed interior opposite coordinate. Change neighbor to enter the first edge, use the two transports successively, and change back to the original opposite coordinate, determination and square root at the end. Write \(h(t)=H(x_0(0)+t)-x_0(0)\). For the original trace \(f\) this gives
\[
                 f(h(t))=\sigma(I+K)f(t)+A(t),                       \tag{5}
\]
in the notation (3), with \(\sigma=\pm1\). The derivative of \(h\) at zero is positive real since it preserves the boundary tangent line and its open side. If different from one, reverse the path if necessary to have \(0<h'(0)<1\).

We justify analytic extension in this case even though the side is only smooth. Rewrite (5) as
\[
                f(t)=\sigma f(h(t))- \int_0^t K(t,s)f(s)\,ds-\sigma A(t).
\]
It has a holomorphic solution on a small full disk taking the prescribed value \(f(0)\), by contraction in the norm of the difference divided by \(t\). The value equation at zero holds by continuity. Choose \(q<1\) with \(|h(t)|\le q|t|\); the integral costs \(O(r)\) in this norm on a disk of radius \(r\). Use bounded holomorphic differences divided by \(t\), with the max norm on vector entries. This solution equals the actual trace. Rotate the parameter so the inward normal is positive real. A narrow sector around this ray is preserved by iterations starting in a still narrower one, in the sense that the iterates all stay in the former sector. Indeed the successive angular changes are bounded by \(C|h^j(t)|\), summable with sum at most \(C|t|/(1-q)\). Include all radial segments from zero as well: along any sequence of radial shortenings and applications of \(h\), the same sum bound holds counting only the applications of \(h\). Thus the set obtained from a small initial open sector by all such operations lies in the open side except for zero. The difference divided by \(t\) is bounded there by one-sided smoothness. Taking the supremum in the difference equation gives a factor at most \(q+O(r)<1\), hence equality of the two solutions there. Holomorphic identity on the open side contradicts naturality. This proves (1).

Suppose \(h(t)=t\). If \(\sigma=-1\), (5) is a Volterra equation with invertible constant leading coefficient and analytic data. The inverse series in Section 1 would give extension. For \(\sigma=1\), the equation says the integral with kernel \(K\) is analytic. If that kernel is not identically zero, write it as \((t-s)^l L(t,s)\) with \(L(t,t)\) not identically zero, by the convergent expansion along the diagonal. Choose a nearby boundary point where this last value is nonzero. Differentiate the integral \(l+1\) times to obtain the term \(l!L(t,t)f(t)\) plus an integral with holomorphic kernel. Rebase at that boundary point, divide by the nonzero coefficient, and invert as in Section 1. This contradicts naturality there. Consequently the normalized return kernel vanishes identically.

Now add all diagonal contributions. At a vertex \(j\) the arriving edge contributes the negative integral from the previous neighbor center to its moving value, times \(x_j'\); the change of neighbor contributes (4) from the previous center to the next center; and the outgoing edge adds the integral from the next center to its moving value. At the initial vertex the two changes through the interior reference add to the same expression because \(x_m=x_0\). Hence
\[
                 0=\sum_j x_j'(t)\int_{x_{j-1}(t)}^{x_{j+1}(t)}
                                  V(x_j(t),b)\,db .
\]
Evaluating the primitive gives (2).

#### 4. Endpoint rigidity

For an open or closed path choose a reference trace \(f(t)\) at the left vertex with an interior neighbor. Use (3) and the variable endpoint of (4) to represent the two endpoint fields at a neighbor \(y\) near the respective ordinary zero. After multiplying each weighted pair by its own constant sign, denote the results by \(Z_i(t,y)\), \(i=L,R\), writing \(x_L(t),x_R(t)\) for the first and last vertex coordinates, respectively. We have
\[
 Z_i(t,y)= f(t)+A_i(t,y)+\int_0^t K_i(t,s,y)f(s)\,ds,\qquad
       \partial_y K_i(t,t,y)=x_i'(t)V(x_i(t),y).                     \tag{6}
\]
In the derivative formula only the last change of neighbor varies with \(y\). Here \(A_i,K_i\) are analytic through the edge. In these coordinates write the two ordinary roots as \(y=d_i(t)\). The equations
\[
                         Z_i(t,d_i(t))=0                              \tag{7}
\]
hold on the open side. Put \(P_i=Z_{i,y}(t,d_i(t))\ne0\).

We record an implicit argument used several times. Treat \(f(t),d_L(t),d_R(t)\) as four scalar current unknowns; the integral terms depending on the past function \(f\) in (6) are varied separately. Equations analytic in the current unknowns and in finitely many such integral terms, also with differentiated analytic kernels, force extension of the unknowns if the current Jacobian has rank four at a boundary point. Indeed rebase at that point and absorb the fixed initial integral into the analytic terms, preserving the current Jacobian (include the dependence on the current \(y\) in the Jacobian). Select four equations. On a small full disk solve by iteration subtracting the inverse fixed center Jacobian times the residual from the four functions, starting at the constant center values. In a sufficiently small sup norm ball the current derivative of this iteration has norm below \(1/3\) by continuity, and the additional integral dependence on \(f\) has norm \(O(r)\) by integration on segments of length at most the radius \(r\). All analytic functions and first derivatives needed are bounded on smaller neighborhoods. The residual on the initial constant vector tends uniformly to zero. This gives a holomorphic solution through the edge. Agreement with the actual solution follows on a small inward normal segment, using the same sup norm uniqueness on that segment, and then by holomorphic identity. Full rank is therefore impossible by naturality. Similarly neither \(d_i\) alone can extend analytically at any such point, since (6), (7) with that \(d_i\) prescribed give a second-kind Volterra equation for \(f\) with analytic coefficients.

The current linearization of (7) is
\[
                          \delta f+P_i\,\delta d_i=0 .
\]
It has rank four for independent \(P_L,P_R\), so they are proportional on the boundary. This proves the stated proportionality since multiplying by the square root at a zero only scales the derivative. The proportionality holds as an identity on the open side too by boundary uniqueness for the determinant. We use here the elementary fact that a holomorphic function continuous to a smooth boundary arc and zero there vanishes on the adjacent side, by zero extension and Morera's theorem (or by the distributional Cauchy-Riemann equation with zero jump).

Choose a common affine projective coordinate \(\pi\) on the two nonzero vectors, thus a ratio of components. Write \(P_L=h_* P_R\) with \(h_*\ne0\). Augment (7) by the identity \(\pi(P_L)=\pi(P_R)\). Its current differential must vanish on the kernel of the previous linearization; otherwise the combined equations have full rank. Since \(P_i\) has no current \(f\)-term by (6), we obtain, first on the boundary then on the open side,
\[
      p_L=h_*p_R,\qquad
      p_i=d\pi_{P_i}(Z_{i,yy}(t,d_i)).
\]
But differentiating the projective equality along the parameter gives \(p_L d_L'=p_R d_R'\), by \(Z_{i,ty}=x_i' V Z_i=0\) at the roots. The common projective ratio cannot be constant on a subarc. Otherwise it is constant on the open side and a nonzero scalar combination has zero Cauchy data on a noncharacteristic complex arc of zeros. Such an arc exists since \(d_i\) is nonconstant. Analytic Cauchy uniqueness would violate the assumed independence of the field entries. Thus \(p_R\) is not identically zero, and
\[
                   d_R'=h_* d_L',\qquad P_L d_L'=P_R d_R'.
\]
Differentiate (7) to get \(Z_{L,t}(t,d_L)=Z_{R,t}(t,d_R)\) with partial derivatives at fixed \(y\). By (6) the \(f'\) terms cancel, leaving an equation of the permitted implicit type with current \(f\) coefficient
\[
               S(t,d_L,d_R)=K_L(t,t,d_L)-K_R(t,t,d_R).
\]
The current derivatives of this new equation in the \(d_i\) are zero by the mixed equation at the roots. Therefore \(S=0\), since otherwise the new equations and (7) have full rank. Again this holds throughout the boundary interval and hence on the open side.

We can also append \(S(t,d_L,d_R)=0\) itself. Rank deficiency requires
\[
                    S_{y_L}+h_* S_{y_R}=0 .
\]
Taking the total derivative and using \(d_R'=h_* d_L'\) yields \(S_t(t,d_L,d_R)=0\) with both last arguments held fixed. The factor \(S_{y_R}=-x_R' V(x_R,d_R)\) is nonzero on some smaller boundary arc: otherwise continuity and the explicit formula for \(V\) give \(d_R=-x_R\pm i/k\) there with locally fixed sign, implying the forbidden analytic extension by boundary uniqueness.

Thus locally \(S(t,y_L,y_R)=0\) is \(y_R=\rho(t,y_L)\) with \(\rho\) analytic through the boundary. The analytic function \(\partial_t\rho\) vanishes at \((t,d_L(t))\). It must vanish identically. Indeed for a nonidentically zero analytic function with such vanishing, choose the least positive order of a \(y_L\)-derivative not identically zero along the boundary graph, in a small polydisk. Some derivative exists by one-variable identity in \(t\) and Taylor expansion in the other variable. The preceding derivative then vanishes along the graph and has a simple root at some boundary point. Holomorphic implicit solution and boundary uniqueness extend \(d_L\), impossible. Therefore \(\rho=\rho(y)\) and \(\rho'(d_L)=h_*\).

Using (6) and differentiating the identity \(S(t,y,\rho(y))=0\) gives, with \(x=x_L(t)\) and \(x_R(t)=\varphi(x)\),
\[
                V(x,y)=\varphi'(x)\rho'(y)V(\varphi(x),\rho(y)) .      \tag{8}
\]
The expression \(\partial_x\partial_y\log V\,/V\) is invariant under (8), by direct differentiation away from zeros. As a function of \(s=x+y\) it is a nonconstant rational function: it tends to zero at infinity and to \(-8\) at zero. Differentiate the resulting equality at generic points by \(\partial_x-\partial_y\). It gives \(\varphi'(x)=\rho'(y)\), hence a common nonzero constant \(c\). Substitution in (8), comparing the constant at infinity and the unique double pole, gives
\[
                \varphi(x)=c x+C,\qquad \rho(y)=c y-C,\qquad c=\pm1 .
\]
On this neighborhood \(Z_R(t,\rho(y))=Z_L(t,y)\). Indeed they solve the same mixed equation by (8), vanish on the same graph, and their \(y\)-derivatives there agree by \(P_L=h_*P_R\). Analytic Cauchy uniqueness at a point with \(d_L'\ne0\) gives the identity. The affine relation for the vertex coordinates extends throughout the original connected germ by analytic identity, and the relation for the ordinary roots by one-sided identity. This proves the strengthened endpoint assertion.

#### 5. Physical implication

In the physical application of the physical appendix the two copies are \(E,\bar E=-E\), with \(E\) the exterior of the signed meridian disk. The kernel continuation in that appendix supplies all the determinations and the chart regularity, including both signs at the regular corners. The change of sign of the cosine potential changes the pair to twice the entire part minus the original pair. The mixed equation follows by multiplying
\(U_{rr}+r^{-1}U_r+U_{zz}+k^2U=0\) by \(\sqrt r\) and using \(a=r+iz,b=r-iz\). Independence follows by continuation back to the physical real end, where the two opposite unit planes cannot satisfy a constant linear relation modulo an \(O(1/|x|)\) remainder. The two signs are connected by continuation around one meridian disk. Naturality follows by the last argument of the physical appendix; an extension even at a pole of a trace with interior neighbor would also give such an extension at nearby nonpoles. The same arguments apply after interchanging \(a,b\).

Suppose ordinary endpoints have been obtained as in Section 4. The affine first-coordinate map must carry the entire left vertex exterior onto the right vertex exterior. Indeed compare the two weighted germs in Section 4 with the neighbor fixed in a small open disk near the ordinary root. In the first plane the two domains are the source exterior and the inverse image of the target exterior. They overlap near the germ. If unequal, there is a path from the overlap to a point outside the closure of one in the other open domain, by regularity of the disks and connectivity. The path can avoid the single point where the sum vanishes, the same obstruction on both sides by the affine relation. At the first exit from the smaller common region, one germ continues through the other boundary. More precisely the path until first contact is in the common open set, and the continuing germ agrees with the chosen trace determination in a connected half-neighborhood of the exit point by continuation along the path. This contradicts naturality. Thus the two domains agree in the comparison coordinate. The other coordinate domains agree as well since they are the negatives of the first domains on both sides and \(\rho(y)=-\varphi(-y)\).

The affine image of the centroid of the bounded disk must be the corresponding centroid. Each is purely imaginary by signed symmetry, so \(C\) is purely imaginary. After restoring the original coordinate order the affine change sends the signed real meridian to itself with
\[
                  r'=c r,\qquad z'=(-1)^m c z+z_0,\quad z_0\in\mathbb R ,
\]
where \(m\) is the number of edges. Both products now agree under this transformation; one may continue the weighted identity to real infinity along matched paths off the zero-sum locus. Such paths exist since deleting a complex hyperplane from the connected product leaves it path connected. On the unweighted pair the two sides differ by a constant multiplier with square \(c\), including the possible choices of signs. At the real end either determination of the first field is its prescribed plane plus \(O(1/|x|)\), since the other determination is twice the entire part minus the first, with the spherical Fourier term decaying there. Taking \(|r|\) large at arbitrary fixed real \(z\) therefore forces \((-1)^m c=1\). For even \(m\) this gives \(c=1\) and \(C=0\) by preservation of the bounded disk. For odd \(m\) it gives \(c=-1\), so again \(C=0\) since the two exteriors are negatives. But then \(z'=z\) and the multiplier must equal one, incompatible with its square \(-1\). This excludes odd paths. In the even case both roots coincide in the common coordinates. They cannot occupy opposite sheets by the common-curve exclusion at the end of the growth argument in the physical appendix. This proves the physical conclusion.

