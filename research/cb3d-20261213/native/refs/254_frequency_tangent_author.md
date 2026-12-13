# Moving a complete inner wall through one matching frequency

Fix an original three-dimensional configuration \(\bar A\Subset B\), incident direction \(d\), and wave number \(k_0>0\). Suppose the two complete sound-soft far fields for \(e^{ik_0d\cdot x}\) agree. The statements in the first three sections use this original plane. The last section constructs an isolated collision for the exact degree-zero-plus-three projection of a plane. The comparison there allows every smooth CB competitor, with arbitrary position, shape and topology.

## Exact first-order equation for the original plane

For the fixed material \(A\) let \(U_A(k)\) denote its actual total field. Let \(q=\partial_{\nu_A}U_A(k_0)\) on its wall, with normal out of the material. For complex inner-wall Dirichlet data \(f\), let \(P f\) denote the trace on \(\partial B\) of the outgoing homogeneous exterior Dirichlet solution for \(A\) at \(k_0\) with trace \(f\) on \(\partial A\). Put
\[
                        g=\partial_k U_A(k_0)|_{\partial B}.
\]
A real smooth inner-wall normal velocity \(h\), with frequency varying at unit speed and \(B,d\) fixed, cancels the entire first variation of the original far-field difference if and only if
\[
                              P(hq)=g.                                      \tag{1}
\]
There is at most one such velocity.

Indeed the Eulerian shape derivative is outgoing, solves the homogeneous equation and has trace \(-h q\) on the moving inner wall by differentiation of the zero trace. On the exterior of \(B\), the fixed-shape frequency derivatives of \(U_A,U_B\) have identical inhomogeneous terms at \(k_0\), since the fields there agree. Their difference is outgoing. In the representation on a sphere enclosing \(B\), all differentiated-kernel terms multiply the zero difference of the original Cauchy data. Thus the difference of the full derivatives, including the inner-wall motion, is homogeneous outgoing on the exterior of \(B\). Its trace on \(\partial B\) equals \(g-P(hq)\) since the fixed \(U_B(k)\) vanishes there for every \(k\). The exterior Dirichlet uniqueness theorem and Rellich's lemma give both implications of (1). If \(P(hq)=0\), the underlying outgoing solution vanishes outside \(B\), hence throughout the connected exterior of \(A\). Consequently \(hq=0\). The conormal \(q\) cannot vanish on any open wall patch by Cauchy uniqueness and the incoming plane at infinity. Continuity gives \(h=0\). [Fixed-geometry differentiated radiation calculation](./frequency-crossing-flux.md)

Equation (1) has a singular-value criterion for arbitrary wall velocities. Fix any integer \(m\ge2\). Use the real Hilbert domain \(H^m(\partial A;\mathbb R)\) and realify \(L^2(\partial B;\mathbb C)\) in the range. The operator \(T:h\mapsto P(hq)\) is compact by elliptic smoothing across the strict positive separation of the walls, and is injective by the preceding argument and continuous embedding of \(H^m\) in \(C^0\) on the two-dimensional wall. Let \((\sigma_j,e_j,f_j)\) be its nonzero singular system. Then (1) has a solution in this domain precisely when
\[
              g\perp\ker T^*,\qquad
              \sum_j |(g,f_j)_{\mathbb R}|^2/\sigma_j^2<\infty .
\]
The unique solution has coefficients \((g,f_j)_{\mathbb R}/\sigma_j\) in the source basis. These assertions follow by expanding in the singular vectors, whose closed source span is the full domain by injectivity. For a smooth motion one also needs the reconstructed \(h\) to be smooth. This test applies at one candidate equality. Injectivity alone does not supply a solution of (1) or an exact nonlinear continuation.

## Which shell spectral equations can be met at a double eigenvalue

Write \(\Omega=B\setminus\bar A\), \(U=U_A(k_0)\), and \(Cw=\partial_{\nu_A}w|_{\partial A}\) for a shell eigenfunction, differentiating from the shell. If (1) holds, every real Dirichlet eigenfunction \(w\) of the shell at \(k_0^2\) satisfies
\[
          \int_{\partial A}h\,q\,Cw\,dS
                    =2k_0\int_\Omega U w\,dx.                            \tag{2}
\]
In fact the full derivative \(V=\partial_k U_A+\text{shape derivative}\) in the shell has traces \(0\) on \(\partial B\) and \(-h q\) on \(\partial A\), and \((\Delta+k_0^2)V=-2k_0 U\). Green's identity against \(w\), with shell outward normal \(-\nu_A\) on its inner boundary, gives (2).

If the shell eigenspace at \(k_0^2\) has real dimension two, **all** of (2) can be met by a real \(h\) supported in any preassigned nonempty open patch of \(\partial A\). For the original plane \(u=\Re U,v=\Im U\) are independent there as shell functions. A dependence on the shell would continue to the connected exterior of \(A\), requiring a nonzero real standing quadrature of the plane to decay at infinity. These two functions form a basis. Set \(a=Cu,b=Cv\). On every nonempty open patch the three functions \(a^2,ab,b^2\) are real-linearly independent. A nontrivial quadratic relation would make \(a/b\) constant on a connected subdisk where \(b\ne0\). Such a disk exists because zero Cauchy data for \(v\) on an open disk are impossible. Constant ratio would in turn give the zero Cauchy pair for a nontrivial real combination of \(u,v\) and violate their independence.

