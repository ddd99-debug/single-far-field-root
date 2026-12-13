# High frequency identification against nonconvex competitors from one upstream graph

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a smooth convex reference \(A\) with positive principal curvatures everywhere. Suppose distinct smooth original \(B_j\ne A\) match its full complex column for \(k_j\to\infty\), \(d_j\in S^2\), and put \(h=k_j^{-1}\). In each experiment choose one supporting point \(y_j\) of \(B_j\) furthest upstream, with material normal \(N_j=-d_j\). Use orthonormal coordinates \(x=y_j+(z,r)\) with last axis \(N_j\). Suppose on a fixed disk about zero the wall has a graph \(r=b_j(z)\) through \(y_j\), with all vertical half-lines strictly above it in \(G_{B_j}\).

* If these graphs have a uniform \(C^1\) bound and common modulus of continuity of their gradients, and the true totals \(U_{B_j}\) have a uniform local \(L^2\) bound in a fixed ball containing the housing of the comparison with clearance, then every \(C^1\) limiting graph agrees near its center with the upstream face of the correspondingly positioned reference. This holds for joint subsequential limits of the frames and graphs.
* Under the same geometry suppose on a fixed smaller disk \(D_0\)
\[
      \|\nabla b_j(\cdot+s)-\nabla b_j\|_{L^2(D_0)}
                       \le C |s|^{1/2}\qquad(0<|s|\le h).
                                                               \tag{U1}
\]
Then the true norms in that ball must tend to infinity. If, moreover, for some fixed \(\tau,c>0\)
\[
             N_j\cdot\nu_{B_j}\ge c\qquad
                   \text{on the entire part of the wall with }r>-\tau ,
                                                               \tag{U2}
\]
those norms must grow faster than every power of \(k_j\). The normal \(\nu_{B_j}\) points out of the material.
* In particular for fixed cap radius and \(C^{1,1/2}\) bound, at all sufficiently high frequencies **no different weakly star-shaped competitor with even one such upper graph** gives the same measurement, in any direction. There is no curvature bound or convexity assumption, no uniform positivity of the star-shapedness, and no hypotheses on other parts of this competitor's wall beyond the star condition and original assumptions. For general topologies the superpolynomial conclusion applies, for example, to any competitors in a compact family of smooth embedded walls with connected material and exterior.

The original conjecture, allowing arbitrary walls at every positive frequency, remains open. Only the single full column at each actual parameter is compared. Below \(D_0\) is centered at zero and has positive radius. The housing can be the one frequency-independent ball of the appended proof.

## Proof

### Uniform estimates only above a level

Pass to a subsequence with convergent \(y_j\) and frames and locally \(C^1\) convergent graphs, using the appended housing, compactness and the gradient hypothesis. Work in the stated frames, so the direction is \(d=-N\) with \(N\) the upward unit vector, and the incident wave is \(p=e^{-ir/h}\) up to a unit phase. We write \(A_*\) for the fixed limiting placement of \(A\). On a sufficiently small fixed disk the graph gradients have norm less than \(1/20\). We can assume this throughout after shrinking. Write \(U=U_{B_j}\) and extend it by zero inside its material. Put \(q=h\partial_\nu U\), taken on the fluid side. In distributions
\[
    (h^2\Delta+1)U=h q\,dS,\qquad
    \operatorname{div}T=\tfrac12\nu |q|^2\,dS,\qquad
    T=\Re(h\nabla U\otimes h\nabla\bar U)-\tfrac{h^2}4\Delta|U|^2 I .
\]
These elementary identities use the zero trace, as in the appended support limit proof. In particular \(\tfrac{h^2}4\Delta |U|^2=(|h\nabla U|^2-|U|^2)/2\).

Under the uniform \(L^2\) hypothesis, integration of this last identity against cutoffs gives the same local bound for \(h\nabla U\). All estimates extend to any fixed larger ball since the actual totals there outside the housing agree by Rellich with those of the fixed reference, uniformly bounded with their scaled gradients by the elementary star multiplier in the appendix. Testing the stress against a cutoff times \(N\) on the one-sided region over the graph gives a local uniform \(L^2(dS)\) bound for \(q\) there. More explicitly use only \(U\) above \(b_j\), zero elsewhere in the disk cylinder. It satisfies the same identities there with just the upper graph source. The cutoffs can have fixed derivative bounds and include compact subdisks of the graph. This does not demand clearance from a different wall just underneath.

