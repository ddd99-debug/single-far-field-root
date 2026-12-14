# A finite axial zero graph with a nonzero limiting center slope requires a full opposite rate

## Statement

Let \(k>0\), \(d\) a real unit vector and \(U=e^{ikd\cdot X}+s_{\rm out}\) the sound-soft total of a nonempty bounded path connected open material in three dimensions with a compact smooth one-sided embedded connected full boundary and connected exterior. The topology is arbitrary. The incident coefficient is one and the outgoing leading term is \(e^{ikr}F(\theta)/(4\pi r)\). Consider the continuations of the total and its physical conjugate. In real orthonormal coordinates \(n,v_0,d\) put
\[
 w=n+i v_0,\quad B=\bar w/2,\quad w(u)=w+ud-u^2 B/2,\quad
 X=\lambda^2 w(u)+aB,\quad Z=d\cdot X=\lambda^2 u .
\]
Take a bounded offset disk \(D\) with the lines \(w(u)\cdot y=a\) missing the wall on a neighborhood of \(\bar D\times\{|u|\le b_0\}\) for some \(b_0>0\), and a continuous choice of \(\sqrt{2(a-w(u)\cdot y)}\) over the wall, holomorphic in the parameters. At large \(|\lambda|\) use the corresponding distances with those leading coefficients times \(\lambda\). Write \(U_\epsilon=e^{\epsilon ikZ}-A_\epsilon\), \(\epsilon=\pm 1\), with
\[
 A_\epsilon=\int_{\partial A}
     \frac{e^{\epsilon ik r_y}}{4\pi r_y}\,q_\epsilon(y)\,dS_y,\qquad
 r_y^2=(X-y)^2,\qquad q_+=\partial_\nu U,\quad q_-=\overline{q_+}.
\]
Here \(\nu\) points from the material into its own fluid. These formulas follow by applying Green's representation to the scattered field, or to the zero extension of \(U\), and then conjugating. All squares of complex vectors are bilinear. The two signs use the same root at each target. Both values of \(\lambda\) occur.

Suppose \(P\notin D,\ c(a)^2=2(a-P)\), with \(c\) holomorphic. Suppose a common zero graph exists on a finite cover at infinity,
\[
 Z=\lambda G(\lambda^{-1/h},a),\qquad G(0,a)=c(a),\qquad h\ge1,
\]
where \(h\) is an integer and \(G\) is holomorphic through parameter zero, locally uniformly over \(D\). Thus both totals vanish at every indicated target, for every choice on the cover. A local graph always suffices after shrinking the disk of offsets.

Put \(\lambda=Rv,\ u=\zeta/R,\ R\to+\infty\). On \(\mathbb C^*_v\times D_a\times\mathbb C_\zeta\) define
\[
 h_\epsilon=\Re(\epsilon ik c(a)v),\qquad
                   L_{\epsilon,R}=R^{-1}\log|A_\epsilon|.
\]
Each sign individually has a limit in local \(L^1\), either \(h_\epsilon\) or \(|h_\epsilon|\). **At least one of the two limits is \(|h_\epsilon|\)**. The estimates refer to the actual marked corrections, not just the regular sums with the opposite marking.

In particular at **every** \(a\in D\) the convex hull in the complex plane of the marked values \(\sqrt{2(a-w\cdot y)}\), \(y\) on the wall, must contain both \(c(a)\) and \(-c(a)\). This is an obstruction to the stated graphs. No assumption about such graphs or a clear axial line is made in the original uniqueness question. That question remains open.

## Proof

### The two possible rates

We include the contact argument of R2410 below, in just the part used here. The graph gives the required roots locally on every fixed scaled chart, since one can choose any branch of \(v^{-1/h}\) on a small disk away from zero. In the coordinates of this argument \(z=Z/R=v^2\zeta\). We use standard compactness of locally uniformly upper bounded plurisubharmonic functions in the form of local \(L^1\) extraction or locally uniform collapse to minus infinity on a connected domain. After extraction the upper estimate along any converging points is the value of the plurisubharmonic representative at the limit, by submeans on fixed balls followed by shrinking the balls. At points with finite value there are recovering sequences by the same submeans and convergence of integrals. These statements apply on exhausted products as well.

### A disk on which a holomorphic solution cannot be exponentially small

Let \(M\) be a constant symmetric matrix in fixed complex coordinates \(X\), write \(D_M=\sum M_{ij}\partial_i\partial_j\), and suppose
\[
                       (D_M+k^2 R^2)f_R=0 .
\]
Suppose at the origin the rates \(R^{-1}\log|f_R|\) admit the uniform upper estimate on a fixed ball
\[
              m+\Re(p\cdot X)+C|X|^2+o(1),                         \tag{2}
\]
and the height \(m\) is attained in the limit at points tending to zero. Then \(p^t M p=-k^2\). Moreover there are points \(X_R\to0\) and \(p_R\to p\) such that, on a fixed complex disk about zero in \(s\),
\[
      \frac1R\log|f_R(X_R+s M p_R)|
                    \longrightarrow m+\Re(s p^t M p)               \tag{3}
\]
uniformly. In particular these disks have no zeros for late indices. Everything is local, and additions of vanishing errors in (2) are harmless.

Maximize the rate minus \(\Re(p\cdot X)+(C+1)|X|^2\) on the closed ball, taking \(C>0\). The maximizers \(X_R\) tend to zero with rate tending to \(m\). Set \(p_R=p+2(C+1)\overline{X_R}\). Then
\[
  g_R(H)=\frac{f_R(X_R+H)}{f_R(X_R)}e^{-R p_R\cdot H},
  \qquad |g_R(H)|\le e^{(C+1)R|H|^2},\quad
                   g_R(0)=1,\quad \nabla g_R(0)=0 .
\]
The equation at the origin and Cauchy at radius of order \(R^{-1/2}\) give \(b_R=R(p_R^tM p_R+k^2)/2=O(1)\). The conjugated equation is
\[
           (\partial_{M p_R}+b_R)g_R=-D_M g_R/(2R).
\]
All coefficients commute. Thus the Taylor coefficient of \(s^j\) of \(e^{b_R s}g_R(s M p_R)\) is precisely
\[
                     \frac{(-1)^j D_M^j g_R(0)}{(2R)^j j!}.
\]
For \(1\le j\le c_0R\) its modulus is at most \(C_1^j\) by Cauchy on polydisks of radii \(c\sqrt{j/R}\), using
\((2j)!/(j!j^j)\le 2^j\). Choose the constants to stay in the original ball. For \(j>c_0R\), Cauchy on a fixed small \(s\) circle of radius \(r_0\) bounds it by \(\exp(C_2 R)r_0^{-j}\), also bounded by \(C_3^j\). On a sufficiently small fixed \(s\) disk the whole Taylor sum is within \(1/2\) of one. This proves (3).

### Scaled coordinates and the contact rule

Take any sequence \(R\to\infty\). Write
\[
 l=v^2,\quad x=w\cdot X=a-\frac{z^2}{2l},\qquad
                      X=R^2 l w+R z d+x B.
\]
The letter \(X\) now again denotes physical coordinates. On either inverse chart in \(v\) for \(l\), the exact equation in \((x,l,z)\) is
\[
                (2\partial_x\partial_l+\partial_z^2+k^2R^2)A_\pm=0. \tag{4}
\]
Thus \(M\) exchanges the first two coordinates and fixes the third. In \((l,a,\zeta=z/l)\) the principal polynomial is \(2p_l p_a+p_\zeta^2/l^2\), by the chain rule. We always work over compact subsets avoiding \(v=0\).

Take simultaneous subsequential plurisubharmonic limits \(F_\pm\) of the rates on the full domain in the statement. Indeed physical separation and the layer formula give the upper bound \(C|v|+o(1)\) on compact sets, with the same \(C\) independent of the compact. By the given graph there are common points over a fixed base \((v,a)\) with bounded \(z\) on the sequence. Their two incident values exclude collapse to minus infinity. The upper limits have upper bound \(C|v|\), and are independent of \(\zeta\) by subharmonic Liouville. We use the plurisubharmonic representatives. Standard compactness, submeans and the resulting uniform upper limit property are used as described above.

