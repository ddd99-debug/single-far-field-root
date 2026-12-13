# A locally rotational crossing is removable for every physical incidence

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take any \(k>0\) and unit \(d\). Suppose two original realizers \(A,B\) have equal full complex far fields. Suppose their entire walls have a transverse intersection along a circle of positive radius \(R\), with that circle on the boundary of the unbounded common fluid. In some small open tube of the **whole circle** assume that the two wall patches are surfaces of revolution about its axis. Outside this tube neither the bodies nor the data have any prescribed symmetry. The plane can have any direction. There is no hypothesis that complete circles in the fluid give a connecting passage from this tube to the end.

Then both walls are real analytic at every point of this circle. The two physical fields admit matching analytic continuations on a neighborhood of it, giving a single solution there. In particular the nonremovable smooth local crossings of a field with just one nonzero azimuthal frequency cannot be used even in a locally rotational tube, regardless of the shapes used outside it.

More precisely, write \(U\) for the common total on the union of the local fluid sides. Use cylindrical coordinates \((r,\theta,z)\) with the circle at \(r=R,z=0\). Define
\[
       u_n(r,z)=\frac1{2\pi}\int_0^{2\pi} U(r,\theta,z)e^{-in\theta}\,d\theta
                                      \quad(n\in\mathbb Z).
\]
Let \(j_n\) be the first total degree of a nonzero meridian jet of \(u_n\) at \((R,0)\), infinity for an absent mode. Either \(\Re u_0,\Im u_0\) are linearly independent over the reals locally, or there is a sequence \(|n|\to\infty\) with \(j_n\le C |n|\) for a fixed finite \(C\).

These are results at a crossing of the specified local geometry. A general pair of walls need not have such a crossing.

## Proof

### 1. Local modes and uniform order control

The fields agree in the unbounded common exterior by Rellich uniqueness and continuation. Transversality and exposure give a single local common sector there, all around the circle after shrinking. The fields consequently give the \(U\) in the statement, smooth up to each original wall on its corresponding side, with all jets agreeing at the circle by passage from the open common sector. The local material sides also rotate because the walls rotate and the sides are one-sided. Thus the modes are well-defined throughout the union sector. Each \(u_n e^{in\theta}\) solves the original three-dimensional Helmholtz equation locally there and vanishes on both walls on the respective sides. The actual union of the open sides is connected. Write \(w_n=\sqrt r\,u_n\). Then
\[
       \left(\partial_r^2+\partial_z^2+k^2+
                         (1/4-n^2)r^{-2}\right)w_n=0 .             \tag{A}
\]
The first nonzero meridian degree is unchanged by this weight.

At any fixed point of the circle apply the boundary order argument of the appendix on the \(A\) side to the real and imaginary parts of \(u_n e^{in\theta}\). This proves that an infinite order implies local absence. It applies also to any real combination of \(\Re w_n,\Im w_n\) by undoing the weight and multiplying by \(\cos(n\theta)\) to obtain a real three-dimensional solution. Nonzero components do not vanish on an open part of the local \(A\) side by continuation.

We need a uniform estimate. For a nonzero real component \(v_0\) of \(u_n e^{in\theta}\) the order at the chosen point is at least \(j_n\). For its lift \(v=e^{kt}v_0\) to four dimensions, the \(G\) of the appendix obeys
\[
       G(2^{-l}r_0)\ \ge\ G(r_0)
         \exp[-l\,C_0\log(G(r_0)/G(r_0/2))]
\]
with fixed radius \(r_0>0\) and \(C_0\) independent of the mode by the fixed chart. On the other hand \(G(s)=O_n(s^{2j_n+6})\) by Taylor's bound. Letting \(l\to\infty\) for each component gives
\[
       G(r_0/2)\le G(r_0)\exp[-(2j_n+6)\log(2)/C_0].
\]
The initial \(G(r_0)\) are uniformly bounded by the local sup norm of the total and the bounded lift. The zero components require no estimate. Choose a fixed small open three-ball \(O\) with closure strictly inside the common sector near the chosen point, well within radius \(r_0/4\). The harmonic interior estimate on small four-balls in the lift at \(t=0\), where the weight of \(G(r_0/2)\) is bounded below, gives
\[
            \sup_O |e^{in\theta}u_n|\le C_1 e^{-c_1 j_n} .          \tag{B}
\]
The constants are independent of \(n\). It suffices that the actual field is bounded on the whole small rotational tube to obtain this estimate on the single ball.

