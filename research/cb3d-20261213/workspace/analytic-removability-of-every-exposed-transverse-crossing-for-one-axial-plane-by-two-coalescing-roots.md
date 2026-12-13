# Two coalescing roots and analytic removability at an exposed transverse crossing

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k>0,\ d\in S^2\). Suppose two such solids give the same complete column, which when centered about some line parallel to \(d\) is invariant under rotations about that line (equivalently the end total is rotational about it). Let \(P\) be an exposed point of transverse intersection of the complete walls, meaning that \(P\) is on the boundary of the unbounded common fluid and the two normals are not parallel. Then **both walls are real analytic near \(P\)**, and the common exterior total has a single real analytic Helmholtz continuation through a whole neighborhood there matching both original fields on their local fluid sides. No analyticity of the unknown walls or nonvanishing pressure is assumed. The conclusion applies to each such rim, allowing hidden fluid components elsewhere. This is local removability, not a proof of global uniqueness.

The local mechanism uses two independent real solutions in a meridian with a nonzero analytic zeroth order term. Merely taking independent real and imaginary parts in three dimensions by multiplying one real transverse solution by an azimuthal mode would not provide these two independent meridian solutions.

## Proof

### 1. A sector and its two independent modes

The end invariance follows from the stated far-field symmetry by Rellich for the centered rotated fields. The angular derivative of each true total vanishes on its entire connected own fluid by interior analyticity. Each rotation generator is tangent to its whole wall: transversality on a patch would imply zero Cauchy data there from the Dirichlet condition, impossible by extension by zero and unique continuation. Hence both materials are rotational. At a point on the axis the two invariant smooth tangent planes would both be horizontal, so the crossing has positive radius. In a meridian let \(r\) denote cylindrical radius and \(z\) axial height. Near the crossing the common fluid has one local sector by transversality, lying in the unbounded component by exposure. The fields agree there by Rellich and continuation. On the union of the local own fluid sides they give a common complex field smooth up to each side. All jets agree at the corner from their common open sector. Its complement locally is the material overlap wedge, of opening \(0<\delta<\pi\).

Multiply the field by \(\sqrt r\). Its real quadratures satisfy
\[
              (\partial_r^2+\partial_z^2+k^2+1/(4r^2))u=0.
\]
Every nonzero real linear combination of the two quadratures has nonzero finite leading Taylor term at the crossing. Indeed no such combination of the physical fields vanishes on an open set, by continuation back to the incident plane with decaying correction. The finite boundary order lemma in the appendix applies on either own side before multiplication, and rotation invariance at positive radius preserves the order on restriction to the meridian. In particular all decisions about orders below concern finite orders.

Choose orthonormal local meridian coordinates centered at the crossing, with \(a=x+i y,\ b=x-i y\), so the two boundary rays of the missing angle have arguments \(0,\delta\) in \(a\), and the missing wedge is between them counterclockwise. Denote the fluid union in the \(a\)-plane by \(D_a\), truncated locally, and its conjugate by \(D_b\). Its tangent sector in the \(a\)-plane has arguments \((\delta,2\pi)\), in the \(b\)-plane \((0,2\pi-\delta)\). In each variable the edges are smooth and the interior is connected, including all smaller closed angular subsectors sufficiently near zero. In independent complex variables the equation takes the form
\[
                   Y_{ab}=V(a,b)Y,\qquad V_0=V(0,0)\ne0,              \tag{1}
\]
where \(V=-(k^2+1/(4r^2))/4\) is analytic. The leading homogeneous harmonic polynomial of each real component vanishes on both rays. At order \(j\) it is therefore proportional to \(a^j-b^j\), and \(j\delta\in\pi\mathbb Z\). Taking a real linear combination to cancel any equal leading orders and then scaling the two components by constants gives orders
\[
        2\le m<l,\qquad Y_j^{\rm lead}=a^j-b^j,\quad j=m,l,\qquad
        \omega=e^{-2i\delta}\ne1,\quad \omega^m=\omega^l=1 .           \tag{2}
\]
Hereafter \(Y\) denotes this two-vector. The argument permits either orientation of the coordinates; in a second use at the other face the two variables may be interchanged with rotations and the components rescaled accordingly.

### 2. Complex profile up to the sector edges

