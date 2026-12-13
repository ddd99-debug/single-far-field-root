# Tangential characteristic contact forced by a second complete wall

## Statement

Fix the original \(k>0,d\in S^2\), the CB obstacle \(A\), and its actual material-outward Dirichlet conormal \(q=\partial_\nu U_A\) for the single coefficient-one plane. Let \(\Gamma=\partial A\), \(\pi x=x-(x\cdot d)d\), and \(h_D(n)=\sup_{x\in D}n\cdot x\). In the following quantitative expressions an arbitrary fixed origin is used. For \(b\in d^\perp,\lambda=s+it\) and \(y\in\Gamma\), put
\[
 Q_y(b,\lambda)=|b-\pi y|^2+(\lambda-y\cdot d)^2,\qquad
 J_A(b,s,t)=\frac{1}{4\pi}\int_\Gamma |q(y)|
 \frac{\exp[-k(|t|-|\Im\sqrt{Q_y(b,\lambda)}|)]}
 {|Q_y(b,\lambda)|^{1/2}}\,dS_y .
\]
The modulus of the imaginary part is independent of the square-root sign.

Assume \(\overline A\Subset B\) is a distinct original CB obstacle with the same complete complex far field. Then for every unit \(n\perp d\) and every \(h_A(n)<h<h_B(n)\), there exist \(b\cdot n>h\), \(y_*\in\Gamma\), and \(t\ne0\) such that
\[
 s=y_*\cdot d,\qquad |t|=|b-\pi y_*|,\qquad J_A(b,s,t)\ge1 .
\]
The circle in the real plane \(y\cdot d=s\) with center \(b+sd\) and radius \(|t|\) is tangent to \(\Gamma\) at every intersection, in the sense that its tangent line lies in the wall tangent plane. There is at least one intersection. The integral is finite even if the contact is degenerate or extends along an arc. This test concerns the true conormal on the whole inner wall, without analytic continuation of its density or a lower cutoff on \(|Q_y|\).

At such contacts with \(r=|b|\) sufficiently large,
\[
  J_A(b,s,t)\ \le\ C_A\|q\|_\infty r^{-1/2}
        \exp[-k(r-R_A-C_A\sqrt{1+r})] ,
\]
where the geometric constants can be chosen for the fixed inner wall and origin. In particular, a nested physical pair requires a contact passing the indicated whole-source test beyond every such \(h\). No converse or all-pair nonexistence is claimed.

## Proof

### The layer bound up to real-source contacts

The actual full zero extension gives \(U_A=p-S^+_\Gamma q\) in \(G_A\), where the outgoing kernel is \(e^{ik|x-y|}/(4\pi |x-y|)\). The reflected germ at real points is \(p^\sharp-S^-_\Gamma\bar q\), with \(p^\sharp=e^{-ikd\cdot z}\) and the incoming kernel. At targets \(z=x+itd,\ x=b+sd\) both continue using the same chosen roots of \(Q_y\), with opposite exponential signs. For either root
\[
 |\Im\sqrt{Q_y}|^2=(|Q_y|-\Re Q_y)/2\le t^2
\]
since \(|Q_y|\le |x-y|^2+t^2\). If both continued fields vanish, select the plane of larger modulus \(e^{k|t|}\). The absolute value of its layer equality gives
\[
           1\le J_A(b,s,t)
              \le \frac{\|q\|_\infty}{4\pi}\int_\Gamma |Q_y|^{-1/2}\,dS_y .       \tag{1}
\]
The same estimate works for any coherent choice of the roots on the real source, whenever both field traces have been continued with those roots.

We establish a bound uniform even as the distance to the characteristic set tends to zero. Put \(R=(|x|^2+t^2)^{1/2}\). For large \(R\),
\[
                  \int_\Gamma |Q_y|^{-1/2}dS_y\le C_A R^{-1/2}.                       \tag{2}
\]
To see the uniformity, consider any sequence \(R\to\infty\), pass to normalized limits \(u=\lim x/R,\ v=\lim(t/R)d\) and write \(L=(u+iv)\cdot(u+iv)\). If \(L\ne0\), then \(Q_y/R^2\to L\) uniformly and the integral is \(O(R^{-1})\). If \(L=0\), \(u,v\) are nonzero orthogonal vectors of equal length. On each two-dimensional tangent plane of the smooth compact source at least one of the two real linear forms \(u\cdot dy,v\cdot dy\) is nonzero. A finite family of smooth rectangular source charts covering \(\Gamma\), narrowed locally before taking the finite cover, has the following property for large indices of this sequence. In each rectangle one coordinate derivative of either \(\Re(Q_y/R)\) or \(\Im(Q_y/R)\) is bounded away from zero and has fixed sign. Indeed their source derivatives converge uniformly to \(-2u\cdot dy\) and \(-2v\cdot dy\); the possibly large constant term is irrelevant. Their coordinate derivatives and the surface Jacobians are uniformly bounded. Holding the other coordinate fixed, change variable to that real component. Its image is an interval of uniformly bounded length, regardless of its position. The integral of \(|w|^{-1/2}\) over any such interval is uniformly bounded. As \(|Q_y/R|\) bounds the modulus of the selected component from above, this gives \(O(R^{-1/2})\). A sequence violating (2) with unbounded ratio would have a normalized subsequence of one of these two kinds. This proves (2).