### 2. Extracting the local mean through a nonrotational exterior

Assume there is no sequence as in the second alternative, so \(j_n/|n|\to\infty\), allowing infinite values. In the actual exterior \(G_A\) let \(L\) be the infinitesimal rotation about the circle axis, equal to \(\partial_\theta\) off that axis. Define
\[
              V_N=\prod_{m=1}^N(1+L^2/m^2)\,U_A .
\]
These are globally defined Helmholtz solutions there by commutation, without rotating the material. On \(O\), \(V_N\) converges to \(u_0\) faster than every geometric sequence. In the Fourier expansion all orders \(1\le |n|\le N\) are killed and the other nonzero orders have multipliers of modulus at most
\[
            |n|^{2N}/(N!)^2\le (e|n|/N)^{2N}\le e^{2|n|}.
\]
Use (B) and sum the tails. Termwise differentiation for each \(N\) uses smoothness in angle on the orbits in the tube.

On each compact subset of \(G_A\) we have \(\sup|V_N|\le C_2 e^{C_3 N}\), with compact-dependent constants. Indeed by local real analyticity the short complex rotation of any point in that compact set stays in an analytic chart in a uniform small angle disk, with uniformly bounded continued total (use a finite subcover). Thus \(|L^{2a}U_A|\le C_4(2a)!C_5^{2a}\). In each term of the product expansion using \(a\) factors the denominator is at least \((a!)^2\), so the bound follows by the binomial theorem.

For completeness the sequence is locally convergent on the entire exterior. Its differences \(V_{N+1}-V_N\) decay on \(O\) faster than every geometric sequence and grow at most geometrically on fixed compact sets. These two bounds propagate the faster decay to any smaller fixed ball reached by a finite chain of overlapping interior balls. Indeed lift the differences harmonically in one more coordinate by \(e^{kt}\). On concentric balls the normalized squared \(L^2\) mean is log convex in log radius by the expansion in orthogonal homogeneous harmonic polynomials, also for complex functions. Thus a middle norm is bounded by positive powers of a smaller and a larger norm. A faster than geometric bound on the smaller ball and a geometric bound on the larger one give faster than geometric decay on the middle one. Start within the cylinder over \(O\) and use this on a finite chain in a compact tube around a path, for example with radii \(r,2r,4r\) and step at most \(r\). Interior estimates give the corresponding sup bounds and derivative bounds on smaller balls. Connectedness of the own exterior and finite coverings now give local smooth convergence to a Helmholtz solution \(V\), identical to \(u_0\) locally by continuation on the local union wherever the \(A\) side is used.

Since \(LV=0\) on \(O\), this holds on all of \(G_A\). At the full end each \(V_N\) has the same rotation average as the actual total, by integrating angular derivatives on complete circles. Passing to the limit and using \(LV=0\) identifies \(V\) there with that average. Writing \(d_z\) for the axial component and \(p_c\) for the plane phase at the circle center, we obtain
\[
          V=p_c e^{ik d_z z}J_0(k\sqrt{1-d_z^2}\,r)+s_0 ,
\]
where \(J_0\) is the ordinary order-zero Bessel function by its integral formula, and \(s_0\) is an outgoing wave decaying uniformly at infinity by averaging the scattered wave.