At a smooth upper test \(T\) for one such \(F\) at \((l,a)\), write
\[
                dT=\Re(p_l\,dl+p_a\,da).
\]
It gives (2) in the coordinates of (4) after translation at **any** lifted point of that base. The attainment needed in (2) follows from local \(L^1\) convergence and submeans by shrinking balls slowly. The change of coordinates here is a fixed local biholomorphism. In particular
\[
                          p_l p_a=-k^2/2.                            \tag{5}
\]
Suppose that near the base point there is a limiting holomorphic graph \(z=G(l,a)\) of the common divisor. For the following rule it suffices that locally a nonempty finite proper family over \((l,a)\) converge to this graph in the sense that the maximum distance in \(z\) tends to zero. The degree may tend to infinity. Let \(g=G/l\). For the physical sign \(m'=+1\) or \(-1\), if \(F> \Re(m'ikG)\) at contact, then
\[
                         g_l p_a+g_a p_l=0.                          \tag{6}
\]
Indeed otherwise the limiting disk of (3) is transverse to \(\zeta=g\), by the principal polynomial in the new coordinates. The nearby disks meet the actual family arbitrarily near the center. To see this use the monic polynomial of the \(\zeta\)-values (local holomorphic coefficients by finite projection). On a small disk boundary in \(s\), replace every root by \(g\) of the current base, linearly, retaining the moving disk. This homotopy of the product is continuous even through branching, and is nonzero on that boundary. The winding is the positive degree times one by transversality. Thus the original product vanishes inside, on disks of any sufficiently small fixed radius. This contradicts (3) and the strict gap to the common incident values, taking the disk small. This argument uses no normal derivative datum and no noncharacteristic hypothesis on the graph.

For this graph \(G_{\rm lim}=cv\) the limiting lower bound \(F\ge h=h_\epsilon\) holds at every base point by the values on the graph and the upper limit property. The following regularity observation justifies the use of test gradients in the classification.