The map from real smooth speeds compactly supported in the chosen patch to the three moments against \(a^2,ab,b^2\) is therefore onto \(\mathbb R^3\), by its trivial finite-dimensional annihilator. Prescribe the three moments to be \(2k_0\) times the entries of the \(L^2(\Omega)\) Gram matrix of \(u,v\). The mixed entries of (2) agree by symmetry, and the resulting \(h\) satisfies it for every \(w\). This uses the varying phase of the true conormal on each patch. Thus even all of the first eigenvalue and eigenspace moment conditions at a double shell eigenvalue leave the full outgoing range condition (1) open.

## A local test from a joint physical continuation

Suppose in addition there is a fixed slightly eroded inner solid \(A_-\Subset A\), with its wall a sufficiently close inward parallel of \(\partial A\), and a single continuation \(\mathcal U(k,x)\) of the actual outer field to \(G_{A_-}\), joint real analytic for \(k\) near \(k_0\) and \(x\in G_{A_-}\). Assume its exterior germ is the actual field for each \(k\). At \(k_0\) it agrees with \(U_A\) throughout \(G_A\). These joint and spatial extension hypotheses are additional. A match at one \(k_0\) provides only the corresponding single-frequency exterior continuation.

At any point \(x\in\partial A\) with \(q(x)\ne0\), a moving local zero wall is isolated at \(k_0\) in a neighborhood of this point whenever
\[
                   J(x)=\Im\{\partial_k\mathcal U(k_0,x)
                                         \overline{q(x)}\}\ne0 .           \tag{3}
\]
In fact in coordinates over the base wall the Jacobian of the two real quadratures with respect to normal distance and \(k\) is invertible at the point. The implicit function theorem makes their common zero set the unique graph of these two variables over wall coordinates. The entire known wall patch at \(k=k_0\) is such a graph, so there are no zeros in a smaller spatial neighborhood at any sufficiently near \(k\ne k_0\). This rules out converging distinct-frequency matches whose walls approach the patch and for which the continued field is the field on the relevant side, for example any bodies containing \(\bar A_-\) with walls in a shrinking tube about \(\partial A\). For these bodies \(G_{\rm candidate}\subset G_{A_-}\) and is connected, so equality outside \(B\) identifies the continued field there.

If \(q\) is nowhere zero on \(\partial A\), there is a sharper local alternative. For \(y\in\partial A\), first solve the single real equation
\[
        \Re\{\mathcal U(k,y+r(k,y)\nu_A(y))\overline{q(y)}\}=0,
                       \qquad r(k_0,y)=0.                                \tag{4}
\]
Its derivative in \(r\) on the base is \(|q(y)|^2>0\). Compactness gives a unique small global normal graph on a common \(k\)-interval and common tube. It is smooth in \(y\) and real analytic in \(k\) for each \(y\), by parametric implicit inversion. The constrained imaginary part
\[
          I(k,y)=\Im\{\mathcal U(k,y+r(k,y)\nu_A(y))\overline{q(y)}\}
\]
has \(I(k_0,y)=0\) and \(\partial_k I(k_0,y)=J(y)\). A complete candidate wall in that tube containing \(\bar A_-\) in its material must equal the graph (4). Its exterior field equals \(\mathcal U\), hence its wall is contained in the graph. A compact connected smooth embedded surface contained in another connected surface of the same dimension is open there by invariance of domain and closed by compactness.

Consequently a sequence of distinct matching frequencies tending to \(k_0\) with such candidate walls implies \(I(k,y)=0\) for all nearby \(k\) and every \(y\), by the real analytic identity theorem at each fixed \(y\). Conversely this vanishing supplies actual matching obstacles at every nearby frequency. The small normal graphs bound smooth CB bodies enclosing \(\bar A_-\) and strictly interior to \(B\) by the tubular isotopy. On each of their entire exteriors the stated continuation satisfies the Dirichlet problem with the original incident and outgoing asymptotics. This is a local continuation criterion for arbitrary varying walls. Its hypotheses and (3) distinguish the test at a proposed equality from the claim that a single equality must continue.

## A physical collision isolated among all smooth shapes

Fix any direction \(d\). Replace the incident plane by its projection onto spherical harmonic degrees \(0,3\) about the origin,
\[
             p_{03}(k,x)=j_0(kr)+7i^3 j_3(kr)P_3(d\cdot\hat x).
\]
It is a genuine entire incident Helmholtz wave for each \(k\), with fixed smooth angular density independent of \(k\). For a centered sphere its physical total is precisely the same angular projection of the original physical single-plane total. The double radial root at separation \(2\pi\) is a historical C095 seed. The following computation determines **every** smooth CB competitor for this projected datum throughout a positive frequency interval. [Historical degree-zero and degree-three construction](./angular-rank.md)

