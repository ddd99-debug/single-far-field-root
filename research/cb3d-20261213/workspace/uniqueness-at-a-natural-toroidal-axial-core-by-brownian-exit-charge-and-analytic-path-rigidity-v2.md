# Single-column uniqueness at a natural toroidal continuation core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take any \(k>0\) and unit \(d\). Use coordinates in which \(d=e_3\), allowing a translation of the origin with the corresponding normalization of the incident phase. Suppose an attainable full complex column has an end total invariant about the \(z\)-axis. Suppose this total has a single real Helmholtz continuation to the exterior of an auxiliary smooth solid \(H\) of revolution about that axis satisfying the original geometry, **with closure disjoint from the axis**. The continuation is smooth to its boundary from outside and no local Helmholtz solution across any point of that boundary agrees with it on the nearby exterior side. No boundary condition on the core is prescribed.

If its meridian boundary is real analytic, or more generally real analytic near arclength-almost every point, the original realizer is unique among all original competitors. This includes competitors meeting the axis or intersecting one another. No regularity, multiplicity or size condition on simultaneous complex zeros is assumed. The existence of such a continuation core for general data is not asserted.

## Proof

Use signed meridian coordinates \(\alpha=r+iz,\ \beta=r-iz\), independent in complex continuation. Let \(K\) be the closed signed meridian section of \(H\) in the first plane, \(E=\mathbb C\setminus K\). Conjugation on sets is denoted by a bar. Work on
\[
      \Omega=\{(\alpha,\beta)\in E\times\bar E:\alpha+\beta\ne0\}.
\]
The total and its conjugate are always continued together. We will use the Riemann domain of actual pair germs (the covering modulo the stabilizer of the pair at a base point), to avoid counting repeated descriptions of one determination. Where a starting determination and a path are fixed one may always follow the path on a universal cover.

Every realizer is rotational. Its angular derivative vanishes in the connected own exterior by continuation from the end. If the generator were transverse to the boundary, both Cauchy data would vanish on a patch, impossible by zero extension and unique continuation. Thus the field of rotations is tangent everywhere and preserves wall and material. Moreover every realizer contains \(H\): otherwise by regular openness there would be a point of \(H\) outside the closed realizer, and one could join it to infinity in the realizer's exterior. At the last contact with the closed core the realizer field gives continuation across that boundary, by agreement from the tail and local connectedness on the exterior side, a contradiction. The core continuation is therefore the realizer total throughout its fluid and vanishes on its wall by exterior limits. The quotient wall of a realizer is a connected compact one-manifold: a free circle quotient away from the axis, and an interval chart at a pole by the rotationally invariant horizontal tangent plane and smooth graph there. Thus the signed material section is a single smooth Jordan disk across the axis or two reflected Jordan disks missing it. This follows by the Jordan curve theorem and boundedness, also at a pole by the smooth signed reflection of its graph.

The scattered field of the continued total has nonzero radiation by attainability: zero radiation would give the plane in an actual realizer exterior by Rellich, contradicting its zero boundary data. Use the smooth extension of this continued scattered field into the auxiliary core in the estimates below. No other experiment is required.

