# Two distinct walls force open positive-slope boundary arcs in the complex meridian product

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

A counted incidence is persistent if a nearby regular common graph carries a whole open arc through it from one boundary to the other. More precisely in the coordinates above it is a point on a local common graph \(B=B(A)\), smooth up to the first boundary from the right half, with \(\Re B(i\theta)=0\) on an open interval containing the given angle and positive real derivative there. The graph on that interval is real analytic in these log coordinates by Schwarz reflection. Let \(\mathcal P_*\) be the relative closure of such incidences within the counted incidences, including sheet labels, and put
\[
          J_{\rm p}=\int_0^{2\pi}
               \sum_{\mathcal P_*\text{ over }\theta}\min(1,b)\,d\theta .
\]
For any \(N\ge1\) distinct original realizers with angular length \(e\) of the union of their real meridian contacts with \(\partial K\),
\[
              4\pi N\le 4\pi+2e+J_{\rm p},\qquad e\le e_0.          \tag{I}
\]
If \(N\ge2\), necessarily \(e<2\pi\) and \(J_{\rm p}>0\). In particular two original walls require a persistent open arc. Its angle change is analytic and cannot be a rotation. When the real contacts have length zero, two walls require \(J_{\rm p}\ge4\pi\) and at least three incidences in \(\mathcal P_*\) over each first angle in a set of positive length.

Thus the column is unique among all original solids in the absence of persistent open arcs, even allowing arbitrary positive measure and unbounded multiplicity of nonpersistent joint contacts. No Dirichlet condition on the core is assumed. The existence of the smooth natural core for a general column is not asserted.

## Proof

The field continuation and real wall cost are given below together with a separate interval lemma (Appendix B). The additional step is to charge ordinary and nonpersistent exits against the same angular measure. We handle the saturated real contact case at the end.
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
 |M_0|+\int_0^{2\pi}\sum_{\text{outside }\mathcal P_*}
                            \min(1,b)\,d\theta\ \le\ 4\pi .         \tag{8a}
\]
Here the sum is over the remaining counted incidences.