Put \(t=2\pi\). Define \(a>0\) as the unique root of
\[
                    2[a(a+t)]^2+15a(a+t)+75-5t^2=0,\qquad b=a+t.
\]
The left side strictly increases for \(a>0\). At zero it is negative and at one it equals \(92+19t-3t^2>0\), so \(0<a<1\). Fix the reference sphere of radius \(b\). For every \(2\pi<kb<3\pi\), its full-complex-data fiber for \(p_{03}\), among all original smooth CB materials, consists solely of that sphere, except at \(k=1\), where it consists of exactly the two balls of radii \(a,b\).

Write \(x=kr,\ y=kb\) temporarily, \(h_l=j_l+i y_l\), and
\[
            D_l(x,y)=j_l(x)y_l(y)-y_l(x)j_l(y).
\]
Here \(y_l\) denotes the spherical Bessel function of the second kind. The real-radius physical total of the outer ball extends on \(r>0\) as
\[
            \mathcal V(k,r,\hat x)=
             \frac{i D_0(x,y)}{h_0(y)}
                  +7i^3 P_3(d\cdot\hat x)\frac{iD_3(x,y)}{h_3(y)}.       \tag{5}
\]
Indeed each outgoing radial correction to the incident \(j_l(x)\) is \(-j_l(y)h_l(x)/h_l(y)\). The elementary outgoing Hankel formulas give
\[
 h_0(z)=-i e^{iz}/z,\qquad
 h_3(z)=e^{iz}(z^3-15z+i(6z^2-15))/z^4 .
\]
Thus \(i^3 h_0(y)/h_3(y)=-y^3/[y^3-15y+i(6y^2-15)]\) is nonreal throughout the interval in the statement. The real factors \(D_l\) in (5) imply \(D_0(x,y)=0\) at **every** zero of the complex field, including directions where \(P_3=0\). A whole sphere of zeros must in addition have \(D_3(x,y)=0\). [NIST DLMF, formula 10.49.6](https://dlmf.nist.gov/10.49.E6)

The center lies strictly in the material of any smooth CB competitor with this datum. Otherwise the competitor's bounded field equals (5) in its connected exterior away from the center by Rellich and unique continuation; removing one point leaves an open connected three-dimensional region connected. At a center on a smooth wall the exterior contains an open cone there. Since \(j_0(y)\ne0\) in the stated interval, the degree-zero outgoing part has a \(1/r\) pole. If the degree-three outgoing coefficient is nonzero it has a pole of order four on every direction where \(P_3\ne0\), in particular on a suitable ray of any such cone. If it is zero the monopole pole remains. Both cases contradict boundedness at the center. With the center interior, the competitor's field equals (5) throughout its own exterior, hence (5) vanishes on its whole wall.

In fact \(D_0(x,y)=\sin(y-x)/(xy)\), so all its positive zeros have \(x=y+n\pi,\ n\in\mathbb Z\). The radius on a connected candidate wall takes values in this discrete set and hence is constant. Its embedded wall is that entire sphere, again by invariance of domain and compactness. This proves the reduction to radial zeros without any assumption on the competing geometry.

For \(s=|x-y|=n\pi\) with \(n\ge1\), the equation \(D_3(x,y)=0\) is equivalent to
\[
                         2(xy)^2+15xy+75-5s^2=0.                         \tag{6}
\]
To see this use \(D_3(x,y)=\Im(\overline{h_3(x)}h_3(y))\). The factor \(e^{i(y-x)}\) is real. For \(A(z)=z^3-15z,\ C(z)=6z^2-15\), direct multiplication gives
\[
           A(x)C(y)-C(x)A(y)
             =-3(y-x)\{2(xy)^2+15xy+75-5(y-x)^2\}.
\]
If \(x>y\), then \(xy=y(y+s)>ys\) and \(2y^2>5\), so (6) is impossible. For \(0<x<y<3\pi\) there are only \(n=1,2\). For \(n=1\) even \(75-5\pi^2\) is positive. For \(n=2\) the left side is strictly increasing as a function of \(y>2\pi\), since \(xy=y(y-2\pi)\) strictly increases, and its only zero is \(y=b\). At that zero \(x=a\). Those radii really give the asserted two obstacles, since (5) has zero traces on both spheres and an outgoing correction to the same entire incidence on the exterior of either one.

The two-parameter radial zero is transverse. Along the monopole-zero radius \(x=y-2\pi\), the derivative in \(y\) of the left side of (6) is \((4xy+15)(2y-2\pi)>0\). In every direction with \(P_3(d\cdot\hat x)\ne0\), the two noncollinear complex coefficients in (5) therefore give a nonzero real Jacobian with respect to \(r,k\) at the inner sphere. This realizes condition (3) in an exact scattering solution with a second complete wall and excludes local continuation even when the entire inner wall may move arbitrarily.

For the complete original plane, the degree-one projection already distinguishes those two spheres at \(k=1\), since \(|D_1(a,b)|=(b-a)/(a^2b^2)>0\). Both the direct test (1) and the shell calculation (2) apply to any original hypothetical nested pair. The existence or exclusion of an isolated equality for the complete plane remains OPEN and NOT_LEAN_FORMALIZED. This note has status AUDIT_FINDING_ONLY.