On a small product \(D_a\times D_b\) there is a holomorphic complexification \(Y(a,b)\) smooth to the two closed sectors with the stated jets. We give details for a nonanalytic wedge. Use the Riemann kernel \(R(\xi,\eta;a,b)\) with \(R_{\xi\eta}=V(\xi,\eta)R\) and value 1 on \(\xi=a\) or \(\eta=b\). It is analytic on small bidisks in all variables by iteration of the rectangular integral from \((a,b)\) with constant initial term 1. Let \(u\) denote the scaled vector on the real meridian. The analytic continuations of the following expressions are defined directly by integrals on the real meridian, along paths from zero with \(\eta=\bar\xi\):
\[
 \int_{0}^{a}(R u_\xi\,d\xi+u R_\eta\,d\eta)
       +\int_{0}^{\bar b}(R u_\eta\,d\eta+u R_\xi\,d\xi).              \tag{3}
\]
The upper limits indicate the final \(\xi\)-coordinates. The two forms are separately closed by (1) for \(R,u\), using the physical Wirtinger derivatives. The local sector may be chosen simply connected, and endpoints at zero are justified by boundedness and the existence of paths of length \(O(|\xi|)\) to that point, with shrinking connectors of the same order. The first integral is holomorphic in \(a,b\): for the antiholomorphic derivative from its moving endpoint the coefficient \(R_\eta\) there is zero. The second has the analogous property since \(R_\xi=0\) at \(\eta=b\). The same endpoint differentiation and fixed-path parameter derivatives give smooth one-sided jets to all orders, including at zero. More explicitly the integral terms with differentiated kernels have limits there by the length bound and all endpoint terms use the smooth common jets of \(u\). When \(b=\bar a\) the integrals add to the endpoint difference of \(Ru\), giving \(u(a)\) since \(u(0)=0\). This proves (1) by holomorphic uniqueness from the diagonal. Taylor estimates on the closed sector products follow by integration along short paths to zero. We write
\[
            F(a)=Y(a,0),\quad G(b)=Y(0,b),\qquad
 Y(a,b)=F(a)+G(b)+\int_0^a\int_0^b V(s,c)Y(s,c)\,dc\,ds.             \tag{4}
\]
In particular \(G_j(b)=-b^j+O(|b|^{j+1})\), with differentiated estimates.

The true second wall has a ray pointing in direction \(\delta+\pi\), in the interior of \(D_a\). Its common zero graph \(b=D(a)\) with \(D(a)=\omega a+O(a^2)\) extends over the angular sector from that opposite ray up to the first boundary ray at argument \(2\pi\), including smooth one-sided values on the latter. In fact the leading \(b\)-directions \(\arg a-2\delta\) on this closed range are strictly inside \((0,2\pi-\delta)\). For all sufficiently small \(a\) in a slightly enlarged such range within the fluid the first component after setting \(b=a v\) and dividing by \(a^m\) is \(1-v^m+O(|a|)\), with a unique simple root near \(\omega\). This follows on a fixed small circle by Rouché. The root is smooth to the corner with sectorial Taylor expansions to all orders: dividing the Taylor expansion by \(a^m\) gives expansions in powers of \(a\) with differentiated remainders, and implicit differentiation at the uniformly simple root gives the same for the root. On the opposite real ray's curved wall arc this is the physical root \(b=\bar a\); hence the other component vanishes along the holomorphic graph by the identity theorem. Consequently for \(a\) on the first edge, in addition to the real zero \(b=\bar a\) we have the zero \(b=D(a)\) inside the second-coordinate fluid.

### 3. Continuing from one edge into most of the missing angle