We use classical conformal invariance of planar Brownian motion under a nonconstant holomorphic map, allowing the random change of clock and stopping. For clarity, real and imaginary parts are continuous local martingales with zero cross variation and equal clocks \(\int |f'|^2dt\) by Itô's formula. The inverse clock gives planar Brownian motion up to its lifetime by the Brownian martingale characterization, and can be continued by an independent Brownian motion if the clock is finite. This also applies to multivalued maps made single valued on a covering disk. See R. Lyons, Stochastic Calculus, §7.5, https://rdlyons.pages.iu.edu/pdf/StochCalc.pdf . Other stochastic estimates used below are given directly.

### 1. Continuations and their markings

In signed coordinates the closed section consists of two disjoint closed Jordan disks \(K_+,K_-=-\overline{K_+}\), with \(K_+\) in the open right half-plane. Indeed the quotient of the connected smooth invariant wall by the free circle action is an embedded circle in the open meridian half-plane, and the bounded inside gives precisely the positive section. Bars on planar sets denote conjugation. Write \(R=\max_{K}|\Re\alpha|\). Take the base point at \(r>R+1,z=0\). As usual the smooth extension of the scattered field into the body, averaged over rotations, is the outgoing potential of the smooth compact density \(-(\Delta+k^2)s\), flat on the wall, by whole-space uniqueness. For the reflected field use the conjugate density and incoming kernel. Denote the resulting two meridional measures, including \(2\pi u\,du\,dh/(4\pi)\), by \(d\mu_j(u,h)\), \(j=+,-\), for source radius \(u>0\) and height \(h\). Their support lies in \(K_+\), a positive distance from the axis. Set
\[
 \begin{split}
 A_y&=(\alpha-u-ih)(\beta-u+ih),\qquad
 B_y=(\alpha+u-ih)(\beta+u+ih),\\
 Q&=(1-t)A_y+tB_y,\qquad t=(1-\cos\phi)/2,\qquad
 B_y-A_y=2u(\alpha+\beta),
 \end{split}
\]
where \(\phi\) is source azimuth and \(y=(u,h)\). Use \(\langle\cdot\rangle\) for normalized angular average. The two entire parts (the planes and the signed sine parts) are
\[
    \mathcal P_j=\exp(jk(\alpha-\beta)/2)
          +ji\int\left\langle\sin(k\sqrt Q)/\sqrt Q\right\rangle\,d\mu_j,
 \qquad j=\pm1 .
\]
The rest of each field is the integral against its own density of the **same** transported cosine period
\[
 C_y=\left\langle\frac{\cos(k\sqrt Q)}{\sqrt Q}\right\rangle
 =\frac1\pi\int_A^B\frac{\cos(k\sqrt v)\,dv}
                              {\sqrt{v(v-A)(B-v)}}                         \tag{1}
\]
on the physical determination, writing \(A=A_y,B=B_y\). At the base \(0<A<B\). A second period is
\[
 D_y=\frac{2}{\pi i}\int_0^{\sqrt A}
       \frac{\cos(kt)\,dt}{\sqrt{(A-t^2)(B-t^2)}}.                        \tag{2}
\]
The letter \(t\) in (2) is a new integration variable. Both integrals are half closed-cycle periods with the same normalization on the double cover of the \(v\)-sphere branched at \(0,A,B,\infty\). To see this, double the arcs by returning on the other sheet and in (2) use \(v=t^2\). The sign of the second cycle is immaterial. The compact surface has genus one by the branch count and the doubled arcs have intersection number \(\pm1\) since they meet only at the shared endpoint and are transverse in a square-root coordinate. Thus they give an integral basis. The only possible essential singularity of the differential is at the single point over infinity. Removing one point does not change first homology, so these homology computations apply to its periods.

Throughout \(\Omega\) the four marked points stay distinct. Compact path continuation is obtained by local isotopies of disjoint disks about the branch points, fixing infinity, and transporting the cycles, including their sheets. Locally one can fix a projected contour away from the punctures and vary the integrand holomorphically. Compactness and a partition of unity in the source give holomorphic continuation under the integrals. When using local endpoint bases of the same two arc types, chosen continuously in \(y\), the arriving cosine period is
\[
                              m C_y+n D_y,                             \tag{3}
\]
with integers independent of \(y\) by connectedness. Here \(m\) is odd, \(n\) even. In fact the mod-two class of a doubled arc depends only on its two labeled endpoints: the difference over two paths with these endpoints is modulo two the full lift of a closed contour, null homologous since a simple contour bounds a disk whose full preimage has that lifted boundary. One can separate the arcs at the endpoints in small branch disks and resolve intersections modulo two for this argument. Sheet reversal does not affect parity. Thus transporting the labeled \(A,B\) arc keeps its mod-two class. We use in particular that \(m\ne0\).

Fix an interior anchor \(y_0=(u_0,h_0)\in K_+\). The markings (3) are controlled by the path of
\[
                           s=A_{y_0}/B_{y_0}.
\]
Indeed scaling \(v\) by \(B_{y_0}\) leaves just \(0,s,1,\infty\), with at most an overall sheet sign from scaling. There are constants \(0<c_0<C_0<\infty\) with \(c_0\le|s|\le C_0\) throughout \(\Omega\), since each ratio of the two linear factors has its zero and pole strictly inside the excluded disks. A turn about \(s=1\) fixes the shrinking doubled arc between \(s,1\) up to sign, because it stays in a disk apart from the other marks. On the other generator it acts by adding a fixed integer multiple of the first, up to the same sign by intersection preservation. Thus \(N\) turns cost at most \(C(1+|N|)\) in matrix norm. Away from 1 a finite set of small disk charts suffices, and transitions for fixed short paths have bounded integer matrices. Near 1 use the shrinking arc and a companion arc from zero to \(s\), without repeated turns (a finite set of angular sectors suffices). The estimates here apply equally to choices differing by uniformly bounded changes of basis.

### 2. Smooth one-sided data and a regular companion at a characteristic contact

Suppose \(\alpha\) reaches \(a\in\partial K\) and \(\bar\beta\) stays in \(E\), at a finite point. Then \(\alpha+\beta\ne0\). We explain the properties of each fixed local determination, including those reached after nontrivial loops.

Start with the real corner \((a,\bar a)\), using the physical determination supplied near that corner by the real fluid (also for negative signed radius). For a negative signed radius this determination is accessible from the base by real exterior paths allowing \(r=0\) and small complex detours around that regular real axis, where the original angular integrals are holomorphic. At the real corner exactly one labeled endpoint for the touching source vanishes, say \(A\); when \(a\) is in the negative half-plane interchange \(A,B\). All other sources outside a small source neighborhood give holomorphic terms for the corner. In the neighborhood of the touching source choose the companion cycle joining 0 to the vanishing endpoint. It gives a holomorphic function even at \(A=0\) when \(B\) stays nonzero, by \(t=\sqrt A\,v\) in (2). Its integral over nearby sources extends on a full product neighborhood. The actual physical contribution (1) has smooth one-sided holomorphic jets up to the real corner.

Here are details of the last regularity assertion and its propagation. With \(M_j=\langle Q^{j-1/2}\rangle\) on any transported cycle, put \(\Delta_0=A-B\). Direct differentiation and integration by parts, first on the physical arc or directly on a closed cycle using the derivative of a single-valued primitive there, give
\[
 \begin{split}
 M_{-1}&=M_1/(AB),\\
 (2j+1)M_{j+1}&=2j(A+B)M_j-(2j-1)AB M_{j-1}\quad(j\ge1),\\
 2dM_1&=M_1\,d\Delta_0/\Delta_0+
                  M_0(dA-A\,d\Delta_0/\Delta_0),\\
 2dM_0&=-M_0\,d\Delta_0/\Delta_0+
                  (M_1/A)(d\Delta_0/\Delta_0-dB/B).
 \end{split}                                                       \tag{4}
\]
For the recurrence differentiate \(\sin\phi\,Q^{j-1/2}\) in the angular parameter, including \(j=0\) (in the fixed \(t=(1-\cos\phi)/2\) coordinate this is, up to a constant, the exact differential of \(\sqrt{t(1-t)}Q^{j-1/2}\)). The system for \((M_0,M_1/A)\) has coefficient norm at most a constant times the sum of the absolute logarithmic differentials of \(A,B,\Delta_0\). Along an exterior normal approach in either coordinate at distance \(l\) from its section, the distance to the corresponding source factor's zero is at least \(l+\delta\) with \(\delta=\operatorname{dist}(u+ih,\partial K)\). In small smooth collar charts approach first along fixed-distance curves and then along the normals, in succession for the two variables. Since \(\Delta_0\) stays away from zero here, Gronwall bounds the two initial moments by \(C(1+\delta^{-1})^N\); each fixed number of derivatives has the same kind of bound by the differential system. The recurrence gives for subsequent moments an additional geometric factor \([C(1+|A|+|B|)]^j\), increasing \(C,N\) as necessary for fixed derivatives. The cosine series divides by \((2j)!\), and the density is flat. This proves the claim by dominated convergence. Near the physical corner the one-sided jets on the diagonal are the true ones.

Connect \(\bar a\) to any desired fluid endpoint in the second plane by a simple path in the conjugated exterior apart from its start, avoiding \(-a\). Use a narrow simply connected tube about this path, with initial boundary arc on the section, as in Section 6 below. On the resulting one-sided product, the continuation of the physical pair from the corner is smooth to the relevant edges by (4). For any other determination near the terminal pair, the field vector has the form
\[
                      m_0\,\mathcal U_{\rm corner} + H_0,             \tag{5}
\]
with an odd integer \(m_0\) and \(H_0\) holomorphic **through** the first-coordinate boundary near the terminal pair. Indeed the two determinations are compared by transporting back down the tube and using the local cycle basis for sources near the touching point. The companion remains holomorphic through that boundary along the path and up to the terminal chart: for sufficiently close sources and \(\alpha\) close to \(a\), its vanishing endpoint is uniformly small relative to the other throughout the tube, by the common first-coordinate factor and separation of the other endpoint. For remaining sources use a cutoff outside a smaller touching neighborhood, where all marked points stay separate along the path including the initial corner. The integer comparison for the touching neighborhood is constant and has the parity proved above. The entire plane and sine terms cause only holomorphic corrections. The correction satisfies the same meridian equation by analytic continuation. The assertions also hold after interchange and conjugation.

Finally, neither component on the edge whose plane grows along \(\beta\to+\infty\) (for the displayed orientation, the minus component) can vanish identically in \(\beta\) on a chart. For fixed \(a\) continue the edge values to large positive \(\beta\) on any fixed connecting path followed by the positive ray. This is possible by the preceding estimates and overlap from the fluid side. At a sufficiently large initial positive \(\beta\) the moments have the polynomial bound in \(\delta^{-1}\) just proved. The system (4) along the remaining ray costs at most an additional polynomial in \(\beta\) since its logarithmic differentials have size \(O(1/\beta)\). Now \(|A|+|B|=O(\beta)\), so the cosine potential is at most a polynomial times \(\exp(C\sqrt\beta)\). The same bound for the entire sine potential follows directly. This is smaller than the growing plane. The analogous assertion holds in the other orientation.

### 3. Estimates on distant sheets

Use an anchor marking as in Section 1 at each endpoint, with local sectors chosen without extra turns. Put
\[
       N_*=(2+|m|+|n|)(2+|\log|1-s||),\qquad
           M=\max(|\alpha|,|\beta|),\quad l=\min(|\alpha|,|\beta|).
\]
Changes among the finite choices of anchor markings cost bounded factors. Two estimates, with constants allowed to depend on the fixed obstacle and experiment, will be used for large \(M\).

(a) The nonplane parts in both fields are bounded by
\[
                  C N_*\exp(C\sqrt{M(1+l)}).                        \tag{6}
\]
(b) When the moduli are comparable, meaning a fixed bound on the larger divided by the smaller, put \(S^2=\alpha\beta\). The bound improves to
\[
                          C N_* e^{k|\Im S|}/M .                    \tag{7}
\]
Here and below either sign of the square root can be used in absolute values.

To prove these, first take \(l\) larger than a sufficiently large fixed constant. All \(A,B\) equal \(S^2(1+O(1/l))\). The physical type cosine arc is the short straight arc in (1), with the root close to \(S\), and the companion goes from 0 to \(A\) in the \(v\)-plane. A bounded choice of detour when \(B\) obstructs that segment suffices. More explicitly, scale \(v=A x\), set \(\delta'=B/A-1\). The integrand in absolute value, omitting the cosine and constants, becomes
\[
       |A|^{-1/2}\frac{|dx|}{\sqrt{|x|\,|1-x|\,|1+\delta'-x|}} .
\]
Follow \([0,1-2|\delta'|]\), and finish within distance \(3|\delta'|\) of 1 on an arc to 1 avoiding \(1+\delta'\), with bounded scaled length and bounded scaled integral. After rescaling about 1, the third puncture is on the unit circle, and a finite cover of that circle by small sectors gives such choices, avoiding the short arc to the third puncture except at the common endpoint. Thus the bound without the cosine is \(C(1+|\log|\delta'||)/|S|\). For all sources \(\delta'=2u(\alpha+\beta)/A\) has modulus comparable with \(|1-s|\) and arguments in an arbitrarily short common arc by making the lower threshold for \(l\) large. Choices are continuous in \(y\) and are precisely bounded-sector choices at the anchor. Along the path \(|\sqrt v|\le C|S|\). In the comparable case \(|\Im\sqrt v|\le|\Im S|+C\): this is direct on the straight segment and follows from \(|S|\,|\delta'|=O(1)\) in the detour. The short arc and the entire sine term have the same estimates without the logarithm. These bounds give (6) and (7).

If one coordinate stays bounded and the other is large, say \(\beta\) large, connect a fixed sufficiently large positive \(\alpha_0\) to \(\alpha\) by bounded paths in the fluid with terminal normal approaches. Use finitely many interior and boundary charts in the bounded range. At the initial point the preceding short and companion arc estimates, also for the two low moments in (4) with the cosine removed, give polynomial bounds in \(M\). The initial \(1-s\) is bounded away from zero for large \(M\) at fixed \(\alpha_0\). On the whole connecting path the anchor \(s\) stays uniformly away from \(0,1,\infty\) by interiority of the anchor and the formula for \(B-A\); the paths have bounded length and uniformly bounded anchor derivative. Comparison of markings thus costs a bounded factor. Apply (4) as in Section 2, with \(O(M)\) in the geometric factor and flat density. This yields (6) also here after absorbing polynomial factors. Interchange the variables for the remaining case.

We need a restriction on the ratio in a fixed transition region. For large comparable moduli write
\[
     \xi=\alpha/S,\qquad
     w=\tfrac12(\xi+\xi^{-1}),\qquad c=(\xi-\xi^{-1})/(2i).
\]
Thus \(r=Sw,z=Sc,w^2+c^2=1\). Work on any fixed compact annulus of the ratio \(\alpha/\beta=\xi^2\) separated from the unit circle, so \(w\ne0\). We claim that for simultaneous zeros on this annulus with \(N_*\le M^{1/8}\), the ratio is restricted, in a finite family of local charts, by
\[
                        |g(\alpha/\beta)|\le C M^{-b}                 \tag{8}
\]
for some \(b>0\), with at least one of finitely many nontrivial real analytic functions \(g\) on those charts. More precisely one may use finitely many compact subcharts in their analytic neighborhoods, with one such inequality per alternative.

If \(|\Im S|\le M^{2/3}\), (7) and the two opposite planes force \(|\Re(\alpha-\beta)|\le C M^{2/3}\). Thus \(|\Re(\xi-\xi^{-1})|\le C M^{-1/3}\), giving (8) since \(|\xi|\) is bounded away from 1. Otherwise choose \(\Im S>M^{2/3}\). For the real angular contour with root close to \(S\),
\[
 \int\langle e^{-ik\sqrt Q}/\sqrt Q\rangle\,d\mu_j
        ={e^{-ikS}\over S}\big(F_j(w,c)+O(M^{-1})\big),
 \qquad
 F_j=\int e^{ikhc}J_0(kuw)\,d\mu_j.                                \tag{9}
\]
This uses \(\sqrt Q=S-hc-uw\cos\phi+O(M^{-1})\), with \(J_0\) defined by angular averaging. The opposite exponential is \(O(e^{-k\Im S}/M)\). Both \(F_j\) are holomorphic functions of \(\xi\in\mathbb C^*\) and not identically zero, by nonzero physical radiation and conjugation. In particular the real axial forward value of the appropriate sign is nonzero by the physical optical theorem, although nonidentity suffices here.

For a local marking of the companion (2) there is likewise
\[
 \int D_y\,d\mu_j
   ={e^{-ikS}\over S}\big(G_j(w,c)+O(M^{-1/3})\big),\qquad
 G_j=\gamma\int e^{ik(hc+uw)}
       \int_{0}^{\infty e^{i\theta}}
           {e^{ik\lambda}\over\sqrt{\lambda(\lambda+2uw)}}\,d\lambda\,d\mu_j ,
                                                                         \tag{10}
\]
where \(\gamma\ne0\) is a fixed numerical factor on the chart (up to orientation \(1/(2\pi i)\)). The ray is in the open upper half-plane and avoids the direction of \(-w\). Here are details on the uniformity and marking. Take \(a=\sqrt A=S-hc-uw+O(M^{-1})\), \(b_1=\sqrt B=S-hc+uw+O(M^{-1})\). In (2), start at \(a\) going back by \(\lambda=a-t\) on the indicated ray for length \(M^{1/3}\), and join to zero by the straight segment in \(t\). Choose the ray also with \(\Re(e^{i\theta}\overline S)\ge c_1|S|\) and \(\sin\theta\ge c_1>0\). Such choices with positive margins and separation from \(-w\) exist on finitely many smaller charts of the compact parameters \(\arg S\in[0,\pi]\) and \(\xi\). The join has modulus smaller than \(|a|,|b_1|\) by at least \(c_2 M^{1/3}\) for large \(M\), and imaginary part between 0 and \(\Im S-c_3M^{1/3}\). Thus the straight segment contributes exponentially little relative to \(e^{k\Im S}/M\), even with polynomial factors. On the ray segment the decreasing exponential in the cosine dominates in the sense that \(e^{-ikt}\) has large modulus and \(e^{ikt}\) is negligible. Use
\[
    (A-t^2)(B-t^2)=\lambda(2a-\lambda)
                       (b_1-a+\lambda)(b_1+a-\lambda).
\]
The last and second factors are \(2S(1+O(M^{-2/3}))\); \(b_1-a=2uw+O(M^{-1})\) and the ray stays angularly separated from \(-w\). The resulting integrable bound with \(e^{-k\lambda_{\rm abs}\sin\theta}\), where \(\lambda_{\rm abs}=|\lambda|\), permits extension to the infinite ray with the stated error. These arcs, squared in the \(v\)-plane, give bounded-sector markings: the terminal departure from \(A\) makes a separated angle with the direction to \(B\), and the straight return lies strictly inside both moduli, with no extra turns. In particular the short arc and this companion give a basis (their intersection at the endpoint is simple), with bounded changes from the choices for (7). The same choices work for all \(u,h\) on a chart. Signs in the leading square root are continuous and common by connectedness.

The ratio \(G_j/F_j\) is not constant on any chart. Indeed write \(q=2uw\) and consider
\[
 I(q)=\int_{0}^{\infty e^{i\theta}}
                    e^{ik\lambda}[\lambda(\lambda+q)]^{-1/2}d\lambda .
\]
To find its differential equation, first rotate to the positive imaginary ray for \(q\) on that ray, substitute \(\lambda=q x\), and integrate the derivative of \(\sqrt{x(1+x)} e^{ik qx}\) (with the sign as determined by this substitution); equivalently use the equation \(s f''+(1-s)f'-f/2=0\) in \(s=-ikq\) for \(f(s)=\int_0^\infty e^{-sx}/\sqrt{x(1+x)}\,dx\). Near \(q=0\) the coefficient of the logarithm is a nonzero constant times \(e^{-ikq/2}J_0(kq/2)\). To make the sign convention explicit, the equation in the \(q\) variable obtained from \(s=-ikq\) is
\[
                        q I''+(1+ikq)I'+(ik/2)I=0 .
\]
Its analytic solution normalized at zero is \(e^{-ikq/2}J_0(kq/2)\) by the Bessel equation, unique by the power recurrence. A second solution obtained by reduction of order has this solution times a logarithm plus an analytic germ. The integral grows logarithmically along the imaginary ray, by integration on \(1\le x\le1/s\) as \(s\downarrow0\), so has a nonzero logarithmic coefficient. For any of the ray choices the same claim follows by varying \(q\) into the direction of that ray and rotating ray and \(q\) together in the upper half-plane, with a common choice of sign. The equation allows continuation along paths off \(q=0\), uniformly on the compact interval of positive \(u\) under consideration. Consequently near a simple zero of \(w\) in the \(\xi\)-plane the logarithmic coefficient in \(G_j\) is a nonzero constant times \(F_j\), by (10). One can approach such a point by continuing off the zeros of \(w\); the analytic coefficient continues single-valuedly, and extra turns add only analytic terms. This excludes constant ratio by nonidentity of \(F_j\).

Multiplying the fields by \(S e^{ikS}\), the leading nonplane coefficients for (3) are
\[
                      \frac{m-j}{2}F_j+nG_j,\qquad j=\pm1 ,
\]
since the entire signed sine term contributes \(-jF_j/2\), with error \(O((1+|m|+|n|)M^{-1/3})\). At least one plane has modulus at most one. If \(n=0\), primitivity gives \(m=\pm1\), so the two nonplane terms are pure opposite exponentials on the short arc (with common sign up to overall reversal). Their product is \(O(M^{-2})\), impossible. If \(n\ne0\), both coefficient pairs \(((m-j)/2,n)\) have norm comparable to \(1+|m|+|n|\). For the component with small plane, divide by that norm. A real unit linear combination of \(F_j,G_j\) then has modulus \(O(M^{-1/3})\). Boundedness on the compact subcharts implies
\(\big|\Im(\overline{F_j}G_j)\big|\le C M^{-1/3}\).
This real analytic function is nontrivial by the nonconstant-ratio assertion and the open mapping theorem. This proves (8).

### 4. Brownian motion on the zero curve and the cost of turns

Suppose a common zero curve exists. Use the connected normalization of an irreducible one-dimensional component in the universal cover of \(\Omega\). The two holomorphic functions cannot vanish identically on any open set by continuation to the physical end. Neither coordinate can be constant on the curve: at fixed fluid coordinate a one-variable identity continues to the other coordinate large positive on a path in its allowed plane avoiding the axis singularity, contradicting the growing-plane argument of Section 2 (which works also with the first coordinate fixed in the open fluid). The universal cover of the normalization is the disk by uniformization, since composition with \(1/(\alpha-\eta)\) for \(\eta=u_0+ih_0\) is a nonconstant bounded holomorphic function. Start planar Brownian motion in this disk and run to its exit time \(\tau\). The coordinates, their logarithms below and the marking are followed continuously along this path. A starting point may be fixed on any regular chart. The initial marking may include any fixed finite continuation from the base.

Both coordinates have finite Brownian clocks almost surely up to exit: each planar Brownian image avoids an entire disk and planar Brownian motion hits that disk almost surely in finite time. Thus both coordinates have finite limits in the closed fluids. The holomorphic sum \(\alpha+\beta\) also has finite clock by the derivative bound in terms of the two clocks; its limit is almost surely nonzero since a point is polar for planar Brownian motion (a constant sum is already nonzero). If the limiting pair were interior to \(\Omega\), the path would converge in its cover since its tail stays in an evenly covered neighborhood. The zero component is closed there. By local finiteness and properness of normalization over a small compact neighborhood, its lifted path would converge in the normalization: the cluster set is connected and contained in a finite fiber. The tail in a small disk in the normalization then converges also in its covering disk, impossible for a path exiting that disk. Hence at least one coordinate reaches its section boundary almost surely.

We claim
\[
               \mathbb E\left[\sup_{t<\tau}\log N_*(t)\right]<\infty .     \tag{11}
\]
Here the anchor markings refer to the fixed finite charts off the puncture 1 and bounded angular sectors near it, with the harmless bounded choices of Section 3. To check this, the process \(s\) is itself a time-changed planar Brownian motion in the compact annulus of Section 1 with the point 1 deleted, or is constant. Any overall sign from scaling is immaterial. In the nonconstant case extend the planar Brownian motion to exit a slightly larger bounded annulus. Its expected lifetime is finite by comparison with a disk. Use a small fixed disk about 1 well inside, and split its visits starting at half its radius and ending at its radius. The expected number of these visits is finite. For instance after exiting at full radius there is a uniform positive probability of exiting the larger annulus before returning to half radius, by the harmonic hitting probability on a bounded smooth domain. During the outside pieces away from 1 subdivide also at moves of a small fixed distance chosen inside the chart scale. The expected number of complete such moves is finite by the Brownian squared displacement identity and the finite expected time (sum the expected squared displacements of successive stopped increments). The remaining incomplete pieces contribute at most a fixed cost per visit. Thus the expected total logarithmic matrix cost outside is finite.

On each inside visit the logarithm of \(s-1\) maps Brownian motion, after time change, into a left half-plane up to the vertical exit line. Starting at fixed distance \(\log 2\) from this line, the maximum displacement \(L\) in the logarithm has tail \(\Pr(L>t)\le C/t\) for \(t\ge2\). Indeed hitting distance \(t\) requires either horizontal approach to depth of order \(t\) before exit (the interval gambler's probability), or vertical travel of order \(t\) before exit. For the latter, conditional on that first vertical travel before exit the final vertical position has probability at least \(1/2\) to be at least as far in the same direction, by symmetry and strong Markov. The half-plane exit law is Cauchy by the Poisson kernel. A first partial visit with fixed starting point obeys the same bound with altered constant. This controls the expectation of \(\log(2+L)\) uniformly on visits. The single-turn powers from Section 1 have at most linear cost in the number of turns, and the factor involving \(\log|1-s|\) has the same bound in \(1+L\). Summing logarithmic costs by strong Markov proves (11). It follows that for each fixed \(\epsilon>0\),
\[
       \Pr\{\sup\log N_*>\epsilon T\}=o(1/T).                           \tag{12}
\]

### 5. No loss of harmonic mass at infinity

Choose \(a_0>0\) small enough that the following logarithms have real parts at least 1. On the disk set
\[
 X=\log((\alpha-\eta)/a_0),\qquad Y=\log((\beta-\bar\eta)/a_0),\qquad
 U_0=\Re(X+Y),\quad Z=X-Y .
\]
We prove
\[
                       \Pr\{\sup_{t<\tau} U_0(t)>T\}=o(1/T).           \tag{13}
\]
Stop at first reaching \(T\) or exit. The expected clocks of \(X,Y,X+Y,Z\) up to this stop are \(O(T^2)\) by the real martingale squared increment identity, since the real parts of \(X,Y\) stay bounded by \(T\); one can first stop inside compact disks. Constant maps use zero clock. The probability any clock exceeds \(T^5\) is \(O(T^{-3})\). For a planar Brownian motion up to clock \(T^5\), the probability that **some** subpath confined to a horizontal strip of fixed width has real displacement at least \(cT\), for fixed \(c>0\), is \(o(1/T)\), even allowing any vertical translate of the strip. Indeed on each interval of length \(2T+2\) starting at integer times a displacement of this size has probability exponentially small by the one-dimensional reflection principle. Any longer subpath in such a strip includes an interval of length \(T\) starting at an integer on which the imaginary part stays within fixed distance of its starting value, also exponentially unlikely by independent increments. Sum over polynomially many intervals. The same bound holds for each of our holomorphic images by the change of clock.

Except on the event in (12), take \(\epsilon>0\) sufficiently small, for example \(1/1000\). On the portion with \(T/4\le U_0\le T\) we have \(M\ge c_4 e^{T/8}\) and \(N_*\le M^{1/8}\) for large \(T\). Fix a sufficiently large constant \(C_1\). We show that on this high portion a traversal from \(\Re Z=C_1\) to \(\Re Z=C_1+1\), or in reverse, has probability \(o(1/T)\), and the same holds for the negative band. A traversal here is a continuous subpath staying in the band between its endpoints. While in one of these bands both moduli are comparable and large. The ratio \(\alpha/\beta\) differs from \(e^Z\) by \(O(e^{-T/8})\), with constants depending on the fixed band, and stays in a compact annulus away from the unit circle. Estimate (8) confines \(Z\) there to a \(2\pi i\)-periodic family of real analytic sublevel sets of area at most \(C e^{-b_1 T}\) per period for some \(b_1>0\). In detail, use slightly enlarged compact subcharts in (8) and bounded derivatives to replace the argument by \(e^Z\). On each compact subchart a nontrivial real analytic function has sublevel area \(O(\delta^\gamma)\) for \(|g|\le\delta\) with \(\gamma>0\). Cover by finitely many smaller charts with some directional derivative of a finite order bounded away from zero, and slice in this direction. The one-dimensional bound at order \(j\ge1\) follows by taking \(j+1\) separated sublevel points and using divided differences; order zero needs no estimate. Exponentiation is a local diffeomorphism on these bounded-real-part charts.

For the Brownian image \(Z\) to traverse in clock less than \(T^{-2}\) requires an order-one displacement in some such short time interval, of probability \(o(1/T)\) by the same Gaussian estimate with a mesh \(T^{-2}\). Otherwise it spends at least \(T^{-2}\) in those sets. Up to time \(T^5\) the Brownian path stays within imaginary coordinates of absolute value \(T^4\) except with exponentially small probability by reflection. For clock \(t\) between \(T^{-2}/2\) and \(T^5\) its planar density is at most \(C T^2\). The expected occupation of the sets in that rectangle during those times is exponentially small times a polynomial, so Markov's inequality excludes the required duration (at least \(T^{-2}/2\) in that time range) with probability \(o(1/T)\). If \(Z\) is constant there is no traversal.

Now suppose the top level is reached and take the last segment from \(T/4\) to \(T\) lying entirely between those levels. Without a traversal it falls into at least one of the following alternatives.

* On the entire segment \(|\Re Z|\le C_1+1\). Then the moduli are comparable and \(\exp(X+Y)\) cannot be positive real. Otherwise \((\alpha-\eta)(\beta-\bar\eta)\) is positive real, so \(|\Im S|=O(1)\) since \(\alpha\beta\) differs from this product by \(O(M)\) and its modulus is comparable to \(M^2\). By (7) the potential parts both have modulus less than one, incompatible with the two planes having unit product. Thus \(X+Y\) stays in a horizontal strip of width \(2\pi\), despite its real displacement \(3T/4\).
* Throughout the segment \(\Re Z\ge C_1\) or throughout \(\Re Z\le-C_1\). In the former case the larger coordinate is \(\alpha\), with \(|\beta|\le C e^{-C_1}|\alpha|+C\) with absolute fixed constants independent of \(C_1\). The plane magnitudes and (6) force
\[
          k|\Re(\alpha-\beta)|/2
                \le C+\log N_*+C\sqrt{M(1+l)} .
\]
For \(C_1\) sufficiently large and then \(T\) large this gives \(|\Re(\alpha-\eta)|<|\alpha-\eta|/2\). Hence \(X\) remains in a horizontal strip of bounded width, while \(\Re X\) starts at most \(T/4\) and ends at least \(T/2\). In the other case use \(Y\).

The strip estimates and the preceding exceptional probabilities prove (13).

Let \(g\) be the exterior Green function with pole at infinity for the complement of \(K\), normalized by \(g(\alpha)=\log|\alpha|+O(1)\) at infinity. It is positive harmonic with zero continuous boundary values. For instance invert about a point inside the excluded disks and take the ordinary Green function at the image of infinity in the bounded smooth domain. Then
\[
                   G=g(\alpha)+g(\bar\beta)
\]
is positive harmonic on the covering disk and \(G-U_0\) is bounded. Optional stopping at the preceding level or exit gives the starting value as its expectation, since the stopped process is bounded and has almost sure limits. By (13) the contribution of the paths stopped at the top tends to zero. Monotone convergence on the increasing events of exit without reaching the top shows that the expected terminal value of \(G\) equals its strictly positive initial value. Accordingly one coordinate reaches its section boundary with the other still in the open fluid with positive probability.


### 5a. The same exit analysis for simultaneous configurations

We detail two extensions of the preceding argument. A configuration has finitely many alternating coordinates on the two copies \(E,\bar E\), joined by edges of a finite connected bipartite graph. On each edge require the specified field pair, ordered with \(E\) first, to vanish. Use the product of the corresponding pullback coverings over the tuples avoiding all edge sums zero. Extra determinations of an edge can be followed on additional covers. These are second countable coverings, since the open bases are second countable manifolds with countable fundamental groups. On a local one-dimensional branch with all coordinates nonconstant use the normalization of the corresponding irreducible curve component. In the uses below there is a point where the first equations on a spanning tree have simple roots in both variables, so this component does have dimension one. For a single edge one can also take any reduced curve component and its normalization. The projections are nonconstant by the nonidentity argument in Section 4; their differentials vanish only discretely, and the first-field derivatives in either variable are likewise not identically zero on a component. Otherwise both first derivatives would vanish along a regular part where neither projection is critical, by differentiation. Analytic Cauchy uniqueness for the mixed equation of Section 6 below then contradicts nontriviality. The same applies to the second entry and to any extra determination also vanishing along that curve.

Use the covering disk of a normalized component, as in Section 4. The finite-clock and convergence argument there applies to every coordinate and every edge sum. Almost surely at least one vertex reaches its boundary and no edge sum has zero limit. All sheet labels stabilize in one-sided local charts: the base tail lies in a product of small disks or half-charts, simply connected, with all exceptional sums avoided. If all coordinates stayed interior, the argument by local properness of normalization and the covering disk would again contradict exit. The estimate (13) applies separately to each edge along this motion. Indeed its proof uses only planar holomorphic time changes on the disk, continuous transport of the marking, and the zero identities throughout the path. It requires no properness of the map to the individual edge curve. Consequently the sum of the vertex Green functions has its initial value as the expectation of the limiting sum: the probability of reaching height \(T\) is \(o(1/T)\) by the finite union bound and the pair estimates, and the stopped sum is bounded. Thus with positive probability some but not all coordinates reach their boundaries.

All local determinations have smooth limits of every finite jet even at a nonreal corner with both coordinates at their boundaries and nonzero sum. This follows from the same two successive normal paths in (4), since for any fixed initial local marking the moment estimates are uniform and the density is flat. At a boundary limit, the first derivatives used above are nonzero almost surely. Indeed follow each such holomorphic function on the disk. A nonconstant holomorphic image cannot have a finite limit equal to zero with positive probability: if its clock is finite this would require planar Brownian motion to hit a point, and for infinite clock planar Brownian motion has no finite limit. A nonzero constant also poses no issue. The same applies to any two coordinates on the same copy whose difference is not identically zero. The time-change argument can start from any point, including a zero, since the disk exit time is positive and nonconstant holomorphic maps have positive clock on nontrivial initial segments. A vertex reaching its boundary has an absolutely continuous hitting distribution there, even on any restricted event, by the planar Brownian first-hit law and harmonic measure on the smooth boundary (invert into a bounded smooth domain and use the Green function formula; a single removed point is polar).

At such a regular terminal configuration, use a boundary vertex as reference. Use its Green function \(u\) and a local harmonic conjugate \(\theta\) as coordinate \(u+i\theta\), in the second plane using \(g(\bar\beta)\) with its own harmonic conjugate. The Green functions are smooth up to the edges, with nonzero normal derivative by Hopf's lemma, so these charts have nonsingular differential also there. A spanning tree of first equations solves locally for all the other coordinates by simple implicit roots, using smooth real extensions across the edges. Their differentials are nonzero complex linear at the limit. The local descriptions use countably many charts, also when specifying a subset of vertices at the boundary.

At almost every such exit all other boundary coordinates, also written in their local Green charts, have positive real derivative with respect to the reference complex parameter. Indeed if the derivative is nonreal, the other real part restricted to \(u=0\) has a simple zero there. This gives only a countable exceptional set of reference angles. If it is negative, the open side in that coordinate requires \(u<\eta(\theta)\) for a smooth function \(\eta\) vanishing at the limit. The Brownian path tail projected onto \(\theta\) stays in a single interval of \(\{\eta>0\}\) since \(u>0\). Its limit must be an endpoint of one of the countably many intervals. Again this is null. The implicit descriptions and one-sided extensions may be fixed on countably many smaller charts for this argument. We can also demand real analytic boundary arcs at **every** vertex reaching its boundary, by absolute continuity.

It follows that the simultaneous interior in a sufficiently small chart around such a limit is
\[
                  u>\max(0,\eta_1(\theta),\ldots,\eta_l(\theta)),
                                                                    \tag{14}
\]
with all \(\eta_j\) smooth and coming from the other active boundary coordinates. Inactive strict conditions stay strict. In a small rectangle with room on the right this is connected; on it the implicit graph is holomorphic. The remaining equations vanish on this whole graph by identity, since the interior curve points near the terminal point give open pieces of the graph. Distinct nearby curve germs on the same marking are impossible by simple roots. If several zero determinations are being followed they vanish there together. The left edge is obtained by limits. On some open subinterval the maximizing indices are constant as a set: for each pair of finitely many functions successively restrict to an interval of strict inequality in either direction or of equality. On that subinterval the active vertices parametrize each other's boundary arcs by local diffeomorphisms with positive derivative, since the graph differentials are complex linear with nearby positive real parts and take the one-sided region to the open sides. More explicitly any maximizing vertex has a nonzero differential, takes the edge to its own boundary and takes the region to an open one-sided neighborhood by the inverse function theorem. On shrinking the rectangle the boundary pieces stay real analytic where this was arranged at the limit.

### 6. Analytic edges and ordinary outlets

The weighted pair \(Z=\sqrt{(\alpha+\beta)/2}\,\mathcal U\) satisfies \(Z_{\alpha\beta}=V Z\) with \(V=-(k^2+(\alpha+\beta)^{-2})/4\), by substitution in the cylindrical Helmholtz equation. A determination has independent entries as germs, since it continues back to the physical determination with its two opposite planes at real infinity.

No pair trace as a function of one coordinate with the other fixed interior can extend across its own boundary at any point. Indeed by Section 2 one may change to the determination continued from the real corner at the cost of a nonzero constant and a holomorphic correction. By the mixed equation transport the extension along an interior path of the other variable to a point close to the real corner. In detail for a short step from \(b_*\), with \(\alpha_1\) in the first open side close to the boundary point \(a\), solve
\[
 Z(\alpha,b)= Z(\alpha,b_*)+Z(\alpha_1,b)-Z(\alpha_1,b_*)
          +\int_{\alpha_1}^{\alpha}\int_{b_*}^b V(s,t)Z(s,t)\,dt\,ds .
\]
This is a contraction on a sufficiently small first disk across \(a\) and a disk about the step, with the first trace extended and the second from the interior, and agrees on overlap by the same equation there. A finite chain suffices along the compact path avoiding \(-a\), with the first disk shrunk and its base reselected if necessary. Near the corner use the physical determination and extend in the first coordinate uniformly for the second in a small open exterior half-chart using bounded-length paths and bounded traces up to the edge. The sum does not vanish there since \(a\) has nonzero real part. By conjugating and interchanging coordinates and entries we now have both extended traces at a crossing of interior base points arbitrarily near the real corner. The same equation gives extension to full disks through the corner, contradicting real noncontinuability. This proves naturality on both copies.

An ordinary outlet means a common graph on a one-sided neighborhood of one boundary coordinate with the other coordinate interior, smooth up to the edge and with first-entry derivative in the interior coordinate nonzero. A persistent edge means a local common graph mapping a boundary arc onto a boundary arc, with both these boundary pieces real analytic, regular in both coordinates and with open side going to open side. The graph then extends biholomorphically across in physical coordinates by analytic flattenings and Schwarz reflection. We require the actual common identities on the open side in both definitions. They are present in the corresponding cases of (14).

Appendix B proves two transport facts, with the path orientations and marked determinations specified there. A path of persistent edges returning to a vertex point has derivative one there. A path joining two ordinary outlets must have even length and give the identity correspondence, and the ordinary roots at the two ends must agree in coordinate and in determination as actual germs. This includes a path with no edges. Thus over each boundary point at most one ordinary outlet can occur.

In fact two different determinations as actual germs cannot carry the same interior common curve germ in the base coordinates. Otherwise follow the two markings on their pullback covering, on the normalization of the common component there. The argument of Section 5a applies to the two vertices with both markings, since there is a nonconstant common branch and one can start at regular points of both determinations. With positive probability one coordinate alone reaches its boundary, where (14) gives ordinary outlets on the two markings. Their equality as actual determinations, just proved, propagates back along the lifted path. This contradicts distinctness. Notice that the endpoint proof in Appendix B will use only equality on an open product from its own local argument, not this common-curve assertion.

### 7. No reduced identity cycle of persistent edges

A cycle is reduced here when no neighboring steps, including the last and first, are exact reversals of the same marked edge germ. Suppose a nonempty reduced cycle composes to the identity on a boundary interval. Choose a shortest such cycle, of even length \(m\). Length two is impossible by the last paragraph of Section 6 and the common analytic germs from the two inverse maps. Nor can any two vertices on the same copy, apart from the return, agree as germs: the shorter subword would be an identity, still reduced internally, and deleting inverse end letters if needed would leave a shorter nonempty cyclically reduced identity. Consequently we may shrink on the interval so that same-copy coordinates are distinct. Following the analytic maps from a small one-sided neighborhood yields an interior complex configuration curve with these same separations and with regular first roots on every edge, by analytic identity of the composition and the open-side graph conditions.

Apply Section 5a to this cycle configuration. Choose an exit with a nonempty proper set of boundary vertices, all the regularity and analyticity there, and all same-copy coordinates distinct. Take the interval of constant maximizing set in (14). At least one vertex and fewer than all are now on their boundaries, since the original strictly interior vertices stayed interior. A maximal consecutive run of boundary vertices has an interior neighbor on each end. For a singleton run there are two ordinary outlets at that vertex with different opposite coordinates, impossible. For a longer run the endpoints have ordinary outlets and are joined by persistent edges, contradicting Section 6 since different vertices on one copy have distinct coordinates. Thus no such cycle exists.

### 8. Charging the marked terminal graphs

At each of the two boundary copies use the length element \(|d\theta|\) of the harmonic conjugate of the Green function. These are smooth positive elements, hence give length coordinates on four circles, of total length \(4\pi\). In fact the flux on the first copy totals \(2\pi\) by integration up to a large circle and is divided equally between its two components by signed symmetry. The conjugated copy has the same property. Write \(X\) for their disjoint union.

Use the terminal charts of the one-edge normalization described in (14), recording the determination as an actual germ and retaining only boundary points on analytic arcs with the two first-entry derivatives nonzero and the sum nonzero. For joint terminals count the positive-slope case, writing \(b>0\) for the complex derivative of the second Green coordinate with respect to the first. A terminal is counted only as a limit of interior common curves on its marking. Set \(M_0\subset X\) equal to the angles admitting regular ordinary outlets of this kind, an open set by the ordinary implicit graph and identity from the interior. We claim
\[
                    |M_0|+\int_{\partial K}\sum_{\text{joint over }\theta}
                                \min(1,b)\,|d\theta|\ \le\ 4\pi .      \tag{15}
\]

Near any such joint terminal, write the implicit graph of the first entry in local Green coordinates as \(B=F(A)\) by a smooth real extension. The real differential is complex linear with positive real derivative at the point, so shrink the chart to give a diffeomorphism with both forward and inverse real parts strictly increasing in the horizontal variable. The entering graph carries the full common identity as in (14). Use the increasing local angle change
\[
                   T(\theta)=\Im F(i\theta),\qquad s(\theta)=\Re F(i\theta).
\]
At a joint terminal \(T'=b\). If \(s>0\) there is an ordinary exit at the first angle. If \(s<0\) there is an ordinary exit at the second angle \(T(\theta)\): hold this second angle fixed and move the second real part from \(s\) to zero. The inverse first real part becomes positive. In either case one is on the boundary of the same connected incoming graph, so both values vanish. The charts can be taken small enough for the segments to stay inside the inverse chart. On an interval where \(s=0\), the holomorphic graph extends by Schwarz reflection in the Green coordinates, with real positive slope along the interval, and these are persistent edges by the real analytic physical boundaries there.

These incidence charts are countable up to restriction. Marked boundary points can be treated in ordinary Hausdorff charts: a small product at the sides with nonzero sum has simply connected open part; each local lift extends as a label to its closed sides, and distinct lifts over the same point are disjoint in such a chart. Local identifications on overlaps use agreement on open product germs, not equality just at a root. This gives a second countable locally compact Hausdorff space by the countable coverings and countable base charts. The incidence conditions are Borel in these charts (including closure from the interior), with no multiplicity ambiguity for the normalization: the regular first equation on the entering graph admits only one common curve there. Split the joint incidences into disjoint Borel pieces in countably many charts, then take compact subsets of finitely many pieces by inner regularity of the projected angular measures in the graphs. Choose mutually disjoint neighborhoods of the chosen compact incidence subsets in the marked space.

Take also any compact subset of \(M_0\) with an open neighborhood \(M\subset M_0\) whose points admit ordinary exits with other Green function bounded below by one positive constant, by finite covering. Use empty \(M\) if appropriate. Shrink the angle domains about the compact pieces of the joint graphs so that the resulting exits and ties are in their respective disjoint incidence neighborhoods and the other Green function at the ordinary exits is less than that constant. This follows by continuity at \(s=0\). Within each chart take a finite union of open intervals containing its compact angular subset with these properties, using their connected components as separate types and restricting the compact set to each (a finite relatively clopen partition). They have disjoint images in one chart by injectivity.

Apply Appendix A using the strict choices \(s>0\) at the first end and the image of \(s<0\) at the second. The open choices on \(X\) are disjoint and avoid \(M\), since otherwise two different ordinary exits would occur at the same vertex, impossible by Section 6. Every mark in the lemma is thus an ordinary outlet. The open ties are exactly the open intervals of \(s=0\), so the maps there are real analytic. Any word of ties fixing a vertex has derivative one by Appendix B. The boundary coordinate change does not affect this derivative. By Section 7 a nonempty reduced tie word cannot act identically on an interval: one may remove inverse end letters until cyclically reduced, and disjointness of the incidence neighborhoods and interval restrictions means that exact reversals of the same marked germ require inverse letters. Finally a nonempty reduced tie word joining marks would be an identity by Section 6, just excluded. Thus all hypotheses are met. Taking suprema of the finite compact costs gives (15).

### 9. Brownian flux without a finite sheet bound

Let \(\mathcal S\) denote the disjoint union of the normalizations of the reduced one-dimensional common zero components in the actual pair covering. There are at most countably many by local finiteness and second countability. On each use
\[
 u=g(\alpha),\qquad v=g(\bar\beta),\qquad f=\min(u,v),\qquad
                         \mu=-\Delta f .
\]
Here \(u,v\) are positive harmonic, \(f\) continuous superharmonic, and the Laplacian includes the area element in a conformal chart. They cannot satisfy \(u=v\) identically on a component by the positive probability of an ordinary exit in Section 5. On regular portions of \(u=v\) the nonnegative measure \(\mu\) has density \(|\nabla(u-v)|\) in length by the jump of normal derivative. The isolated critical points of \(u-v\) give no atoms by boundedness of the gradients and excision on small circles.

Fix any compact restriction \(\mu_0\) of this measure on finitely many components. Run the conformal Brownian motion of Section 4 from each starting point with this initial mass. Push \(\mu_0\) to the terminal charts by the distribution of its limit, calling the resulting measure \(\nu\). Almost surely it reaches the regular charts used in (15) by Section 5a, and hence \(\nu\) has total mass \(\mu_0(\mathcal S)\). The law is independent of the starting lift in the covering disk by conformal invariance. The limiting labels and coordinates are measurable by chart limits. No multiplicity of disk lifts is counted.

Here is the local exit formula we use. For a bounded smooth test \(\varphi\) on \(\mathcal S\) supported in one small regular terminal chart up to its edge, continuous there, vanishing near the other chart sides and with bounded coordinate derivatives through order two,
\[
      \int\varphi\,d\nu-\int\varphi\,d\mu_0
                         =\int_{\mathcal S} W\,\Delta\varphi,\qquad
                           0\le W\le f .                              \tag{16}
\]
Indeed exhaust the components by increasing relatively compact smooth domains. With the Green kernel of \(-\Delta\) on each such domain, its potential \(W_j\) of \(\mu_0\) is bounded by \(f\) by Green representation for the continuous superharmonic \(f\), since \(-\Delta f=\mu\ge\mu_0\) and the boundary values are nonnegative. Equivalently solve first with the full measure \(\mu\) in that domain by subtracting the harmonic extension of the boundary values; distributional uniqueness and the local logarithmic Green formula give the potential, also by smooth approximation. The kernels are positive and symmetric. The potentials increase to \(W\). For the Brownian stopping on first exit from the exhaustion domains, the formula with \(W_j\) is simply harmonic extension of the boundary test minus its initial value by Green representation, integrated in the initial point. This harmonic extension gives the Brownian expectation by bounded optional stopping, or by conformal time change to Brownian motion for a smooth metric on the relatively compact domain, whose exit is almost surely finite. For clarity the lifted process must leave every compact domain before disk exit by Section 5a, and its increasing exit times tend to disk exit since earlier compact time segments have compact images. The tests converge at these times to their terminal values almost surely, being extended by zero away from their charts. Dominated convergence applies also to the right side because \(f\) and the coordinate Laplacian of the fixed test are bounded in the bounded chart. This proves (16) with the indicated normalization of the Green kernel.

In a chart near an exit with first coordinate on its boundary, use \(u,\theta\) as the first Green chart. These are conformal parameters on the normalized sheet by simple implicit roots. The chart is a half-rectangle in the ordinary case and the right side of a Lipschitz graph as in (14) in the joint case. For a nonnegative smooth \(\chi\) compactly supported in the angle interval take
\[
                      \varphi=\chi(\theta)\ell(u/\epsilon)
\]
with a smooth convex decreasing cutoff on the nonnegative ray, zero from one onward and \(\ell(0)=1\). It vanishes on the initial compact set for small \(\epsilon\), since \(u>0\) there. The terminal integral dominates the integral of \(\chi\) over this chart's terminals with \(u=0\). The second derivative in \(u\) in (16) contributes at most \(\int\chi\,d\theta\): use \(W\le u\), nonnegativity of \(\ell''\), and \(\int_0^1 t\ell''(t)\,dt=1\). The term from \(\chi''\) is \(O(\epsilon^2)\) by the same bound on \(W\) and integration over the strip of width \(\epsilon\). Letting \(\epsilon\) decrease to zero gives domination by angular length for every Borel portion of the corresponding edge, which projects injectively in the chart. Apply the same argument with the second Green chart at all terminals with \(v=0\). At a joint terminal the measure is dominated in first angle by both \(d\theta\) and \(b\,d\theta\) in absolute length, hence by \(\min(1,b)|d\theta|\) (split at \(b=1\)). Sum by a countable disjoint chart partition. Ordinary exits are unique over their angles and a terminal incidence cannot hide more than one local normalized germ. We obtain by (15)
\[
                           \mu_0(\mathcal S)=\nu(\text{all terminals})\le4\pi .
\]
An increasing compact exhaustion of the countable union gives \(\mu(\mathcal S)\le4\pi\).

### 10. Cost of actual walls

For a realizer let \(\Gamma\) be the whole signed boundary, consisting of one or two ovals, and \(e_\Gamma\) the harmonic angle length of its contact with \(\partial K\). Everywhere off that contact and the axial poles we may follow the physical pair determination along the real locus. It is a single germ there by the physical potential formula, including at negative signed radius. The signed wall is a zero by continuation as explained at the beginning. Indeed a nontrivial real component of the total is real analytic in a meridian neighborhood, and at a critical zero its leading homogeneous term is a nonzero planar harmonic polynomial, with nonvanishing gradient away from the origin. Thus such critical zeros are locally isolated. At a regular point the implicit function theorem and analytic continuation give the common complex branch on the physical sheet. There the equation of that branch has \(\beta\) the Schwarz function of the real arc, with nonzero derivative, since it takes \(\alpha\) on the real arc to \(\bar\alpha\). On this branch \(u=v\) along the arc and the normal derivatives in the \(\alpha\)-chart satisfy
\[
               \partial_n u=\partial_n g,\qquad
               \partial_n v=-\partial_n g .
\]
Indeed the antiholomorphic map \(\alpha\mapsto\bar\beta\) fixes the arc pointwise and its real differential reflects the normal. Here \(n\) is the outward normal of the bounded oval. Where \(\partial_n g\ne0\) the regular density formula therefore gives \(2|\partial_n g|\). The exceptional poles and critical points have length zero. The total signed flux of \(g\) out of the material across all of \(\Gamma\) is \(2\pi\), by integration on the exterior of the signed disks up to a large circle. Here the signed disks jointly contain \(K\); where they meet its edge they are tangent with the same outward normal by enclosure. The common length element on the intersection is the same on both curves and \(\partial_n g\,ds=|d\theta|\) there. Thus the contribution to \(\mu\) of this realizer is at least
\[
                  2\int_{\Gamma\setminus\partial K}|\partial_n g|\,ds
                                            \ge4\pi-2e_\Gamma .
\]
Two distinct realizer ovals cannot count the same positive length here. For completeness, consider any tangential meeting of two such ovals at positive radius. Both are contained in the closed exterior of the core, the continued total vanishes on both, and this total is smooth on the closed exterior. Extend it smoothly locally to perform Taylor expansions. A nontrivial real component has a finite leading order, also at wall contacts with the core by the finite boundary order lemma below on the actual exterior of either body. At positive radius its signed meridian leading term has the same finite order by rotational invariance and is planar harmonic by the cylindrical equation. Flatten one graph with orthonormal linear part. The extended real component is \(s W(x,s)\) in tangent and transversal coordinates, with smooth \(W\) and leading term \(P_m/s\), where \(P_m\) is harmonic and vanishes on the tangent line. The leading term of \(W(x,h(x))\) for the other tangent graph \(s=h(x)=O(x^2)\) is \(\partial_s P_m(x,0)\), a nonzero one-variable monomial by harmonic Cauchy uniqueness. Thus for all small \(x\ne0\), \(W(x,h(x))\ne0\) and the two graphs coincide. At an axis pole the same proof in full three-dimensional graph coordinates applies: \(\partial_s P_m(x,0)\) is a nonzero tangential polynomial; if unequal graph values accumulate then \(W(x,h(x))\) vanishes on open sets accumulating at the contact, so every derivative at it would vanish. The tangent at a common pole is necessarily the horizontal plane. It follows that the locus of tangential meetings is both open and closed on the first wall, and if nonempty the two whole walls coincide by connectedness. All remaining intersections for distinct signed ovals are transverse and isolated. In particular distinct ovals cannot meet at a contact with the core since both would then be tangent to it.

For distinct physical realizers the two sets \(\Gamma_j\cap\partial K\), \(j=1,2\), are therefore disjoint. Each \(\Gamma_j\) here includes its entire signed section, whether one or two ovals. Their contact lengths, measured on the single first-coordinate copy of \(\partial K\), satisfy
\[
 e_{\Gamma_1}+e_{\Gamma_2}
  =\int_{(\Gamma_1\cup\Gamma_2)\cap\partial K}|d\theta|
  \le \int_{\partial K}|d\theta|=2\pi .
\]
The last equality uses the flux of \(g\) in Section 8 on this copy, including both component circles. Conversely the disjoint real contributions just proved and the bound from Section 9 give
\[
       8\pi-2(e_{\Gamma_1}+e_{\Gamma_2})\ \le\ \mu(\mathcal S)\ \le\ 4\pi .
\]
Hence equality holds in the contact length bound. The union of the two contact sets is closed in \(\partial K\), and any nonempty relative open complement would have positive angular length by the positive normal derivative of \(g\). The contacts therefore cover the entire signed core boundary. By the exterior trace agreement proved at the start of the proof the continued total vanishes there. On a real analytic meridian arc this implies local Helmholtz extension by analytic elliptic boundary regularity for the homogeneous Dirichlet problem with analytic coefficients and analytic noncharacteristic boundary. Such arcs exist by hypothesis. This contradicts the core assumption and proves uniqueness.

### Appendix A. Angular cost of mixed ties and strict choices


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


### Appendix B. Analytic paths on the toroidal covering

Here the local labels and formula numbers are separate. Denote the alternating coordinates by \(x_j\). A path comprises the persistent edges of Section 6, in either orientation with arbitrary incident determinations on successive edges. All current variables refer to the local chart of the corresponding edge. The first-coordinate naturality and independence needed below were proved in main Section 6. At a fixed **interior** opposite coordinate two determinations at a given vertex differ by multiplication by a nonzero real rational factor and a holomorphic additive term through the edge, by (5) in main Section 2, since each can be compared with the same physical corner continuation. Changing a square root can also contribute a sign. No such comparison through a joint corner is required.

We prove that a path returning to the starting point has derivative one. A path between ordinary outlets must be even, with the identity germ between vertex coordinates and the same opposite root and determination at both ends. Ordinary graphs are defined in main Section 6; only simple roots for one scalar entry are needed there. For a closed path denote the composition by \(H\).
#### 1. Characteristic traces

Use the common parameter \(t\) starting in an open one-sided neighborhood of zero, with zero at the chosen boundary point. All coordinates \(x_j(t)\) are holomorphic through zero with nonzero derivatives and carry this one-sided neighborhood to their respective open sides. For an edge \(j,j+1\), let the two vertex traces be values of the same weighted pair \(Z\) on the edge chart with the neighbor fixed at its center value, the moving coordinate being \(x_j(t)\) or \(x_{j+1}(t)\). Both traces vanish at zero. We will also change the fixed neighbor at a vertex, possibly changing determination and square root.

We use operators on these trace germs of the form
\[
           f(t)\mapsto \sigma\left(f(t)+\int_0^t K(t,s) f(s)\,ds\right)+A(t),
           \qquad \sigma\in\mathbb Q\setminus\{0\},                                     \tag{3}
\]
where \(K\) is scalar holomorphic through \((0,0)\), and \(A\) is a holomorphic vector through zero. Integrate on the open side up to the initial endpoint, using smooth one-sided limits. One can use a small simply connected smooth half-chart with paths from zero of length \(O(|t|)\) staying within \(O(|t|)\) of zero, by flattening the smooth boundary in real coordinates. All formulas are independent of paths within a sufficiently small such domain by primitives and continuity. An integral of an analytic input extends through zero. The normalized linear parts \(I+K\) (writing the kernel for its integral operator) multiply by adding the two kernels and the convolution \(\int_s^t K_1(t,u)K_2(u,s)\,du\). Hence their **diagonal kernels add**. The inverse is of the same kind with negative diagonal kernel: the \(n\)-fold kernel product on a small complex disk is bounded by \(C^n|t-s|^{n-1}/(n-1)!\) by straight-segment integration. These formulas hold on the one-sided domain as well by using an ordered path and analytic continuation of the inner kernel integrals. Constant factors multiply separately.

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
The formula is valid along a path of charts by integration of the mixed derivative along the path, with the one-sided endpoints obtained by limits. The integral in (4) is path independent since the potential has a rational primitive in \(b\). To change determination when either fixed neighbor is a boundary point, first transport to a fixed interior opposite coordinate along a path with the desired continued germ, change there, and transport out with the new germ. One may follow any chosen terminal germ backward to that interior reference. The switch itself costs just a nonzero real rational factor and an analytic additive term. The diagonal contributions add as in (4) by path independence. If \(b_1\) is interior the kernels and analytic terms may also be taken holomorphic in \(b_1\) near its selected value, by appending a short variable complex segment to a fixed path. This argument works on either copy by symmetry of \(V\).

In particular a trace with a boundary neighbor is nonextendible through any nearby vertex under the naturality hypothesis: otherwise changing to a fixed interior neighbor gives an extension by (3), also at nearby vertices by rebasing the integral there. Rebasing adds a holomorphic term from integration up to the new base. Multiplication by the nonzero analytic square root and the local coordinate change preserve this conclusion.

#### 3. Closed paths

For a closed path start with a trace at the first vertex with a fixed interior opposite coordinate. Change neighbor to enter the first edge, use the two transports successively, and change back to the original opposite coordinate, determination and square root at the end. Write \(h(t)=H(x_0(0)+t)-x_0(0)\). For the original trace \(f\) this gives
\[
                 f(h(t))=\sigma(I+K)f(t)+A(t),                       \tag{5}
\]
where \(\sigma\) is nonzero real rational. The derivative of \(h\) at the origin is positive real because it preserves the boundary tangent line and the open side. If it differs from one, reverse the path if necessary to have \(0<h'(0)<1\). Use a real analytic boundary flattening in the parameter at the starting point; the integral kernels in (3) transform holomorphically by substitution, with the same leading factor, so that the open side becomes an upper half-disk. In this parameter write the same symbols. Shrink to have \(|h(t)|\le q|t|\) with \(q<1\); the half-disk maps to itself.

Rewrite (5) as
\[
             f(t)=\sigma^{-1} f(h(t))-\int_0^t K(t,s)f(s)\,ds
                                       -\sigma^{-1}A(t).
\]
Choose an integer \(N\) with \(|\sigma|^{-1}q^N<1/2\). The Taylor polynomial of \(f\) of order \(N-1\) at zero is preserved to that order by the equation, by the smooth one-sided jets. Solve on the full disk in the affine space given by that polynomial plus \(t^N\) times a bounded holomorphic pair. In the sup norm of the difference divided by \(t^N\), the composition costs at most \(|\sigma|^{-1} q^N\) and the integral \(O(r)\) on a disk of radius \(r\). Hence contraction gives a holomorphic solution. The same difference estimate on the upper half-disk gives equality with the actual smooth trace, which has the prescribed Taylor remainder bound by integration along rays. This contradicts naturality. Thus the derivative is one.

#### 4. Endpoint rigidity

For an open or closed path choose a reference trace \(f(t)\) at the left vertex with an interior neighbor. Use (3) and the variable endpoint of (4) to represent the two endpoint fields at a neighbor \(y\) near the respective ordinary zero. After multiplying each weighted pair by its own nonzero real constant, denote the results by \(Z_i(t,y)\), \(i=L,R\), writing \(x_L(t),x_R(t)\) for the first and last vertex coordinates, respectively. We have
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


#### B5. End identifications for the two signed disks

For a path of \(m\) edges with ordinary outlets, the map \(\varphi(x)=cx+C\) must take the entire left vertex exterior onto the right vertex exterior. Fix the opposite coordinate \(y\) in a small open disk in the equality of weighted germs obtained above. Compare the source exterior and the inverse image of the target exterior. If these open domains differed, one would contain a point outside the closure of the other by regularity. Join to it from the common germ in the former connected domain by a path avoiding the single point where \(x+y=0\), also exceptional on the other side since \(\varphi(x)+\rho(y)=c(x+y)\). At the first exit from the common open part, one determination continues across the boundary of the other and agrees with it there on a one-sided neighborhood by continuation and local connectedness. This contradicts naturality of a fixed trace. Hence the domains agree. The other coordinates match in the same way since their domains are negatives of the first ones and \(\rho(y)=-\varphi(-y)\).

Continue the equality at fixed interior \(y\) with \(x\) going to positive real infinity after a finite path. On the right this gives \(\varphi(x)\) going to infinity along a translated positive or negative real ray. On each side the nonplane parts are at most a polynomial in \(|x|\) times \(\exp(C_1\sqrt{|x|})\), by the moment estimate (4) of main Section 2 along the ray, where all three logarithmic derivatives are \(O(1/|x|)\); start from the fixed finite transported markings at the beginning of these rays. The growing planes must therefore have the same entry in the pair, since the constant ratio between the unweighted fields is nonzero. Equating the signs of the large linear coordinate in \(\alpha-\beta\) gives \((-1)^m c=1\). For even \(m\), this gives \(c=1\) and \(C=0\) by compactness of the excluded disks. For odd \(m\) it gives \(c=-1\) and again \(C=0\) since the two domains are negatives. In both cases the planes on both sides then agree identically. The growing exponential forces the unweighted multiplier to equal one. But for \(c=-1\) its square is strictly negative: it is \(c\) times the square of a nonzero real number from the two normalizations, because the arguments of the square roots are related by the factor \(c\). This excludes odd paths. In the even case the unweighted holomorphic pair germs agree on an open product in identical coordinates, hence they represent the same actual determination, and the two ordinary roots coincide. This proves the endpoint assertion without any prior sheet uniqueness along zero curves.

### Appendix C. Finite boundary order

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







