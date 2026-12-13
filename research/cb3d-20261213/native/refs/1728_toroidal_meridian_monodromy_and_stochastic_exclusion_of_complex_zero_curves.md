# A toroidal meridian, its angular periods and escape of a complex common zero curve

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take arbitrary \(k>0,\ |d|=1\), and a body of revolution \(H\) around a line parallel to \(d\), whose closed material misses that line. In its signed meridian let \(K\) be the closed material section in the complex coordinate \(\alpha=r+iz\), where \(z\) is measured along \(d\). Put \(E=\mathbb C\setminus K\). In complex coordinates \(\alpha,\beta=r-iz\) understood as independent, let
\[
       \Omega=\{(\alpha,\beta):\alpha\in E,\quad
                      \bar\beta\in E,\quad \alpha+\beta\ne0\}.
\]
Continue the true total and its conjugate **together** from a real positive-radius exterior base point to the universal cover of \(\Omega\). If this pair has a common zero curve germ there, the physical wall contains a nonempty real analytic open patch.

Consequently, if no such patch exists, a single axial plane at any positive frequency has locally isolated simultaneous zeros on this complex cover and the original full complex datum determines the material among all original competitors. The meridian section need not be convex. There is no assumption on the geometry of a competitor or absence of hidden common fluid. This is a reference-class theorem only.

## Proof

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

### 6. Obtaining and resolving a second root

The distribution of the hitting coordinate on its section boundary on this event is absolutely continuous with respect to arclength. Indeed its planar Brownian image reaches the boundary at the first hit, possibly in a restricted event. The unrestricted first-hit law is harmonic measure, absolutely continuous on these smooth curves by the Green function representation (or invert into a bounded smooth domain; a single point is polar). Up to interchange and conjugation assume the hitting coordinate is \(\alpha\). At each such terminal pair one can use a small simply connected product of a one-sided collar chart and an interior disk, avoiding \(\alpha+\beta=0\). The path eventually stays there. There are countably many local determinations on a countable cover by these charts, by second countability or countability of the fundamental group. The limits are simultaneous zeros of a smooth one-sided determination by Section 2.

