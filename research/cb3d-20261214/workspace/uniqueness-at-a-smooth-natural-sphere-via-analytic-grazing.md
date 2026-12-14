# Uniqueness at a smooth spherical continuation boundary by angular counting and analytic grazing

## Statement

Take \(k>0\), a unit vector \(d\), and only the incident plane \(p=e^{ikd\cdot x}\) with coefficient one. A solid is any bounded nonempty connected open subset of \(\mathbb R^3\) with full compact connected smooth embedded one-sided boundary and connected own exterior. Smooth means \(C^\infty\). The total solves \((\Delta+k^2)U=0\) throughout that exterior with zero Dirichlet value and \(U=p+s\) for outgoing \(s\). Use the complete complex pattern in \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\).

Suppose the real exterior germ for an attainable pattern has a continuation to \(|x|>R\), \(R>0\), smooth up to the sphere from outside. The center is arbitrary after translation and normalization by a constant phase. The sphere need not have zero trace. Take the continued field pair \(\mathcal U=(U^+,U^-)\) from \(U,\overline U\) on the two lifts defined in Part I below. Assume there is no nonempty open set of orthonormal frames \((n,v)\) in real three-space such that for each frame in it **both** entries extend holomorphically on **both** lifts through **every** point of
\[
           Rn+\lambda(n+i v),\qquad |R+2\lambda|>R.                  \tag{L}
\]
Then the pattern has only one realizing solid in the indicated original class. In particular no size or regularity condition on the set of simultaneous zeros on the rotated sphere is needed. No connectivity is assumed of the joint fluid. This is a conditional result. General data need not have such a smooth natural sphere.

## Proof

We use the full arguments reproduced at the end. Part I is the spherical argument R1776. We use its Sections 1–3, the elementary local zero estimates in Section 4, the real-wall lower bound of Section 5, and the two supporting appendices. We **replace** the zero-area step in its Section 4. Part II gives the two trace continuation arguments P386 and P387. Part III is the interval lemma from R1874, Appendix B, needed only in the case with no open tie intervals. All notation in the appended parts is local to them.

### 1. The accounting on a plane

Suppose there are two distinct realizers. By Part I they contain the open ball and their own exterior fields coincide with the continuation on their respective fluids. In particular they need not be compared by crossing a hidden chamber.

Use the oriented central planes and coordinates of Part I, \(u=Z_1+iZ_2,\ w=Z_1-iZ_2\). As there, include both markings, and on the open product \(|u|,|w|>R\) use only the curves \(\mathcal S\) satisfying (5) of that part. In particular one entry has both sliced derivatives nonzero, its full gradient has nonzero bilinear square, and its **ambient** zero graph is common. Use
\[
 A=\log(u/R),\quad B=\log(w/R),\quad
 f=\min(\Re A,\Re B),\qquad \mu=-\Delta f .
\]
These logarithms have local angle coordinates \(\theta,\psi\) taken modulo \(2\pi\). Every plane we use has nonzero projection of \(d\). For a positive-measure set of planes, Part I, Section 5 gives
\[
                         \mu(\mathcal S)>4\pi.                       \tag{8}
\]
Indeed the required planes meeting the open missed patch in an arc include a nonempty open family and the section regularity there holds almost everywhere.

For each fixed weight \(\chi_N\) of Part I, its support closure is compact on the bounded marked closure and the three factors in the nonvanishing condition of (5) stay away from zero there. We will bound from above the limit superior as \(\epsilon\downarrow0\) of
\[
           \int_{\{f=\epsilon\}\cap\mathcal S}
                       \chi_N |\nabla f|\,d\ell                     \tag{9}
\]
through the good levels of (6) in Part I. Count an ordinary exit when just one real log coordinate is zero, at a limit of \(\mathcal S\) with those nonvanishings. Mark its angle on the corresponding one of the two angle circles. There is at most one such exit at each angle there, including the choice of lift. This is the ordinary uniqueness in Part I, Section 2, which also gives persistence on an open interval. Let \(M_0\) be all such marked angles, without the weight cutoff.

At a joint limit with both real coordinates zero and the same nonvanishings take the local graph \(B=F(A)\) of \(U^+=0\), using a smooth extension and real implicit inversion of the complex \(B\) coordinate. Smooth extensions on the plane up to the corner follow from Part I, Section 1, or by continuing the smooth jets from the closed product of two half-boxes. On the closed side the differential is complex linear with
\[
                  b=F'(A)=-u U^+_u/(w U^+_w).
\]
There are corresponding inverse charts. If a joint zero is not isolated among joint zeros in such a chart then \(b\) is real. Indeed take a sequence of increments in both pure imaginary coordinates. The first increment is nonzero by local injectivity and the ratios tend to \(b\). The isolated exceptions are countable by a countable chart cover. The nonvanishings exclude \(b=0\). If \(b<0\) the point cannot be a limit at fixed first angle with \(\Re A=\epsilon,\ \Re B\ge\epsilon\), by the expansion at that angle. It cannot be the analogous limit at fixed second angle either, by inversion. These two elementary projection tests also show why only positive \(b\)'s are charged.