In a small chart about one such incidence denote by \(B=F(A)\) the smoothly extended graph used in Section 5, a real diffeomorphism on open neighborhoods with real parts of both the forward and inverse derivatives in the horizontal direction strictly positive. Shrink to avoid every persistent incidence. Define the smooth increasing angle change
\[
        T(\theta)=\Im F(i\theta),\qquad s(\theta)=\Re F(i\theta).
\]
On the zero set of \(s\) the graph lies on the two boundaries, and \(T'=b\) at the counted incidences. On any interval where \(s\equiv0\), its vanishing forces the derivative of the holomorphic graph from the incoming side to be real positive throughout, by the Cauchy-Riemann equations and shrinking the chart. All these points are persistent: as in Section 5 the connected incoming side carries the common graph, with every such point in its closure. Thus \(s\ne0\) on a dense open set.

If \(s>0\), the first angle gives an ordinary exit. If \(s<0\), the second angle \(T(\theta)\) gives an ordinary exit: hold that second angle fixed and move the horizontal coordinate of the output from \(s\) to zero. The inverse first real part increases from zero to a strictly positive value. At this new boundary point both fields vanish by closure from the connected incoming side. The entire construction is local on one sheet, with charts small enough that the short horizontal segments stay inside the inverse chart. This proves the two complementary open choices needed in Appendix B.

We give the localization details, since different joint graphs can project to the same angular sets. Split the incidences outside \(\mathcal P_*\) into countably many disjoint Borel pieces in these charts as in Section 5. Take finitely many pieces and compact subsets in each, using inner regularity in the projected angle and the continuous chart parametrization on the subset. Their compact incidence images are disjoint on the cover, so choose pairwise disjoint open neighborhoods there. Also take a compact subset of \(M_0\). There is an open neighborhood \(M\subset M_0\) of this compact subset whose angles each have a regular ordinary exit with the other log radius bounded below by a common positive constant, by a finite subcover (take \(M=\varnothing\) for an empty subset). Shrink the joint chart domains about the compact pieces so that their two kinds of ordinary exits lie in their respective disjoint incidence neighborhoods and have other log radius smaller than that constant. This is possible by continuity at \(s=0\). Within each chart use a finite union of open subintervals in the first angle containing its compact set with these properties, taking connected components and restricting the compact set accordingly. These restrictions are compact since the components form a finite relatively clopen partition there. The second-angle intervals in a single chart are disjoint by injectivity.

Use these subintervals as the types in Appendix B, with the positive choice \(s>0\) on the first end and the image of the negative choice \(s<0\) on the second. The resulting open choice sets are pairwise disjoint and avoid \(M\). Indeed any overlap between different chart pieces, or with \(M\), would give two distinct ordinary exits throughout an open interval, excluded by Section 3. Within one chart the interval restrictions prevent same-end overlap, and the two circles are disjoint. The two choices for one type pulled back to the first end are disjoint with dense union. The lemma bounds the cost of all selected compact pieces plus \(|M|\) by \(4\pi\). Taking suprema over the compact subsets and finite families proves (8a), with no integrability assumption.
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
                       \le 4\pi+J_{\rm p}.
\]
Thus \(\int\chi_*\,d\mu\le4\pi+J_{\rm p}\). Send \(\epsilon\) down to zero first, then \(M\) up to infinity. Monotone convergence gives
\[
                   \mu(\{D\ne0\})\le4\pi+J_{\rm p}.                  \tag{10}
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

Two distinct realizer ovals cannot count the same positive length here. For completeness, consider any tangential meeting of two such ovals at positive radius. Both are contained in the closed exterior of the core, the continued total vanishes on both, and this total is smooth on the closed exterior. Extend it smoothly locally to perform Taylor expansions. A nontrivial real component has a finite leading order, also at wall contacts with the core by the finite boundary order lemma below on the actual exterior of either body. At positive radius its signed meridian leading term has the same finite order by rotational invariance and is planar harmonic by the cylindrical equation. Flatten one graph with orthonormal linear part. The extended real component is \(s W(x,s)\) in tangent and transversal coordinates, with smooth \(W\) and leading term \(P_m/s\), where \(P_m\) is harmonic and vanishes on the tangent line. The leading term of \(W(x,h(x))\) for the other tangent graph \(s=h(x)=O(x^2)\) is \(\partial_s P_m(x,0)\), a nonzero one-variable monomial by harmonic Cauchy uniqueness. Thus for all small \(x\ne0\), \(W(x,h(x))\ne0\) and the two graphs coincide. At an axis pole the same proof in full three-dimensional graph coordinates applies: \(\partial_s P_m(x,0)\) is a nonzero tangential polynomial; if unequal graph values accumulate then \(W(x,h(x))\) vanishes on open sets accumulating at the contact, so every derivative at it would vanish. The tangent at a common pole is necessarily the horizontal plane. It follows that the locus of tangential meetings is both open and closed on the first wall, and if nonempty the two whole walls coincide by connectedness. All remaining intersections for distinct signed ovals are transverse and isolated. In particular distinct ovals cannot meet at a contact with the core since both would then be tangent to it. Their angular contact lengths sum to the angular length of the union, bounded by \(e_0\) by the trace in Section 1. Summing (11) in (10) proves (I). When \(e=0\) and \(N\ge2\), \(J_{\rm p}\ge4\pi\). The strict comparison of Section 5 applies also to the restricted count over \(\mathcal P_*\). Indeed at an incidence with both entries regular, in a small neighborhood conjugate interchange takes regular persistent arcs to such arcs by the smooth implicit uniqueness and the reciprocal slope, and so preserves the relative closure there in both directions. The exceptional sets are null as in Section 5. Thus the integral of the restricted count is strictly larger than \(4\pi\), or infinite, proving the three-incidence assertion.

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






### Appendix B. Angular cost lemma



Let \(X\) be a finite disjoint union of finite circles with length \(dx\). An edge type \(i\) is an increasing \(C^2\) diffeomorphism \(T_i\) between open arcs, with the two ends distinguished. Use letters \(i,\bar i\), with inverse letter corresponding to the inverse map. There are finitely many types. Write \(D_a\) for the open source arc of letter \(a\). There is a compact set \(K_i\subset D_i\) of edges to charge and \(K_{\bar i}=T_i K_i\). No invariance of the compact sets under the other maps is required.

Suppose there are open sets \(O_a\subset D_a\) for all letters, pairwise disjoint on \(X\). For each type the two sets
\[
            O_i,\qquad T_i^{-1}O_{\bar i}
\]
are disjoint with dense union in \(D_i\). Also let \(M\) be an open set disjoint from all \(O_a\). Then
\[
 |M|+\sum_i\int_{K_i}\min(1,T_i'(x))\,dx\ \le\ |X|.               \tag{1}
\]
The sum is over types once, not both directions. In particular, the complementary sets of the dense unions may have positive length. The result still holds for a countable collection by finite restriction. It requires disjointness for the open choices on the arcs, even when the compact sets are small.

#### Proof

Use chronological order for words. The empty word is allowed. A word is defined along compact sets at \(x\) if each successive letter has the corresponding point in its \(K_a\). Its map is then defined on an open interval about \(x\). Free reduction preserves the map there, by actual cancellation, and the intermediate steps left after reduction are a subsequence of the original steps.

#### 1. The constraint on an interval

For a letter \(a\) call the sign initial if the argument lies in \(O_a\), final if its image lies in \(O_{\bar a}\). On any interval where finitely many given words are defined with all intermediate steps in their open arcs, a dense open set has a strict sign at every step of every word. This follows by pulling back the dense open alternatives by the intermediate diffeomorphisms. Along a reduced word, after the first final sign all remaining signs must be final when strict, by disjointness and absence of backtracking. In particular if on a subinterval one sign is everywhere final, the image after all steps lies on a dense open subset in the last arrival set \(O_{\bar a}\), where \(a\) is the last letter.

Here and below this gives a disjointness assertion for two different words of the same length **provided the last place at which the letters differ is at or after a forced final sign in both words**. Indeed, cancel a common suffix using injectivity, and the two earlier images are disjoint open intervals since any intersection would meet two disjoint open sets simultaneously by density. We will ensure the proviso by retaining words with the same initial block.

A nonempty reduced word cannot start and finish in \(M\) even just at one point. An open interval about that point would still start and finish there, with a dense set of strict signs, and the first would have to be final.

#### 2. An obstruction to small return maps

Fix an interval \(I=(-r,r)\) in a length coordinate. Suppose two words \(g,h\) and their inverses are defined throughout \(I\), with every intermediate map in its open chart, and represent noncommuting elements of the free group on the letters. We claim that this is impossible if their maps on \(I\) are sufficiently close to the identity, with displacement at most \(\eta r\) and absolute log derivative at most \(\eta\), for an absolute small \(\eta>0\). For instance take \(\eta=10^{-5}\).

We include the group details. Noncommuting words \(g,h\) freely generate on this pair. Indeed, their subgroup acts freely on the ambient word tree by left multiplication. The quotient is a graph with this tree as its universal cover, so the subgroup is free by a spanning tree, of rank at most two by abelianization and exactly two by noncommutation. The epimorphism from the rank two group onto this subgroup is injective: a finite-rank free group is residually finite by extending the partial permutations of a finite simple path spelling a given nonempty reduced word to permutations on its vertices, one permutation per generator. Reduction ensures no conflicting prescriptions, and the path endpoints differ. A surjective endomorphism induces an injection, hence a permutation, on homomorphisms to each fixed finite group by precomposition. Thus any kernel element dies in every finite quotient. This proves the assertion after identifying the subgroup with a rank two free group.

Now use four new free generators \(c_j=g^j h g^{-j}\), \(1\le j\le4\). Freeness follows by combining runs with equal \(j\), leaving nonzero powers of \(g\) between nonzero powers of \(h\). On \((-r/2,r/2)\) these generators and their inverses have displacement below \(r/100\) and log derivative in \((-1/100,1/100)\). They are mutual inverses on the relevant overlaps. All intermediate maps of these words are defined there.

There is a finite number \(L\ge1\), depending on the words, such that two reduced expressions in the new generators with different first new letters have reduced ambient words with common prefix shorter than \(L\). To see this, let \(R\) bound the lengths of the expanded new letters. A common prefix vertex in the ambient word tree lies on both expanded paths, since it lies on their geodesics. On each path a new-letter prefix vertex is within distance \(R\) of that vertex. The two new-letter prefixes then differ by an element in the ambient ball of radius \(2R\). Only finitely many subgroup elements lie there, so their new lengths are bounded by a constant \(B\). But the distance in the new tree is the sum of the two prefix lengths there. Therefore the ambient common prefix has length at most \(RB+R\). This reasoning includes an empty prefix.

Choose a point \(z\in(-r/8,r/8)\) at which all words of ambient length at most \(L\) that are defined in the open charts have strict signs at every step. This is possible by the dense open property on their domains, omitting domain boundaries, with finitely many words. Fix a neighborhood of \(z\) of radius \(\rho<r/16\) where those defined prefixes remain defined with those signs. Among length \(L\) prefixes at \(z\), at most one can have every sign initial, by disjointness of initial choices at every vertex. Thus at most one first new letter can occur for a reduced expression with ambient length at least \(L\) and this exceptional prefix. Forbid that first letter if it exists.

Build reduced expressions of \(m\) new letters, keeping the images of \(z\) in \([-r/8,r/8]\). Whenever the image is nonnegative choose a map moving it to the left or fixing it; whenever negative choose the opposite. Each inverse pair has an option by monotonicity and inversion, and the displacements are small enough. Excluding the forbidden first letter or the inverse of the preceding letter still leaves at least three choices. There are at least \(3^m\) distinct resulting free words. Their ambient reduced lengths are at most \(Rm\), and for all sufficiently large \(m\) all are at least \(L\) by finiteness of the smaller ambient ball and freeness.

All the expanded maps on \((z-\rho e^{-m/100},z+\rho e^{-m/100})\) stay in the required open charts, by the derivative bound for each new step and the room around the center trajectory. Reduction keeps the maps there. Each image has length at least \(2\rho e^{-2m/100}\) and lies in \(I\). By the forbidden choice and the neighborhood at \(z\), the first \(L\) ambient letters of each reduced word include a forced final sign on this small interval. Retain a common length and a common prefix of length \(L\), losing at most a factor \((Rm+1)\) times the fixed number of such prefixes. By Section 1 all retained images are disjoint. Their total length tends to infinity, a contradiction.

#### 3. Subexponential counts at small derivative growth

Fix \(0<\epsilon<1\). At any \(x\) consider the reduced words of length at most \(n\) defined along compact sets such that every prefix map \(F\) satisfies
\[
                   |\log F'(x)|\le\epsilon n .
\]
For all large \(n\) their number is bounded uniformly by
\[
                     C(1+n)^3 e^{6\epsilon n}.                       \tag{2}
\]
Constants may depend on the finite system and the threshold on \(\epsilon\).

In fact every such word is defined on the interval of radius \(r_n=e^{-3\epsilon n}\) at \(x\). Each prefix log derivative differs there from its center value by \(o(1)\) uniformly. Take fixed collars of all the compact sets inside their open source arcs with a uniform bound \(C_0\) for the first derivatives of the letter log derivatives. By induction all intermediate differences from the center trajectory are at most \(2 e^{\epsilon n}r_n\): the sum of log derivative errors from previous image intervals is at most \(2n C_0 e^{\epsilon n}r_n=o(1)\), and integration gives the stated bound, within the collars for large \(n\).

Group the words by output circle and endpoint in arcs of length at most \(e^{-5\epsilon n}\) using \(O(e^{5\epsilon n})\) bins, and by log derivative at \(x\) in bins of width \(\eta/100\) in the indicated range. In a group with one chosen word \(w_0\), the returns \(w w_0^{-1}\) and their inverses are defined on the interval of radius \(r_n/4\) at \(x\). Indeed both maps from the original interval have comparable derivatives, their center separation is \(o(e^{-\epsilon n}r_n)\), and the inverse of either can be used after the other on this smaller interval. Each return displacement at the center is \(o(r_n)\) by the inverse derivative bound, with absolute log derivative at most \(\eta/50\) on the smaller interval for large \(n\). Hence they satisfy Section 2, including the displacement bound there. All the returns in a group must commute in the free group.

There are at most \(4n+1\) such distinct elements. If there is a nontrivial one its centralizer acts by translations on its invariant line in the word tree, the line obtained by repeating its cyclic reduction in both directions and translating back. This line is unique since displacement away from it increases by twice the distance to it; a commuting element preserves the line and cannot reverse its translation direction. The integer translation determines the element by freeness on vertices, and has size at most word length, here at most \(2n\). The group with no nontrivial return has size one. This proves (2).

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
satisfies \(H_n=o(n)\). For the paths with all partial sums within the bound, (2) gives conditional entropy at most \(6\epsilon n+O(\log(n+1))\) at each start. All other paths have entropy at most \(n\log(1+\#\{\text{letters}\})\) conditionally and have vanishing mean probability. Split by the event at a further cost at most \(\log 2\), then let \(\epsilon\) tend to zero. These are finite distributions with measurable coefficients.

For a letter \(a\) let \(a\nu\) mean prepend \(a\) and freely reduce, a permutation of the free group. Conditional on the first step, the distributions mixing to \(\nu_x^{n+1}\) are \(a\nu_{T_a x}^n\) and, for a stay, \(\nu_x^n\). Their mean entropies integrated over the starts give \(H_n\) by stationarity. Thus \(H_{n+1}-H_n\) equals the integrated probability-weighted relative entropy of each component with respect to the mixture, by expanding the finite sums. This is nonnegative and bounds from below a quarter of the corresponding mean squared \(\ell^1\) difference: for probabilities \(p,q\) the relative entropy is at least \(2(1-\sum\sqrt{p q})=\sum(\sqrt p-\sqrt q)^2\) by \(-\log t\ge1-t\) applied to \(\sqrt{q/p}\), and use Cauchy-Schwarz. Along a subsequence the increments tend to zero by sublinear growth. Since stays have probability at least \(1/2\), the triangle inequality through the mixture gives
\[
        \sum_a\int w_a(x)\|\nu_x^n-a\nu_{T_a x}^n\|_1\,dx\longrightarrow0      \tag{3}
\]
on that subsequence. All expressions for a step of weight zero can be taken as zero after weighting.

#### 5. Paying each edge once

Let \(Y\) be the union of the compact-edge orbits meeting \(M\), a Borel set by the countable words and the chart domains. On \(Y\) each point has exactly one reduced word leading along compact edges to \(M\), allowing the empty word. Existence follows by reduction and uniqueness by reversing one word and following another, using Section 1. Allocate to the first letter of that word a unit at that point if the word is nonempty, allocating nothing on \(M\). The allocations \(p_a(x)\) are measurable. For each edge in \(Y\), exactly one of its two ends allocates to it, since prepending the edge to the return word at the other end and reducing gives the unique return word here.

On \(X\setminus Y\) let \(p_a(x)\) be the \(\nu_x^n\)-probability that the reduced word starts with \(a\). Then \(\sum_a p_a\le1\). The probability of starting with \(a\) under \(a\nu_{T_a x}^n\) is exactly \(1-p_{\bar a}(T_a x)\), since prepending cancels only against \(\bar a\) and the remaining reduced suffix then cannot start with \(a\). Thus in both regions
\[
   \sum_i\int w_i(x)\,|1-p_i(x)-p_{\bar i}(T_i x)|\,dx=o(1)
\]
by (3), summing once per type. Change variables at the second end. The cost on the left of (1) excluding \(|M|\) equals \(\int \sum_a w_a p_a\,dx+o(1)\), which is at most \(|X|-|M|+o(1)\). This proves (1).