The second component has finite order \(m'\ge1\) as a function of \(\beta\) at each such contact by the edge nonidentity in Section 2. At a point of order \(m'\) its \((m'-1)\)-st \(\beta\) derivative has a simple zero. The smooth implicit function theorem gives a graph \(\beta=D(\alpha)\) smooth to the boundary and holomorphic inside (use a smooth local extension for the real implicit theorem). Every nearby contact of this same order and determination lies on that graph. Countable charts for each order suffice. Thus there is a chart in which simultaneous vanishing on this graph holds on a set of positive edge arclength. It follows that the two compositions vanish on a one-sided neighborhood. Indeed one can map a half-disk conformally to a local chart, smoothly up to the edge with nonzero derivative. Use a positive harmonic function with zero values on the arc and smooth positive data away from it on a smooth local subdomain, the Hopf lemma and its harmonic conjugate. A bounded holomorphic function continuous to the edge with zero values on a subset of positive length vanishes identically by Jensen's inequality on mapping to a disk: the negative part of its log modulus would otherwise have unbounded integral by Fatou. Use a smaller edge portion away from the corners.

In a neighborhood of a fixed point \(a\) of this arc start at the real corner \((a,\bar a)\) with the physical pair. Connect \(\bar a\) in the \(\beta\)-plane to \(D(a)\) by a simple smooth path entering \(\bar E\) (the conjugated fluid), meeting the boundary only at its start, and avoiding \(-a\). This is possible since \(\Re a\ne0\). Use a narrow simply connected bounded tube \(T\) about the path, having a short smooth initial boundary arc on \(\partial\bar K\), containing a disk about \(D(a)\) and with closure avoiding \(-a\). It may be chosen smooth, with uniformly bounded lengths of interior paths from a fixed point and standard smooth collar charts. Shrink the first-coordinate neighborhood as needed. Sections 1 and 2 give the continuation from the physical corner on the product of the one-sided neighborhood with \(T\), smooth to its relevant edges, with no singularity from \(\alpha+\beta=0\).

For the meridian equation \(U_{rr}+r^{-1}U_r+U_{zz}+k^2U=0\) put \(\psi=\sqrt r\,\mathcal U_{\rm corner}\) on this product, with either fixed determination of the square root. Thus
\[
 \psi_{\alpha\beta}=V(\alpha,\beta)\psi,\qquad
                 V(\alpha,\beta)=-\frac14\left(k^2+\frac1{(\alpha+\beta)^2}\right).
\]
The real zero is \(\psi(a,\bar a)=0\) along the real edge. By (5), the simultaneous zero on the graph is a zero of \(\psi-H\) with \(H=-\sqrt r\,H_0/m_0\) holomorphic on a full neighborhood of the terminal pair and satisfying \(H_{\alpha\beta}=VH\). Only its germ at that end is needed. The letter \(H\) in these local equations denotes this correction. All choices are fixed on a smaller chart.

Let \(A(t)\) parametrize the real edge by the inverse of the conformal flattening used in this section, with the upper half-disk mapping to \(E\), so \(A'(t)\ne0\). From now on \(A,B,D\) denote functions of this parameter, with \(B(t)=\overline{A(\bar t)}\) holomorphic in the lower half-disk and smooth up to the interval, and \(D(t)\) denoting \(D(A(t))\) holomorphic on the upper side. On the interval put
\[
 Y(t,\beta)=\psi(A(t),\beta),\qquad
       P=Y_\beta(t,B),\quad Q_*=(Y-H(A,\cdot))_\beta(t,D).
\]
We have \(Y(t,B)=0,\ Y(t,D)=H(A,D)\). In all profiles \(\beta\in T\). Differentiation and the differential equation give, on the real interval,
\[
 \begin{split}
 \dot Y(t,\beta)&=-\dot B P+\dot A\int_B^\beta V(A,b)Y(t,b)\,db,       \tag{14}\\
       L\dot A+Q_*\dot D &=P\dot B,\\
              L&=\int_B^D V(A,b)Y(t,b)\,db-H_\alpha(A,D).              \tag{15}
 \end{split}
\]
A dot means derivative in \(t\). In particular (14) is an equation for the **whole** analytic profile, with a known lower-side input \(B(t)\). Neither \(Y\) nor \(A\) is assumed extendible across the real edge.

Shrink to an interval where \(P\ne0\) and \(\det(P,\dot P)\ne0\), the determinant being over the two components. This can always be done inside any open interval. The vector \(P\) on the real edge is a common nonzero scalar times the two conormals \(q,\bar q\), because the tangential derivatives vanish and the coordinate derivatives are complex linear combinations of the real derivatives. The actual conormal cannot vanish on an open arc by zero extension and Cauchy uniqueness. Nor can its phase modulo \(\pi\) be constant there, since that would give zero Cauchy data for a fixed real quadrature of the true field, impossible from the axial plane at infinity. The derivative of the projective ratio therefore does not vanish identically on any regular interval.

We now solve for \(\dot A,\dot D\) by formulas involving only \(A,D,Y\) and the known \(B,\dot B\). All formulas used will have nonvanishing denominators after shrinking to an open subinterval.

* If \(\det(L,Q_*)\ne0\) somewhere, use (15) directly.
* Otherwise \(P,L,Q_*\) are collinear by (15) and \(\dot B\ne0\). If \(Q_*\) is not identically zero, choose an interval on which it is nonzero. Write \(\pi\) for a common affine projective coordinate for \(P,Q_*\), a quotient of components with nonzero denominator. By (14), (15) and vanishing of the fields at the two roots,
\[
             \dot P=Y_{\beta\beta}(B)\dot B,\qquad
             \dot Q_*=(Y-H)_{\beta\beta}(D)\dot D.
\]
For the second identity the mixed derivative at \(D\) is \(V(A,D)(Y(D)-H(A,D))=0\). Differentiating \(\pi(P)=\pi(Q_*)\) gives
\[
       \dot D=
       \frac{d\pi_P(Y_{\beta\beta}(B))\dot B}
            {d\pi_{Q_*}((Y-H)_{\beta\beta}(D))}.                     \tag{16}
\]
The numerator is nonzero by the projective variation, hence so is the denominator. If instead \(Q_*\equiv0\) on the interval, take the least order \(j\ge2\) of the second component of \(Y-H\) in \(\beta\) along these roots, shrinking so that its \(j\)-th derivative is nonzero. The finite order follows from Section 2 since \(Y-H\) equals the selected pair times a nonvanishing scalar. All lower derivatives of that component vanish along the interval. Differentiating its \((j-1)\)-st derivative gives \(\dot D=0\), because \(\partial_\alpha\partial_\beta^{j-1}(\psi-H)=\partial_\beta^{j-2}(V(\psi-H))\) has zero second component there.
* With \(\dot D\) now known in the collinear case, if \(L\ne0\) somewhere use a nonzero coordinate of (15). Otherwise \(L=0\) on the interval. Differentiate this identity by (14). The endpoint terms at \(D\) cancel against \(H_{\alpha\beta}(A,D)\dot D\), and the one at \(B\) vanishes. The result is
\[
 \begin{split}
      N\dot A &= P\dot B\,J,\\
      N &=\int_B^D\left[V_\alpha(A,b)Y(b)
                +V(A,b)\int_B^b V(A,c)Y(c)\,dc\right]db-H_{\alpha\alpha}(A,D),\\
      J &=\int_B^D V(A,b)\,db
            =-\frac{D-B}{4}\left(k^2+\frac1{(A+B)(A+D)}\right).
 \end{split}                                                        \tag{17}
\]
If \(J\ne0\) somewhere, a nonzero coordinate of \(N\) gives \(\dot A\). Finally if \(J\equiv0\), then \(D\ne B\) because one is in the fluid and one on its boundary, so differentiate \((A+B)(A+D)=-1/k^2\). The coefficient \(2A+B+D\) of \(\dot A\) either is nonzero somewhere or vanishes on the interval. In the latter case simply differentiate \(2A+B+D=0\). Both give \(\dot A\). This covers negative as well as positive signed radii.

### 7. Actual continuation from the profile equation

On the chosen interval use the specific formulas just obtained, retaining only the selected scalar equations needed to solve for the two velocities. Together with (14) they give an ordinary differential equation for \((A,D,Y)\) in
\[
       \mathbb C^2\times\{Y\in C^4(\overline T;\mathbb C^2):
                                      Y\text{ holomorphic in }T\}.
\]
This is a complex Banach space in the usual norm. The real-edge solution is smooth in \(t\) with values in this space. Every operation on the right is holomorphic in the unknowns near the selected data, including evaluation of the profile jets at the moving **interior** \(D\) by Cauchy's formula. Integration in the tube is bounded as a primitive with fixed interior base point in the indicated norm, by bounded path lengths and differentiation of the primitive. Subtracting its value at \(B\) supplies a moving lower endpoint. The evaluations at \(B\) up to order two are bounded linear functionals, continuous in operator norm to the edge by the spare derivatives and the smooth chart. Their dependence on \(t\) is holomorphic on the open lower half-disk, since \(B(t)\) is then interior to the tube after shrinking. The same holds for the known \(\dot B\). Hence the right-hand side is continuous up to the interval, holomorphic in the lower half-disk and uniformly bounded and Lipschitz in a small ball of the unknowns there, by the explicit operations and nonzero denominators.

Center the parameter at a chosen interior point of the interval. With the actual initial values there, successive integral iteration along straight segments from zero in the closed lower half-disk is a contraction on a sufficiently small disk in the space of continuous functions holomorphic inside, in a small closed ball about the constant initial vector. Integration preserves that space, by primitives in the interior and continuity to the edge. On the real interval uniqueness of the ordinary integral equation gives exactly the original solution. Thus \(A(t)\), already holomorphic above, has a matching holomorphic extension below and is holomorphic across by Morera. Its derivative is nonzero. This gives a real analytic arc on the actual meridian and therefore an open real analytic physical wall patch. This proves the assertion about a common zero curve.


### 8. The original comparison

If there is no analytic patch, the simultaneous zeros in this cover are locally discrete by the local dimension theorem for complex curves. At every physical point of positive radius the original determination is reached by real paths with at most the small detours around the regular axis described in Section 2. The physical zero set in positive-radius fluid thus consists locally of circular orbits. On the real axis the trace is analytic and not identically zero by the plane at infinity. The fluid with the axis and circular zeros deleted is path connected: detour a compact path first off the axis and then off the locally finite smooth circles. For any matching original competitor, equality holds on the unbounded common fluid by Rellich and interior continuation. The connected nonzero region just obtained must be entirely in that common fluid, since a first contact with the competitor wall along a path in it would force a zero by continuity. Any protruding material contains a positive-radius nonzero fluid point and is therefore impossible. Thus the competitor is contained in the reference by regular openness. If its closure misses a reference wall point, the competitor field gives analytic continuation through an open reference patch with zero Dirichlet trace there. Cauchy uniqueness implies a nonzero gradient somewhere on the patch, giving an analytic subpatch by the implicit function theorem on a real component. Otherwise the competitor closure contains the whole reference wall and hence the reference material by connectedness of the competitor exterior. Regular openness finishes the proof.