Suppose a constant unit multiple of \(u_0\) is real, including the possibility of zero. The same is true of \(V\) everywhere by continuation. Along the rotation axis at infinity this is impossible if \(d_z\ne0\), by choosing a sequence of heights with fixed nonreal rotated plane phase. If \(d_z=0\), the same axis forces the rotated \(p_c\) to be real. The rotated \(s_0\) would then be real and outgoing, hence zero on the end by the incoming and outgoing asymptotics or Rellich uniqueness. It follows by continuation that \(V=p_c J_0(kr)\) throughout \(G_A\). This contradicts the crossing: the two local meridian wall arcs are transverse and this function cannot vanish on both. Indeed one has nonzero radial tangent component, giving a whole interval of zeros of the nontrivial analytic Bessel function. The local identity propagates from \(O\) to the union sector by (A) for the mean, so both wall traces are available. This proves the alternative even in the absence of a rotational passage to the end.

### 3. Separation at the coalescing roots

Choose two nonzero real meridian solutions from real linear combinations of \(\Re w_n,\Im w_n\) within a mode, allowing different modes in the two choices. Denote their orders by \(j_1,j_2\), and their mode indices by \(n_1,n_2\). They can be chosen so that
\[
             \frac{k^2+(1/4-n_1^2)/R^2}{j_1+1}
                \ne
             \frac{k^2+(1/4-n_2^2)/R^2}{j_2+1}.                    \tag{C}
\]
In the independent zero-mode case take two real solutions of different orders by canceling a common leading term if necessary. At a fixed order the leading harmonic polynomial vanishing on a given ray is unique up to scalar. The boundary order lemma prevents a flat nonzero combination and the zero-mode numerator is positive. In the other case choose the real or imaginary part at each index attaining \(j_n\) in the sequence. The quotients tend to minus infinity, so two differ. This is where the illumination at the end rules out a coincident leading coefficient for every pair of modes.

The rest of the proof uses these two scalar equations. For indexing formulas with \(j=m,l\), use \(m=j_1,\ l=j_2\), treating them as two separate row labels even when the numbers are equal. A subscript \(j\) on the component, its potential, or a row means the corresponding label, and \(j\) in powers and scalar coefficients means its numerical order. Write \(V\) in the two-equation formulas for the diagonal matrix of the potentials \(V_j\), and take all kernels in the complexification separately for each row.

Choose orthonormal local meridian coordinates centered at the crossing, with \(a=x+i y,\ b=x-i y\), so the two boundary rays of the missing angle have arguments \(0,\delta\) in \(a\), and the missing wedge is between them counterclockwise. Denote the fluid union in the \(a\)-plane by \(D_a\), truncated locally, and its conjugate by \(D_b\). Its tangent sector in the \(a\)-plane has arguments \((\delta,2\pi)\), in the \(b\)-plane \((0,2\pi-\delta)\). In each variable the edges are smooth and the interior is connected, including all smaller closed angular subsectors sufficiently near zero. In independent complex variables the equation takes the form
\[
                   Y_{ab}=V(a,b)Y,\qquad V_j(a,b)=-\tfrac14(k^2+(1/4-n_j^2)/r^2),             \tag{1}
\]
where \(n_j\) here denotes the chosen mode index on the row of order \(j\), and the coefficients are analytic. The leading homogeneous harmonic polynomial of each real component vanishes on both rays. At order \(j\) it is therefore proportional to \(a^j-b^j\), and \(j\delta\in\pi\mathbb Z\). After constant rescalings we have
\[
        2\le m,\quad 2\le l,\qquad Y_j^{\rm lead}=a^j-b^j,\quad j=m,l,\qquad
        \omega=e^{-2i\delta}\ne1,\quad \omega^m=\omega^l=1 .           \tag{2}
\]
Hereafter \(Y\) denotes this two-vector. The argument permits either orientation of the coordinates; in a second use at the other face the two variables may be interchanged with rotations and the components rescaled accordingly.

### 4. Complex profile up to the sector edges