Fix \(\delta/2<\delta'<\delta\). Use a smooth conformal parametrization \(b=B(t)\) of the conjugate first edge with \(B(0)=0,B'(0)=1\), holomorphic on the upper side and smooth to the diameter, with \(t>0\) on the edge. Here we use the smooth side of the **one original wall**, extended through the vertex as a smooth curve. Locally one obtains the conformal chart by the conjugate of a harmonic function positive on the fluid side, zero on the boundary arc, using the Hopf lemma, smooth boundary regularity and a rescaling. The closed \(t\)-sector \(0\le\arg t\le\delta'\) maps into the closed \(b\)-fluid for small radii, strictly inside away from the initial edge and vertex. Indeed its tangent directions apart from the initial ray lie inside, and near the initial ray use the side preserved by the conformal chart. For real \(t>0\) put
\[
              A(t)=\overline{B(t)},\qquad D(t)=D(A(t)).
\]
We use \(D(t)\) temporarily for the second root in this parametrization. Their initial jets are \(A=t+O(t^2),\ D=\omega t+O(t^2)\). Along this real interval the whole profile \(Z(t,b)=Y(A(t),b)\) has the two zeros \(B(t),D(t)\). We construct holomorphic \(A,D,Z\) into the sector with these real interval values, using \(G\) on the already known \(b\)-fluid.

For trial velocities \(A',D'\) integrate along radii from zero to define \(A,D\), then set
\[
 \begin{split}
 K(t,b)&=G'(b)+\int_0^t A'(s)V(A(s),b) Z(s,b)\,ds,\\
 Z(t,b)&=\int_{B(t)}^b K(t,c)\,dc .                                   \tag{5}
 \end{split}
\]
Here \(K\) denotes a vector of \(b\)-derivatives. All \(b\) paths can go through zero, by primitives with continuous limits. The actual solution has (5), by (1) and its first zero. Uniformly for bounded trial velocities with the initial slopes, (5) defines \(Z\) by contraction for small sector radius on any fixed sufficiently small truncated \(b\)-fluid, and gives holomorphic functions in both interiors with continuous boundary values. One may take supremum norms, using bounded path lengths and the small \(t\) factor; path integration from the vertex preserves holomorphy by taking limits of interior primitives. Define
\[
          P=K(t,B(t)),\qquad Q=K(t,D(t)),\qquad
          L=\int_{B(t)}^{D(t)} V(A(t),c)Z(t,c)\,dc.
\]
Enforcing the second root by differentiation gives the update
\[
           L\,A'_{\rm new}+Q\,D'_{\rm new}=P B'.                       \tag{6}
\]
Indeed (5) gives \(Z_t=-PB'+A'\int_B^b V(A,c)Z(t,c)dc\), so a fixed point has \(Z(t,D(t))\) constant and zero by the initial value.

The different scales of the two columns in (6) are important. Uniformly for trials \(A'=1+O(t),\ D'=\omega+O(t)\), on \(|b|\le C|t|\) in the closed sectorial fluid,
\[
 \begin{split}
 Z_j(t,b)&=t^j-b^j+O(|t|^{j+1}),\\
 P_j&=-j t^{j-1}+O(|t|^j),\qquad
 Q_j=-j\omega^{-1}t^{j-1}+O(|t|^j),\\
 L_j&=V_0(\omega-1)\frac{j}{j+1}t^{j+1}+O(|t|^{j+2}) .
 \end{split}                                                         \tag{7}
\]
For these estimates take the supremum for \(|s|\le|t|\) and \(b\) in the fluid of radius \(C|t|\), with \(C\) large fixed, using paths to zero inside that radius of length at most a constant times the radius. Such paths exist by the smooth edges, for instance following a linear interpolation in angle between the two polar boundary angle functions with fixed interpolation fraction. The integral correction in (5) has norm \(O(|t|^2)\) there and \(G_j(b)-G_j(B(s))=O(|t|^j)\). Integration of the leading terms gives (7). Dividing row \(j\) by \(t^{j-1}\) and using unknowns \(t^2 A'_{\rm new},D'_{\rm new}\) gives a uniformly invertible matrix since \(m\ne l\), \(\omega\ne1\) and \(V_0\ne0\).


Here are the contraction details at this singular initial point. Choose a large integer \(p\ge3\) and take the Taylor polynomials through degree \(p+4\) of the two actual velocities on the real interval as center. Take a closed unit ball about that center in the difference norm
\[
 N=\sup_{0<|t|\le h}\max\{|\Delta A'(t)|/|t|^p,\,|\Delta D'(t)|/|t|^{p+2}\}.
\]
Use continuous functions on the closed sector holomorphic inside, a complete space for this weighted ball. For each \(p\) make \(h\) sufficiently small. Constants below can be chosen independently of \(p\) by keeping the velocities and their first-order expansions with quadratic error uniformly bounded (shrink \(h\) for the higher Taylor coefficients). The original real velocities are in the corresponding real-interval ball.

The updated velocities are uniformly bounded. Indeed take the linear Taylor polynomial of the actual \(D'\) as a preliminary second unknown in (6). After row scaling the residual with first unknown zero is \(O(|t|^2)\). In fact \(K_j=G'_j+O(|t|^{j+1})\) at the endpoints by (5). Thus the constant and linear terms after scaling in \(P B'-Q D'_{\rm preliminary}\) depend only on \(B,D\) through order two, \(G_j\) through order \(j+1\) and the indicated first derivatives. They vanish by the exact real equation (6) and (7), and these coefficients agree for the trials. The inverse bound now gives the claimed bound also for \(A'_{\rm new}\).

For two trials, radial integration gives
\[
 |\Delta A|\le N |t|^{p+1}/(p+1),\qquad
 |\Delta D|\le N |t|^{p+3}/(p+3).
\]
On \(|s|\le |t|\), \(|b|\le C|t|\) as in (7), subtraction in (5) gives
\[
 \sup|\Delta Z_j|\le C_1N |t|^{j+p+2}/(p+1),\qquad
 \sup|\Delta K_j|\le C_1N |t|^{j+p+1}/(p+1).
\]
Indeed the integral of \(|\Delta A'|\) contributes \(|t|^{p+1}N/(p+1)\) times the bound \(O(|t|^j)\) for \(Z_j\), the change in \(V\) is controlled by \(|\Delta A|\), and the term with \(\Delta Z_j\) in the profile equation is absorbed using the \(O(|t|^2)\) operator bound. The change of endpoint for \(Q_j\) costs at most \(C_2|t|^{j-2}|\Delta D|\) by a Cauchy disk of radius comparable with \(|t|\) about the interior endpoint (use a larger fixed \(C\) for the estimates above). Thus
\[
 |\Delta P_j|+|\Delta Q_j|\le C_3N |t|^{j+p+1}/(p+1),\qquad
 |\Delta L_j|\le C_3N |t|^{j+p+2}/(p+1).
\]
For \(L\) the moving endpoint term is even smaller, since its integrand is \(O(|t|^j)\). Subtract (6), using the uniform bound on either updated pair. The scaled right side is \(O(N|t|^{p+2}/(p+1))\) and the inverse bound gives a Lipschitz constant \(C_4/(p+1)\) in the stated norm.

Choose \(p\) to make this less than \(1/2\). The center maps within half the radius for sufficiently small \(h\). To justify this, the center update admits expansions in powers of \(t\) with uniform sector remainders to any fixed order. In (5) on the shrinking domains of (7), finitely many iterates suffice for any given precision since the remaining norm is reduced by \(O(|t|^2)\) at each step. Taylor expansion of \(G,V,B\) and the center gives polynomials in \(t,b\) there, integrated by their primitives, with remainders bounded using the same path lengths. Endpoint substitution and the scaled inverse in (6) preserve expansions, allowing two orders of loss in the first output. On the real ray the exact velocities differ from the center by \(O(|t|^{p+5})\). Applying the difference estimates on that interval with exponent \(p+1\) (the estimates only require the displayed low-order bounds) shows that the output minus center is \(O(|t|^{p+1})\) in the first component and \(O(|t|^{p+3})\) in the second. The same holds on the sector by the expansions. This proves the ball assertion.

The fixed point therefore exists and agrees with the actual velocities on the real interval by the identical contraction there. All higher Taylor asymptotics hold, since the construction with any larger exponent on a smaller sector of the same angles agrees by uniqueness in the first ball after shrinking. This also proves the required asymptotic expansions for \(Z(t,0)\) via (5). At the fixed point (5) gives \(Z(t,B(t))=Z(t,D(t))=0\), using (6) and continuity to the vertex.

Since \(A'=1+O(t)\), \(A\) is injective on this convex sector of width less than \(\pi\) for small \(h\), by integrating on segments. Its image fits against the first edge from the missing side and covers up to any fixed angle \(\delta''<\delta'\) there for small radii. Indeed the initial side is the exact first edge, the terminal side has angle \(\delta'+O(|t|)\) and the outer arc stays away from zero. The image is bounded by these arcs by injectivity and has the positive orientation. Define
\[
                       F_1(A(t))=Z(t,0).
\]
This is a continuation of \(F\) through the first edge away from zero, by equality of the continuous traces and Morera's theorem. In the added region the two-variable profile \(Y_1(a,b)=Z(t(a),b)\) satisfies (4) with \(F_1,G\) by integrating (5), using paths from zero within the image. The coefficients in the sectorial expansion of \(F_1\) are those of \(F\), by the real trace along the known curved edge and inversion of the series \(A(t)\). There are two common roots as functions of \(a\), with slopes 1 and \(\omega\), and with full expansions from \(B,D,A\).

### 4. Uniqueness of the two continuations

Do the same at the other edge, still continuing the **first** variable. Explicitly rotate that edge to angle zero by \(a'=e^{-i\delta}a,\ b'=e^{i\delta}b\), then conjugate both variables and the values, so the transformed solution is
\[
 \widetilde Y(a'',b'')=\overline{Y(e^{i\delta}\overline{a''}, e^{-i\delta}\overline{b''})}.
\]
Rescale the two leading coefficients, possible because \(e^{ij\delta}=e^{-ij\delta}\). The same proof applies to this holomorphic system with the same missing angle, and returning to the original variables yields \(F_2,Y_2\) from the other edge with the original \(G\). The two added sectors overlap in a central angular interval since \(2\delta'>\delta\). On a smaller closed central interval of positive width the two roots for either profile are uniformly interior to \(D_b\) at scale \(|a|\), one near \(a\), the other near \(\omega a\). Denote them in that order by \(B_i(a),D_i(a)\), \(i=1,2\), reverting to \(a\) as parameter. Both \(F_i\) have the same full asymptotic series. Both profiles on \(|b|\le C|a|\) have the same joint expansion by (4). The series for each pair of corresponding roots also coincide, since after division by \(a^m\) the first component has simple leading roots in \(b/a\). Thus all three differences are flat to every order. This alone does not imply equality on sectors.

Fix a ray of this interval. On it (4) holds for both solutions with a straight first-variable path. For a small radius \(h_0\), let
\[
 M=\sup_{0<|a|\le h_0,\ j=m,l}|\Delta F_j(a)|/|a|^{j+p}
\]
on this ray, finite for every positive integer \(p\). For \(|s|\le|a|\) on the ray and \(b\) in the fluid of radius \(C|a|\), we have
\[
 |\Delta Y_j(s,b)|\le 2 M |s|^{j+p}.
\]
Indeed take the supremum on the initial segment to \(s\) times this fixed \(b\)-domain and absorb the integral operator of norm \(O(|s||a|)\). Integration once more in (4) yields, uniformly on this \(b\)-domain,
\[
 \Delta Y_j(a,b)=\Delta F_j(a)+O(M |a|^{j+p+2}/(p+1)).              \tag{8}
\]
All constants here and below are independent of \(p\).

Subtract the zero equations for \(B_1,B_2\), and those for \(D_1,D_2\), using (8) at \(B_2,D_2\), then subtract these two vector equations to eliminate \(\Delta F\). The resulting two-column system for \(\Delta B,\Delta D\) has columns the averaged \(\partial_b Y_1\) on the two short straight segments between like roots, with a minus sign on one column. After dividing row \(j\) by \(a^{j-1}\) its inverse is bounded by \(C_5|a|^{-2}\). In detail, at the first profile's exact roots the columns up to sign are \(P,Q\) of (6), now satisfying
\[
                  P\,\partial_a B_1-Q\,\partial_a D_1=L .
\]
Here \(\partial_a B_1=1+O(a)\), and (7) with \(t=a+O(a^2)\) gives a scaled determinant with nonzero leading coefficient of degree two by the different \(j+1\) denominators. Averaging changes the scaled entries by \(O(|a|^3)\) or smaller, by flat root differences and \(O(|a|^{j-2})\) second derivative bounds from interior disks. This proves the inverse bound. By (8) the scaled right side is \(O(M|a|^{p+3}/(p+1))\), whence
\[
 |\Delta B|+|\Delta D|\le C_6 M |a|^{p+1}/(p+1).
\]
Returning to either original pair of equations gives \(M\le C_7 M/(p+1)\). Choosing \(p\) large proves equality on the ray. Holomorphic uniqueness gives equality on the overlap near zero. Equivalently one can truncate both additions within their covered angles, with \(\delta/2<\delta''<\delta'\), using just the connected central overlap.

Thus \(F\) extends to a punctured disk and is bounded there, so zero is removable. Since the components before constant rescaling were real, diagonal reflection gives \(G\) holomorphic on a disk as well (each component is its reflected \(F\) times a constant of modulus one). Equation (4) on a full small bidisk now gives the joint holomorphic continuation, agreeing by the same integral uniqueness on the original sector product. The two smooth real wall arcs are analytic through zero. Indeed for the first component after substitution \(b=a v\) and division by \(a^m\), the implicit roots near 1 and \(\omega\) are analytic in \(a\) across zero. Each smooth arc on both sides satisfies \(\bar a=b(a)\) with its corresponding root by the tangent and uniqueness. This complex equation has real rank one at zero because \(b'(0)\) has modulus one. A real component after a constant rotation with nonzero differential defines a real analytic curve containing the arc, hence equal to it near zero. Division by \(\sqrt r\) and rotation back at positive radius prove the claims.

## Appendix. Boundary order used above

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




