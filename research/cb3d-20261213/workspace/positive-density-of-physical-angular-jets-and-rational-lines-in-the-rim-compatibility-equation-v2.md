# Positive density of angular jets and a rational line forced by the actual plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take any \(k>0\) and unit \(d\). Suppose two original realizers \(A,B\) have equal full complex far fields. Suppose their entire walls have a transverse intersection along a circle of positive radius \(R\), with that circle on the boundary of the unbounded common fluid. In some small open tube of the **whole circle** assume that the two wall patches are surfaces of revolution about its axis. Outside this tube neither the bodies nor the data have any prescribed symmetry. The plane can have any direction. There is no hypothesis that complete circles in the fluid give a connecting passage from this tube to the end.

Write \(U\) for the common total on the union of the local fluid sides. Use cylindrical coordinates \((r,\theta,z)\) with the circle at \(r=R,z=0\). Define
\[
       u_n(r,z)=\frac1{2\pi}\int_0^{2\pi} U(r,\theta,z)e^{-in\theta}\,d\theta
                                      \quad(n\in\mathbb Z).
\]

Define \(j_n\) as the first nonzero total degree in the meridian Taylor expansion of \(u_n\) at \((R,0)\), with infinity for absence. Let
\[
        S_N=\{1\le n\le N:\min(j_n,j_{-n})\le N\}.
\]
Either the two real components of \(u_0\) are linearly independent on the local sector or
\[
                 \liminf_{N\to\infty}\frac{\#S_N}{N}>0 .             \tag{1}
\]
Both the mode index and the jet degree in this bound are cut off at the same \(N\).

Write \(\delta=p\pi/q\) in lowest terms for the angle between the boundary rays of the omitted material overlap sector in the meridian, \(0<\delta<\pi\). Rationality follows in the proof. There is a real polynomial \(P(j,n^2)\) from the two meridian wall jets through degree \(q+1\), the radius and \(k\), specified by the recurrence below. It vanishes at every first order \(j\) of a nonzero real meridian solution obtained from a real or imaginary part, or a real combination thereof, of \(u_n\). If the zero-mode components are dependent then either the polynomial vanishes identically or
\[
                 P(an+b,n^2)\equiv0\quad\text{for some }a,b\in\mathbb Q,
                          \quad a\ge0 .                              \tag{2}
\]
If the zero-mode components are independent, \(P(j,0)\) must have at least two distinct positive integer zeros divisible by \(q\), or be identically zero.

Here are more explicit restrictions for \(q=2,3,4\), including a further order for the right angle. Put \(Q=q\) for \(q=3,4\) and \(Q=4\) for \(q=2\). Use a local holomorphic polynomial coordinate
\[
          (r-R)+iz=f(w),\qquad f(0)=0,\quad |f'(0)|=1,\quad
                         w=s e^{i\phi},
\]
ordering the rays counterclockwise. Up to degree \(Q\) in \(s\), straighten the first wall to \(\phi=0\), the second to \(\phi=\delta+\eta s^Q\). This normalization is possible for equal columns as shown below. Define
\[
 \begin{split}
 V_n(w,\bar w)&=-\tfrac14 |f'(w)|^2
               [ k^2+(1/4-n^2)(R+\Re f(w))^{-2}],\\
 h&=Q-2,\quad c_n=[w^h\bar w^0]V_n,\quad
 B_0+B_1 n^2=-\frac h{h+1}\Im\!\left[(e^{ih\delta}-e^{iQ\delta})c_n\right].
 \end{split}
\]
The coefficients denote ordinary power-series coefficients in \(w,\bar w\). Then
\[
               \eta(j+1)(j+Q-1)=B_0+B_1 n^2                         \tag{3}
\]
at all the above orders. In particular:

* If \(\eta=0\), then \(B_0=0\). For incidence not parallel to the axis one must have \(B_1=0\) as well.
* If \(\eta\ne0\), the local mean has dependent components, and no path from the local common sector to infinity in **either** own fluid can consist of points whose complete rotation circles are in that same fluid. There are two possibilities. First, \(B_1=0\) and \(B_0=\eta(j_*+1)(j_*+Q-1)\) for a fixed positive multiple \(j_*\) of \(q\). All present orders equal \(j_*\) and the complex leading transverse sine coefficient around the circle cannot take values in a single real line through zero. Second, \(B_1\ne0\) and necessarily
\[
        B_0=-\eta(Q/2-1)^2,\qquad B_1=\eta a^2,\qquad
                              a\in\mathbb Q,\ a>0 .                  \tag{4}
\]
The average \(u_0\) is zero in the tube. Every present order satisfies \(j+Q/2=a|n|\). 
* For \(q=3,4\) with \(\eta B_1\ne0\), the unbounded common fluid itself contains a bounded connected component of the nonvanishing set of the common field, also a whole nonvanishing component in each own fluid. In fact some fixed rotation about the circle axis multiplies the entire local total by \(-1\).

The conclusions are necessary conditions at a locally rotational rim and do not assume rotational symmetry away from it. No general uniqueness conclusion is drawn from them.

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


### 2. A sparse filter using only physical rotations near individual points

Suppose (1) fails and work along a sequence \(N\to\infty\) with \(s_N=\#S_N=o(N)\). In the connected own exterior \(G_A\) let \(L\) be the infinitesimal rotation, equal to \(\partial_\theta\) off the axis, and set
\[
                 V^{[N]}=\prod_{m\in S_N}(1+L^2/m^2)U_A .
\]
These fields solve the Helmholtz equation by commutation and do not involve any new illumination. There is a bound \(\exp(o(N))\) on each fixed interior compact set, including first derivatives. Indeed short complex rotations about each point in that compact set are available on a uniform small angle disk by interior analyticity and finite covering. Thus \(|L^{2b}U_A|\le C^{2b+1}(2b)!\) there. A term using \(b\) factors has denominator at least \((b!)^2\); the binomial bound gives \(C(1+4C^2)^{s_N}\). Ordinary interior estimates on slightly larger compact sets give the derivative assertion.

On a smaller fixed ball in \(O\) from (B), all complete orbits stay in a compact interior portion of the local fluid. Analyticity and compactness on those orbits give \(|u_n|\le C e^{-\gamma |n|}\) for some \(\gamma>0\), by shifting the periodic Fourier contour a fixed small distance. Together with (B) this shows
\[
              \sup |V^{[N]}-u_0|\le C e^{-cN}                       \tag{5}
\]
on that ball. In detail, each frequency \(0<|n|\le N\) not killed by the filter has \(j_n>N\). For \(|n|\le N\) its multiplier is bounded by \((2N^2)^{s_N}/(s_N!)^2=\exp(o(N))\), using \(x\log(1/x)\to0\) as \(x\downarrow0\), with value one for the empty product. For \(|n|>N\) replace \(N\) in the numerator by \(|n|\) and bound the additional factor by \(\exp(2s_N|n|/N)\). The exponential angular decay absorbs this factor, proving (5). The finite differentiations are valid on these compact orbits. The estimate holds for derivatives on a smaller ball by the equation.

A sequence of Helmholtz solutions with these subexponential compact bounds and exponential smallness on a fixed ball has exponential smallness on every fixed compact subset of the connected open domain, with possibly smaller positive rate. To see this, lift by multiplication by \(e^{kt}\) in an extra variable. The normalized squared volume means of a harmonic function on concentric balls are log convex in the logarithm of radius by orthogonal homogeneous harmonic expansion, including for complex values. A middle norm is bounded by positive powers of the smaller and larger norms. Hence exponential smallness on the smaller ball and a subexponential bound on the larger one give exponential smallness on the middle ball. Use finite chains within compact tubes along paths, with radii \(r,2r,4r\) and center step at most \(r\), then take interior estimates and finite coverings.

Apply this to \(LV^{[N]}\), small by (5). If the local mean is real after multiplication by a constant unit scalar \(\gamma_0\), also apply it to \(\Im(\gamma_0 V^{[N]})\). On any compact annulus sufficiently far out the rotation average of \(V^{[N]}\) is exactly that of the true field, by integration of angular derivatives. Denote the latter average by \(M\). Angular integration of the small derivative gives \(V^{[N]}-M=O(e^{-c' N})\) uniformly on the annulus. Thus \(\gamma_0 M\) is real on the end. But there
\[
             M=p_c e^{ik d_z z}J_0(k\sqrt{1-d_z^2}\,r)+s_0 ,
\]
where \(p_c\) is the plane phase at the center, \(d_z\) its axial direction component, and \(s_0\) the averaged outgoing wave. This follows by integrating the incident exponential. On the axis the decaying scattered term gives a contradiction if \(d_z\ne0\), by choosing a sequence of heights with nonreal rotated plane phase. Otherwise \(\gamma_0 p_c\) must be real and the rotated \(s_0\) is a real outgoing wave, hence zero by incoming and outgoing asymptotics and Rellich uniqueness.

In the remaining case \(M=p_c J_0(kr)\) on the end. This formula is entire on real three-space and solves the equation, being a plane average. Apply the same propagation argument **back from the annulus** to \(V^{[N]}-p_c J_0(kr)\) on \(G_A\). By (5) the local mean agrees with that entire function on a ball, then throughout the local union sector by continuation of the mean. This contradicts the two transverse wall arcs since the radius varies on at least one of them, and \(J_0\) cannot vanish on a real interval. This proves (1) in the dependent case.

### 3. Constructing the polynomial for every denominator

At least one mode is present by continuation from the incident end. Take any nonzero real combination of the two real quadratures of \(u_n\) and multiply by \(\sqrt r\). Its meridian order \(j\) is finite by Section 1 and unchanged by the weight. The leading homogeneous polynomial is harmonic by (A) and vanishes along both tangent rays. A nonzero linear polynomial would give just one line, so \(j\ge2\). A harmonic homogeneous polynomial of degree \(j\) with a zero on the first ray is a multiple of \(s^j\sin(j\phi)\) in polar coordinates with that ray at zero. This proves rationality of the angle and \(j\in q\mathbb N\).

Make a holomorphic polynomial coordinate \(f\) as in the statement, first through degree \(q+1\). After the initial rotation, at step \(l=1,\ldots,q\) compose on the right with \(w\mapsto w+c w^{l+1}\). This subtracts \(\Im c\) and \(\Im(c e^{il\delta})\) from the two angular coefficients at degree \(l\) provided all preceding angular corrections have vanished. Indeed the argument shift is \(s^l\Im(c e^{il\phi})\) to leading order and the radial change is \(O(s^{l+1})\). The angular expansions on each ray exist by smooth regular parametrization using positive radius. The two real adjustments are independent up to \(l=q-1\). At \(l=q\) straighten just the first, choosing the still free real part zero. Write \(\eta_q\) for the remaining second coefficient. Higher terms play no role here.

In this coordinate the weighted real solution \(Y\) satisfies \(Y_{w\bar w}=V_nY\) by conformal transformation of (A). Normalize the term of order \(j\) to \(\Im w^j\). Recursively construct the homogeneous terms through \(j+q\). At step \(l=1,\ldots,q\) form the degree \(j+l-2\) part of \(V_nY\) from previous terms and integrate every monomial \(w^a\bar w^b\) to
\[
                w^{a+1}\bar w^{b+1}/((a+1)(b+1)).
\]
An absent input gives zero. Denote this particular term by \(T_l\). Add a harmonic combination of \(\Re w^{j+l},\Im w^{j+l}\). Its cosine coefficient is \(-T_l(1)\) from the first boundary. For \(l<q\) the sine coefficient is uniquely fixed by vanishing at \(\delta\), as \(\sin((j+l)\delta)=(-1)^{jp/q}\sin(l\delta)\ne0\). At \(l=q\) the remaining condition is
\[
       \eta_q j+(-1)^{jp/q} T_q(e^{i\delta})-
                              \cos(q\delta)T_q(1)=0,                 \tag{6}
\]
where evaluations use \(w,\bar w\) conjugate. The first term accounts for shifting the leading sine.

This defines a polynomial test without needing a different recurrence for each \(j\). Keep each monomial with a tag recording \(j\) added to one exponent, so the forms are \(w^{j+a}\bar w^b\) and \(w^a\bar w^{j+b}\) with nonnegative \(a,b\). Products with \(V_n\), integration, and the harmonic additions preserve these forms. At the second ray every term has the same factor \((-1)^{jp/q}\) which cancels in determining the sine coefficients and in (6). Thus the coefficients are rational in \(j\) and polynomial in \(n^2\), with only positive integer shifts of \(j\) in denominators apart from fixed nonzero constants. Clear denominators by their product to form \(P(j,n^2)\), using the normalized coordinate just chosen. This finite calculation uses only the stated jets. In the independent zero-mode case the uniqueness up to scale of the leading sine gives two distinct orders, by canceling a leading term if necessary; finite order of a nonzero combination follows from Section 1.

Suppose now (1) holds and \(P\) is not identically zero. For arbitrarily large \(N\) at least \(c N\) distinct integers \(1\le n\le N\) have some positive integer \(j\le N\) with \(P(j,n^2)=0\), for a fixed \(c>0\). Discard \(n<c N/2\), keeping at least \(c N/2\) and \(j/n\le2/c\). For all sufficiently large positive real \(x\), the real roots in \(y\) of \(P(y,x^2)=0\) form finitely many real analytic branches \(y=g(x)\). Indeed factor the nonconstant-in-\(y\) part without repetitions over \(\mathbb R(x)\), and omit the finitely many roots and poles of the scalar factors, leading coefficients and nonzero discriminant. The implicit real branches then order globally on the remaining ray. If there is no such part the integer count is impossible.

Each branch has either \(g''\equiv0\) or \(g''\) eventually of one strict sign. To see this, implicitly differentiate twice on its irreducible factor over \(\mathbb R(x)\). The numerator after clearing denominators is either divisible by that factor or relatively prime to it, in the latter case excluding common zeros beyond finitely many \(x\) by the polynomial Bézout identity over \(\mathbb R(x)\). One branch accounts for a positive fraction along a subsequence of \(N\)'s. Infinitely many pairs of its integer points have first-coordinate gap at most some fixed integer by the count on \([cN/2,N]\). Its derivative is eventually bounded since it is eventually monotone and the ratios \(g(n)/n\) stay bounded along an unbounded sequence. Indeed divergence to either infinity would force the ratios to diverge by integration. Slopes of these pairs therefore lie in a finite set of rationals. A strictly monotone derivative precludes repetition of a slope on disjoint successive intervals by the mean value theorem. Thus the branch is affine, with rational slope and intercept by the integer points and nonnegative slope by positivity along the sequence. This proves (2).

### 4. The first restrictions for small denominators

When \(q=2\), \(T_2\) comes just from the real constant \(V_n(0)\) times the leading sine. It is radial times that sine and gives zero on both rays, so (6) forces \(\eta_2=0\). Continue the coordinate adjustment through \(l=3,4\) to get the asserted normalization. Use \(\eta=\eta_Q\) for all three cases.

At the \(Q\)-th step only the potential terms \(c_n w^h+\bar c_n\bar w^h\) can contribute a mismatch at the two rays apart from the shift \(\eta\). Indeed the degree \(j+1\) field term vanishes. For \(Q=4\) the radial quadratic potential times the leading sine yields a radial multiple of that sine after integration. The constant potential times the degree \(j+2\) field term gives another such radial correction. For \(q=2\) this field term can also have a free sine of degree \(j+2\), but its integral against the constant still vanishes on both rays. These exhaust the inputs at this step.

For the two indicated terms multiplying the leading \((w^j-\bar w^j)/(2i)\), evaluation of the particular integral at a ray \(\phi=0,\delta\) gives
\[
  \cos(j\phi)\Im(c_n e^{ih\phi})
           \left(\frac1{j+h+1}-\frac1{(h+1)(j+1)}\right).
\]
Indeed the two monomials carrying \(c_n\) have angular factors \(e^{i(j+h)\phi}\) and \(e^{i(h-j)\phi}\), equal on these rays, and those with \(\bar c_n\) give their conjugate contributions. The bracket is \(hj/((h+1)(j+1)(j+h+1))\). Subtracting the first-ray value times the cosine of \((j+Q)\delta\) at the second ray and including the shift gives (3).

For \(\eta=0\), a nonzero linear polynomial \(B_0+B_1 n^2\) permits at most one absolute index. By (1) the mean must have independent real components, so \(B_0=0\) and only the mean is present. Then \(LU_A=0\) locally and hence everywhere by continuation. Rotating the field on the end and taking the difference, two planes related by any such rotation differ by a decaying function, forcing their wave vectors equal. Thus the incidence must be axial.

If \(\eta\ne0\), (3) allows at most one positive order at each absolute index, so the zero-mode components cannot be independent. Apply the integer count argument of Section 3 to (3) itself. Writing it as
\[
         (j+Q/2)^2=(B_1/\eta)n^2 + B_0/\eta+(Q/2-1)^2 ,
\]
a constant positive-order branch would mean \(B_1=0\). We address this possibility separately below.

If \(B_1=0\), the only possible order is the same positive \(j_*\in q\mathbb N\) for every present mode. This gives exactly the first alternative for \(\eta\ne0\) in the statement. The degree \(j_*\) transverse Taylor term of the weighted field is \(A(\theta)s^{j_*}\sin(j_*\phi)\) with smooth \(A\), by Fourier uniqueness on the circle and the harmonic leading form. If \(A\) took values in a real line through zero, rotate the field by a constant phase to make that coefficient real. Its imaginary part has all transverse jets through degree \(j_*\) zero. Every angular Fourier coefficient of that part solves the same mode equation and has the same two zero boundaries, so must vanish identically: any nonzero real component would have finite order greater than \(j_*\), contradicting (3), which applies also to combinations at indices \(n,-n\) by the identical equation. The actual total would then be real after a phase rotation on an open set, impossible by continuation to the incident plane and decaying correction.

If \(B_1\ne0\), the affine branch has positive slope \(a\). Comparison of coefficients gives \(b=-Q/2\) and (4). Hence \(j+Q/2=a|n|\) on all present modes and \(u_0=0\). For \(q=Q\) this says \(2a|n|/Q\) is an odd integer. Rotation by \(2\pi a/Q\) therefore gives the negative of the whole local field by Fourier uniqueness.

In both cases with \(\eta\ne0\) the local mean has dependent components. For either \(H=A,B\) the points with complete rotation circle in \(G_H\) form an open set by compactness of the rotation group. Its component containing the end has an analytic rotation average of \(U_H\). If a path of such points connected the local common sector to the end, this mean would agree with \(u_0\) on a local open set and be real up to the same phase throughout that component. The end argument in Section 2 gives the impossible axial behavior when \(d_z\ne0\), or the Bessel function on the end otherwise. In the latter case continuation back on the component then gives the same contradiction on the transverse arcs.

Finally, whenever the indicated negative rotation \(g\) occurs, choose a nonzero point in the local common sector. It exists by continuation from the incident end. Its nonzero component in \(G_A\) is contained in the unbounded common fluid \(E\): on the relative frontier of \(E\) in \(G_A\) the total vanishes by agreement in \(E\) and the trace on \(B\). The same argument with \(A,B\) reversed shows both nonzero components are precisely the same component in \(E\). On the component of \(G_A\cap g^{-1}G_A\) containing the point, continuation gives \(U_A(gx)=-U_A(x)\). This component is bounded. Otherwise it contains the full end, contradicting the sum of the two incident planes being decaying there (already along the rotation axis the planes coincide). On its relative frontier in \(G_A\), \(gx\) is on the wall of \(A\), so \(U_A(x)=0\). Thus the chosen nonzero component cannot leave the bounded component of the intersection. This proves the final assertion.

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