Under (U2) even a polynomial \(L^2\) bound suffices to give these uniform estimates in a smaller top slab. We give details since there is no regularity assumption on the lower obstacle. For fixed levels \(-\tau<u<v<0\) use
\[
                   f=(r-u)_+^5(1+\epsilon |z|^2).
\]
Inside a fixed large ball about the frame origin the Hessian is nonnegative for sufficiently small fixed \(\epsilon>0\) and dominates \(c_{u,v}I\) for \(r\ge v\). Indeed in the positive region, with \(t=r-u\), its horizontal block is \(2\epsilon t^5 I\), mixed block \(10\epsilon t^4 z\), and vertical entry \(20t^3(1+\epsilon |z|^2)\). The gradient has nonnegative normal component on the wall by (U2) for small \(\epsilon\). Cut the gradient vector field off in a fixed outer annulus beyond the housing. In the stress identity the annular terms cost \(O(1)\) by the fixed reference bound. Integrating the scalar part twice onto the cutoff divergence costs at most \(C h^2\int_{r>u}|U|^2+O(1)\) in the ball. The boundary pressure term has favorable sign. Thus
\[
      \int_{r>v}|h\nabla U|^2\le C_{u,v}
                              \left(1+h^2\int_{r>u}|U|^2\right)
\]
within a common ball containing the housing, with the fixed outer annulus absorbed into the constant. For any higher level \(v'<0\), testing the scalar identity with a cutoff equal to one above \(v'\) and supported above \(v\) gives the same bound for \(\int_{r>v'}|U|^2\). A finite iteration through nested levels, as many times as the polynomial requires, gives uniform bounds above \(-\tau/2\). Shrink the graph disk well inside this slab. The local estimate for \(q\) follows as before.

Henceforth use only the uniform bounds in the indicated upper region. In the star-shaped case \((x-o_j)\cdot\nu\ge0\) for a center in the closed material, and the appended radial multiplier gives the uniform bound with no dependence on any interior ball. For smooth compact families the graph and (U1) follow from uniform charts and curvature. To check (U2), a violating sequence with heights tending to the support level would give a limiting point of support with normal different from \(N\), impossible on a smooth one-sided wall. Local uniform charts about the top point also put the entire upper ray of the graph in the exterior on a sufficiently small common disk, since the graph and the support plane are close there.

### The two graph transforms

Use upper and lower directions \(\omega_\sigma=(\xi,\sigma\alpha)\) with \(\xi\) in a small open disk about zero, \(\alpha=(1-|\xi|^2)^{1/2}\), and \(\sigma=\pm1\). Label the line through \((z,r)\) by \((Z,\xi)\), where
\[
                        Z=z-r\,\xi/(\sigma\alpha)
\]
is its intersection coordinate at height zero. Take any smooth complex test \(a(Z,\xi)\) supported close to \((0,0)\). The corresponding rays near height zero meet the graph once and stay in its upper fluid thereafter when followed upwards. Indeed the projected graph map \(z\mapsto z-b_j(z)\xi/(\sigma\alpha)\) has derivative close to the identity and sends zero to zero. Up to height zero the intersection and segment stay inside the disk by the slope bound. Above zero there is no obstacle. Fix a large height \(H\) with the whole slab \(H\le r\le H+1\) strictly beyond the housing. Define
\[
 \begin{split}
  J_j&=(1+|\nabla b_j|^2)^{1/2},\qquad w_j=J_j q(z,b_j(z)),\\
  Q_\sigma(\xi)&=(2\pi h)^{-1}\int
       e^{-i(z\cdot\xi+\sigma\alpha b_j(z))/h}
       a(z-b_j(z)\xi/(\sigma\alpha),\xi) w_j(z)\,dz .
 \end{split}                                                     \tag{U3}
\]
Fix a smooth compact localization of \(w_j\) equal to one as multiplier on a neighborhood of all tested feet. All measures below can be taken on common subsequences by the local \(L^2\) bounds.

For each \(R\in[H,H+1]\) the following difference tends to zero in \(L^2(dR\,d\xi)\):
\[
 Q_\sigma(\xi)-(2\pi h)^{-1}\int e^{-i(z\cdot\xi+\sigma\alpha R)/h}
     a(z-R\xi/(\sigma\alpha),\xi)
             (h\partial_r U+i\sigma\alpha U)(z,R)\,dz .              \tag{U4}
\]
To see this apply Green's identity divided by \(h\) with test
\[
    W=e^{-i\omega_\sigma\cdot x/h}(a+h a_1),
              \qquad 2i\omega_\sigma\cdot\nabla a_1=\Delta a .
\]
Here \(x\) is in the moving coordinates, \(a=a(Z,\xi)\) along the lines, and \(a_1\) has zero value at \(r=0\). The transport preserves the tube support and all derivatives are uniformly bounded on this fixed height range. The residual is \(O(h^3)\). Use the region above the graph until \(r=0\) and the free slab above zero, up to \(R\), or cut integrals off beyond the tube. In detail at small nonpositive heights down to the minimum graph level in the chart the tube stays strictly inside the chart, and one may extend the small graph smoothly with a cutoff to zero near its edge, using just the portion in the tube. No other wall is touched there. The bottom term is \(-qW\) since the trace vanishes. The volume error with the normalization in (U4) is \(O(h)\) by Cauchy–Schwarz. The top amplitude corrections and their derivatives are \(O(h)\) in the indicated norm by Plancherel with smooth symbols and the volume bounds in the slab. Equivalently integrate their quadratic kernels in \(\xi\) to obtain bounds \(C_L h^{-2}(1+|z-z'|/h)^{-L}\) before the small factors. The bottom amplitude correction costs \(O(h)\) in \(L^2(d\xi)\) by the same kernel bound, since
\[
   \left|\nabla_\xi\big((z-z')\cdot\xi
                +\sigma\alpha(b_j(z)-b_j(z'))\big)\right|
                      \ge \tfrac12 |z-z'|
\]
and all higher derivatives are \(O(|z-z'|)\). Integration by parts takes place only in \(\xi\). This proves (U4), including at the uppermost graph points.

Let \(\lambda_\sigma\) be the end line measure with these velocities in this slab, in coordinates \((Z,\xi)\). We use the convention that the interior measure on each oriented line is ordinary length times its line measure. By (U4)
\[
          \lim\int |Q_\sigma|^2\,d\xi
                       =\int 4\alpha |a(Z,\xi)|^2\,d\lambda_\sigma . \tag{U5}
\]
Indeed average in \(R\) with a smooth nonnegative weight of integral one supported inside the slab. The right transform of (U4), modulo its unit height phase, is the unitary horizontal Fourier transform with a smooth symbol. By the free interior measure identities in the appendix its squared norm uses
\(|a|^2|\omega_r+\sigma\alpha|^2\) on unit momenta with horizontal component \(\xi\). This also follows by expanding the square, replacing the amplitude at \(z'\) by its value at \(z\) with Schur error \(O(h)\), and applying the interior measure to the resulting horizontal operator and vertical derivatives. Vertical momentum can be cut off above a large constant with vanishing limiting error by the local scaled Sobolev estimates at every order. The opposite sign drops out and \(d\text{length}=dR/\alpha\) gives (U5).

On this slab \(U\) agrees with the true reference field. Thus \(\lambda_-\) consists only of parallel rays of direction \(d\) with area on their transverse labels. On the upper cone \(\lambda_+\) consists exactly of the reflected rays of \(A_*\) with weight \((-d\cdot n)dS_{A_*}\) at each emitting point of material normal \(n\). These are the free-end conclusions of the appended convex limit proof. They apply in the converging frames by applying that proof in the original coordinates and changing the line labels by the convergent rigid motions. More explicitly, localized phase space tests pulled back by those motions converge in smooth norms with common compact supports. The limiting direction in the transformed frame is \(-N\). The possible forward contribution is outside the upper cone.

Write \(b=\lim b_j,\ J=(1+|\nabla b|^2)^{1/2},\ n=(-\nabla b,1)/J\). Take a semiclassical measure \(\mu(dz\,d\eta)\) of the localized \(w_j\) in horizontal position and momentum. Direct evaluation on the graph gives
\[
 \lim\int |Q_\sigma|^2\,d\xi
   =\int \frac{|a(z-b(z)\xi/(\sigma\alpha),\xi)|^2}
                       {1-\sigma\nabla b(z)\cdot\xi/\alpha}\,d\mu(z,\eta),
 \qquad        \eta=\xi+\sigma\alpha\nabla b(z).                    \tag{U6}
\]
Here use the unique inverse for each sign on the small disk, with test zero off its image. For verification, expand the square and use the same uniform kernel estimate as for (U4). The region \(|z-z'|>Lh\) has uniformly small operator norm as \(L\to\infty\). Within \(Lh\) replace the amplitude product by its limiting diagonal value and \(b_j(z)-b_j(z')\) in the phase by \(\nabla b(z)\cdot(z-z')\). At fixed \(L\) the errors in the normalized integrands after removal of the prefactor are uniformly \(o(1)\) by \(C^1\) convergence. Schur's test controls these errors. Changing variable to \(\eta\) gives the displayed positive Jacobian. The limiting kernel has the same rapid tail in \(|z-z'|/h\). Although its symbol need only be continuous in \(z\), it can be uniformly approximated with all the finitely needed momentum derivatives by smooth symbols, with a small operator norm error by the same tail bound. This proves (U6) from the definition of the measure. The existence and positivity statement for bounded \(L^2\) sequences is the same interior semiclassical measure theorem used in the appendix, here in two dimensions without an equation.

### Determining the support point and a whole neighborhood

The maps from \((z,\xi)\) to line coordinates and to \((z,\eta)\) are local homeomorphisms in the tested sets. This follows from the small gradient bound and from the two explicit changes of variable. Combine (U5) and (U6), using polarization and compact localization. In \((z,\eta)\) coordinates the line measure on each side is exactly
\[
                       \frac{d\mu}{4J|n\cdot\omega_\sigma|}.           \tag{U7}
\]
Shrink the domain so both sign charts about \((z,\eta)=(0,0)\) are available. Equal \(\eta\)'s mean equal restrictions of the two momenta to the tangent graph, so the corresponding velocities are reflections and the absolute normal factors coincide. Consequently on a neighborhood of the central line the outgoing measure is *precisely* the specular image of the incoming one. The input has \(\xi=0\) and \(\eta=-\nabla b\), with weight \(dz=(-d\cdot n)dS_b\). Thus for all \(z\) sufficiently close to zero the line through \(x=(z,b(z))\) with direction \(e=d+2a_0n,\ a_0=-d\cdot n>0\), is the measured reference line of that direction. Indeed this holds almost everywhere by the positive input weight and the description of \(\lambda_+\), then everywhere by continuity. Locally its outgoing weight is exactly \(a_0 dS_b\), with no extra part in an open neighborhood in line space by (U7).

Let \(x_A(n)\) denote the reference inverse Gauss map for \(A_*\). We have
\[
                      x=x_A(n)+t e .
\]
Here \(n\) is near \(N\). The continuous map \(z\mapsto n(z)\) is injective near zero since the same \(n\) would give the very same line and near-vertical lines meet the small-slope graph only once in the disk. By invariance of domain its image is open. On a smaller connected neighborhood of \(N\), \(t\) is a \(C^1\) function of \(n\) by solving the graph equation along this line, transverse by \(n\cdot e=a_0\). Differentiate the parametrization and dot with \(n\). Since \(n\cdot de=2\,da_0\) and \(n\cdot dx_A=0\), we get \(a_0\,dt+2t\,da_0=0\), so \(t=c_0/a_0^2\). In particular \(x(n)\) is smooth. Writing \(s=x\cdot n\), \(s_A=x_A\cdot n\), we have
\[
  s=s_A+c_0/a_0,\quad x=s n+\nabla_{S^2}s,\qquad
  R=dx=R_A+c_0(2I/a_0+2\,da_0\otimes da_0/a_0^3),\quad R_A=dx_A .
\]
These equalities use the spherical metric on tangent planes and do not require convexity of the graph.

The measured line labels are identical as functions of \(n\) and the direction alone determines \(n\). By (U7) and the area formula for the smooth injective map \(n\mapsto x\), \(|\det R|=\det R_A\) first almost everywhere and then everywhere. To localize this comparison one may restrict to directions in a small open neighborhood of \(-d\) whose unique reference lines stay in the common chart of (U7), and to the corresponding inverse image about the center. Each such line has just one graph foot in the chart. Thus \(R\) is nonsingular. At the central point the graph has a maximum, since \(b_j\le0\) and \(b_j(0)=0\). Its now smooth second fundamental form for the upward normal is semidefinite with the convex sign there, so \(R(N)\) is positive definite. Strict determinant monotonicity at \(N\) gives \(c_0=0\). This proves the first claim, in particular identifying the supporting point in space.

### The gap with a half-order gradient estimate

Under (U1), assume that the claimed divergence fails. Pass to the bounded subsequence, or, under (U2), to a polynomially bounded subsequence and use the upper estimates above. In either case the first claim applies using just those estimates. Return to fixed world coordinates. Near the identified point the fixed reference cap and moving lower cap now have the geometry of (2) of the appended gap proof, with the following minor chart detail. One may keep the moving graph coordinates throughout the real-variable estimates, writing \(r=a_j(z)\) for the cap of \(A\) in those frames. We have \(a_j\to b\) smoothly and \(b_j\to b\) in \(C^1\). All upper graphs over a smaller disk are strictly above the lower graphs: the strict support inequalities (1) of that proof hold for *arbitrary* different competitors, by the appended illuminated half-space theorem. The upper rays are in the unbounded joint exterior. The caps of \(A\) contain a common fixed spatial subpatch about the limiting tip, which becomes analytic by nonvanishing conormal and equality to the other field above the cap, as in that proof. Shrink so the caps used lie well within this fixed analytic patch. Rigid coordinate changes converging to a fixed one preserve the uniform analytic estimates there by the analytic implicit function theorem. The vertical cutoff in the gap proof can be chosen at common levels because the limiting upper graph has a strict maximum with positive curvature at the center.

All bounds through inequality (7) of the gap proof therefore hold with \(a_j,b_j\) on these smaller disks. The global convexity estimates used for the comparison field there are replaced by our upper volume and graph bounds. We replace estimate (3) on total curvature as follows. Keep the notation \(m,\theta,Z=m e^{i\theta/h}-1,\ w=\chi(b_j)\) of that proof, restricted to the lower graph. In particular \(f=\nabla_z\theta\) tends to zero uniformly. By (U1) and the chain rule with the uniform smooth phase and gradient bounds,
\[
    \|f(\cdot+s)-f\|_2\le C\sqrt h\quad(|s|\le h)
\]
on a neighborhood of the weight support. Mollify there at scale \(h\) with a smooth unit integral kernel supported on the unit disk before rescaling. Then \(\|f-f_h\|_2\le C\sqrt h\), \(\|h\operatorname{div} f_h\|_2\le C\sqrt h\) by subtracting the center value under the derivative convolution, and \(\|f_h\|_\infty=o(1)\).

Write \(I=\int w|h\nabla Z|^2,\ L=\int w|Z|^2\). In this pairing replace the first factor \(h\nabla Z\) by \(i m e^{i\theta/h} f_h\) with error at most \(C\sqrt{h I}\) by the derivative formula. Integrate the remaining \(h\nabla\bar Z\) by parts. Derivatives on \(f_h\) cost \(C\sqrt{h L}\) and on \(w,m\) cost \(O(h)\) by the uniform first derivative and bounded trace estimates. Differentiating the exponential costs at most
\[
 C\|f_h\|_\infty\int w |Z||f|
              \le o(1)\sqrt L\,(\sqrt I+h),
\]
since \(|f|\le C(|h\nabla Z|+h)\). Young's inequality with arbitrarily small fixed coefficients now gives \(I\le \delta L+C_\delta h\) for any fixed \(\delta>0\), for large \(j\). Absorb this in (7) of the appended gap proof to recover (8).

The two conjugate transported tests, (9)–(10) there, now give a point of strictly positive gap at most \(C_0 h\) in the common analytic chart. The last scaled analytic Cauchy estimate uses only this chart of the fixed reference with the already verified bounds. As proved there it gives nonvanishing throughout that vertical segment including the lower endpoint, contradicting the true zero trace. This completes the proof.

### Included dependencies

The following packet supplies the gap argument, the fixed-reference half-space and contact estimates, the elementary multiplier, housing, and the measured ray description for the smooth convex reference. The changing solids of the present result are never assumed convex.