At a joint limit with \(b>0\) shrink the chart so that \(\partial_{\Re A}\Re F>0\), with the corresponding inverse derivative also positive, and
\[
     T(\theta)=\Im F(i\theta),\qquad a(\theta)=\Re F(i\theta)
\]
has increasing angle map \(T\). On joint limits \(T'=b\). The graph on the incoming side \(\Re A>0,\ \Re F(A)>0\) is common throughout a smaller such chart. In detail this side is connected locally, being above a continuous threshold in \(\Re A\), and contains points of \(\mathcal S\) accumulating at the joint point. Along every path on it the ambient implicit graphs overlap, so their common identity propagates by analytic uniqueness in the ambient graphs. One can take the upper horizontal bound for \(\Re A\) small and then the angular interval small enough to keep the threshold strictly below that bound. All nearby graph points with \(a=0\) are consequently joint limits. If \(a>0\) there is an ordinary exit at the first angle. If \(a<0\) there is an ordinary exit at the second angle \(T(\theta)\). For this latter fact increase the real part of \(B\) from \(a\) to zero holding its angle fixed, using the smooth inverse. The real part of \(A\) increases from zero, and the endpoint at \(\Re B=0\) is reached from the common open side by increasing slightly further. These statements use the smooth extensions only to locate the endpoints. An open interval on which \(a=0\) will be called a joint arc.

We give the limiting bound for (9), including the case \(b=1\). The ordinary cost is at most \(|M_0|\). The joint cost is at most
\[
           \sum_{\text{disjoint joint pieces}}
                    \int\min(1,b)\,d\theta ,                        \tag{10}
\]
with each positive joint incidence counted once on the cover, and with local angle projections used in the integral. The pieces may be restricted to the compact support closure in use.

To verify this, cover the compact limiting set by finitely many small charts. At ordinary points use the projection onto the boundary coordinate. At positive joint points use the preceding charts. Around remaining joint points one may choose charts with either \(b\) nonreal throughout the joint part or \(\Re b<0\) there, and use both separate projections as in Part I, Section 4. Take a continuous partition of unity near the limiting set with supports compact in these charts. By compactness this suffices at all small levels. For ordinary points and the last kind of joint charts, the contribution of a branch \(\Re A=\epsilon\) is bounded by integration in \(\theta\), with the partition weight, since \(|\nabla\Re A|\,d\ell=|d\theta|\) there. Likewise use \(\psi\) for \(\Re B=\epsilon\). The local counts per projection are at most one after shrinking, giving bounded integrands on fixed intervals. Every cluster at a fixed angle must be one of the stated limits, and in these last joint charts joint clusters are possible only on angle-null sets, by the two projection tests. Ordinary exits in any chart are charged in their own boundary angle.

In a positive joint chart the **whole** local level is a single graph over \(\theta\) wherever counted. Indeed put \(A=r+i\theta\), take \(r_2(\epsilon,\theta)\) from \(\Re F(r_2+i\theta)=\epsilon\), and use
\[
                  r=\max\{\epsilon,r_2(\epsilon,\theta)\}.
\]
Both roots and the chart are available in a fixed slightly larger neighborhood by shrinking the angular interval. On the first branch the density in \(d\theta\) is one. On the second it is
\(\left|d\Im F(r_2+i\theta)/d\theta\right|\), uniformly bounded. At a joint limit the latter tends to \(b\), since the extension derivative at the limiting point is multiplication by the positive real \(b\). At a fixed joint angle \(r_2=\epsilon/b+o(\epsilon)\). Thus the limiting cost is at most \(\min(1,b)\), even at equality, since the single graph is integrated only once. Ties in levels may be dropped at the good levels as in Part I. If \(a>0\) the limit is ordinary at the first angle. If \(a<0\) it is ordinary at the second angle, and the limiting density changes to its angle measure by the increasing local second-angle parametrization of \(\Re B=0\) (the orientation follows from the complex derivative with positive real part). This parametrization need not be the map \(T\) used for the complementary choices. These bounds with the continuous partition weights follow by bounded upper convergence on each chart, using zero outside its support. Summing recombines the partition weights at each limiting incidence. This proves the claimed costs. All joint sets used here are Borel in the charts, since they are described by closures, nonvanishings and continuous derivatives. Graph projection is one-to-one on each small joint piece.

Suppose there are no joint arcs on this plane anywhere in the positive joint charts. Apply Part III to bound the sum of \(|M_0|\) and (10) by \(4\pi\). More explicitly, split the incidences into disjoint Borel pieces in the charts and take any finite selection of compact subpieces by inner regularity on projected angles. Separate their compact images on the marked closure by disjoint open neighborhoods. A compact subset of \(M_0\) has an open neighborhood \(M\subset M_0\) with the other log radius in the ordinary exits there bounded below by some \(\eta>0\), by persistence and compactness. Shrink the joint domains near the subpieces so both complementary ordinary choices are in their assigned incidence neighborhoods with other log radius smaller than \(\eta\). Use finitely many open intervals about each projected compact set, taking connected components of their union and restricting the compact set accordingly. Take the resulting restrictions of \(T\) as the types of Part III. The initial sets \(a>0\) and the final sets \(T(\{a<0\})\) are all disjoint on the two circles and avoid \(M\). Otherwise ordinary uniqueness would fail, or two restricted components of one chart would overlap at the same end despite injectivity. They also satisfy the required disjointness after pulling the final choice back within each type. The open tie sets are empty by assumption, so all three tie hypotheses of Part III hold vacuously. Its conclusion and inner regularity give the bound. This argument can be made with a fixed cutoff and then repeated for every cutoff.

By (6) of Part I and monotone convergence of the weights, absence of these arcs would imply \(\mu(\mathcal S)\le4\pi\). Hence **on a positive-measure family of planes there are joint arcs**.

### 2. From the arcs to an analytic surface

At a joint arc use \(u=R e^{i\theta}, w=R e^{i\psi}\), and write
\[
 Z=R e^{i\tau}\omega,\qquad
 \tau=(\theta+\psi)/2,\qquad
 \omega=e_1\cos\alpha+e_2\sin\alpha,\quad \alpha=(\theta-\psi)/2 .
\]
Take consistent half-angles for the marking. On the arc \(\psi'=b>0\). It cannot be that \(b=1\) everywhere on an interval. Otherwise \(\omega\) would be constant and \(U^+\) zero for an interval on the boundary of the radial exterior \(|l|>R\) at \(Z=l\omega\), marking \(l\). Reflection across the circle for the zero boundary values and holomorphic uniqueness would force vanishing on the entire radial exterior, impossible for the true field on the positive real ray. Shrink to a subarc with \(b\ne1\). Its representation \(\tau=g(\omega)\) along the great circle satisfies
\[
             \left|\frac{d\tau}{d\alpha}\right|
                     =\left|\frac{1+b}{1-b}\right|>1,\qquad
             \partial_\tau U^+=i(u U^+_u+w U^+_w)\ne0.              \tag{11}
\]

Use local analytic central projection coordinates \(\omega=\omega(x)=(x,1)/\sqrt{1+|x|^2}\), after real rotation, so that great circles become affine lines. Write \(\omega(z)\) for their holomorphic parametrization using the local square root and the bilinear square in the formula. In the variables \((\tau,z)\in\mathbb C\times\mathbb C^2\) with marking \(R e^{i\tau}\), the physical open side is exactly
\[
             -\Im\tau > L(z)=\operatorname{arsinh}|\Im\omega(z)|.     \tag{12}
\]
In fact \(\omega(z)^2=1\), so its real and imaginary parts are orthogonal with lengths \(\sqrt{1+|\Im\omega|^2}\) and \(|\Im\omega|\). Apply the minimum-distance formula of Part I. These are nonsingular local holomorphic coordinates in the ambient space.

The two fields admit smooth extensions of their jets from the closed side of (12). All derivatives have continuous limits by the flat source estimate of Part I, Section 1. The closed side is a Lipschitz epigraph, so nearby points can be joined in it by paths of length at most a fixed multiple of their distance, lifted slightly into the open side and then taken in the limit. Integrating the derivatives along these paths yields the Whitney Taylor estimates of every order (apply the fundamental theorem successively to the jets after subtracting the Taylor polynomial at the first point). The smooth Whitney extension theorem applies locally. The jets on the closed side are holomorphic jets.

By (11) the first extended equation defines a smooth complex-valued graph \(\tau=g(z)\) near any of the selected subarc points, by real implicit inversion. It is holomorphic wherever the graph lies on the strict side (12), and has complex-linear differential at true boundary points. Cover the selected points by countably many such charts, including choices of lift. Shrink subarcs as necessary. In some fixed chart a positive-measure family of affine lines has nonempty open segments of real \(x\) along which
\[
    g(x)\in\mathbb R,\qquad \mathcal U(g(x),x)=0,\qquad
                    |\partial_\ell g(x)|>|D\omega(x)\ell|,           \tag{13}
\]
where \(\ell\) is the real unit line direction and the notation for the fields in these coordinates is used. Here (11) gives the last inequality, and the correspondence between planes and lines is a smooth local diffeomorphism of parameter spaces. The families may be taken measurable. One may work in bounded line-coordinate boxes, with closed segments of rational endpoints in the line parameter, chart margins, and a positive lower bound for the strict gap. The equalities and uniform closed inequalities on each such segment are Borel by continuity and a countable dense test set.

By Fubini in line direction, line offset and position on the segment, there is a real point \(x_0\) with a positive-length set of directions \(\ell\) through it for which (13) holds on a uniform interval centered there, with uniform strict gap. Indeed at fixed direction the offset and position have ordinary area Jacobian one, and one may shrink to middle subsegments. Orient the directions with \(\partial_\ell g(x_0)<0\).

For all these directions \(g(x_0+\zeta\ell)\) is holomorphic on a uniform small **upper** half-disk in the line parameter \(\zeta\). Indeed at a real point of the interval its imaginary part is zero and the derivative in the imaginary direction has imaginary part \(\partial_\ell g<0\), by the complex-linear differential. The derivative of \(L\) along the same direction from above is \(|D\omega\,\ell|\). Taylor estimates on compact smaller charts and the uniform gap prove (12) there. Schwarz reflection for the real boundary values gives a holomorphic function on a uniform disk with uniform bound. The second field evaluated on this graph also vanishes on the half-disk, by the zero boundary values on the interval, reflection and uniqueness.

We spell out why the holomorphic lines yield a single holomorphic germ. Set
\[
        P_j(\ell)=\frac1{j!}D_{\mathbb R^2}^j g(x_0)[\ell,\ldots,\ell].
\]
These are real-variable homogeneous polynomials of degree \(j\), a priori with complex coefficients. Cauchy estimates give \(|P_j|\le C^{j+1}\) on the positive-measure direction set. They are real there and thus have real coefficients. In a smaller direction patch write \(\ell=(1,t)/\sqrt{1+t^2}\), rotating axes if necessary. Then \(P_j(1,t)\) has an exponential bound of this same kind on a bounded set of \(t\)'s of positive length. All its coefficients are bounded by \(C_1^{j+1}\) for one fixed constant. For example interpolate at \(j+1\) ordered nodes of the closure of that set, with consecutive gaps at least its measure divided by \(2(j+1)\), obtained by successive measure quantiles. For the node of index \(l\) starting at zero the absolute denominator is bounded below by
\((c_1/(j+1))^j l!(j-l)!\) with \(c_1>0\), while the coefficients of the numerator are bounded by \(C_2^{j+1}\) since the nodes are bounded. This gives the asserted exponential estimate upon summation.

Thus \(G(z)=\sum_j P_j(z-x_0)\) is holomorphic in a ball and real on the real part. On the indicated upper half-lines in complex parameters it agrees with \(g\) by Taylor expansion in \(\zeta\). In particular **both** entries vanish there on \(G\). Take a direction of accumulation in the chosen patch with the same strict gap at \(x_0\). At sufficiently small fixed \(\zeta\) in an open sector about the positive imaginary axis, (12) on \(G\) persists for directions in a complex neighborhood of this direction (in the analytic slope parametrization). This follows also from the real coefficients and the strict first derivative inequality. The one-variable identity theorem in slope and the locally invertible map \((\zeta,t)\mapsto x_0+\zeta(1,t)/\sqrt{1+t^2}\) give common vanishing on an open complex subset of the graph.

We need the common identity on its local open side near the real patch. Here is a connectivity justification. Put \(H(z)=-\Im G(z)-L(z)\). At \(x_0\) there is a real vector \(\ell_0\) with
\(-DG(x_0)\ell_0>|D\omega(x_0)\ell_0|\).
Near \(x_0\), motion along \(i\ell_0\) increases \(H\) at a rate bounded below by a positive constant. In fact the derivative of the first term keeps a strict margin over \(|D\omega(z)\ell_0|\), which bounds the absolute Lipschitz rate of the second term along this motion. Thus in a sufficiently small box the positive side is an epigraph with connected local interior (shrink the transverse radius with the height fixed so that the top is all positive). The open vanishing obtained arbitrarily close to \(x_0\) extends to that side by holomorphic uniqueness. It extends to its boundary by continuity. Also the real function on sphere directions
\[
                 h(\omega(x))=G(x)
\]
is real analytic and satisfies \(|\nabla_{S^2}h|>1\) throughout a smaller real patch. This argument does not infer interior from the measure of the real zero set alone.

### 3. Grazing a ruling

Fix a point \(\omega_0\) of this real patch. There are two distinct, nonopposite unit tangents \(v\) with \(dh(v)=1\). Take one for which \(d\) has nonzero projection on \(\operatorname{span}(\omega_0,v)\). At least one works since those two tangents span the tangent plane. Write \(\tau_0=h(\omega_0)\) and
\[
 \omega(\zeta)=\omega_0\cos\zeta+v\sin\zeta,\qquad
         D(\zeta)=h(\omega(\zeta))-\tau_0-\zeta .
\]
Here \(h\) in a complex neighborhood denotes the just obtained holomorphic germ. The real analytic germ \(D\) has \(D(0)=D'(0)=0\). For real \(\delta\) consider
\[
 Z_\delta(\zeta)=R e^{i(\tau_0+\delta+\zeta)}\omega(\zeta).
\]
This is a complex null line in a local holomorphic parameter. With planar axes \(\omega_0,v\) its two coordinates are
\[
        u=R e^{i(\tau_0+\delta+2\zeta)},\qquad
        w=R e^{i(\tau_0+\delta)} .
\]
Thus \(\Im\zeta<0\) gives an ordinary point on a ruling (L), using the fixed \(w\) edge. Its anchor is the real point with \(w\) as above and \(u=\bar w\), and its ruling direction is the complex null direction along the varying \(u\). In particular \(|R+2\lambda|=|u|>R\). Its marking is \(R e^{i(\tau_0+\delta+\zeta)}\).

If \(D\equiv0\), then for \(\delta=0\) the whole real arc lies in the joint zero set. At fixed \(w\) each field is holomorphic for \(|u|>R\) on the lifted line and continuous up to that arc. Holomorphy here follows, for example, by uniform convergence from \(|w|>R\) on compact subcharts or the flat source formula of Part I. Zero boundary values imply by one-variable reflection and identity that both fields vanish throughout the connected lifted line. This is impossible. Indeed \(d\cdot Z=\gamma u+\bar\gamma w\) with \(\gamma\ne0\). Choose \(u\) on a ray with \(\Im(\gamma u)=-|\gamma|\,|u|\). The first plane then grows as \(\exp(k|\gamma|\,|u|+O(1))\), whereas \(|r_x|=O(\sqrt{|u|+1})\) uniformly for the sources in (2) of Part I, and (3) there bounds the reciprocal by \(1/(R-|x|)\). Flatness gives only \(O(\exp(C\sqrt{|u|+1}))\) for the source integral. Both choices of signs obey that estimate.

Otherwise \(D\) has finite order \(m\ge2\). For arbitrarily small nonzero real \(\delta\), choosing its sign, \(D(\zeta)=\delta\) has a simple root with \(\Im\zeta<0\) tending to zero. Indeed write \(D=a\,\xi(\zeta)^m\), \(a\ne0\) real, with a real analytic change of variable of derivative one, and take \(\delta/a<0\) with root argument \(-\pi/m\). The resulting ordinary point lies on the analytic graph and the intersection is transverse since \(D'\ne0\). It is reached by the **same common identity from the open side**. In the coordinates of (12) it lies within the preceding box, with \(H=0\) by the formulas for \(u,w\), hence is in the closure of the graph's connected positive side.

This last intersection persists for an open set of real frames by the implicit function theorem in the line parameter. Stay within the same ambient box and keep the strict ordinary inequality, with the nearby marking. At each of these points the analytic zero graph is transverse to the ruling and both entries vanish on it from the strict side. Part II (P386 and the propagation on (387.1) in P387) therefore continues each entry through every point of that whole ordinary ruling on both lifts. To see the input side explicitly, use the coordinates \(a,b,z\) there with the ruling at \(a=z=0\). The graph is \(b=\beta(a,z)\) by transversality, and the side \(\Re a>C((\Im a)^2+|z|^2)\) in a small fixed \(b\)-disk lies strictly outside the ball in the circle sense. Its graph trace vanishes by the open identity, giving exactly the analytic zero trace required there. This contradicts the no-open-frame hypothesis.

Both possibilities have failed, completing the proof.


# Part I. Reproduced spherical argument R1776

# A joint boundary obstruction to a second physical wall from one complete plane-wave column

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\) and one attainable complete complex column. Suppose the total at the real end has a Helmholtz continuation to \(|x|>R\), smooth up to the sphere from outside, with \(R>0\). An arbitrary real center is allowed after translating the coordinates and normalizing the incident phase. The sphere need not be sound-soft. Use the holomorphic field pair \(\mathcal U=(U^+,U^-)\) issuing from the total \(U\) and its conjugate, on the two lifts of the domain of complex targets with real characteristic circle strictly outside the closed ball. See Appendix A and the proof for the definition. Throughout, squares of complex vectors and dot products used in holomorphic expressions are bilinear.

Assume there is no nonempty open set of frames \((n,v)\), with \(n,v\) real orthogonal unit vectors, such that at every frame in this set **both** fields on **both** lifts extend holomorphically through every point
\[
                 Rn+\lambda(n+iv),\qquad |R+2\lambda|>R.             \tag{1}
\]
This is a condition on the singularities of the single continued pair. It only concerns open sets in the three-dimensional space of frames.

For \((\omega,\phi)\in S^2\times \mathbb R/(2\pi\mathbb Z)\), take the one-sided limits of the two fields and their complex gradients at
\[
                              Z=R e^{i\phi}\omega ,
\]
marking the central square root by \(R e^{i\phi}\). These limits exist. Define \(J\) by the following tests at this marking.
* Both values vanish. The map \((\omega,\phi)\mapsto\mathcal U(R e^{i\phi}\omega)\) has real differential of rank one.
* For \(N=e^{i\phi}\nabla U^+(Z)\), there is a nonzero complex scalar \(c\) such that
\[
                cN=T+i a\omega,\qquad T\in T_\omega S^2
                     \text{ real},\quad a\in\mathbb R,\quad |T|>|a|.
\]
In particular this gradient is nonisotropic. These tests do not include points where both gradients vanish. The parameter pair \((-\omega,\phi+\pi)\) represents the same target with the other marking.

If there are two distinct original realizers, \(J\) must have positive two-dimensional Hausdorff measure. Consequently if \(\mathcal H^2(J)=0\), the original material is determined uniquely against every original competitor. No regularity, topology or incidence restriction in addition to the original ones is imposed on the competitors. No counting hypothesis on singular or multiple joint zeros is required. We have **not** established the smooth continuation and singularity conditions or the size condition on \(J\) for general data.

## Proof

### 1. The lifts, real directions and growth

We use the spherical representation of Appendix A. There is also a useful volume representation. Extend the scattered field smoothly inside, unchanged outside the sphere, using the exterior normal jets in a collar, and set \(g=-(\Delta+k^2)s\) for this extension. Such an extension follows by summing the jets times normal monomials divided by their factorials with cutoffs equal to one near zero, supported close enough that the \(j\)-th term has \(C^{j-1}\) norm at most \(2^{-j}\) for \(j>0\), then cutting off on the inner side. Thus \(g\) is smooth and compactly supported in the closed ball, flat at its boundary. By radiation uniqueness
\[
 U^\pm(Z)= e^{\pm ikd\cdot Z}+
     \int_{|x|\le R} g_\pm(x)\frac{\exp(\pm ik r_x)}{4\pi r_x}\,dx,
       \quad r_x^2=(Z-x)^2,\quad g_+=g,\quad g_-=\bar g .             \tag{2}
\]
The marking at \(x=0\) fixes all \(r_x\) by continuation in the real ball. The two lifts are connected to the real end. Indeed for any point write
\[
 Z=e^{i\phi}(a\omega+i b\eta),\quad
    \omega,\eta\text{ real orthogonal unit},\quad a\ge b\ge0,
                      \qquad r_0=e^{i\phi}\sqrt{a^2-b^2}.
\]
Here \(Z^2\ne0\) by avoidance at the center, so \(a>b\), by taking out the phase of the marked root. The minimum distance of its real characteristic circle from zero is \(a-b\). To check, for \(Z=P+iV\) the squared minimum is
\[
              |P|^2+|V|^2-2|P\times V|=(a-b)^2
\]
including the real case. Thus \(a-b>R\), and decreasing \(b\) to zero and then moving the phase to zero gives a path on the specified lift to the physical real end. The volume and surface formulas agree on both lifts by identity. All the same assertions hold locally in complex dimension three before taking plane sections.

At contact with \(a-b=R\), all derivatives in (2) have continuous limits. Indeed for \(x\) in the ball
\[
       |(Z-x)^2|\ \ge\ \operatorname{dist}(x,\mathcal C_Z)^2
                   \ \ge\ (R-|x|)^2                                 \tag{3}
\]
where \(\mathcal C_Z\) is the circle. The squared modulus in the first comparison is the product of \(l^2+(s-|V|)^2\) and \(l^2+(s+|V|)^2\) for the longitudinal coordinate \(l\) of \(x-P\) along \(V\) and perpendicular length \(s\). The lower bound, flatness and dominated convergence give the assertion on bounded sets, since the root for each interior source has its unique limit obtained along the segment from zero. In particular the marked traces on the rotated sphere are smooth in their real parameters, by taking \(R+\epsilon\) in place of \(R\) and using the uniform derivative limits. Smoothness in any closed local product of half-planes used below follows the same way. Derivatives on the boundary refer to these limits.

There is no point of the real sphere through which the exterior continuation has a local real analytic Helmholtz extension. Otherwise one can choose the extension of \(s\) to agree with that solution near a smaller sphere patch, by a smooth cutoff. The support of \(g\) then misses a neighborhood of this patch. At every point of (1) anchored on the smaller patch the characteristic circle touches the ball only at its anchor by Appendix A. Consequently (2) is holomorphic near each such target on both lifts: the squared distances on the compact support are uniformly nonzero locally and the limiting roots are the marked ones by continuation from the adjacent side. This would give a forbidden open set of frames.

Every realizer therefore contains the open ball. Otherwise smooth regular openness gives a point of the ball outside the closed realizer. Join it to infinity in the connected own fluid. The last meeting with the sphere is then in this fluid, whose field agrees on the exterior side there with the ball continuation by Rellich and continuation from the end, contradicting nonextension. For this argument use a path eventually outside a fixed large ball. Hence each realizer's entire fluid lies outside the closed ball, and the same continued field equals its total there and up to its boundary. This uses no joint exterior assumption.

Choose any oriented real plane \(E\) through zero with orthonormal basis \(e_1,e_2\), with \(d\) having nonzero projection on \(E\), and use independent coordinates
\[
    u=Z_1+i Z_2,\qquad w=Z_1-i Z_2,\qquad
    Z=\tfrac12(u+w)e_1+\tfrac1{2i}(u-w)e_2.
\]
Here \(Z^2=uw\) and \(a-b=\min(|u|,|w|)\), by the cross product formula. The domain of the slice is \(|u|,|w|>R\) with the two determinations of \(\sqrt{uw}\). On this slice
\[
          d\cdot Z=\gamma u+\bar\gamma w,\qquad
           \gamma=(d\cdot e_1-i d\cdot e_2)/2\ne0 .
\]
For simultaneous zeros escaping to infinity on either lift let \(M=\max(|u|,|w|), m=\min(|u|,|w|)\). Then \(m/M\to0\). Otherwise on a subsequence with \(m\ge c M\) we have \(r_x=r_0+O(1)\) over the ball, \(|r_0|\ge c' M\), by expanding the root. The product of the two layer bounds is \(O(M^{-2})\) since the imaginary exponents at the center cancel, contradicting the unit product of the plane moduli. In the remaining regime \(|r_x|=O(\sqrt{mM+M})=o(M)\). Estimates (2)–(3) give \(|\Im(d\cdot Z)|=o(M)\) by using the growing plane sign. Thus the imaginary part of the larger coordinate multiplied by its own coefficient \(\gamma\) or \(\bar\gamma\) is \(o(M)\), and
\[
          \Re\big((\gamma u)^2+(\bar\gamma w)^2\big)
                            =|\gamma|^2 M^2+o(M^2).                    \tag{4}
\]
All fixed-order derivatives of (2) on this zero set have at most exponential growth in \(M\), by (3) and flatness. This estimate applies even when one coordinate approaches its edge extremely fast.


### 2. Multiplicity at an ordinary contact

We need the following consequence of Appendix A. At each frame in (1) there is at most one marked point in that range which is a limiting **ambient** common graph, simple in the ruling parameter for \(U^+\), with \(\nabla U^+\cdot\nabla U^+\ne0\) there. Here the common graph is required on the interior side. We give the proof to include the issue of signs.

For a given such graph the simple root and the graph at the ordinary face persist for nearby frames. The field pair is smooth up to this face by (2)–(3), or by Appendix A. The one-sided graph meets the face transversely since the differential of clearance is \(\Re((n+iv)\cdot dZ)\), annihilating the ruling, whereas that ruling derivative of \(U^+\) is nonzero. A smooth extension and the implicit function theorem give a connected smaller side of the first graph. Vanishing of the second component on any interior open part then gives the common identity on the whole side by analytic uniqueness. These same arguments show that if points of true ambient common graphs approach such a simple limiting point from the interior, the limiting graph has precisely this property.

Suppose two distinct parameter values occur. In a small open frame chart they stay distinct. The two ruling derivative vectors must be proportional throughout that chart by Appendix A and the no-open-set hypothesis. We recall the differential argument ruling this out. Write \(w_0=n+iv\), \(u_0=n\times v\), \(y=Rn\), \(P_i=y+\lambda_i w_0\), \(L_i=\ker d U_i^+(P_i)\), for the two marked graphs. The ratio \(\psi_i\) of the second derivative to the first is the restriction to the contact of a holomorphic ratio on the corresponding graph, smooth to its one-sided boundary. Indeed locally use a fixed ambient derivative nonzero on the first entry, since the differentials there are proportional. Its differential on \(L_i\) is complex linear up to the boundary. The maps \(P_i\) have real rank three: on real variations,
\[
             w_0\cdot dP_i=i v\cdot dy,\qquad
 u_0\cdot dP_i=(1+\lambda_i/R)t+i\lambda_i\theta
       \quad\text{if }dy=t u_0,\ u_0\cdot dv=\theta .
\]
The last expression is a real-linear isomorphism to \(\mathbb C\) by \(\Re(1/\lambda_i)+1/R>0\). The coordinates \(w_0\cdot V,u_0\cdot V\) are independent on \(L_i\), since their common ambient kernel is the ruling. After complexifying the real variations of both maps together, their image is exactly
\[
                 (V_1,V_2)\in L_1\times L_2,\qquad
                          w_0\cdot V_1=w_0\cdot V_2 .
\]
In fact the determinant of the two rows acting on \(t,\theta\) is \(i(\lambda_2-\lambda_1)\). Differentiating the common ratio \(\psi_1=\psi_2\) and taking \(V_2=0\) gives that the first ratio differential annihilates \(L_1\cap w_0^\perp\). Thus on the frame chart both the fiber rotation \(X\) sending \(v\) toward \(u_0\) and a smooth lift \(Y_0\) of \(dy=u_0\) at fixed angle kill \(\psi_1\). Their bracket also kills it, and projects onto \(-v\). These three fields span, so the ratio is constant \(c\) on a smaller chart.

The image of this chart is open in the smooth real three-dimensional boundary of the first complex graph by the rank computation. The ratio on the graph must then be constant inside as well. For example in local holomorphic graph coordinates extend the difference from the constant by zero across the smooth face; there is no distributional \(\bar\partial\) boundary term by its zero trace, hence the extension is holomorphic. Now \(U^- -c U^+\) has zero Cauchy data on an interior noncharacteristic graph patch, so vanishes there as an ambient germ by solving the analytic equation recursively in a transverse variable. Continuing on the connected lift contradicts the independent plane terms at the real end, where the two scattered fields tend to zero.

If two different markings occur at the same parameter, the graph continuations on a smaller frame chart must stay at equal parameters by the preceding argument. At these endpoints the average of the opposite-lift pairs vanishes. This average \(\mathcal P\) is entire: (2) gives the planes plus integrals against \(\pm i\sin(k\sqrt Q)/(4\pi\sqrt Q)\). By the elementary spherical integral for the sinc function they are planes plus spherical Fourier transforms of smooth densities. Since the averages vanish on the open boundary patch of the first graph, they vanish on its interior by the same zero-extension argument. But the entire pair cannot have a common complex hypersurface. Indeed project its simultaneous zeros onto the complex two-plane perpendicular to \(d\). When the imaginary part of the projection is bounded and the imaginary longitudinal part becomes unbounded, divide the growing component by its plane modulus. For the spherical integral the resulting integrand is bounded and tends to zero except at a single pole, uniformly in the real part in this estimate. With the whole imaginary part bounded both spherical integrals tend to zero at real infinity, uniformly by compactness of the bounded imaginary shifts and decay for smooth spherical densities (or integrate over latitudes after rotation). Thus the whole preimage of any bounded set of imaginary transverse parts is bounded. The projection on the simultaneous zero set is proper and has finite fibers by one-variable isolation and the growing-plane bound. A two-dimensional irreducible analytic component would project onto the entire complex two-plane: a finite holomorphic map has analytic image of the same dimension, by the proper mapping and dimension theorems, or locally by Weierstrass preparation in the longitudinal variable. This contradicts boundedness over the whole real transverse plane. This proves the assertion including the markings.

### 3. A weight excluding all critical limits

Take the indicated plane \(E\). In its open two-sheeted domain retain just the points with the following properties:
\[
 \begin{gathered}
 U^+=U^-=0,\qquad
     D=U^+_u U^+_w(\nabla U^+\cdot\nabla U^+)\ne0,\\
           U^-\text{ vanishes on the local ambient graph }U^+=0.
 \end{gathered}                                                       \tag{5}
\]
The gradient in \(D\) is in the full ambient space. This set \(\mathcal S\) is a smooth complex curve, possibly disconnected, open and closed relative to the smooth sliced first-zero set with \(D\ne0\). In fact the graph is simple, and the ambient identity propagates in a connected implicit neighborhood. Both projections \(u,w\) are local coordinates. No part of the argument counts isolated coincidences of scalar zeros on the slice.

Put
\[
       f=\min(f_1,f_2),\qquad f_1=\log(|u|/R),\qquad f_2=\log(|w|/R),
                    \qquad \mu=-\Delta f\ \text{ on }\mathcal S.
\]
The Laplacian times area on a Riemann surface is meant in conformal parameters. The measure \(\mu\) is positive since \(f\) is a minimum of harmonic functions, with density \(|\nabla(f_1-f_2)|\) along regular equal-value arcs, by the jump formula. Define
\[
 G=c_0 D \exp\big(-(\gamma u)^2-(\bar\gamma w)^2\big),\qquad
                 \chi_N=\max(0,1+N^{-1}\log|G|).
\]
For small fixed \(c_0>0\), \(|G|\le1\) on \(\mathcal S\) by (3)–(4). These subharmonic weights increase to one. For each fixed \(N\), the closure of their support in the closed slice is compact and \(D\) is bounded away from zero there, since \(|G|\ge e^{-N}\) on it. For \(f\ge t>0\) this support is compact **in** \(\mathcal S\) by the relative closedness in (5). Critical ends, no matter their multiplicity, are thus removed before passage to the edges.

For almost every small \(t>0\), Green's identity gives
\[
     \int_{\{f>t\}}\chi_N\,d\mu
          \ \le\ \int_{\{f=t\}}\chi_N|\nabla f|\,ds.                 \tag{6}
\]
For detail, apply the distributional Laplacian to \((f-t)_+\); on the strictly larger side it is \(-\mu\) and the boundary term is the positive derivative jump on the level. Test against \(\chi_N\) using a compact auxiliary cutoff identically one on the relevant support, and use \(\int(f-t)_+\Delta\chi_N\ge0\). One may approximate the maximum defining \(\chi_N\) by smooth convex nondecreasing functions of \(1+N^{-1}\log|G|\) zero below a small positive threshold, converging uniformly to the positive part. The formula for the level follows by integration on the pieces where \(f=f_i\). The level sets of each \(f_i\) are smooth; ties where the two arcs meet can be omitted for almost every \(t\). Indeed on a component where \(f_1=f_2\) identically one uses just one harmonic function, and elsewhere the equality set is locally a union of real analytic arcs and isolated critical points of a nonzero harmonic difference. Exclude critical values of the restrictions along these arcs and all constant arc values using countably many charts. Transverse arc intersections have zero length and the bounded gradients give no point terms. This also gives (6) by ordinary piecewise Green integration.

On \(f_1=t,\ f_2\ge t\) the measure \(|\nabla f_1|ds\) is just \(|d\arg u|\) by conformality. The analogous statement holds on the other part of the level. Counting both pieces gives an upper bound even in the identically tied case. It suffices to show that for almost every plane the limsup of each resulting integral is at most \(2\pi\).


### 4. Ordinary and joint exits

Fix \(N\), and count in the closure of the weight support. For \(u=R e^{t+i\theta}\) count points with \(|w|\ge |u|\) on \(\mathcal S\) in this support. The count is uniformly bounded for small \(t\). In fact in any small closed product chart of \(\log u,\log w\) at a possible limiting zero, with marking fixed, \(\partial_{\log w}U^+\ne0\) there by the support property. This derivative is uniformly close to a nonzero constant on a sufficiently small chart by (3). Integration along a segment in the second log variable at fixed first gives injectivity on the chart, including at the corner by continuity. Finitely many such charts suffice by compactness. The weighted integral over \(\theta\) is bounded above by the integral of this count, which is measurable by local projections on the smooth curve.

For fixed \(\theta\), each cluster point over \(u=R e^{i\theta}\) with \(|w|>R\) is an ordinary point of (1), with the anchor direction \(n_\theta=\cos\theta\,e_1+\sin\theta\,e_2\), tangent \(v_\theta=-\sin\theta\,e_1+\cos\theta\,e_2\) and parameter \(\lambda=(w e^{i\theta}-R)/2\). The nonzero \(w\) derivative is simplicity along this ruling. The limiting ambient graph is common by Section 2. Thus **at most one** such point occurs, counting both lifts, and local injectivity permits at most one inverse point approaching it over each given \(u\).

Consider a cluster point with \(|u|=|w|=R\). Write \(u=R e^{i\theta},\ w=R e^{i\psi}\) at this point. Put
\[
                         \zeta=-\frac{u U^+_u}{w U^+_w}.
\]
Increments \(\delta_1,\delta_2\) in the two log variables to any neighboring zero on this chart satisfy
\[
                      \delta_2=\zeta\,\delta_1+o(|\delta_1|).         \tag{7}
\]
Indeed the first-order Taylor expansion is uniform on the closed product of half-boxes by the continuous derivatives and convexity in log coordinates, and the second coefficient is nonzero. First bound \(|\delta_2|\le C|\delta_1|\), then obtain (7). Along the approach with fixed \(\theta\), \(\delta_1=t,\ \Re\delta_2\ge t\), so \(\Re\zeta\ge1\). Moreover for all but a null set of projected angles of joint limits, \(\zeta\) is real. To see this take countably many injective charts as above. At a joint zero that is an accumulation point of other joint zeros in a chart, both increments in (7) can be taken purely imaginary and the first is nonzero by injectivity. The remaining isolated points are countable. This argument needs no open arc of joint zeros.

We show that the joint points still possible have a null set of projected angles on almost every plane if \(\mathcal H^2(J)=0\). In the marking of the statement, the joint coordinates are
\[
         \theta=\phi+\alpha,\qquad \psi=\phi-\alpha,\qquad
                  \omega=\cos\alpha\,e_1+\sin\alpha\,e_2.
\]
Indeed take the phase of \(\sqrt{uw}\) for \(\phi\); both possible markings are respected. In the three real parameters \((\omega,\phi)\), zeros at which the real derivative of the pair has rank at least two lie locally on smooth submanifolds of dimension at most one by the implicit function theorem applied to two real components or linear combinations. Their union has \(\mathcal H^2\) measure zero. Rank zero would give \(\nabla U^+=0\) since the two angular tangent directions together with \(i\omega\) span complex three-space over \(\mathbb C\), contrary to (5).

At rank one, the image of the differential of \(U^+\) on these real parameters lies in a real line, and is nonzero. Multiplying by \(c\ne0\) to make that line real gives \(cN=T+i a\omega\) with \(T\) real and tangential and \(a\) real. Let \(b_0=T\cdot v_\alpha\). Since \(u\partial_u\) and \(w\partial_w\) at the joint point have ambient vectors \(R e^{i\phi}(\omega-i v_\alpha)/2\) and \(R e^{i\phi}(\omega+i v_\alpha)/2\), respectively, we get
\[
                      \zeta=\frac{b_0-a}{b_0+a}.
\]
The denominator is nonzero. The condition \(\zeta\ge1\) implies \(|b_0|\ge |a|\). Hence \(|T|\ge|a|\), and equality is forbidden by nonisotropy in (5), which persists on the weight support. These points therefore belong to \(J\).

For clarity, any subset of \((\omega,\phi)\) of \(\mathcal H^2\) measure zero contributes only a null set of \(\theta\) for almost every plane. Adjoin the circle of oriented planes containing \(\omega\). In local smooth coordinates the product of the original set with a bounded interval has \(\mathcal H^3\) measure zero (cover by balls of small radii and split the interval into pieces of the corresponding lengths). Its smooth image in the plane-and-angle coordinates \((E,\theta)\) has three-dimensional measure zero on countably many relatively compact charts. Use smooth local choices of \(e_1,e_2\) on the plane space and Fubini. The conclusion is unchanged for the other edge, by reversing the second basis vector and interchanging \(u,w\). The sets can be taken measurable, or covered by measurable null sets.

It follows that on almost every plane and for almost every \(\theta\) there is no joint cluster and the upper limiting count is at most one. Use compactness and the local injectivity at the unique possible ordinary limit for this last inference. The uniform finite bound for each fixed \(N\) allows dominated upper convergence along any sequence of levels tending to zero. Thus each edge costs at most \(2\pi\) in the limsup in (6). Taking regular levels down to zero and then the integer \(N\) to infinity gives
\[
                              \mu(\mathcal S)\le4\pi                 \tag{8}
\]
on almost every plane. In particular no contribution from arbitrary-order critical limits was discarded by requiring a finite bound on their unweighted multiplicities.

### 5. Real wall cost and the contradiction

Consider two distinct original walls. They cannot be tangent at a meeting point. Both lie in the closed real exterior of the ball where \(U\) is smooth up to its boundary, and both have zero trace. Take a smooth extension for Taylor calculations. By the finite-order lemma in Appendix B a nontrivial real quadrature of the total has finite first nonzero degree at the point, with leading homogeneous harmonic polynomial \(P\) vanishing on the tangent plane. Flatten the first graph by subtracting its height in orthonormal tangent coordinates \((x',s)\). The extended quadrature is \(s W(x',s)\) for smooth \(W\) and \(\partial_sP(x',0)\not\equiv0\) by harmonic Cauchy uniqueness. For a second tangent graph \(s=h(x')=O(|x'|^2)\), \(W(x',h(x'))\) has that nonzero leading polynomial. Yet it vanishes on each open set where \(h\ne0\). If such points accumulate at the contact, all derivatives of this smooth function vanish at the contact by continuity, impossible. Hence tangent meetings force local equality. The set of tangent meetings is both closed and open on the first wall, and both walls are compact connected embedded surfaces, so any such meeting would give the same wall and bounded material. This proves the assertion.

Each wall contains the sphere's open ball on its material side, so every meeting with the sphere is tangent to the sphere. Its set of contact directions is closed with empty interior: an open sphere patch of the wall would have zero Dirichlet trace and yield analytic continuation by analytic boundary regularity for the Helmholtz equation on the analytic sphere. Equivalently one can use local analytic Dirichlet regularity in a flattened sphere chart. The two contact sets are disjoint by the preceding tangency argument. Their complement contains a nonempty open spherical patch.

The real conormal of either wall is nonzero almost everywhere in area. Otherwise at a density point of its zero set all tangential derivatives of each component vanish, since a first nonzero homogeneous Taylor term would be nonzero in a cone of positive density. The zero Dirichlet trace and the equation solved successively for higher normal jets then give infinite order, contradicting Appendix B. The two walls meet transversely if at all, and those meetings have zero area. For almost every plane through zero both wall sections are transverse smooth closed curves (finite unions are allowed), with only a length-null subset from the conormal zeros and wall meetings. In detail the incidence set \((x,m_0)\) of a wall point and a unit plane normal with \(m_0\cdot x=0\) is a smooth circle bundle since \(|x|\ge R\); apply Sard to its projection to \(m_0\) and the coarea formula for the null subsets. Thus the plane can be chosen satisfying these assertions, (8), the nonzero projection of \(d\), and meeting the open patch of missed contact directions in an open arc. The last condition holds in an open set of planes.

On each section, off the sphere contacts and the discarded length-null sets, the projected gradient of \(U^+\) on the real plane is a complex nonzero multiple of a real nonzero normal to the section. Its full gradient has nonzero bilinear square. Thus both \(U^+_u,U^+_w\ne0\). A real quadrature with nonzero derivative gives analyticity of the local zero surface by the implicit function theorem and the actual zero trace, and the real identity extends to an ambient common holomorphic graph. Therefore these arcs on the physical lift lie in \(\mathcal S\). In the local coordinate \(u\), the holomorphic graph \(w=w(u)\) takes the value \(\bar u\) along the real arc. The differential of \(u\mapsto\overline{w(u)}\) is reflection across the arc tangent, since it is conformal with reversed orientation and fixes the arc. Hence with \(g(u)=\log(|u|/R)\), and \(\nu\) the outward section normal, the two normal derivatives of \(f_1,f_2\) are \(\partial_\nu g,-\partial_\nu g\). These arcs cost at least \(2|\partial_\nu g|\,ds\) by the regular density of \(\mu\) wherever this is nonzero.

For the full section of each bounded material the signed integral of \(\partial_\nu g\) is \(2\pi\), by the divergence theorem excluding a disk about zero; any extra curves cost no negative net flux beyond this signed formula. On the contact set with the sphere the section normal is outward radial, so the signed portion there is just the angular length \(a_i\) of that contact set on the circle. This length formula applies to closed contact subsets by arclength on the common circle. Thus the two walls together, without double counting any positive-length arc, give
\[
             \mu(\mathcal S)\ \ge\ 2(2\pi-a_1)+2(2\pi-a_2)>4\pi .
\]
Indeed the contact subsets are disjoint and miss an open arc. This contradicts (8) and proves the result.


## Appendix B. Finite boundary order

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

## Appendix A. The ordinary ruling theorem and proof, with independent notation

# Two independent contact roots anywhere outside the focal disk of a smooth spherical core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0,d\in S^2\) and one attainable full complex column. Suppose the total at the real end has a Helmholtz continuation to \(|x|>R\), for some \(R>0\), smooth up to the sphere from outside. An arbitrary center can be used after translating the coordinates and adjusting the constant phase. There is **no** Dirichlet assumption on this auxiliary sphere. Denote this field and its reflected conjugate together by \(Y=(U,\bar U)^t\) on real points.

For \(Z=P+iV\), its real characteristic circle is the circle of center \(P\), radius \(|V|\) in the plane normal to \(V\), a singleton if \(V=0\). Use the continuation on the domain where this circle misses the closed ball and is outside it, with either consistent lift defined below. Fix any \(y=R n,\ |n|=1\), and any real unit \(v\perp n\). On the ruling
\[
                Z=y+\lambda(n+iv)
\]
take any two finite marked parameters satisfying
\[
                |R+2\lambda_i|>R,
                 \qquad\text{equivalently}\qquad
                \Re(1/\lambda_i)>-1/R .                              \tag{1}
\]
Suppose at each point the corresponding pair has a common zero on its one-sided limits, with a simple regular common graph on the adjacent open side. That is, a scalar component simple in the ruling parameter defines there a hypersurface of zeros of both entries, reaching the given root. Require the two vectors of derivatives in \(\lambda\) to be linearly independent over \(\mathbb C\). The lifts may be chosen separately at the two contacts.

Then **both entries extend holomorphically through every point of this ruling satisfying (1), on both lifts**. In particular at a ruling with even one nonextendible ordinary point, two such common graphs must have proportional derivative vectors. The result uses neither an additional illumination nor a restriction on the topology of a realizer. It is a conditional analytic continuation criterion. Points with equality in (1) are excluded.

The proof includes an analytic multiplier estimate on supported harmonic exponential integrals. It allows us to move two contacts into one supporting half-plane even if their original ruling parameters have negative real parts. At the end we include the supporting-plane Fourier estimates used in the proof, independently of any archived verdict.

## Proof

### 1. Spherical representation and the change of coordinates

The scattered field has a representation by one smooth outgoing single layer on the sphere and finitely many outgoing multipoles based at zero. For the conjugate use the conjugate densities and incoming kernels. Here is a construction. In the smooth spherical harmonic trace of the scattered field remove the finitely many degrees \(l\) with \(j_l(kR)=0\) by subtracting the corresponding radiating multipoles with radial factors \(h_l^{(1)}(k|x|)/h_l^{(1)}(kR)\), with \(j_l\) the regular spherical Bessel function. Finiteness follows from the fixed-argument series \(j_l(t)=t^l/(2l+1)!!\,(1+O(1/l))\) for \(t\) in a fixed bounded positive range; the Hankel denominator is nonzero by the Wronskian. The remaining trace admits a smooth interior Helmholtz extension by the Dirichlet Fredholm alternative: its pairing with every normal derivative of a Dirichlet eigenfunction vanishes by separation of variables in the ball. Equivalently use the factors \(j_l(kr)/j_l(kR)\) for the remaining harmonics. The continuous glued field has only the single surface source from the jump of its normal derivative. The single layer formula follows by whole-space radiation uniqueness. Choose the density sign so we write plane and multipoles **minus** the layer with kernel \(\exp(\pm ik\sqrt Q)/(4\pi\sqrt Q)\), \(Q=(Z-x)^2\), using bilinear squares.

When the real circle is outside the closed ball, \(Q\ne0\) for every source in the ball. The two simultaneous choices of roots are specified by the sign of \(\sqrt{Z^2}\) at the center and continuation within the contractible ball. They are locally holomorphic in \(Z\); the multipoles, obtained by source derivatives of the fundamental solution or the finite Hankel formula, have the same marking. This defines the two lifts. Changing the lift negates the cosine part of the kernel. The sine divided by \(\sqrt Q\) is entire in \(Q\). All multipoles are holomorphic locally where \(Z^2\ne0\).

For a ruling point as in the statement parametrize circle displacements from \(y\) by \(p\). They satisfy
\[
          n\cdot p=\tfrac12\Re(1/\lambda)|p|^2,\qquad
          |y+p|^2-R^2=(1+R\Re(1/\lambda))|p|^2 .
\]
Indeed \(P-y\) lies in \(V^\perp\), \(p\cdot(P-y)=|p|^2/2\), and the projection of \(n\) into that plane is \(\Re(1/\lambda)(P-y)\). Thus (1) gives just one contact with strictly positive second variation. Also \(Z^2=R(R+2\lambda)\ne0\). The adjacent open side has smooth defining function given by the minimum real exterior signed distance over the circle, by the nondegenerate minimum and separation elsewhere. Its differential at contact is \(\Re((n+iv)\cdot dZ)\). This follows by differentiating \((Z-y_{\rm touch})^2=0\) with the minimizing circle point varying. In particular the ruling directions are complex tangential there.

Fix also a third parameter obeying (1), the proposed continuation point. In coordinates relative to \(y\) write the old position as \(x\), and use new relative coordinates \(Z'\) via
\[
 Z'=\frac{x-\tau x^2 n}{1-2\tau n\cdot x+\tau^2 x^2},\qquad
 x=\frac{Z'+\tau (Z')^2 n}{s(Z')},\qquad
 s(Z')=1+2\tau n\cdot Z'+\tau^2(Z')^2 .
\]
Choose \(-1/(2R)<\tau<0\) sufficiently close to the left endpoint that \(\Re(1/\lambda_i)>2\tau\) at all three parameters. The real ball is mapped smoothly to the ball tangent at zero with center \(-R' n\) and radius \(R'=R/(1+2R\tau)\), by substituting in \(2R n\cdot x+x^2\le0\). The parameters change to \(\lambda_i'=\lambda_i/(1-2\tau\lambda_i)\) with positive real parts. The identity
\[
                (x_1-x_2)^2=\frac{(Z'_1-Z'_2)^2}{s(Z'_1)s(Z'_2)}
\]
shows that the open sides correspond locally since \(s\ne0\) at these points, including on the source ball. A zero quadratic distance to the closed real ball is exactly a circle intersection with that ball. The center choices therefore correspond to the two local determinations.

From now on omit primes in the transformed chart and use \(X,T\) along \(n\) and the real tangent plane. Multiply the pair by the local common factor \(s(Z)^{-1/2}\), with either determination fixed locally. On each of the three patches, the result equals a holomorphic vector plus a fixed sign times the vector
\[
 -\int_{\Gamma}\frac{\cos\sqrt{k^2 (Z-Y)^2/(s(Z)s(Y))}}
                         {4\pi\sqrt{(Z-Y)^2}}\ q(Y)\,dS_Y,              \tag{2}
\]
where \(\Gamma\) is the transformed sphere and \(q\) is the original vector density pulled back times \(s(Y)^{-3/2}\). Indeed the surface Jacobian is \(s(Y)^{-2}\). The transformed root in (2) is the supporting-side determination specified below and the relative sign is constant over the whole source sphere by connectedness. This argument also treats both lifts. Multiply each pair separately by its corresponding sign so that its layer is exactly (2). Signs and Kelvin factors are common to both entries, so zero graphs and independence are preserved, including the nonzero derivative from the change of parameter.

Let \(u=n\times v\), and use \(a=X+i v\cdot T,\ b=X-i v\cdot T,\ z=u\cdot T\). The positions now considered have \(a=z=0,\ \Re b>0\). For \(\Re a,\Re b>0,\ z\) real the source square root is the supporting-side one, continued from the positive square root in the real exterior. Indeed \(A=a-a_Y\), \(B'=b-b_Y\) have positive real parts and
\[
         \sqrt{(Z-Y)^2}=\sqrt{B'}\,\sqrt{A+(z-z_Y)^2/B'}
\]
with right half-plane roots. One-sided smoothness also on the full nearby ordinary boundary follows by integration by parts: the derivative of \((Z-Y)^2\) in a real source coordinate along \(v\) at contact is \(-i b\), with nonzero imaginary part. Transfer differentiations of the scalar radical kernel to this coordinate by dividing by its nonzero derivative, with the other analytic factors differentiated in the usual way. Use a local cutoff. After any fixed number of differentiations the remaining singularity is bounded by a constant times \(|\Im (Z-Y)^2|^{-1/2}\), uniformly integrable by that same source coordinate change. Away from its zero slice passage to the limit is continuous, and the remainder of the sphere is separated. This gives the asserted smooth jets on smooth boundary charts.

Use one constant invertible component basis making the first component simple at both roots, and write \(Y_i\) for the respective signed transformed pairs in this basis (the subscript \(i\) now labels the patch). Let \(\gamma_i\) be small fixed positive circles in the right \(b\)-half-plane about these roots. For \(a=it,\ z\) real near zero and for \(v\) on a small interval about its initial direction we have
\[
            \frac{1}{2\pi i}\int_{\gamma_i} Y_{i,2}/Y_{i,1}\,db=0.     \tag{3}
\]
To see this, the simple graph on the open side is parametrized locally by \(a,z\); the defining differential of the contact face on it is a nonzero multiple of \(d\Re a\) at the base (or directly use the transformed ball). Hence it has a connected one-sided neighborhood by the smooth implicit function theorem on extensions of the smooth jets. The common identity propagates on that side by analytic uniqueness. For nearby frames and \(\Re a>0,\ z\) real the unique simple first zero inside the circle is on the same graph, since the entire parameter box there is on the supporting side and the graphs are locally unique. Equivalently first continue on a small interior box and then throughout the adjacent connected parameter patch. The boundary limit gives (3); denominators on the circles stay uniformly separated from zero. No equation for the pair off these two charts has been assumed.


### 2. Analytic multipliers from derivatives of a single spectrum

At the fixed support write \(Y=(X,T)\) and
\[
 E_p(Y)=e^{r X+i p\cdot T},\quad r=|p|,\qquad
 C_A(p)=\int_\Gamma E_p(Y) A(Y) q(Y)\,dS_Y,\quad C=C_1.               \tag{4}
\]
In this proof \(A\) ranges over functions bounded by one and holomorphic on a fixed complex neighborhood of the sphere, which can be decreased a fixed amount. The norm and constants can absorb any fixed change of field basis. We claim that for \(r\) sufficiently large and any fixed sufficiently small \(\delta>0\), \(N=\lfloor\delta r\rfloor\), there are coefficients with
\[
 C_A(p)=\sum_{|\gamma|\le N} c_\gamma(p,A)\partial_p^\gamma C(p)
                       +O(e^{-c_\delta r}),\qquad
 |c_\gamma|\le C_0^{|\gamma|+1} .                                    \tag{5}
\]
The constants except the exponential rate can be taken uniform as \(\delta\) decreases. This assertion is independent of the zero equations. We prove it since an absolute estimate of a differently weighted source integral need not transfer a directional exponential bound.

Let \(v=p/r\), \(\mathcal D=\partial_X+i v\cdot\partial_T\). The analytic wall has graph \(X=f(T)=O(T^2)\) at the support. In variables \(H=T-i v X,\ S=X-F(H)\), its equation is \(S=0\) by analytic inversion and \(\mathcal D=\partial_S\). Construct holomorphic amplitudes \(b_j\), \(j\ge0\), by
\[
            2\mathcal D b_j=-\Delta b_{j-1},\quad b_{-1}=0,\qquad
            b_0|_\Gamma=A,\quad b_j|_\Gamma=0\ (j>0).                \tag{6}
\]
Here and below the conditions on the graph are local. On a uniform small polydisk \(\|b_j\|\le C_1^{j+1}j!\). In detail use coefficientwise majorants in \(w=S+H_1+H_2\); the Laplacian in these coordinates has order two and coefficients majorized by \(K/(1-cw)\) for fixed large \(c,K\). The initial function is majorized by \(K/(1-cw)\). Induct with \(K D^j j!(1-cw)^{-1-2j}\). At the step to \(j\), two derivatives cost \(O(j^2)\) and add two to the exponent; the coefficient adds one, and the primitive in \(S\) removes one and costs \(O(1/j)\). Lower derivative orders fit the same bound. Enlarge \(D\) and shrink the polydisk, uniformly in \(v,A\); the analytic changes at the origin have uniformly bounded inverses on small polydisks. Thus in the original \(X,T\) coordinates the absolute sums of homogeneous coefficients of degree \(l\) are bounded by \(C_2^{j+l+1}j!\). Write \(b_j(0,T)=\sum_\gamma b_{j\gamma}(iT)^\gamma\), at the **plane** \(X=0\).

Set \(H_\gamma=E_p^{-1}\partial_p^\gamma E_p\). For \(a_0=|\gamma|\), this is a polynomial in \(r^{-1}\) with coefficient of \(r^{-h}\) homogeneous in \(Y\) of degree \(a_0-h\), \(0\le h\le a_0\), of absolute coefficient sum at most
\[
                C_3^{a_0+1} a_0!/(a_0-h)! .
\]
Indeed take the coefficient of \(\xi^\gamma\) times \(\gamma!\) in
\(\exp((|p+\xi|-r)X+i\xi\cdot T)\), using the holomorphic square root near \(p\). Scale \(\xi=r\eta\) and take the term of exponential order \(a_0-h\), using Cauchy on a fixed small \(\eta\)-polydisk. At \(X=0\) the polynomial is just \((iT)^\gamma\). Since each \(\partial_p^\gamma E_p\) is harmonic in \(Y\), its amplitude coefficients satisfy the recurrence in (6) with the corresponding plane data, by equating powers of \(r^{-1}\) at fixed \(v\).

Form the polynomial
\[
       \sum_{j+|\gamma|\le N} r^{-j} b_{j\gamma} H_\gamma
                          =\sum_{a=0}^N r^{-a} P_a(Y).
\]
Each \(P_a\) has degree at most \(N-a\). These coefficients obey the same recurrence and have plane values equal to the truncations of \(b_a(0,T)\) through that degree. In fact \(P_a\) equals the Taylor polynomial of \(b_a\) through degree \(N-a\). Induct in \(a\): for \(a=0\) use the constant transport equation, and at each next step the Laplacian lowers the previous available order by two and the transport primitive from the plane restores one. Uniqueness of the polynomial with those plane data and that \(\mathcal D\)-derivative follows from transversality to the plane.

On a small fixed patch of \(\Gamma\) the sum of the errors is therefore bounded by
\[
       C\sum_{a=0}^N (C_4/r)^a a!\,(C_4|Y|)^{N-a+1}
                           \le C e^{-c_\delta r},
\]
choosing the patch and then \(\delta\) sufficiently small. Here \(\sum r^{-a} b_a=A\) exactly on the patch. Off that patch \(X\le-c'<0\). The polynomial and \(A\) there cost at most \(C_5^{N+1}\) by the same Taylor bounds and \(a!/r^a\le1\), absorbed by the support gap after decreasing \(\delta\). Integrate after multiplying by \(E_p q\) and use \(c_\gamma=\sum_{j\le N-|\gamma|}r^{-j}b_{j\gamma}\); the geometric bound in (5) follows at once. This proves (5).

### 3. Passing a saturated exponential estimate to every multiplier

Let \(F\) be nonnegative, smooth on the unit circle and extended homogeneously of degree one, with \(F(0)=0\). Its support in angle will be small. For \(B>0\) put
\[
 G_B(p)=B F(p)/(B+F(p)),\qquad W(p)=\exp(\varepsilon G_B(p)).
\]
Fix \(d_0\ge 5\). For a small number \(0<A_*<1\) and a large integer \(N_0\), suppose
\[
           |C(p)|\le A_*(1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/8.    \tag{7}
\]
All constants in the following bound are independent of \(A_*,N_0,B,\varepsilon\), provided \(N_0\) is sufficiently large depending on \(A_*\) and \(0\le\varepsilon\le\beta^2\) for sufficiently small \(\beta\):
\[
          |C_A(p)|\le C_6 A_* (1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/4 .
                                                                         \tag{8}
\]
Uniformly for all \(A\) there is arbitrary real rapid decrease, also for each fixed number of derivatives, by the strict support gap and integration by parts in direction \(p/r\) on the graph. For complex \(p'\) with \(|p'-p|\le c r\) the same argument gives
\[
    |C_A(p')|\le C_M(1+r)^{-M}\exp(C|\Im p'|^2/r).                   \tag{9}
\]
Indeed \(\Re\sqrt{p'\cdot p'}\ge c' r\) and \(X\le-c''|T|^2\); complete the square, retaining a strict gap outside the graph. The full phase derivative on the graph in the real frequency direction has modulus bounded below by \(c' r\), and higher derivatives cost \(O_j(r)\). The same bounds apply to \(C\).

For \(m\ge1,\ m\le\delta r\) put \(\alpha=\max(\beta,\sqrt{m/r})\). We may take \(\beta>0\). The estimate (7) implies
\[
       |\partial_p^\gamma C(p)|\le C A_* (1+r)^{-d_0}
                          W(p)^{-1}(C\alpha)^m,\qquad |\gamma|=m.     \tag{10}
\]
Here are details of the complex interpolation. We have \(|\nabla G_B|\le C\), \(|\nabla^2 G_B|\le C/r\) uniformly away from zero, by the chain rule and \(|\nabla F|^2\le C F/r\), the latter by the nonnegative smooth angular function and Taylor's inequality. At any real center near \(p\) restrict the spectrum to a complex line of real unit direction. Multiply by the exponential of the real affine tangent of \(\varepsilon G_B\) minus \(C\varepsilon\zeta^2/r\) in line displacement \(\zeta\). On the diameter of a disk of radius \(c\alpha r\) the result divided by \(C A_*(1+r)^{-d_0}\) is bounded by one by (7). On the semicircle the log modulus is at most \(C\alpha^2 r\) by (9), increasing the lower bound on \(N_0\) depending on \(A_*\). Both halves of the disk have harmonic measure of their circular arc bounded by \(C|\Im\zeta|/(\alpha r)\) in the inner half disk, by odd reflection from the diameter and scaling. The subharmonic bound at imaginary displacements at most \(c' m/\alpha\) is thus \(Cm\) for a small fixed \(c'\). At real shifts of this size the log weight costs \(O(\varepsilon m/\alpha)=O(m)\). Taking real centers at the real parts of the proposed complex displacements gives the bound on a complex polydisk of radii \(c''m/\alpha\). Cauchy's estimate gives (10). The diameter ranges stay above \(N_0/8\) by the choice of small constants.

Now take \(\delta\) in (5) small enough that the geometric factors in (10) and (5) are summable in \(m\), also taking \(\beta\) small. The constants in (10) can be fixed before these choices. Further decrease the upper bound on \(\beta\) so that \(\varepsilon G_B(p)\le c_\delta r/2\). The exponential error in (5) is absorbed for \(N_0\) large, proving (8). In particular the same interpolation procedure with (8) as the diameter bound applies to all these spectra above a slightly larger threshold.


### 4. The local Fourier series with analytic coefficients

From now on let \(\lambda\) denote a continuous Fourier variable. For real \(t,z\) near zero, \(a=it\), and \(b\) on a fixed compact part of \(\Re b>0\), the harmonic part of (2), meaning the cosine replaced by one, has symbol
\[
 D_{A,h}(\lambda,\xi;b)=
     -\frac{\lambda^{-h}}{8\pi^2\lambda}\, e^{-b\theta}
             C_A\big((\lambda-\theta)v-\xi u\big),\qquad
          \theta=\xi^2/(4\lambda),                                    \tag{11}
\]
with \(A=1,\ h=0\), integrated over \(\lambda\ge\lambda_0,\ \xi\in\mathbb R\) against \(e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi\), modulo holomorphic functions. Take \(\lambda_0\) large and fixed. The full (2) is the same expression plus terms with \(h\ge1\) and normalized \(A\) as in Section 2, each multiplied outside its Fourier integral by a holomorphic coefficient. At order \(h\) their summed uniform coefficient bounds on a fixed complex target neighborhood are at most \(C^{h+1}/h!\), also allowing dependence on \(v,b\). Choose these neighborhoods on the three patches separately, always avoiding \(s(Z)=0\).

Indeed for independent squared wave number \(H\) the kernel representation with \(A'=a-a_Y,\ B'=b-b_Y,\ z'=z-z_Y,\ Q=A' B'+(z')^2\) uses
\[
 \frac1{8\pi^2}\int_{\lambda_0}^{\infty}\int_{\mathbb R}
       e^{-\lambda A'-B'(\xi^2-H)/(4\lambda)+i\xi z'}\,
                                  \frac{d\xi\,d\lambda}{\lambda}.
\]
For positive real parts of \(A',B'\) and real \(z'\), integrate first the Gaussian to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+H B'/(4\lambda))\). On expanding the last exponential in \(H\) use, with \(s_0=Q/B'\),
\[
 \int_{\lambda_0}^\infty \lambda^{-1/2-j}e^{-\lambda s_0}\,d\lambda
 =\Gamma(1/2-j)s_0^{j-1/2}
   -\sum_{l\ge0}\frac{(-s_0)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian integral at \(j=0\). The half-integer denominators give normally convergent remainder series, holomorphic for bounded \(H\), \(\Re B'>0\), all \(A',z'\). The identity \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives \(\cos\sqrt{HQ}/(4\pi\sqrt Q)\) for the other terms with the required branch. Substitute \(H=k^2/(s(Z)s(Y))\). At order zero in \(\exp(B'H/(4\lambda))\) the source exponent is
\((\lambda+\theta)X_Y+i((\lambda-\theta)v-\xi u)\cdot T_Y\);
the real frequency has length \(\lambda+\theta\). At positive order \(h\) take the source multiplier \((b-b_Y)^h/s(Y)^h\), normalized in its fixed analytic neighborhood, and the target factor \(s(Z)^{-h}\) with the scalar constants. This proves (11) with the stated coefficients. Absolute convergence first on the strict side, then uniform rapid decrease by (9), justifies the smooth limits. The formulas on complex target neighborhoods used for remainders concern the analytic factors only, until decay of the main spectra is established.

Here are details of the sampling used below. For \(1\le\omega\le2\), large integer \(N_0\), and small fixed \(c_*>0\), replace each continuous integral modulo an analytic function near the origin by the smooth series
\[
 T_{A,h}=\omega\sum_{\substack{l\ge N_0,\ j\in\mathbb Z\\
                              |j|\le c_*\omega l}}
           D_{A,h}(\omega l,j;b)e^{-i\omega l t+i j z}.              \tag{12}
\]
Its real absolute coefficient sum tends uniformly to zero as \(N_0\to\infty\); it is analytic off the torus origin. The local remainders and the analytic bounds off any fixed neighborhood of the origin are uniform for fixed \(N_0\) in all these parameters including \(A,h\).

For the proof, on complex shifts of \(\lambda,\xi\) of size at most \(\eta\lambda\), with real initial \(\lambda\ge\lambda_0\), the symbol in (11) has bound
\[
                    C\exp(C\eta^2\lambda-c_2\xi^2/\lambda).            \tag{13}
\]
In fact the argument of \(C_A\) moves by \(O(\eta(\lambda+\xi^2/\lambda))\) and its analytic square root remains \(\lambda+\theta\) in the shifted variables. Use (9) and absorb the \(\eta^2\xi^2/\lambda\) loss and the change \(O(\eta(\xi^2/\lambda+|\xi|+\eta\lambda))\) of the Gaussian exponent into the displayed bounds. The factor \(\lambda^{-h}\) has modulus at most one on these complex neighborhoods. The same exponential estimate with polynomial prefactors holds for any fixed derivatives by Cauchy on small disks. At shifts of size at most \(M\log\lambda\) with any fixed \(M\) we still have arbitrary polynomial decrease for \(|\xi|\le C\lambda\) by (9) and the Gaussian, also for fixed derivatives.

For detail on localization, smooth the lower end of the \(\lambda\) cutoff on a fixed compact interval. This changes the integral by an analytic function because of Gaussian decay in \(\xi\). The resulting spectrum is Schwartz on the real plane. Its inverse integral is analytic off the origin and on \(|(t,z)|\ge r_0>0\) extends to complex balls of a fixed radius there with bound \(C_{r_0}(1+|(t,z)|)^{-4}\). To see this first multiply by \((1+t^2+z^2)^2\) by integrating by parts on the spectrum. The compact \(\lambda\)-transition is bounded on fixed small strips. Above that transition, for center \(w=(t,-z)\), deform the two frequency coordinates by the imaginary vector \(-i\eta\lambda w/|w|\). The damping from the phase is \(e^{-\eta\lambda|w|}\), which dominates (13) for \(\eta\) small depending on \(r_0\), even with small complex changes of \(w\), using the remaining Gaussian for the \(\xi\) term. The finite lower edge swept out by the deformation has bounded integral by the same Gaussian and nonpositive real phase at the center. The deformation is justified on truncated rectangles by Stokes for the holomorphic two-form. On the moving end at \(\lambda\to\infty\) for intermediate shift size \(\eta'\lambda\), the near-zero shift portion \(\eta'\lambda\le M\log\lambda\) admits arbitrary polynomial decay by the same integration by parts on the source chart for \(|\xi|\le C\lambda\), since the imaginary part of the phase derivative remains comparable with \(|p|\), and (13) away from this range is Gaussian. On the rest take \(M\) large and use the phase damping. The \(\xi\)-ends go to zero by the Gaussian at each fixed finite \(\lambda\) truncation. First prove equality at real centers, then use the deformed representation for the local holomorphic extension. Division by \((1+t^2+z^2)^2\) gives the asserted bound.

Periodize this inverse integral with periods \(2\pi/\omega,2\pi\). All noncentral copies sum analytically near zero by the bound just obtained. Fourier integration of the periodization gives the sampled coefficients with factor \(\omega\) in (12), by ordinary Fourier inversion. Removing any remaining finite lower band of longitudinal indices changes it by an analytic function. Removing the indicated off-cone terms changes it by another analytic function by the real Gaussian bound. This proves all assertions, including uniform smallness by real rapid decrease.

### 5. A torus product estimate

For clarity we give the nonlinear Fourier argument explicitly, adapting the supporting-plane calculation of the native investigation (Propositions 265–267). The labels S1–S4 below are local to this section. Temporarily write \(N=N_0\), \(A=A_*\), and \(n\) in Fourier indices for an integer, unrelated to the support normal. Use any of the scalar tails in (12), with either component, any normalized source multiplier and any \(h\ge0\). We write \(C_{\rm src}\) for the corresponding scalar spectrum in (11). By (8)
\[
         |C_{\rm src}(p)|\le C A(1+|p|)^{-d_0} W(p)^{-1},
                     \qquad |p|\ge N/4 .                                \tag{S1}
\]
Take \(0<\beta\) small, \(\beta N\le1\), \(0\le\varepsilon\le\beta^2\). Write \(Z_1=e^{-i\omega t}-1,\ Z_2=e^{iz}-1\), and let \(Z^s\) be any product of \(s\) such factors. For \(j\ge1,\ s\ge0,\ j+s\le c\beta^2 L\), with a small fixed \(c\), we have
\[
 |[Z^s T_1\cdots T_j]_{L,0}|
 \le (C A)^j(C\beta)^s(1+L)^{-d_0-1}\, W(Pv)^{-1},\qquad
      P=\omega L,\quad 1\le\omega\le2.                               \tag{S2}
\]
Brackets denote Fourier coefficients on this torus in the convention of (12). Uniformity includes \(b\) on the indicated compact sets, and all \(h\), since each extra factor \((\omega l)^{-h}\) is at most one in modulus even on the complex disks used below. The constants are independent of \(A,N,\beta,\varepsilon,B,\omega\) under our choices. We always test in the direction \(v\) chosen anew at the output.

For \(l\ge N\) set \(p_{ln}=(\omega l-(n^2)/(4\omega l))v-nu\).

Put \(D=(i/\omega)\partial_t\), so its eigenvalue on a series term is \(l\). For \(m\ge0\), the coefficient of \(Z^m D^m T\) at indices \((l,n)\) is a mixed backward difference of order \(m\) of \(l^m[T]_{l,n}\), up to sign. It vanishes for \(l<N\). We claim that for \(l\ge N\) its absolute value is bounded by
\[
 CA(1+l)^{-d_0-1}(C\beta)^m(l+m/\beta^2)^m
 \max_{\mathcal I}\left\{ W(p_{l'n'})^{-1}e^{-c_1(n')^2/l'}\right\},   \tag{S3}
\]
where \(\mathcal I\) uses lattice indices in the tail cone and cutoff with \(0\le l-l',n-n'\le m\) (both differences in this interval). An empty maximum means zero. The constants in the Gaussian can be decreased a fixed number of times. For \(m=0\) this follows immediately from (S1) and (11).

Here are details of the gain for \(m>0\). If \(m\ge c_0 l\) with a fixed small \(c_0>0\), the triangle estimate on differences suffices, since \((1+l)/(1+l')\le1+m\) and \(\beta(l+m/\beta^2)\ge m/\beta\). The same estimate works when \(l\le 2N\) since \(\beta l\le2\). For remaining indices with \(|n|\ge c_* \omega l/2\), take \(c_0\) small enough that all contributing \(|n'|\ge c_* \omega l/4\). Retain half the real Gaussian and use the other half \(e^{-c_2 l}\). This pays for \((C\sqrt{m/l})^m\) since \((m/2)\log(l/m)\le c_2 l+C_2 m\) with a fixed \(C_2\). In every case \(\sqrt{m/l}\le \beta+m/(\beta l)\). Thus the sharp cutoff causes no boundary loss. In the remaining case \(m<c_0l,\ |n|<c_*\omega l/2,\ l>2N\), the whole difference rectangle is in the uncut range.

To bound derivatives on this rectangle set \(\alpha=\max(\beta,\sqrt{m/l})\). Work at any real point of the rectangle in the two frequency variables, using the same formula for the symbol without the lattice sampling. Its frequency \(p_0\) has length comparable to \(l\). We first show that within complex displacements \(O(m/\alpha)\) in these variables the continued spectrum satisfies
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}W(p_0)^{-1} e^{C m}.                      \tag{S4}
\]
For clarity, real rapid decay and (9) of Section 3 can be combined to the stronger bound
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}\exp(C|\Im p|^2/l)
\]
for real part comparable to \(l\) and \(|\Im p|\) a sufficiently small fraction of \(l\), by increasing the lower bound on \(N\). Indeed integration by parts on the wall chart along the real tangential frequency still has denominator comparable to \(l\), the derivatives of the exponent are \(O_j(l)\), and the modulus has the completed-square bound. Use more than \(d_0\) integrations, with the off-chart strict gap retained. This avoids any interpolation loss in polynomial factors.

In these two frequency variables take any real center near the rectangle and restrict to a complex line through it with real unit direction, variable \(\zeta\). The log weight \(\varepsilon G_B(p)\) on the real interval has a real affine tangent with error at most \(C\varepsilon|\zeta|^2/l\), by the derivative bounds and the rational frequency parametrization. Multiply the spectrum by the exponential of that affine function minus \(C\varepsilon\zeta^2/l\), and divide by \(CA(1+l)^{-d_0}\). Its modulus on the real diameter is at most one by (S1). On the semicircle of radius \(c_3\alpha l\) it is bounded by \(\exp(C\alpha^2 l)\) using the preceding complex bound and \(\varepsilon\le\alpha^2\). In the inner half disk the harmonic measure of the circular arc is at most \(C|\Im\zeta|/(\alpha l)\), by scaling and odd reflection of the harmonic measure across the interior diameter. Apply the two-constants estimate in both halves. At imaginary displacements at most \(c_4 m/\alpha\) this gives the exponent \(Cm\). Real motions of the center of this size cost at most \(C\varepsilon m/\alpha\) in log weight. Taking the real center at the real part of any proposed complex argument gives (S4) for a fixed small radius factor, sufficient for bidisk Cauchy estimates.

On the same bidisk the Gaussian factor in the symbol has bound \(C\exp(-c n^2/l+Cm)\), by absorbing the mixed term and using \((m/\alpha)^2/l\le m\). The \(l^m\) multiplier costs at most \((Cl)^m\). Derivatives of total order \(m\) thus cost at most \(m!(C\alpha/m)^m\le (C\alpha)^m\) times these bounds. Express the differences as unit-step integrals of the derivatives. The weight at the rectangle and at a lattice corner differs by at most \(e^{Cm}\), and the Gaussian comparison costs at most \(e^{Cm}\) upon decreasing its constant. Since \(\alpha l\le\beta(l+m/\beta^2)\), (S3) follows.

We next distribute these gains without selecting a distinguished large internal frequency. Apply \(D^s\) to the whole expression on the left of (S2), then divide its target coefficient by \(L^s\). Say \(r\) derivatives hit the \(s\) factors of \(Z^s\). There are at most \(\binom{s}{r}s^r\) choices of these derivatives and their assigned factors, all differentiated nonconstant terms being unit monomials or zero. At least \(s-r\) undifferentiated factors remain. Distribute one of these to each derivative hitting a tail. Reserve any extra \(Z\)'s as ordinary trigonometric polynomials. The resulting monomial shifts have size at most \(s\) in each coordinate and total absolute coefficient cost at most \(2^s\). For the \(j\) tails the derivative counts \(m_i\) sum to \(s-r\), with multinomial coefficients, and (S3) applies individually.

In every convolution term \(\sum l_i\) is between \(L-s\) and \(L\), and the corresponding maximizing \(l'_i,n'_i\) of (S3) satisfy \(|\sum l'_i-L|+|\sum n'_i|\le 4s\). To compare weights use homogeneity **before saturation**. For those indices,
\[
 F(p_{l'_i n'_i})=\omega l'_i F(v)-n'_i\partial_u F(v)
                  +O((1+(n'_i)^2)/l'_i).
\]
Summing, and using subadditivity and monotonicity of saturation, gives
\[
 G_B(Pv)\le\sum_i G_B(p_{l'_i n'_i})
                   +C\left(s+j+\sum_i(n'_i)^2/l'_i\right).
\]
Consequently the weight factors can be replaced by \(W(Pv)^{-1}e^{C(s+j)}\) times a remaining Gaussian, for sufficiently small \(\beta\). The remaining Gaussian is treated below before summing the indices.

The factors in the derivative sum obey, with \(x^{\overline h}=x(x+1)\cdots(x+h-1)\),
\[
 (l_i+m_i/\beta^2)^{m_i}
        \le C^{m_i}\beta^{-2m_i}(1+\beta^2 l_i)^{\overline {m_i}}.
\]
This follows by comparing the \(j'\)-th factor to \((\beta^2 l_i+m_i)j'/m_i\). The multinomial sum of the rising factorial products is
\((j+\beta^2\sum l_i)^{\overline {s-r}}\), by expanding \((1-x)^{-\gamma}\). After the powers of \(\beta^{-2}\) this costs at most \((C L)^{s-r}\) under the size condition in the statement.

For the Fourier convolution estimate one may separate the Gaussian from this multinomial sum uniformly, even for \(m_i>l_i\). Indeed (S3) with \(n'_i\) in the cone implies \(|n_i|\le C l_i+m_i\). For \(|n_i|\le 2 C l_i\) the inequality \(n_i^2/l_i\le C'((n_i')^2/l'_i+m_i)\) follows by splitting \(m_i\ge l_i\) and its complement. For larger \(|n_i|\) the factor \(e^{-c_5|n_i|}\) can be inserted at cost \(e^{C' m_i}\). Thus independent summable factors can always be retained of the form
\[
                 (1+l_i)^{-d_0-1}
          \exp(-c_6\min(n_i^2/l_i,|n_i|)).
\]
Their convolution at the shifted target is bounded by \(C^j(1+L)^{-d_0-1}\): one longitudinal index is at least \((L-s)/j\), use its pointwise bound and sum the others in \(\ell^1(\mathbb Z^2)\), absorbing the polynomial in \(j\). This bound does not depend on the particular allocation of the order, and the rising-factorial sum above applies pointwise before summing the indices.

Combining and dividing by \(L^s\), the remaining factor is at most
\[
       C^s\sum_{r=0}^s\binom{s}{r}(s/L)^r\beta^{s-r}
                  \le(C'\beta)^s .
\]
This proves (S2).

### 6. Two residues and the uniform exponential bound

Keep \(N=N_0,\ A=A_*\), and use \(F\) supported on a sufficiently small angular interval about the given direction, positive on a smaller interval. For each of the two circles in (3) write the corresponding field as \(H+T\), dropping the patch index for this calculation. Here \(T\) is the sum of all tails in (12) with their analytic coefficients from Section 4; it includes the harmonic tail with multiplier one. Thus \(H\) is holomorphic near the real rectangle, uniformly in \(v,\omega,b\) for fixed \(N\), and \(T\) is uniformly small there on the real rectangle for large \(N\). The first entry \(H_1\) stays uniformly separated from zero on the circles, with bound independent of large \(N\). Shrink analytic neighborhoods depending on \(N\) to retain these bounds to a fixed factor. Expand the quotient on the real rectangle as
\[
 \frac{H_2}{H_1}
   +\frac{T_2}{H_1}-\frac{H_2T_1}{H_1^2}
   + \sum_{j\ge2}\left(
      \frac{H_2(-T_1)^j}{H_1^{j+1}}
       +\frac{T_2(-T_1)^{j-1}}{H_1^j}\right).
\]
Expand each \(T\) into its analytic coefficients times the individual periodic tails. Summed over all multiplier choices for a fixed \(j\), the suprema of the coefficients on the analytic neighborhood are bounded by \(K^{j+1}\), \(K\) independent of \(N\), because \(\sum_h C^{h+1}/h!\) is finite. Expand these analytic coefficients in \(Z_1,Z_2\) from Section 5. The sums of absolute Taylor coefficients at degree \(s\) are bounded by \(K^{j+1}D_N^s\), for \(D_N\) finite at each fixed \(N\). The coordinates are uniformly comparable for \(1\le\omega\le2\).

We justify passage from this **local** identity to estimates of global Fourier coefficients. Choose a small inner box and a larger box strictly inside the real patch, in torus coordinates \((\omega t,z)\), on which the Taylor tails of any such coefficient beyond order \(S\) are bounded by \(K^{j+1}2^{-S}\). Use a cutoff equal to one on the inner box supported on the larger, bounded between zero and one and with derivatives in the first coordinate of order \(h\le M\) bounded by \((C_N M)^h\). For instance convolve the indicator of an intermediate box with \(M\) normalized short intervals of width proportional to \(1/M\) in each variable and a smaller smooth mollifier, staying within the margins. Differentiating one interval per derivative proves the estimate. The cutoff is understood as a function on the real torus.

Take \(M=\lfloor c_N L\rfloor\) with \(c_N>0\) small. The analytic term with \(j=0\), times the cutoff, has coefficient at \((L,0)\) bounded by \(C_N e^{-\tau_N L}\) by integrating by parts \(M\) times and using Cauchy bounds. For \(j\ge1\) truncate the expansion at \(j\le J,\ s\le S\), with \(J=S=\lfloor\kappa L\rfloor\) and \(\kappa>0\) small. Since the tails have arbitrarily small real sup norm for large \(N\), the errors on the larger box are \(O(2^{-S}+2^{-J})\), after taking \(N\) sufficiently large independently of \(\kappa\). Now replace the cutoff by one on the truncated terms. The difference is supported away from the origin. There the periodic tails are analytic with fixed uniform bounds depending on \(N\), by Section 4. All estimates are taken after summing the absolute analytic coefficient bounds for the individual tails. Thus the coefficient error for each term of orders \(j,s\), including its Taylor coefficient, is bounded by
\[
         C_N^{1+j+s}(C_N M/L)^M.
\]
Indeed on a fixed smaller complex neighborhood away from the origin all its analytic factors together have sup norm at most \(C_N^{1+j+s}\); take derivatives by Cauchy and use the cutoff bounds. The order-zero estimate for the complement of the cutoff needs no differentiation at its inner zero region. Choose \(c_N\) sufficiently small and then \(\kappa\) sufficiently small. The sum of these errors is exponentially small in \(L\), uniformly in \(v,\omega,b\). This proves the replacement, with some positive rate depending on the choices. No global division by \(Y_1\) was used.

Assume (7) for one saturation parameter \(B\). Take \(\beta\) small enough with \(\beta N\le1\), \(C\beta D_N\) sufficiently small, and decrease \(\kappa\) so that \(J+S\le c\beta^2 L\). Use (S2) and integrate over either contour. The parts with \(j\ge2\) or \(j=1,\ s\ge1\) cost at most
\[
          C_7(A^2+A\beta D_N)(1+L)^{-d_0-1} W(Pv)^{-1},\qquad
                             P=\omega L .                             \tag{14}
\]
This follows by summing geometric series for small \(A\), with \(C_7\) independent of \(N,\beta,B,A\). For \(j=1,\ s=0\), only the chosen output frequency is tested, so each positive \(h\) contributes the further factor \(P^{-h}\) in (11). These terms together cost at most \(C_8 A P^{-1}(1+L)^{-d_0-1} W(Pv)^{-1}\) for \(L\ge N\) by (8) and the summable coefficient bounds. Thus only the harmonic part remains.

Specifically multiply (3) by the real cutoff, take coefficient \((L,0)\), and use the preceding estimates on its zero value. The two harmonic linear terms are the scalar \(-\omega/(8\pi^2 P)\) times the matrix with rows
\[
     \frac{1}{2\pi i}\int_{\gamma_i}
      \left(-\frac{H_2(0,0;b)}{H_1(0,0;b)^2},
                        \frac{1}{H_1(0,0;b)}\right)\,db
\]
acting on \(C(Pv)\). In fact \(\xi=0\) gives \(\theta=0\) exactly. At the initial direction, as \(N\to\infty\) these rows tend uniformly in \(\omega\) to
\[
                  \frac{1}{R_{i,1}}\left(-\frac{R_{i,2}}{R_{i,1}},1\right),
                  \qquad R_i=\partial_b Y_i
\]
at the corresponding roots, by uniform convergence on the contour and the residue formula for a common simple zero. They are independent by hypothesis. In a smaller fixed angular interval they therefore have a uniform inverse bound for all large \(N\), by continuity of the actual contour integrals and uniform smallness of the real tails. The support of \(F\) is chosen within this interval. The inverse bound can be fixed before the smallness choices below.

Choose \(A>0\) sufficiently small that (14)'s quadratic cost after inversion and multiplication by \((1+P)^{d_0} W(Pv)\) is at most \(A/8\). Choose \(N\) sufficiently large for all the estimates above and so that the unweighted supremum \((1+r)^{d_0}|C(p)|\) at \(r\ge N/8\) is below \(A/8\). Choose \(\beta\) sufficiently small as above so the other part of (14) costs at most \(A/8\), then the truncation and localization constants. For each large \(r\) choose an integer \(L\) with \(r=P=\omega L,\ 1\le\omega\le2\). The positive-\(h\) cost is at most \(A/8\) for sufficiently large \(r\). The localization errors are exponentially small with constants now fixed independently of \(\varepsilon,B\); since \(G_B\le C r\), we can take \(0\le\varepsilon\le\varepsilon_0\le\beta^2\) so that these errors after inversion and weighting also cost at most \(A/8\) at all sufficiently large \(r\). Outside the angular interval the weight is one. On the remaining bounded range decrease \(\varepsilon_0>0\) again so that the weighted supremum stays below \(A/2\) there, uniformly in \(B\).

We have improved the bound (7) to \(A/2\). At \(\varepsilon=0\) the strict starting bound holds. For each fixed \(B\) the weighted supremum is continuous in \(\varepsilon\) since \(G_B\le B\). It therefore stays below \(A\) up to \(\varepsilon_0\) for every \(B\). Let \(B\to\infty\); (7) and (8) now give exponential decay on a smaller angular interval of \(C\) and **all** the required \(C_{\rm src}\), uniformly in the unit multiplier class.

### 7. Continuation

Use (11) at the third transformed point, on compact \(b\)-neighborhoods in \(\Re b>0\). The third patch and its coefficient sizes were fixed before the estimates. For \(|\xi|\le c'\lambda\) with small \(c'>0\), the frequency direction stays in the interval of exponential decay. For \(|\xi|>c'\lambda\), the Gaussian gives exponential decay in \(\lambda+|\xi|\). All the integrals therefore converge holomorphically on a full complex neighborhood of \(a=z=0\), using synthesis \(e^{-\lambda a+i\xi z}\); the analytic coefficients are summable there. The remainder is holomorphic there already. Equality with the true fields on the open side follows from their representation for \(\Re a>0,\ z\) real and holomorphic uniqueness. Changing the lift only changes the sign of the singular kernel and analytic terms, so both lifts extend. Invert the analytic coordinates and Kelvin factors. As the third point was arbitrary subject to (1), this proves the statement.

# Part II. Reproduced trace results P386 and P387

# Proposition 386. One holomorphic trace across a complex null ruling suffices for ambient continuation

## statement

In complex Cartesian coordinates \(a=x_1+i x_2,\ b=x_1-i x_2,\ z=x_3\) allow arbitrary translations. Suppose \(U\) satisfies
\[
                      4U_{ab}+U_{zz}+k^2U=0
\]
holomorphically near \(a=z=0,\ b=b_0\) on the side
\[
                  \Re a>C\big((\Im a)^2+|z|^2\big),                  \tag{386.1}
\]
with a fixed open \(b\)-disk and fixed small coordinate bounds. There are **no bounds** assumed towards the edge. If \(\beta(a,z)\) and \(f(a,z)\) are holomorphic germs at zero with \(\beta(0,0)=b_0\) and
\[
                    U(a,\beta(a,z),z)=f(a,z)
\]
on the indicated side, then \(U\) extends holomorphically across \((0,b_0,0)\). In particular the trace can be identically zero. Neither a transverse conormal derivative of \(U\) nor a second independent zero is required. The transversality here is of the prescribed analytic graph to the null line.

## proof

Write \(\xi=b-\beta(a,z)\), \(W(a,\xi,z)=U(a,\xi+\beta(a,z),z)\), \(v=W_\xi\). Write \(I v=\int_0^\xi v(a,\eta,z)\,d\eta\), so \(W=f+I v\). The equation becomes
\[
 v_a=(\beta_a-\beta_z^2/4)v_\xi
       +\tfrac12\beta_z v_z+\tfrac14\beta_{zz}v
       -\tfrac14(\partial_z^2+k^2)I v
       -\tfrac14(f_{zz}+k^2 f).                                    \tag{386.2}
\]
This is an evolution in \(a\) with all coefficients analytic on a fixed polydisk, including the prescribed term.

Center at \(a=\delta>0\), sufficiently small, and put \(t=a-\delta\). There is a fixed \(c>0\) such that the initial data \(v(\delta,\xi,z)\) are holomorphic on \(|\xi|,|z|\le2r,\ r=c\sqrt\delta\), by (386.1). Their bounds may depend arbitrarily on \(\delta\). We show the time radius of the Taylor solution is at least \(r/K\) at \(\xi=z=0\) with a fixed \(K\).

Use coefficientwise majorants, replacing each coefficient by its modulus. With \(s=\xi+z\), the initial data are majorized by \(M/(1-s/r)\) for some \(M=M(\delta)\ge1\) by Cauchy estimates. For a positive-coefficient series \(V(t,s)\) majorizing \(v\), the two first derivatives in \(\xi,z\) are majorized by \(V_s\). Crucially, \(I\partial_z^2 v\) is majorized by \(V_s\) as well, since
\[
          \int_0^\xi V_{ss}(t,\eta+z)\,d\eta
                           =V_s(t,\xi+z)-V_s(t,z).
\]
The series \(I V\) is bounded coefficientwise by \(sV\). Thus a majorant for the right side of (386.2) is
\[
                \frac{C_1}{1-(t+s)/r_0}(1+V+V_s)
\]
for fixed \(C_1,r_0>0\), by shrinking the fixed coefficient polydisk and enlarging \(C_1\) for the factor \(s\).

Take \(V=M/(1-(K t+s)/r)\) with \(K\ge1\) and \(r<\min(1,r_0/2)\). Then \(1,V\) are each bounded coefficientwise by \(V_s\). Multiplying \(V_s\) by the displayed geometric factor without \(C_1\) costs a factor at most two: replace \(t+s\) by \(K t+s\) and use \(\sum_{j\ge0}(r/r_0)^j\le2\) in the single variable. Choosing \(K\ge6 C_1\) gives \(V_t=K V_s\) dominating the full right side. Induction on the powers of \(t\) in (386.2) proves convergence for \(K|t|+|\xi|+|z|<r\). This radius does not depend on \(M\).

The convergent Taylor solution is the old one near the initial point by the differential recurrence. For small \(\delta\), \(K\delta<r/2\). The new region contains the endpoint and a neighborhood, and agrees with the old solution along the intervening positive real \(a\)-segment. In the shifted coordinates the overlap with (386.1) in sufficiently small coordinate bounds is connected, by convexity after using a uniform small \(\xi\)-disk. Recover \(W=f+Iv\) and undo the change. This proves the assertion.

# Proposition 387. Exact recovery of real continuation from traces on the complex rulings of a sphere

## statement

Let \(s\) be an outgoing Helmholtz germ at infinity, continued as a single-valued solution on \(|x-c|>R\), \(R>0\). One can add any entire Helmholtz field, in particular the prescribed plane, and denote the result by \(U\). Fix \(y=c+Rn\), \(n\) real unit. For \(v\) any real unit vector perpendicular to \(n\), consider the full portion of a complex line
\[
                  Z=y+\tfrac b2(n+i v),\qquad |R+b|>R.                \tag{387.1}
\]
Write \(a=(Z-y)\cdot(n+i v),\ b=(Z-y)\cdot(n-i v)\), and \(z\) for the third orthogonal coordinate relative to \(y\). The two determinations on the adjoining outside are marked by \(\rho^2=(Z-c)^2\), as specified in the proof.

The following are equivalent.

1. \(U\) continues analytically as a real-space Helmholtz solution through \(y\).
2. For each \(v\), at some point of (387.1) on at least one determination, there is a graph \(b=\beta(a,z)\) holomorphic across \((a,z)=(0,0)\) on which the trace of \(U\) from the adjoining outside is holomorphic through zero.
3. \(U\) on **both** determinations continues as an ambient holomorphic field through **every** point of (387.1), for every \(v\).

Thus at a real obstruction there is a direction \(v\) where even one analytic Dirichlet trace transverse to this line, anywhere on its entire indicated part, is impossible.

## proof

Translate to \(c=0\). Let \(m(Z)\) be the minimum distance to the origin on the real characteristic circle
\(\{x\in\mathbb R^3:(Z-x)^2=0\}\), using the singleton for real \(Z\). Direct minimization in the plane perpendicular to \(\Im Z\) gives
\[
           m(Z)^2=|Z|^2-\sqrt{|Z|^4-|Z^2|^2}.
\]
For \(m(Z)>R\) use any concentric sphere of radius \(R'\) strictly between these numbers to represent the outgoing part by the real exterior Green formula. Each kernel distance root is specified by its value \(\rho\) at the origin and continuation in the whole real ball of radius \(R'\), which is simply connected and free of zeros. This gives a holomorphic germ in \(Z\) because the ball is compact, and the integral is independent of the chosen intermediate sphere by Green's identity in the intervening annulus. At a real exterior point the positive choice gives the original \(U\). No growth or boundary values at the radius \(R\) are needed.

On \(z=0\), \(m=\min(|R+a|,|R+b|)\). Along any compact path of (387.1), the smaller value at \(a=0\) is strictly separated. The formula for \(m^2\) then gives \(m\ge |R+a|-C_0|z|^2\) nearby, since the two squared quantities in it have no linear term in the third coordinate. This gives a common neighborhood of the form (386.1) for the exterior determinations. Proposition 386 gives local ambient continuation at the point supplied in condition 2.

We give the propagation along (387.1) explicitly, following the characteristic integration argument in the earlier native record 39-postcut. On a compact lifted path of \(b\)'s there is a fixed disk size in \(b\) and \(h>0\) such that the old fields at \(a=\delta>0\) are holomorphic in those disks for \(|z|\le2h\sqrt\delta\) for all sufficiently small \(\delta\). If continuation is known at \(b_0\), choose \(\delta\) so small that the data there extend to \(|a-\delta|\le2\delta,\ |z|\le 2h\sqrt\delta\). Write
\[
 G=U(\delta,b,z)+U(a,b_0,z)-U(\delta,b_0,z),\qquad
 {\cal T}=-(\partial_z^2+k^2)/4 .
\]
With \(I_a,I_b\) integrations from \(\delta,b_0\), respectively, the series
\[
               \sum_{j\ge0}{\cal T}^j I_a^j I_b^j G
\]
solves the equation with these data. In fact, for \(r=h\sqrt\delta\) and \(|z|\le r\), Cauchy estimates for \({\cal T}^j\) on the \(2r\)-disk cost at most
\(4^{-j}(2j)!\, r^{-2j}(1+k^2r^2)^j\).
Integration contributes \((|a-\delta||b-b_0|)^j/(j!)^2\). Hence the series converges on \(|a-\delta|<2\delta\) for a fixed sufficiently small step in \(b\) independent of \(\delta\). Uniqueness by the integrated Taylor recurrence gives agreement near the initial data and then on the old side. A finite chain of these steps, allowing smaller \(\delta\) at each one, transports continuation along the path. The lifted \(b\)-region is connected: \(\rho^2=R(R+b)\) and \(|\rho|>R\) parametrize it. Thus continuation at one point on one determination suffices for this \(v\) on both determinations.

If condition 1 holds, all directions have ambient continuation near \(b=0\) at small positive \(b\) on the original determination by complexification at \(y\), with agreement from the outside by identity. This gives condition 2, and the preceding argument proves 2 implies 3.

To prove the converse use coordinates \((x_1,x')\) along and perpendicular to \(n\), with \(y=(R,0)\). Fix \(\lambda>0\). For \(|\omega'|\le1\), the complex points
\[
                      (R+\lambda,i\lambda\omega')
\]
have \(m=R+\lambda-\lambda|\omega'|\). The interior of the disk is on the known exterior determination and the rim is covered by condition 3 with \(b=2\lambda\). The extension germs agree with the disk from that side. They give uniform neighborhoods of evaluation for values and first derivatives over the closed disk by compactness. Equivalently one may take finitely many small charts and a partition on the parameter disk, choosing the branches reached from the interior. At every chart the determination agrees for a sufficiently small positive outward displacement of the disk.

For real \(x=(x_1,x')\) close to \(y\) with \(x_1>R\), consider in three real auxiliary variables \(p=(p',p_3)\) the wave
\[
               W(t,p)=e^{ikp_3}U(x_1+\lambda-t,x'+i p').
\]
It satisfies \(W_{tt}=\Delta_p W\) on the backward cone of \((\lambda,0)\) from \(t=0\), since \(|p'|\le\lambda-t\) there and every corresponding characteristic circle has first coordinate at least \(x_1\). The determination is obtained by increasing the imaginary part continuously from zero. If \({\rm Av}\) denotes normalized sphere average, the spherical mean formula gives
\[
 \begin{split}
 U(x)={\rm Av}_{|\omega|=1}\, e^{ik\lambda\omega_3}
 \big[&(1+ik\lambda\omega_3)U
            +i\lambda\omega'\cdot\nabla' U-\lambda\partial_1 U\big]
                      (x_1+\lambda,x'+i\lambda\omega').             \tag{387.2}
 \end{split}
\]
Indeed the radius times the spherical average solves the one-dimensional wave equation by the divergence theorem and has odd extension in radius. The one-dimensional formula differentiated at radius zero gives the average of \(W(0,\lambda\omega)+\lambda\omega\cdot\nabla_pW(0,\lambda\omega)+\lambda W_t(0,\lambda\omega)\), as displayed. The right side is holomorphic in \(x\) near \(y\) by the uniform neighborhoods just established, and equals the real field on an exterior open set. This proves 1.

# Part III. Reproduced mixed interval lemma from R1874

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
