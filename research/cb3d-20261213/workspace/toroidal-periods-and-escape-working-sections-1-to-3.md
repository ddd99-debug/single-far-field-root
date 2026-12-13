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