Here are details of the regularity implication used also below. For an upper semicontinuous function with locally bounded upper-test gradients, maximize its value at \(X'\) minus \(m|X'-Y'|^2\) on the closed ball for \(Y'\) in a smaller ball. The functions here are locally bounded above and below. For large \(m\) the maximizers are interior and \(2m|X'-Y'|\) is uniformly bounded by the test condition. Comparing the suprema in both directions at nearby centers costs at most \(C|\Delta Y'|+m|\Delta Y'|^2\), hence \(C|\Delta Y'|\) by subdivision. The suprema decrease to the function by upper semicontinuity. Thus it is locally Lipschitz. At differentiability points, limits of upper-test differentials recover the differential: subtract the linear approximation and the penalty \(\varepsilon |X'-Y'|^2/r_1\) in a ball of radius \(r_1\) so small that the error is below \(\varepsilon r_1/2\), then maximize and send \(\varepsilon\) to zero.

Apply (5)–(6) with \(G=c v\) to an upper test where \(F>h=\pm\Re(ikcv)\) for the corresponding sign. There \(g_l=-c/(2v^3),\ g_a=1/(cv)\). In particular the graph is characteristic for (4) in these coordinates. The disk argument still gives (6). Together the equations give exactly the two possible real differentials \(dh,-dh\), since \(p_a^2=-k^2 v^2/c^2\). At a point of equality \(F=h\), which is a lower bound by the root values, any upper test has differential \(dh\). Hence \(F\) is locally Lipschitz with \(dF=\pm dh\) almost everywhere, using the regularity argument above.

Use coordinates \(\xi=\pm ik c(a)v,\ a\). In these coordinates \(F\) is independent of \(a\), and locally of \(\Im \xi\), by the vanishing distributional derivatives. It therefore depends only on \(t=\Re\xi\), also across the two parts of the punctured imaginary axis by continuity from \(t\ne0\). Its scalar function is convex by subharmonicity (also about \(t=0\) by testing near a nonzero imaginary point). Its value at zero is zero from the upper bound \(C|v|\) and the lower bound \(h\), by approaching \(\xi=0\). It majorizes \(t\), and its derivative is either \(1\) or \(-1\) almost everywhere. Thus necessarily
\[
                  F=\max\{h,-h-B_3\},\qquad 0\le B_3\le\infty .       \tag{13}
\]
The value \(B_3=\infty\) means just \(h\). Each sign is considered separately.

In the finite-graph setting there need be no further labels. We use the following consequence of the change of scale, separately for each sign. Choose a smooth probability density \(\mu\) on an annulus in \(v\) times smaller open disks in \(a,\zeta\), compactly supported, rotation invariant in \(v\), positive on some subproduct. Set
\[
 E(R)=\int L_{\epsilon,R}\,d\mu,\qquad B_*=\int |h|\,d\mu>0 .
\]
The average is continuous for all sufficiently large real \(R\), by local integrability of the logarithm and dilation of the smooth test. On a subsequence with limit (13), its limits at \(R\) and \(tR\) respectively are
\[
         e(B_3),\qquad e(B_3/t), \qquad
             e(s)=\int(-2h-s)_+\,d\mu ,
             \qquad t>0.
\]
Indeed \(v\) changes to \(t v\), \(\zeta\) to \(\zeta/t\), and the scaling denominator gains \(t\). Thus \(0\le\liminf E\le\limsup E\le B_*\). If they differ, let \(e_0\) be strictly between them. There are arbitrarily large last crossings of \(e_0\) on intervals ending at later scales \(R'\) with \(E(R')\le e_0-\delta_0\), for a fixed \(\delta_0>0\). Call the crossings \(R\). Extract at those \(R\). Since \(e(B_3)=e_0\) one has \(0<B_3<\infty\) and \(e(B_3/t)>e_0\) for every \(t>1\). The ratios \(R'/R\) cannot have a finite limit even equal to one, by the same change of variables with moving bounded positive dilation. They must diverge, contradicting \(E(2R)\le e_0\). Thus there is just one limit of \(E\). The two-scale formula excludes a limit strictly between zero and \(B_*\). A zero limit forces \(B_3=\infty\) on every extraction by testing arbitrarily large fixed \(t\). A limit \(B_*\) forces \(B_3=0\). This proves the first assertion.

Suppose both signs have their single signed rates \(h_\epsilon\). Below we use (1) to denote these two rates, (2) to denote the absolute rates \(|h_\epsilon|\) of the sums \(J_\epsilon=A_\epsilon(\lambda)+A_\epsilon(-\lambda)\) on the **whole** offset plane, and (3) to denote
\[
        |f_{jm}|\le C_\delta \delta^j j!/(j+|m|)!\quad(\delta>0),
 \qquad f(\theta)=e^{ik\theta\cdot o}F(\theta),\quad
        w\cdot o=P,\quad d\cdot o=0,
\]
where \(o\) is real, \(f_{jm}\) its centered pattern's orthonormal spherical harmonic coefficients in the frame about \(d\). The following argument from R2413 establishes (2) and (3) using only (1), the physical layers and the contact calculation given above. The \(F\) used as a limiting rate in the preceding calculation no longer denotes such a rate.

### Whole-plane continuation of the rate of the regular sum

The two opposite markings reverse every distance, so \(J_\pm\) are integrals of the entire kernel proportional to \(\sin(k r_y)/r_y\), where \(r_y^2=(X-y)^2\). This gives entire regular Helmholtz solutions with no need to continue a single marking through the projection of the wall. In the variables of (2),
\[
                 r_y^2=2R^2v^2(a-w(\zeta/R)\cdot y)+(aB-y)^2 .
\]
By \(|\sin(k r)/r|\le k e^{k|\Im r|}\) and compactness, the rates have upper bound in the limit
\[
             \max_{y\text{ on the wall}}
                            |\Re(ik v\sqrt{2(a-w\cdot y)})| .
\]
This applies uniformly with vanishing slack on compacta, including where the square root vanishes. For \(a\in D\), (1) evaluated at opposite \(v\)'s gives opposite rates, so the larger exponential dominates in measure off the real equality set, which has measure zero. Thus no subsequence collapses. Each plurisubharmonic limit \(I_0\) is independent of \(\zeta\) by Liouville, is even in \(v\), and equals the right side of (2) on \(D\) by equality of representatives. At smooth upper contacts in \((\rho=v^2,a)\) it satisfies \(p_\rho p_a=-k^2/2\) by the constant-coordinate contact calculation above, which only needs the Helmholtz equation. In particular these assertions apply on the whole offset plane. The last upper bound is \(O((1+\sqrt{|a|})|v|)\), and for large \(|a-P|\) it is at most the right side of (2) plus \(K |v|/\sqrt{|a-P|}\).

We give the rigidity argument for this upper bound in detail. Take \(I\) to be the upper semicontinuous regularization of \(\sup_{t>0} I_0(tv,a)/t\). This is plurisubharmonic by local uniform upper bounds and submeans (on shrinking translations of a fixed disk one can pass to the upper limit by reverse Fatou). It is positively homogeneous of degree one in \(v\), is even, and satisfies the same bounds and equality on \(D\). It has the same upper contact rule. Indeed the two covectors for a dilate are scaled by \(t\) and \(1/t\) respectively. At a strictified upper contact for the envelope take points and individual dilates approaching its value and maximize their difference from the test on a closed ball. The maximizing points converge to contact by upper semicontinuity of the envelope.

Pass to
\[
              b'=1/(a-P),\qquad \eta=ik\sqrt{2(a-P)}\,v ,
\]
and denote the resulting function by \(G(\eta,b')\). In the rest of this section write \(b\) for \(b'\). This is well defined by evenness, and plurisubharmonic. For small \(|b|\),
\[
                  G(\eta,b)\le |\Re\eta|+C|\eta|\,|b| .             \tag{11}
\]
We use the removable upper extension across \(b=0\) and \(\eta=0\). For each \(b\) the function is convex nonnegative in \(\eta\) and Lipschitz with constants uniform on compact \(b\) sets. In fact an even positively one-homogeneous subharmonic function, unless identically minus infinity, is convex and nonnegative. Writing it as \(r h(\theta)\) gives \(h''+h\ge0\) in distributions. Smooth by angular convolution. The tangential second derivative is nonnegative with radial direction in the Hessian kernel. Also \(h(\theta)+h(\theta+\pi)\ge0\) by integration of \(h''+h\) against a nonnegative half-sine. This proves convexity through zero and nonnegativity by evenness, and the result for the original function follows by distributional convergence and subharmonic representatives. Almost all slices are noncollapsed by local integrability, so joint upper semicontinuity gives nonnegativity everywhere, and the argument applies to all slices. The bound by a constant times \(|\eta|\) on compact \(b\) sets now gives the Lipschitz assertion by subadditivity.

At an upper test at nonzero \(\eta,b\) write \(T=2\partial_\eta G\), with derivatives of a real function at contact denoting derivatives of the test. Convexity in \(\eta\) gives a supporting covector with \(\Re(\eta T)=G\). In the new coordinates the rule becomes
\[
                  2 b\partial_b G=\eta(T-1/T)/2.                    \tag{12}
\]
Indeed \(p_\rho=\eta T/(2\rho)\), \(p_a=b\eta T/2-2b^2\partial_b G\).

We record two upper-test facts. A test after fixing some coordinates can be lifted to nearby full contacts by making the restricted test strict with a quartic, adding to it a large quadratic penalty in the frozen coordinates and maximizing the difference on a small closed ball. By compactness and upper semicontinuity the contacts, values and free derivatives converge to the prescribed ones. At differentiability points of a locally Lipschitz function nearby upper contacts can recover the first derivative by the shrinking quadratic argument above. Also if every upper test of a locally bounded upper semicontinuous function has nonnegative derivative in one real coordinate, the function is nondecreasing in that coordinate. Freeze the other coordinates as just described. If there is a drop between two points, subtract an affine function of small negative slope retaining the drop, and also subtract a small positive multiple of the reciprocal distance to a point just left of the first one. The difference still drops between the points and tends to minus infinity at the pole. An interior maximum supplies a test of negative derivative, impossible. For zero test derivatives use both orientations.

At a positive upper contact of \(G(i,b)\), lift to (12). A limiting \(T\) is bounded by the slice Lipschitz estimate and nonzero by \(\Re(iT)=G(i,b)>0\). The derivative in \(\log |b|\) is \(G(i,b)(1+|T|^{-2})/2\ge0\). At zero the derivative is zero by nonnegativity. Hence \(G(i,b)\) is nondecreasing along each ray from zero. On the open offset disk of equality it vanishes. Thus it vanishes on an open angular sector down to zero. There by evenness, homogeneity and subadditivity \(G(\eta,b)=g(b)|\Re\eta|\). On \(\Re\eta>0\) its Levi matrix has zero \(\eta\bar\eta\) entry, so the mixed entries vanish by positivity and \(g\) is constant on a connected such sector touching the equality disk. This uses positivity of the matrix of distributional measures, equivalently smoothing locally on smaller products. Thus \(G=|\Re\eta|\) on that sector and at \(b=0\) by (11).

On compact subsets of \(\Re\eta>0,\ B'\in\mathbb C\) we claim the locally uniform upper estimate
\[
                 \limsup_{t\downarrow0}
                    \frac{G(\eta,tB')-\Re\eta}{t}\le0.              \tag{13}
\]
These plurisubharmonic functions are locally bounded above by \(C|\eta|\,|B'|\) by (11), and are zero on the fixed open sector in the \(B'\)-variable on compact sets for small \(t\). Any sequence admits a subsequential limit \(J_0\) with that upper bound and equality to zero on the sector. Strictify upper contacts, obtain approaching contacts by local \(L^1\) convergence and submeans, and substitute \(T=1+t\cdot 2\partial_\eta\mathrm{Test}\) in (12). Division by \(t\) yields at upper tests for \(B'\ne0\)
\[
                 B'\partial_{B'} J_0=\eta\partial_\eta J_0.
\]
In coordinates \((s=\eta B',\eta)\) both real \(\eta\) test derivatives vanish. Apply the zero-derivative fact to \(\max(J_0,-m)\) and then let \(m\to\infty\). Connected fibers give \(J_0=j_0(s)\), where \(j_0(s)=J_0(1,s)\) is subharmonic and bounded above by \(C|s|\), with removable upper extension at zero. It is zero in an angular sector of opening strictly greater than \(\pi\), since the fixed open sector in \(B'\) is multiplied by the whole right half-plane. On a sector of opening \(\alpha<\pi\) containing all remaining directions in its interior, compare with \(\varepsilon |s|^p\cos(p\arg(s/s_0))\) about its bisector \(s_0\), with \(1<p<\pi/\alpha\). This harmonic function is positive in that sector, dominates on large circles and suffices on the sides and at zero. Let \(\varepsilon\downarrow0\), then use the maximum principle on the whole plane to conclude \(j_0=0\). This proves (13) by the upper limit property.

Set \(H(\eta,b)=\max_{|\omega|=1}G(\eta,\omega b)\). It is plurisubharmonic, with (12) at upper tests by an attaining rotation. It is nondecreasing and convex in \(\log|b|\) at each \(\eta\), with limit \(|\Re\eta|\) at zero by the sector and (11). Put \(h(r)=H(1,b)\), \(r=|b|\). At an upper test in log radius, lift the angularly constant test in \(\eta\). The limiting \(T\) has \(\Re T=h\ge1\). The imaginary part of (12) gives \(\Im T=0\), so \(dh/d\log r=(h-1/h)/2\) at upper tests and almost everywhere by local convexity in log radius. Hence \(h^2=1+A r\) with \(A\ge0\), and (13) gives \(A=0\).

Finally \(m(r)=\max_{|\eta|=1}H(\eta,b)\) is continuous and convex nondecreasing in log radius. Where \(m(r)>1\), at a radial upper test choose an attaining \(\eta=e^{i\theta}\). Multiplying that test by \(|\eta|\) gives a full test with \(T=m e^{-i\theta}\). Since the left side of (12) is real, \(\sin(2\theta)=0\). The horizontal choices are impossible by \(h=1\). Therefore \(i\) is a maximizing direction, by evenness. Such test radii are dense in the open set \(m>1\) by approximation at differentiability points, so the conclusion holds throughout it by continuity.

At any such radius put \(u(\theta)=H(e^{i\theta},b)\), which is Lipschitz and \(>1\) near \(\pi/2\). At differentiability points there, lift approaching angular upper tests (using homogeneity in the modulus of \(\eta\)) to full tests. The covector satisfies \(e^{i\theta}T=u-i u'\) in the limit. The left side of (12) is real, since the \(b\) angle does not enter \(H\). Thus
\[
          (-u')(u^2+(u')^2+\cos 2\theta)=u\sin 2\theta .
\]
Just to the left of \(\pi/2\) this forces \(u'<0\) almost everywhere, contradicting the maximum at \(\pi/2\). Hence \(m\le1\) everywhere. The bounded convex function \(H(i,b)\) of the whole log radius is constant, and so zero by its limit at zero. Thus \(G(i,b)=0\) everywhere. The earlier convexity and Levi argument gives \(G=|\Re\eta|\) globally. Equality at \(a=P\) for \(I\) follows by plurisubharmonic representatives.

Returning to \(I_0\), for fixed nonzero \(v\) it lies below the claimed harmonic function in \(a\) on the connected plane slit along the ray where the right side of (2) vanishes. Equality on an open part in \(D\) and the strong maximum principle give equality throughout this slit plane. Equality of subharmonic representatives yields (2) everywhere. This proves the claimed convergence and upper bounds.


### From the regular waves to the measured axis

On the real sphere the signed layers and the convention for \(F\) give
\[
        J_+(X)=-\frac{ik}{8\pi^2}\int_{S^2} F(\theta)e^{ik\theta\cdot X}\,d\theta .
\]
Indeed if \(A_+=\int e^{ik r_y}/r_y\,d\mu(y)\), then \(F=-4\pi\int e^{-ik\theta\cdot y}d\mu(y)\) and the two markings sum to \(2i\int\sin(k r_y)/r_y\,d\mu(y)\). The other sign has the reflected conjugate formula. Both identities extend to all complex \(X\).

Put \(X=o+Y\) on the null cone parametrized by
\[
           \bar w\cdot Y=t^2,\qquad w\cdot Y=-u_0^2,\qquad
                                      d\cdot Y=t u_0 .
\]
On \(|t|=M R,\ |u_0|=1\) for any fixed positive \(M\), \(2\lambda^2=t^2+\bar P,\ Z=t u_0\) and \(a=P-u_0^2+Z^2/(2\lambda^2)=P+O(R^{-2})\). Since \(R u\) stays bounded, both regular waves cost \(\exp(o(R))\) on the whole torus by (2).

For clarity the coefficients \(P_{jp}(\theta)=[t^p u_0^{2j-p}](\theta\cdot Y)^j\) are spherical harmonics of degree \(j\) and weights \(p-j\) (up to the common choice of orientation), with
\[
       \|P_{jp}\|_2^2
         =\frac{4\pi\,j!\binom{2j}{p}}{2^j(2j+1)!!}.
\]
Nullity gives harmonicity, rotations give the weights from the three monomials, and orthogonality separates them. To check the normalization, integrate \(|\theta\cdot Y|^{2j}\) by polarizing the identity \(\int(\theta\cdot x)^{2j}d\theta=4\pi(x^2)^j/(2j+1)\). Nullity leaves \(4\pi j!(Y\cdot\bar Y)^j/(2j+1)!!\) with \(Y\cdot\bar Y=(|t|^2+|u_0|^2)^2/2\), giving the formula. Thus the reciprocal norm costs at most \(C^{j+1}\). Taking \(R=j\) and \(p=j+|m|\), the two signs give the two angular weights (the densities are \(f\) and its conjugate). Cauchy applied to the regular waves, using that total degree \(2j\) only receives the indicated exponential term of order \(j\), gives
\[
          |f_{jm}|\le C^{j+1}j! e^{o(j)}(M j)^{-j-|m|}.
\]
Since \((j+|m|)!\le(2j)^{j+|m|}\), arbitrary \(M\) yields (3) after absorbing finite orders.

Lastly the compact physical source formula and Taylor expansion on the real sphere give \(|f_{jm}|\le C^{j+1}/j!\), by orthogonality to every degree below \(j\). At a fixed real nonpolar latitude, use the complexified azimuthal parameter \(\xi=e^{i\varphi}\). On \(|\xi|=R\) or \(1/R\) a normalized harmonic costs at most \(C\sqrt{2j+1}R^{|m|}\) by the real addition identity and its weight. For \(0<\delta<1/2\), sum (3) using \(j!/(j+|m|)!\le1/|m|!\) and \(\sum_{j\ge m}(2j+1)^{1/2}\delta^j\le C(2\delta)^m\) for \(m\ge0\) and \(\delta\le1/4\). This gives a bound \(C'_\delta e^{2\delta R}\), hence exponential type zero at both ends. Equality with the holomorphic latitude continuation follows from local uniform convergence and equality on the real circle. The compact source estimate also gives such local convergence before using (3).

Choose a latitude on which the field is not identically zero. Such a latitude exists by exterior uniqueness for zero far field and impossibility of the incident plane vanishing on the wall. For different transverse centers the ratio of the two centered patterns away from zeros is \(\exp(A\xi+B_1/\xi)\) with \(A\ne0\) by reality of their transverse difference. Thus one pattern is exponentially small on an arc of fixed positive angular measure at every large radius \(R\), with log modulus at most \(o(R)\) everywhere on that circle. Its circular log mean would be \(\le-c_4 R\), impossible as the finite circular log mean is convex in \(\log R\) by subharmonicity and bounded below by an affine function of \(\log R\). This proves uniqueness of the axis. A change of orthonormal transverse frame preserves (3), since it changes phases or exchanges the two weights.

### A second scaling pinned by the finite graph

In this application there is no recentering. We will prove the sharper condition
\[
 (j!|f_{jm}|)^{1/j}\to0
       \quad\text{whenever }j\to\infty,\quad |m|/j\to1.             \tag{S}
\]
We use the signed radial approximation and a simplified variant of the angular argument of the native records 75-LOW1–2, ZM1–2 and ZM4. The scale bound \(|G-c|=O(|\lambda|^{-1/h})\) will fix the limiting graph itself at this second scaling. To avoid notation conflicts, \(s\) below is the axial coordinate of the complex unit direction, \(W=\bar w\cdot\omega,\ V=w\cdot\omega,\ WV=1-s^2\). The letters \(h=r/R,\ b=R/r\) in the approximation are radial variables, unrelated to the integer \(h\) in the statement or to the real part of a phase. ADJ3 and RIG2–3 in the approximation mean exactly (1) and (2)–(3), respectively, available here at every scale.

### LOW1. Separating the markings


Under ADJ3 and RIG2–3 we can separate the two markings on the actual selected scales, to exponential accuracy on the whole trapped disk, without analytic continuation of a signed layer through the wall. Here and below the estimates refer to the actual subsequence. Translate by the real transverse o of RIG3. Put r²=(X−o)², r/R=h→c(a)v, ω=(X−o)/r. Use complex directions ω²=1 parametrized by s=d·ω and L=bar w·ω/R≠0, so w·ω=(1−s²)/(RL). For ε=±1 put g_+=−e^{ikθ·o}F(θ)/(4π), g_- the complex conjugate on the real sphere. Denote by g_{ε,n} their orthogonal degree n spherical harmonics, holomorphically extended. For a single integer sequence N_R=o(R), N_R→∞, define
   Q_ε(h,L,s)= Σ_{n≤N_R} g_{ε,n}(ω) B_{ε,n}(R h),
   B_{ε,n}(r)= Σ_{j=0}^n (ε i/(2k r))^j (n+j)!/[j!(n−j)!].
These are polynomials in 1/h and Laurent polynomials in L. On every compact set where h≠0, |s| bounded, W=RL has 1≤|W|≤C R they have modulus ≤ exp(o(R)). This holds also for any fixed lower cutoff |W|≥c_0>0. On compact parts of the signed layer chart (v,a,ζ) of (1) we have
    r e^{-εik r} A_ε(X)=Q_ε(h,L,s)+O(exp(−δ R)),                     (1)
for some δ>0 depending on the compact part.

Proof. In the (v,a,ζ) variables h²=2v²(a−P)−(bar w·o)(a−P−v²ζ²/2)/R², and bar w·(X−o)=2R²v²−bar w·o. Thus the holomorphic root with h→c(a)v is well-defined on connected subproducts with margins for large R and changes sign under v↦−v, with L tending to 2v/c(a). In (h,L,s) the transformed regular jump J_ε equals, for a finite harmonic truncation of the measured density, exactly
   r^{-1} [ e^{εik r} Q_ε(h,L,s)− e^{-εik r} Q_ε(−h,−L,−s)] .        (2)
To verify constants and signs, from the signed layers the full jump is εik/(2π) times the sphere integral of g_ε(θ) exp(εik r θ·ω). For the constant the identity follows by sine integration. For a harmonic homogeneous polynomial H_n apply H_n(∂_Y)/(εik)^n to the constant case in Y=rω. Contracting derivatives with its trace-free coefficients gives H_n(Y)(r^{-1}∂_r)^n. Applying the latter to each exponential over r gives the two displayed terms. Indeed the radial multiplier of the positive-ε exponential satisfies B_{n+1}=B_n+(B_n'−(n+1)B_n/r)/(εik), verified by the sum, and the opposite exponential brings the parity (−1)^n from H_n(−ω). Continuation gives the identity for complex directions.

We give the cutoff estimates in detail. A normalized weight m harmonic costs ≤C^{n+1} max(1,|W|)^{|m|} for bounded s and |W|≥c0. To see this, its homogeneous extension on bounded complex triples costs ≤C^{n+1}, by the real addition identity followed by polarization (the real symmetric multilinear norm costs n^n/n! via the signed polarization sum). Evaluate first at W=1 and then use its single rotation weight, which only multiplies by W^{±m}. Also |B_{ε,n}|≤exp(C n²/R) when h stays on a compact annulus. The physical density bound gives |g_{ε,nm}|≤C_0^{n+1}/n!, by expanding its compact-source exponential on the real sphere. Thus for n≤αR with α small the normalized sum costs at most exp(Cα log(C/α) R+O(log R)). For αR≤n≤βR, the estimate of RIG3 costs an arbitrarily small exponential base in n times n!/(n+|m|)!, absorbing all angular and radial factors even by n!/(n+|m|)!≤1/|m|! and exp(CR). This includes both signs. Hence on every fixed such interval the sum costs exp(−M R) for every M after passing sufficiently far out.

For n>βR we bound the complete regular term rather than its two parts. The scalar radial multiplier in the sphere integral after removing H_n(ω) costs ≤C^{n+1}(C R)^n e^{C R}/n! by Taylor on real ω and orthogonality to lower degrees (take a unit normalized harmonic and a real direction where its modulus is at least 1/√(4π); the scalar is independent by the differentiation identity). After angular evaluation and multiplication by the density, the bound is e^{C R}(C'R/n)^{2n} times polynomial factors. Taking β sufficiently large gives any required exponential loss. By a diagonal choice of N_R between successively smaller fixed αR cutoffs, on a countable exhaustion of h annuli, bounds on s, and W ranges with margins, (2) differs from J_ε by exp(−M R) for each fixed M. On the same choice all normalized truncated sums are exp(o(R)), using the small-n bound. This choice can be made independent of the two signs.

On the initial connected clear product the actual normalized A_ε is exp(o(R)) above by (1), as is the error in (1). On a nonempty open set with Re(εik c(a)v)>0 the opposite-marking term is exponentially small in this normalization, for both the actual and truncated fields. Subtract the jump identity and (2) to obtain (1) on that set. It propagates on every fixed compact of the product by subharmonicity: an upper bound o(R) on compacta for the logarithm of the error and a strict negative multiple of R on one ball give such a strict bound on successively overlapping balls by three circles on lines with fixed ratios. One may enlarge the product first to contain the starting ball and the negatives of the desired points. This gives (1) on BOTH signs throughout. None of the steps presumes the infinite outgoing Hankel expansion converges through a trapped source cut.

### LOW2. Arbitrary exponential accuracy

In (1) of LOW1 one can take every fixed δ>0. Indeed for a compact set of (a,ζ) with a in a smaller disk, consider the normalized error as a function of v. Its logarithm divided by R is ≤o(1) on every compact of C*, uniformly over those parameters. At sufficiently large fixed |v| on an open sector where Re(εik c(a)v)>2M, the dominant-marking proof of (1) gives ≤−3M there, with M as large as desired. This works on a covering by finitely many smaller a disks and sectors. If the conclusion fails at points with convergent parameters and v≠0, take their (a,ζ) parameters varying as given, and take a subsequence with a noncollapsed subharmonic limit on C* in v. The compact upper bounds are uniform and a finite lower rate at convergent points precludes collapse. The limit is bounded above by zero, hence constant by removable singularities and subharmonic Liouville. This is impossible because on the indicated sectors that same limit is at most −3M for each integer M. No positive lower bound on |c(a)| outside compacta is used.

Put \(g_+=-f/(4\pi)\), \(g_-=\overline{g_+}\) on the real sphere and use their holomorphic extensions to complex directions. Their forward values are nonzero. Indeed \(F\) cannot vanish identically by the outgoing spherical expansion and continuation to the zero wall. The optical identity
\(\Im F(d)=k\|F\|^2/(16\pi^2)>0\)
follows by integrating the imaginary flux on a large sphere. The two scattered terms pair to \(k\|F\|^2/(16\pi^2)\), the plane alone has zero net flux and the mixed part is \(-\Im F(d)\) by the boundary representation of the scattered field at \(d\).

Assume (S) fails. Define
\[
 A(r,H)=\max_{\epsilon,\ |W|=r,\ |s-1|\le H}\log|g_\epsilon|,
                  \qquad r\ge1,\quad 0\le H\le1.
\]
The finite maximum is continuous since \(V=(1-s^2)/W\). The bound (3) and the harmonic estimates of LOW1 give \(A(r,1)\le o(r)\) by summing \(C_\delta (C\delta)^j r^{|m|}/|m|!\). At \(s=1,V=0\) each function of \(W\) extends through zero with nonzero value, so each circle maximum is bounded below. Put \(H(r)\) equal to the largest \(H\) with \(A(r,H)\ge rH\), zero if there is none. Then \(H(r)\to0\), it is upper semicontinuous, and equality holds when positive at large \(r\).

If \(H(r)\le r^{-\gamma}\) eventually for some \(0<\gamma<1/2\), use \(2r^{-\gamma}\) to get the log bound \(2r^{1-\gamma}\) there. For nonnegative \(m\) write the \(W^m\) part as \(W^m\sum_{j\ge0} a_{mj}(s-1)^j\) for each sign. Then \(|a_{mj}|\le C^{m+j+1}/(m+j)!\). Indeed in harmonic degree \(n\) the coefficient of \(W^m\) is polynomial of degree at most \(n-m\) in \(s\), of cost \(C^{n+1}\) on the fixed circle \(|s-1|=1\) before multiplication by the centered coefficient. Sum the compact-source bound \(C^{n+1}/n!\). At \(r=m^{1+\gamma/2}\), Cauchy gives
\[
              |a_{mj}|\le e^{O(m)} r^{-m+\gamma j}.
\]
For \(j\le m/8\) this is \(\le e^{O(m)}m^{-m(1+\gamma/4)}\), while the factorial estimate suffices for \(j>m/8\). Thus the entire Fourier part on the real sphere has the first bound after increasing constants, using \(|W|\le1,\ |s-1|\le2\). Projection onto the degree \(n\) harmonics with this weight proves (S) since \(n/m\to1\). Conjugacy on the real sphere and both signs take care of the two orientations.

Consequently \(r^\gamma H(r)\) is unbounded for each \(\gamma>0\). Take \(\gamma\downarrow0\), choose arbitrarily large record radii for this quantity, and then take \(R\) at a maximum of \(H\) on the tail starting there. The maximum exists by upper semicontinuity and decay. It is still a record of \(r^\gamma H(r)\). With
\[
             \eta=H(R)>0,\qquad M=\eta R=R^{1-o(1)}
\]
we have \(\eta\to0,\ R^\gamma\eta>1\) and \(H(tR)\le\eta\max(1,t^{-\gamma})\) for \(tR\) above a fixed threshold. Thus at \(W=R L,\ s=1+\eta y,\ |L|=t\), for \(|y|\le1\) the log upper bound divided by \(M\) is \(2t\max(1,t^{-\gamma})\), by using twice the parameter bound at \(tR\). It holds for all \(t\ge1\) and locally uniformly on compact annuli. On \(|y|\le K\) take \(K+2\) in place of 2. Also
\[
     \max_{\epsilon,\ |L|=1,\ |y|\le1}\log |g_\epsilon|=M.           \tag{P}
\]
This last identity will suffice without any optimization over translating centers.

### Transport to bounded inverse radii

Use \(W=RL,\ s=1+\eta y,\ b=R/r\) and
\(Q_\epsilon=\sum_{n\le N_R} g_{\epsilon,n}(\omega) B_{\epsilon,n}(R/b)\).
This is a polynomial in \(b\) including zero. Because \(M=o(R)\) we can require \(N_R/M\to\infty\) in LOW1 by slowing the diagonal choice. Also require the individual angular tails at \(b=0\) to be \(\le e^{-D R}\) for each fixed \(D\) on compact annuli of \(L\), bounded \(s\). For degrees between any two fixed positive multiples of \(R\) this follows as in LOW1, and above a sufficiently large multiple use \(C^{n+1} R^n/n!\). At this stage the angular functions entering the expansion are \(G_\epsilon=g_\epsilon\), with the center fixed at \(o\). Formula (3) of the next local calculation is local to it. Its (2) follows with the bound \(2|L|\) in our setting. For the angular operator, writing \(T=W\partial_W\), we have
\[
 \Delta_{S^2}=-T^2-T-2sT\partial_s+\partial_s((1-s^2)\partial_s).
\]
Indeed the derivative at fixed real azimuth is \(\partial_s-sT/(1-s^2)\), and the squared azimuth derivative is \(-T^2\). This gives the identity by substitution and continuation.

On all b,y compacta and L∈C*, pass to simultaneous subsequential psh limits
        log |Q_ε|/M → I_ε(L)   in local L¹.                       (1)
They are independent of y,b. Each I is subharmonic on the whole plane, I(0)=0, and
        I_ε(L)≤ 2 |L| .                             (2)
The same uniform limsup bound holds on compacta (with vanishing slack) for Q, independently of the y,b compactum. The angular tail at b=0 is exponentially small at every fixed rate in R as in LOW1, using also the factorial bound above degree βR.

Here is the estimate. For m≥0 the angular polynomial W^m(s−1)^j has total degree n=m+j. Under −Δ_S it goes to n(n+1) times itself plus 2jn W^m(s−1)^{j−1}, by the formula above. Write the radial multiplier with index p as (ε i b/(2k R))^p/p! times ∏_{i=0}^{p−1}(−Δ_S−i(i+1)), and use 0≤p≤n. Expanding by the h lowering steps, the diagonal steps each cost C n² and the successive lowering steps cost 2n times the current exponent j−h'. The binomial choice of steps divided by p! thus gives the total bound
      |W|^m exp(C n²/R) (|s−1|+ C n/R)^j .                       (3)
Here C depends on the b disk. The same holds with V in place of W. Expand the angular truncation in W^m(s−1)^j and V^m(s−1)^j (the latter m>0), with n≤N_R. The coefficients satisfy C^{n+1}/n! uniformly by the argument before (P), also for the V sector by reflecting the transverse frame. The latter sector contributes O(1) on compact sets and even at bounded s. For W powers their coefficients may be replaced by the actual Taylor-Laurent coefficients a_{mj} of G_ε up to exp(−D R) total error on fixed compacta: Cauchy on |W|=C' R with C' larger than required, |s−1|=C'' sufficiently large, using the angular tail and (3). Negative powers in W do not affect this extraction.

For n≥δ M, j≥δ' n, any fixed δ,δ'>0, the factorial bound and (3) give exp(−c n log R), locally uniformly even for bounded s, since M=R^{1−o(1)}. For n≥K M, j<n/8, put u=n/M. Cauchy at |W|=√u R, |s−1|=η and the angular bound above (P) gives
      |a_{mj}| R^m η^j ≤ exp(C M√u (1+log u)) u^{−m/2}.
Thus (3) costs exp(−c n log u) for K sufficiently large on fixed compacts. In fact for |L|≤C_0, y and b fixed in arbitrary large disks, K can first depend on these disks. Of all the terms n≤K M only j=o(M) need be retained at any finite exponential rate, by the first bound and diagonalization. On them the growth from (3) after removing |W|^m η^j is exp(o(M)). Cauchy at |W|=t R, t=|L|, |s−1|=η gives the exact upper estimate (2), independent of the b,y sizes. The same bounds apply locally uniformly in t on compact annuli.

Compactness for psh functions and the upper-limit property apply. No collapse is possible by the circle mean at y=b=0 from the forward values and the angular tail. Liouville in y and b gives (1). Each circle maximum of I is ≥0 by the same circle test. Removability with (2) gives I(0)=0.

### The limiting graph at the second scaling

Use complex affine coordinates
\[
 X-o=R^2 l w+R z d+\eta q B,\qquad L=2l/z,\qquad z\ne0 .
\]
For \(L\ne0\) take \(z\) so \(a_0=P+z/L\) is in the offset disk. We may always choose such \(z\). For \(q\) in arbitrary bounded disks, locally the inverse chart has \(a=a_0+\eta q+O(R^{-2})\) and \(v=\lambda/R\to L c(a_0)/2\), choosing the sign so \(r/\lambda\sim c(a)\), \(r/R\to z\). Indeed
\[
 2\lambda^2=2R^2l+\bar P,\quad a=P+\eta q+Z^2/(2\lambda^2),
 \qquad r/R=\sqrt{z^2+2\eta l q}=z+\eta Lq/2+O(\eta^2).
\]
Hence \((W/R,(s-1)/\eta,R/r)\to(L,-Lq/(2z),1/z)\), a locally invertible holomorphic change with uniformly controlled inverse Jacobians on smaller charts. For either sign put \(a_\epsilon=\epsilon ik,\ f_R=e^{-a_\epsilon R z} A_\epsilon\). The functions satisfy
\[
 (2\partial_l\partial_q+\eta\partial_z^2+2a_\epsilon M\partial_z)f_R=0,\qquad
 M^{-1}\log|f_R|\longrightarrow
 J_\epsilon=I_\epsilon(L)+\Re(a_\epsilon Lq/2)
\]
in local \(L^1\). The equation follows by scaling the constant Helmholtz equation and conjugating. For convergence, pull back the logarithmic limits just obtained, using continuous approximation in \(L^1\) and the Jacobian bound. The error \(O(e^{-D R})\) in the normalized spherical approximation has no effect in measure on the logarithmic scale \(M=o(R)\), since the limiting logarithms are finite almost everywhere. Compact upper bounds and plurisubharmonic compactness then give the asserted convergence, using also \(\log|r|=o(M)\).

In these coordinates the common graph becomes a holomorphic graph \(q=q_R(L,z)\to0\) locally uniformly, choosing any local branch. In fact
\[
 \frac{Z-\lambda G(\lambda^{-1/h},a)}{M}=-L q/2+o(1).
\]
Here \(h\) is again the finite cover degree. Use the expansion of \(r/R\), \(r=c(a)\lambda+O(1/R)\) on these compact sets and \(R^{-1/h}=o(\eta)\). The convergence is holomorphic so the assertion follows by Rouché and the implicit function theorem. Both \(f_R\) are 1 on the graph. The upper limit property now gives \(I_\epsilon(L)\ge0\) for every \(L\ne0\).

We use the following disk estimate from 75-ZM4, including its proof. The limit function \(I\) below is one of the \(I_\epsilon\), and \(a\) in this local lemma is the nonzero constant \(a_\epsilon\). We only need the nonvanishing disks through a set filling almost every starting point in volume, with the indicated control of their velocities.

Write a=a_ε, f_j=f_R, u_j=M^{-1} log |f_j|−Re(a L q/2), I=I_ε. Thus u_j tends to I in local L¹, the convergence called (2) here. Derivatives of real-valued functions use real differential Re(P·dX). Complex coordinates (L,z,q) and affine coordinates (l,z,q), l=Lz/2, are distinguished throughout.

All estimates are inside compact boxes with several margins. The gradients in (2) converge to the weak gradient in local L¹: the positive real Laplacians have uniformly bounded mass on compacta by (2) with cutoffs. Subtract the potentials of these measures localized with a smooth cutoff equal to one on a larger compactum. The fundamental solution of the real Laplacian and its first derivatives are locally integrable. Approximation in L¹ by smooth kernels and weak convergence of the measures give L¹ convergence of the potentials and their gradients. Apply harmonic interior estimates to the remainders. In particular all limit gradients are finite almost everywhere.

For a large parameter C maximize on a closed larger box
       u_j(X)−|X−Y|_C²,    X=(L,z,q),    |X|_C²=C|L|²+(|z|²+|q|²)/C
for centers Y in an interior box. For C→∞ sufficiently slowly as j→∞ the following hold:
 (i) maximizers are interior, converge in distance to their centers uniformly, and satisfy the upper contact inequality with quadratic remainder |ΔX|_C²;
 (ii) the set of these contacts covers the interior box except for volume tending to zero;
 (iii) at contacts, the complex q and z derivatives of u_j (in this coordinate system) are o(1/C).
Indeed for fixed C any limit of maximizers maximizes the limit penalized function at the limiting center, by the psh upper-limit property and recovery at every point of finite limit value by submeans. That maximizer has the same z,q as its center and, for large C, L arbitrarily close uniformly. For the latter assertion use fixed small balls around center values of L, each containing a point where I is bounded below, with a uniform lower bound by finite covering. Thus take C in a slow diagonal, also with M/C→∞ and η C→0. Differentiating at the maximum gives (iii). In real coordinates scaled to convert the norm to the ordinary Euclidean one, the contact-to-center map is X↦X−∇u_j/2. It is smooth near contacts since f_j does not vanish there. Its derivative at contacts is symmetric nonnegative with trace the real dimension, as u_j is pluriharmonic there. Thus its determinant is ≤1. By change of variables with multiplicities, the contact set has volume at least the volume of the center box. One may use the elementary bound on image volume by the integral of absolute Jacobian, from linear approximation on fine cubes on a neighborhood of the compact contact set. The contacts are compact by the maximum property and continuity away from zeros. Their part outside the box has vanishing volume by (i). This proves (ii).

Retain contacts with |2∂_L u_j|≤G for a fixed large G. In affine (l,z,q) write P for the complex differential at that contact of M^{-1}log|f_j|. Write D=2∂l∂q+η∂z², and V=(P_q,a+ηP_z,P_l). With g(H)=f_j(X+H)e^{−M P·H}/f_j(X) in these affine coordinates, one has
   (∂_V+b_j)g=−Dg/(2M),  b_j=M(2P_l P_q+ηP_z²+2aP_z)/2.
We claim uniformly on a disk |s|≤c_G independent of j,
   M^{-1}log |f_j(X+sV)|=M^{-1}log |f_j(X)|+Re(s P·V)+O_G(1/M).   (4)

For details, use linear scaled increments
 U=√C(Δl−L Δz/2), Z'=Δz/√C, Q'=Δq/√C
at the contact. In these coordinates D has bounded coefficients since η C→0. On a ball of radius c/√C,
          log|g|≤K_G M (|U|²+|Z'|²+|Q'|²).
Indeed ΔL=2U/(√C(z+Δz)), and the remainder from replacing it by its linear part after pairing with the bounded L differential costs O_G(|U Z'|); the phase aLq/2 adds also O(|U Q'|). The asserted estimate follows from the contact quadratic. The scaled length of V is O_G(1/√C) because P_q=a L/2+o(1/C), P_l and P_z are bounded. Thus a fixed s disk stays inside that ball, after shortening it. At zero g=1, ∂g=0, so Cauchy at radius c'/√M gives b_j=O_G(1). All coefficients are constant and commute. As in the characteristic disk argument above, the j'-th Taylor coefficient of e^{b_j s}g(sV) is (−1)^{j'}D^{j'}g(0)/((2M)^{j'}j'!). For 1≤j'≤c' M/C the bound at radius c''√(j'/M) gives modulus ≤K_G'^{j'}, using (2j')!/(j'! j'^{j'})≤2^{j'}. Beyond that cutoff Cauchy on the fixed s circle gives the same form because the cost there is at most exp(K_G'' M/C). On a sufficiently small fixed disk the Taylor sum is within 1/2 of one. This proves (4). The shrinkage of the Gaussian neighborhood does not shorten the disk.

We give the consequence directly. Almost everywhere convergence of the values and gradients, as well as eventual contact at almost every starting point, hold on a further subsequence by the volume assertion. Work on smaller boxes where (4) applies. For almost every fixed \(L\) with \(I_\epsilon(L)>0\) let \(p=2\partial_L I_\epsilon(L)\), and fix \(G_0>|p|+1\) as the derivative cutoff in that calculation. At almost every \((z,q)\) with \(q\) sufficiently small and \(z\) on a smaller disk, the limiting rate is \(>I_\epsilon(L)/2\). At each such starting point the disks (4), shortened by a uniform positive factor depending on \(G_0\), the margins and \(I_\epsilon(L)\), have rate strictly positive throughout for late indices. They therefore avoid the actual graph. In \((L,z,q)\) they converge uniformly on this disk to
\[
 L_s=L,\qquad z_s=z+a_\epsilon s,\qquad
              q_s=q+s(2p+a_\epsilon q)/z .
\]
Indeed the complex derivatives in the affine coordinates tend to
\(P_q=a_\epsilon L/2,\ P_l=(2p+a_\epsilon q)/z\) and \(P_z\) is bounded. The limiting formula follows by the definition of \(V\) in the calculation. If \(p\ne0\), taking an even smaller open disk of starting \(q\)'s about zero gives a simple zero of \(q_s\) inside the fixed disk. Rouché applied to the moving \(q\)-coordinate minus \(q_R\) evaluated along the moving base then forces the forbidden intersection. Almost every starting point in this open set was available. The argument uses countably many boxes and integer cutoffs, so \(2\partial_L I_\epsilon=0\) almost everywhere on \(\{I_\epsilon>0\}\).

On the zero level the weak gradient vanishes almost everywhere too, by absolute continuity of local \(W^{1,1}\) functions on almost every coordinate line and the one-variable derivative at density points of a level. The \(W^{1,1}\) property was proved in the disk calculation, or follows from the locally integrable derivative of the logarithmic potential in one complex dimension. Thus both \(I_\epsilon\) are constant, hence zero by the bounds near zero. Applying the uniform upper limit property at inverse radius zero on the compact in (P), and using the angular truncation error there, contradicts (P). This proves (S).

### Identification on a whole angular cylinder

We include the estimates from R2416 that apply now with \(L_*=0\) by (S). In this part \(s=d\cdot\omega\), \(M=\max(|W|,|V|)\), and (3) again denotes the measured coefficient bound. Formula numbers (4)–(7) are local.

### Spherical estimates at weights close to the degree

For complex \(\omega^2=1\) write
\[
                 W=\bar w\cdot\omega,\quad V=w\cdot\omega,\quad
                   s=d\cdot\omega,\qquad W V=1-s^2 .
\]
Use \(\mathscr Y_{jm}\) for orthonormal harmonics with homogeneous harmonic extensions. Write \(l=j-|m|\), and \(M=\max(|W|,|V|)\). We have
\[
 |\mathscr Y_{jm}(\omega)|
      \le C(j+1)^C K_{jl}\, M^{j-l}(1+|s|)^l,\qquad
 K_{jl}\le C_0^j,\quad
   \lim_{\tau\downarrow0}\limsup_{j\to\infty}\max_{l\le\tau j} K_{jl}^{1/j}
                \le1.                                               \tag{4}
\]
One can take \(K_{jl}\) to be the sum of the multinomial coefficients times \(2^{l-2i}\) for counts \(j-l+i,l-2i,i\), \(0\le 2i\le l\). Indeed the null-cone coefficient formula at the end of the regular-wave calculation above takes the indicated extreme-side coefficient of
\((t^2 V/2+t u_0 s-u_0^2 W/2)^j\), or exchanges \(W,V\). Its norm is at least \(2^{-j}/(C(j+1)^C)\) by that formula. In each term pair \(i\) factors of \(W,V\), using \(|WV|\le(1+|s|)^2\). The stated bounds follow since for \(l\le \tau j\) at most \(\tau j\) choices fall outside the most frequent category, with sum bounded by \(2^l\sum_{p\le \tau j}\binom jp 2^p\) for small \(\tau\). Here and below constants can absorb low orders. The same homogeneous bound holds for real \(Y=y-o\) in place of \(\omega\), with \(M=|w\cdot Y|\) and \(1+|s|\) replaced by \(C(1+|Y|)\), by the very same polynomial expansion.

A compact source formula for any realizing wall gives
\[
                   f(\theta)=\int e^{-ik\theta\cdot Y}\,d\mu(Y)
\]
for a finite complex measure on that translated wall. In particular \(j!|f_{jm}|\le C^{j+1}\) by Taylor expansion and orthogonality. The exact projection of the kernel against \(\overline{\mathscr Y_{jm}}\) is
\[
 \frac{4\pi(-ik)^j}{(2j+1)!!}\overline{\mathscr Y_{jm}(Y)}
 \sum_{h\ge0}
       \frac{(-k^2 |Y|^2/2)^h}
            {h!\,\prod_{p=1}^h(2j+2p+1)} .
\]
For example expand the scalar integral \(4\pi\sin(k|Y|)/(k|Y|)\) and apply the conjugate harmonic differential polynomial divided by \((-ik)^j\). Trace freeness leaves on \(|Y|^{2n}\) the multiplier \(2^j n!/(n-j)!\) times \(|Y|^{2n-2j}\) and the harmonic polynomial, giving the formula. The sum is uniformly bounded, and \(j!/(2j+1)!!\le C(j+1)^C 2^{-j}\). Applying the real version of (4) proves the upper bound in (1).

### What would be accessible beyond the measured length

Use \(L_*=(2/k)\lim_{\tau\downarrow0}\limsup_j\max_{|m|\ge (1-\tau)j}(j!|f_{jm}|)^{1/j}=0\), and fix any \(a_0\in D\). Use a closed smaller disk about \(a_0\) with this strict inequality. For \(r^2=(X-o)^2\ne0,\ \omega=(X-o)/r\), consider the signed spherical series
\[
 \begin{split}
 Q_\epsilon(r,\omega)&=\sum_{j=0}^\infty g_{\epsilon,j}(\omega)
                                             B_{\epsilon,j}(r),\\
 B_{\epsilon,j}(r)&=\sum_{p=0}^j
        \left(\frac{\epsilon i}{2 k r}\right)^p
                    \frac{(j+p)!}{p!(j-p)!},
 \qquad \epsilon=\pm1 .
 \end{split}                                                        \tag{5}
\]
Here \(g_{+,j}\) is the degree \(j\) part of \(-f/(4\pi)\) and \(g_{-,j}\) that of its conjugate on the real sphere. Thus the estimates apply to both signs, including (3) of the single-rate assumption above.

Fix \(M_0>0\) with \(L_* M_0<1\). There is \(\eta_0>0\) such that for large \(R_0\) the series (5) converge normally with
\[
             |Q_\epsilon|\le e^{C R_0}
 \quad\text{if}\quad |r|\ge R_0,\quad M\le M_0 R_0,\quad
                                  1+|s|\le\eta_0 R_0 .              \tag{6}
\]
Constants do not depend on larger \(|r|\). To see this, bound the radial sum by the absolute sum at \(R_0\). The last coefficient there is
\[
               \frac{(2j)!}{j!(2kR_0)^j}
                        \le j!\left(\frac2{k R_0}\right)^j .
\]
The term \(j-h\) relative to it is bounded by \((k R_0)^h/h!\), since each factor \((j-i)/(2j-i)\le1/2\). This gives an extra factor of at most \(e^{kR_0}\). For \(l\le\tau j\) and large \(j\), combine (4) and the definition of \(L_*\) with a small slack in \(L_*\) and in \(K_{jl}^{1/j}\). Taking \(\tau>0\) sufficiently small and \(\eta_0\le M_0\), the remaining factor decays geometrically, since \(L_*M_0<1\). For \(l>\tau j\) use \(j!|f_{jm}|\le C^{j+1}\) and choose \(\eta_0\) sufficiently small so the factor \(\eta_0^{\tau j}\) gives geometric decay even after all fixed exponential costs. This proves (6), with margins when the constants are taken strictly. It also shows the part \(j>B_0 R_0\) is exponentially small for sufficiently large fixed \(B_0\).

When \(1+|s|\) is bounded the bound in (6) improves to \(\exp(o(R_0))\). Indeed keep only \(j\le B_0 R_0\). The radial sum there is at most \(\exp(Cj^2/R_0)\), by \((j+p)!/(j-p)!\le(2j)^{2p}\). Absorb this and the fixed angular costs in an exponential in \(j\). For every \(\delta>0\) the fixed-axis bound gives for these terms, after increasing constants,
\[
                     C_\delta (C\delta)^j
                           \frac{(M_0 R_0)^{|m|}}{|m|!}.
\]
Summing first over \(j\ge |m|\) then over the weights and taking \(\delta\) arbitrarily small proves the improvement.


### Identification on the prescribed marking

Choose \(M_0\) strictly greater than the supremum of \(1/|a-P|\) on the small offset disk, with \(L_*M_0<1\), shrinking the disk if necessary. In the actual chart
\[
 \begin{split}
     r^2&=2\lambda^2(a-P)-\bar P(a-P-\lambda^2u^2/2),\\
     r W&=2\lambda^2-\bar P,\qquad r V=a-P-\lambda^2u^2/2,\qquad
     r s=\lambda^2 u .
 \end{split}                                                        \tag{7}
\]
Use the root with \(r/\lambda\) close to \(c(a)\) for \(|u|\) small and \(|\lambda|\) large. This changes sign at \(-\lambda\) with \(u,a\) fixed. By (7), (6) holds with margin at \(R_0=|r|\) over this whole chart for sufficiently small \(|u|\).

Write \(\widetilde A_\epsilon=e^{\epsilon ikr}Q_\epsilon(r,\omega)/r\). It gives exactly the same regular sum as \(A_\epsilon\) under reversal of \(\lambda\). Indeed that sum is
\[
           \frac{\epsilon ik}{2\pi}
                    \int_{S^2} g_\epsilon(\theta)
                              e^{\epsilon ik r\theta\cdot\omega}\,d\theta ,
\]
where \(g_\epsilon=\sum_j g_{\epsilon,j}\), by the regular sum identity in the regular-wave calculation above. For one homogeneous harmonic \(H_j\), apply \(H_j(\partial_{X-o})/(\epsilon ik)^j\) to the identity for constants. Trace freeness reduces the differentiation of a radial function to \(H_j(X-o)(r^{-1}\partial_r)^j\). Applied to the two exponentials divided by the signed radius, this gives the polynomials (5) at \((r,\omega)\) and \((-r,-\omega)\). In detail the polynomial for the first term satisfies
\[
       B_{\epsilon,j+1}
          = B_{\epsilon,j}+
            (B'_{\epsilon,j}-(j+1) B_{\epsilon,j}/r)/(\epsilon ik)
\]
by differentiation and direct substitution in (5), and the other term uses the parity of \(H_j\). The integrated series converges by real-sphere convergence of the densities, the two radial series by (6).

Now fix \(a\) in the smaller disk and take \(Z=\lambda y\) with \(y\) in a fixed bounded disk about zero. On this chart \(s\) stays bounded. Both \(r e^{-\epsilon ikr}A_\epsilon\) and \(Q_\epsilon\) are bounded by \(\exp(o(|\lambda|))\), the former by (1) of the single-rate assumption above and \(r=c(a)\lambda+O(1/|\lambda|)\), the latter by the last part of (6). These upper estimates hold in all arguments of \(\lambda\). For fixed \(a,y\), the difference \(E(\lambda,y)\) of these two normalized quantities is holomorphic in an exterior annulus. Equality of the two regular sums gives
\[
                  E(\lambda,y)=e^{-2\epsilon ikr} E(-\lambda,-y).
\]
The second argument changes sign to keep the physical point fixed. On some fixed open sector the difference therefore decays at a strictly positive exponential rate since \(c(a)\ne0\). Its circular log mean would be bounded above by a negative constant times the radius, impossible for a nonzero function by convexity of its circular mean in the log radius. Hence \(E=0\). By holomorphic identity in \(u=y/\lambda\), first at each sufficiently large fixed \(\lambda\), the marked fields equal the spherical formulas on the entire smaller product for small \(|u|\). This identification did not use a path of physical clear lines out of the offset disk.

### Propagation all the way down the angular radius

For a constant \(C_*>1\), choose it sufficiently large that the hypothesized graph, over a smaller offset disk at large \(|\lambda|\), has \(1<|W|<C_* |r|\) with margin, and \(s\to1\). This follows from (7) and \(r/\lambda\to c(a)\ne0\). Its image lies on common hypersurfaces of
\[
  e^{\epsilon ik r(s-1)}=Q_\epsilon(r,\omega)/r,\qquad
  \omega\ \text{given by } W,\ s,\ V=(1-s^2)/W .                    \tag{8}
\]
Indeed the maps above are local coordinate changes at the points considered. We will show that no such hypersurfaces reach the region
\[
  1\le |W|\le C_*|r|,\qquad |s-1|\le \delta |W|
\]
for a fixed small \(\delta>0\), \(|r|\) large. The proportionality to \(|W|\), rather than \(|r|\), matters here.

Choose constants \(0<\beta<1<L,\ L\beta<1\) and \(\kappa>0\) with \(\kappa C_*<\beta\). Use (6) with \(M_0> 4(L+2)/\kappa\), and choose \(\delta>0\) sufficiently small for its \(\eta_0\) bound below. This is possible because (S) gives \(L_*=0\). All restrictions are taken with margins. In particular (8) is holomorphic on a neighborhood of the entire displayed region for large \(|r|\), by (6) with \(R_0\) the larger of \(\kappa|W|\) and a sufficiently large fixed constant. Here \(|V|\le2\delta+\delta^2|W|\). Bounded \(|W|\) in this region is impossible for simultaneous zeros as \(|r|\to\infty\), since the two left sides multiply to one and the \(Q_\epsilon\) are bounded uniformly by (6).

Suppose there is a sequence of common hypersurface points with
\[
 |r_j|\to\infty,\quad N_j=|W_j|\to\infty,\quad N_j\le C_*|r_j|,
 \qquad |D_j|=\delta N_j,\qquad D_j=s_j-1 .
\]
Consider
\[
 W=\xi W_j,\quad s=1+D_j\xi,\quad
 V=-(2+D_j\xi)D_j/W_j,\qquad |\xi|\le L,\quad |r|\ge\beta |r_j|.
\]
This is holomorphic also at \(\xi=0\), where one uses the unit direction in Cartesian coordinates. With \(R_0=\kappa N_j\), the bounds in (6) hold, since \(M\le (L+2)N_j\) and \(1+|s|\le 2+L\delta N_j\). At simultaneous solutions on this cylinder,
\[
       |r|\le e^{C N_j},\qquad |\Im g|\le C N_j,
          \qquad g=rD_j \xi ,
\]
by the product of the two equations and then each signed equation. A common analytic curve passes through \((r_j,1)\), by restricting a defining factor of the common hypersurface. It cannot restrict identically to zero on a neighborhood, since that would imply both equations on the cylinder identically, contrary to the radius bound. Take the one-dimensional components of the simultaneous analytic set with margins.

On these curves over \(\alpha_j\le|\xi|\le L\), with
\(\alpha_j=e^{-(C+3)N_j},\ D'_j=(2C+2)N_j\), compare
\[
 2\Re\exp((L\beta |r_j| |D_j|\pm g)/D'_j)
             \quad\text{with}\quad
        \frac{\log(L/|\xi|)}{\log(L/\alpha_j)}.
\]
The two expressions on the left are positive. Each is at least one at \(|r|=\beta|r_j|\) and at \(|\xi|=\alpha_j\), using the radius bound at the latter edge. The expression on the right vanishes at \(|\xi|=L\). The lower comparison follows from the minimum principle on the curve normalizations. The part considered is compact by the bounds, and no positive-dimensional compact component can be contained in the open cylinder, by the maximum principle on the coordinates. At \((r_j,1)\) this gives
\[
 |\Re g|\le L\beta |r_j||D_j|+O(N_j\log N_j),\qquad
 |r_j|\le L\beta |r_j|+O_\delta(\log N_j).
\]
Since \(N_j\le C_*|r_j|\), this is impossible. Thus the outer boundary \(|s-1|=\delta |W|\) is free of the common divisor uniformly for large \(|r|\).

Finally fix \(r\) at any one sufficiently large graph point. In the annulus \(1<|W|<C_*|r|\), take the common divisor of (8) restricted **from the three complex coordinates**, in \(|s-1|<\delta |W|\). Its intersection with this fixed \(r\) slice is nonempty by choice and projects properly to the annulus by the just proved boundary exclusion. It has no full \(s\)-fiber since the divisor is closed also across the boundary, which is disjoint from it. Its projection is open by local Weierstrass preparation in \(s\), and closed by properness. Thus the projection includes \(W=2\), already excluded by the bounded-\(|W|\) argument. This contradiction proves that at least one sign has the absolute rate.

For this sign, the layer bound at any \(a\) gives
\[
 |\Re(\epsilon ik c(a)v)|\le
     \max_y \Re\big(\epsilon ik v\sqrt{2(a-w\cdot y)}\big)
\]
for every complex \(v\), by the uniform upper bound from the leading distances, local \(L^1\) convergence and continuity of the two sides. The separating real-linear functionals on the complex plane give both convex-hull inclusions. This finishes the proof.