There is also a local bound at any nonreal finite target \(x_*+it_*d\), \(t_*\ne0\), for integrals of \(|Q_y|^{-p/2}\) at nearby real \(b,s,t\), with any fixed \(1<p<2\). At a source zero the two ambient real vectors \(x_*-y,\ t_*d\) are nonzero and orthogonal. The same source-coordinate argument applies to \(\Re Q_y,\Im Q_y\), now using the integrable power \(|w|^{-p/2}\). Off the source zeros one has the immediate local bound. Compactness gives a finite cover. The source zeros lie on a circle, of surface measure zero. It follows by uniform integrability and pointwise convergence off the circle that \(J_A\) is continuous through this target on the real \(b,s,t\) parameter space. In this argument the exponential factor is single-valued, bounded by one, and continuous away from the circle. In particular no positive gap in the characteristic distances is needed at the limit.

### A real wall patch over a prescribed exterior transverse cap

Fix \(n,h\) as in the assertion. The projection of \(B\cap\{n\cdot x>h\}\) contains a nonempty open subset of \(d^\perp\). Choose there a regular value of the smooth compact wall projection \(\Gamma_B\to d^\perp\), using Sard's theorem. A line through such a value meets \(B\), hence meets its boundary, and the wall is a local graph over the transverse plane at every such intersection. Nearby we can also require \(q_B=\partial_{\nu_B} U_B\ne0\), because vanishing on an open wall together with the zero trace would force the genuine exterior field to vanish. Write \(b_0+\lambda_0 d\) for such a graph point, with \(b_0\cdot n>h\) and \(\lambda_0\in\mathbb R\).

Strict nesting gives \(G_B\subset G_A\). Exterior uniqueness and Rellich give \(U_A=U_B\) on \(G_B\). Thus \(U_A\) is real analytic through the chosen wall patch, is zero on it, and \(\partial_d U_A=(d\cdot\nu_B)q_B\ne0\) at the graph point. The graph is real analytic there: one real component of a constant complex multiple of \(U_A\) has nonzero \(\partial_d\), and its implicit graph agrees with the given graph. On the complex two-plane \(z=b_0+\zeta n+\lambda d\), the fields \(U_A,U_A^\sharp\) have a common nonvertical complex zero curve at \((0,\lambda_0)\). This follows by complexifying the real-analytic graph restricted to \(b=b_0+\zeta n\) and using the one-variable identity theorem for each trace. The outgoing field has nonzero \(\lambda\)-derivative at the starting point.

### Continuing the projected common curve to its first boundary

For complex \(\zeta,\lambda\) now take \(Q_y=(z-y)\cdot(z-y)\), bilinearly. The open set \(O\subset\mathbb C^2\) where every \(Q_y\ne0\) contains the starting point. Over its component there is a covering by the compatible square-root families on \(\Gamma\). At the start use the positive real roots. Along any path these families lift continuously, since compactness of the source gives a uniform nonzero lower bound locally along the path. At a given target two lifts differ by a common sign, as their quotient is continuous on the connected source wall with values in \(\{1,-1\}\). Locally a lift extends holomorphically in the target by the usual local series for the root, uniformly in the source. This constructs a cover of at most two sheets in the component reached from the initial lift. Both integrated fields are holomorphic on this complex surface. Here \(U^\sharp\) as continued means the incoming exponential with the same continued root and the conjugated density.

Let \(Z\) be the irreducible analytic component of their common zero locus containing the initial curve germ. Near that point the outgoing zero is simple in \(\lambda\), so \(Z\) is a complex curve. Its projection to \(\zeta\) is nonconstant, and therefore open even at its singular points. One can apply the one-variable open mapping theorem to a local normalization branch; no local branch can be identically vertical on an irreducible nonvertical curve, by the analytic identity theorem. Irreducible components of an analytic set are closed in the ambient complex surface.

The open set \(\operatorname{proj}_\zeta Z\) contains \(0\). Along the positive real ray the interval issuing from zero has a finite right endpoint \(T>0\), because (1)–(2) preclude all common zeros as \(b=b_0+\zeta n\) goes to real infinity, uniformly in complex \(\lambda\). Select \(\zeta_j\uparrow T\) in that interval and lifts \((\zeta_j,\lambda_j)\in Z\). Equations (1)–(2) also bound \(\lambda_j\). Take a subsequence with limit \(\lambda_*=s+it\). If all real-source \(Q_y\) remained nonzero at \((T,\lambda_*)\), a small evenly covered neighborhood would give a convergent subsequence of the lifts in the same component. Closedness of \(Z\) and openness of its projection would extend the interval past \(T\), which contradicts its choice.

There is therefore a contact \(Q_{y_*}(b,\lambda_*)=0\) at \(b=b_0+Tn\). Since \(b\cdot n>h>h_A(n)\), \(b\ne\pi y\) for every \(y\in\Gamma\), and \(t\ne0\). The real and imaginary parts of the contact equation give the claimed circle. At any intersection the differential of \((\Re Q_y,\Im Q_y)\) on the two-dimensional source wall cannot have rank two: if it did, the real implicit function theorem would furnish a source zero for every nearby target, including the preceding source-free targets. The ambient differential has rank two and its kernel is the tangent line of the circle. Rank loss on the wall means precisely that this line is tangent to the wall. The previously proved continuity of \(J_A\) and (1) give \(J_A(b,s,t)\ge1\).

### Size of the actual-source requirement

Fix \(R_A\) bounding \(|y|\) on \(\Gamma\). At a contact, \(|s|\le R_A\) and \(||t|-r|\le R_A\). Uniformly in \(y\in\Gamma\),
\[
 Q_y=|b-\pi y|^2-|b-\pi y_*|^2+(s-y\cdot d)^2+2it(s-y\cdot d)
        =O_A(1+r).
\]
It follows that \(|\Im\sqrt{Q_y}|\le C_A\sqrt{1+r}\). Equation (2), valid also at integrable contacts, now gives the stated exponential upper bound. The proof forces an actual contact with sufficient source strength; the hypotheses of the original problem do not impose an incompatible upper bound for every inner wall and every positive nesting gap.