On a small product \(D_a\times D_b\) there is a holomorphic complexification \(Y(a,b)\) smooth to the two closed sectors with the stated jets. We give details for a nonanalytic wedge. Use the Riemann kernel \(R(\xi,\eta;a,b)\) with \(R_{\xi\eta}=V(\xi,\eta)R\) and value 1 on \(\xi=a\) or \(\eta=b\). It is analytic on small bidisks in all variables by iteration of the rectangular integral from \((a,b)\) with constant initial term 1. Let \(u\) denote a row of the scaled vector on the real meridian, with its own scalar potential and kernel. The analytic continuations of the following expressions are defined directly by integrals on the real meridian, along paths from zero with \(\eta=\bar\xi\):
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

### 5. Continuing from one edge into most of the missing angle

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
 L_j&=V_j(0,0)(\omega-1)\frac{j}{j+1}t^{j+1}+O(|t|^{j+2}) .
 \end{split}                                                         \tag{7}
\]
For these estimates take the supremum for \(|s|\le|t|\) and \(b\) in the fluid of radius \(C|t|\), with \(C\) large fixed, using paths to zero inside that radius of length at most a constant times the radius. Such paths exist by the smooth edges, for instance following a linear interpolation in angle between the two polar boundary angle functions with fixed interpolation fraction. The integral correction in (5) has norm \(O(|t|^2)\) there and \(G_j(b)-G_j(B(s))=O(|t|^j)\). Integration of the leading terms gives (7). Dividing row \(j\) by \(t^{j-1}\) and using unknowns \(t^2 A'_{\rm new},D'_{\rm new}\) gives a uniformly invertible matrix since \(\omega\ne1\) and the two values \(V_j(0,0)/(j+1)\) differ by (C).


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

### 6. Uniqueness of the two continuations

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
Here \(\partial_a B_1=1+O(a)\), and (7) with \(t=a+O(a^2)\) gives a scaled determinant with nonzero leading coefficient of degree two by the different \(V_j(0,0)/(j+1)\) ratios in (C). Averaging changes the scaled entries by \(O(|a|^3)\) or smaller, by flat root differences and \(O(|a|^{j-2})\) second derivative bounds from interior disks. This proves the inverse bound. By (8) the scaled right side is \(O(M|a|^{p+3}/(p+1))\), whence
\[
 |\Delta B|+|\Delta D|\le C_6 M |a|^{p+1}/(p+1).
\]
Returning to either original pair of equations gives \(M\le C_7 M/(p+1)\). Choosing \(p\) large proves equality on the ray. Holomorphic uniqueness gives equality on the overlap near zero. Equivalently one can truncate both additions within their covered angles, with \(\delta/2<\delta''<\delta'\), using just the connected central overlap.

Thus \(F\) extends to a punctured disk and is bounded there, so zero is removable. Since the components before constant rescaling were real, diagonal reflection gives \(G\) holomorphic on a disk as well (each component is its reflected \(F\) times a constant of modulus one). Equation (4) on a full small bidisk now gives the joint holomorphic continuation, agreeing by the same integral uniqueness on the original sector product. The two smooth real wall arcs are analytic through zero. Indeed for the first component after substitution \(b=a v\) and division by \(a^m\), the implicit roots near 1 and \(\omega\) are analytic in \(a\) across zero. Each smooth arc on both sides satisfies \(\bar a=b(a)\) with its corresponding root by the tangent and uniqueness. This complex equation has real rank one at zero because \(b'(0)\) has modulus one. A real component after a constant rotation with nonzero differential defines a real analytic curve containing the arc, hence equal to it near zero. Rotating these analytic curves at positive radius proves analyticity of both original wall patches at the circle.

Finally the actual three-dimensional fields have analytic continuation through their respective analytic patches by analytic elliptic boundary regularity for the Dirichlet problem with analytic coefficients, analytic boundary and zero data (Morrey and Nirenberg). They agree in the open common sector and hence as germs throughout a neighborhood of each point of the rim. These local germs give a common solution on a neighborhood of the circle by uniqueness of analytic continuation on overlapping sufficiently small balls centered on the circle, or by shrinking to a finite family of overlapping normal tube charts. This last use of the original fields avoids an assumption of convergence of continued mode series beyond a wall.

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



