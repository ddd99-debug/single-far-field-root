# Proposition 349. A prescribed analytic equation on the physical common surface reaches a transverse contact arc

## statement

Use the marked free set and \(\mathcal D,P\) of Proposition 344. In this proposition a jet function means any holomorphic function on the free marking space with the bounded-set two-point Taylor property of Proposition 344 to every fixed order. These include polynomials in \(Z,r_c,1/r_c\), the derivatives of \(F,G\) of any fixed orders and entire functions of these quantities. There is **no growth condition at infinity** on a jet function.

Fix \(Z_0\in\mathcal D\) where \(D D^\sharp\ne0\) as in Proposition 348. Let \(T\) be any jet function such that
\[
                  T(Z_0)=0,\qquad dF\wedge dT(Z_0)\ne0 .
\]
On the connected regular curve of this equation through \(Z_0\) on \(\mathcal D\), one can reach a **nonreal Lipschitz arc** of terminals satisfying the same equation and \(P D D^\sharp\ne0,\ dF\wedge dT\ne0\). One may preserve any finite list of strict nonvanishings of jet functions at \(Z_0\) on the arc, and a countable list almost everywhere on it. The arc has the following stronger properties.

* In a chart at the arc, the physical common graph fills a connected Lipschitz side up to a three-real-dimensional terminal graph. On this common graph \(T\) is a holomorphic coordinate together with one other coordinate \(a\). They and the inverse parametrization have continuously limiting derivatives of all fixed orders from inside. In the coordinates \((a,T)\) the side is a Lipschitz epigraph in a **fixed real direction of \(a\)**. The arc is its boundary at \(T=0\). Thus there are arcs on all nearby exact levels too.
* At every point of the arc, each active circle contact has strictly positive first variation of signed clearance in that same direction on the curve. It suffices to vary the circle point at fixed local angle in a smooth circle frame. In particular the contact covectors restricted to the curve never vanish. Uniqueness of the touching point and positive second variation in the circle angle are not assumed.

The same construction works within the component defined by keeping all the specified finitely many functions nonzero in the interior.

## proof

**Keeping a regular slice to a finite terminal.** Choose a complex linear coordinate \(a\) so that \(J=\det\partial(F,T,a)/\partial Z\) is nonzero at \(Z_0\). Form \(M=J P D D^\sharp\) times the finitely many additional functions to be kept nonzero. Follow the connected component \(C\) through \(Z_0\) of the open regular curve in \(\mathcal D\) given by \(T=0,\ M\ne0\). It is closed at any free limit retaining \(M\ne0\), by the local common graph identity, the inverse function theorem in \((F,T,a)\), and connectedness of a small parameter disk at such a limit. All markings here and below are kept separate.

Let \(c\in A,\ r=\operatorname{dist}(c,\partial A)\), and write
\[
              L=\log(|Q_c|/r^2),\qquad Q_c=(Z-c)^2 .
\]
This nonnegative pluriharmonic function tends to infinity on escape. Indeed \(|Q_c|\) is the product of the minimum and maximum distances from \(c\) to the circle. The minimum is at least \(r\), and the maximum at least the Hermitian length \(|Z-c|\), by the mean squared distance. On \(L\le N\) the marked closure of \(C\) is thus compact, using the ordinary topology that records \(r_c\) as well as \(Z\). The fields and all the indicated jets are continuous on it.

Choose \(N>L(Z_0)+2\), and \(B_N>\max(1,\sup_{L\le N}|M|)\) on this closure. For sufficiently small \(\epsilon>0\) the function
\[
                       N-L+\epsilon\log(|M|/B_N)
\]
is positive at \(Z_0\). Extend by minus infinity at a zero of \(M\). The positive maximum on this compact part of the closure cannot be on \(L=N\) or \(M=0\). To exclude an interior maximum one can add a sufficiently small positive multiple of \(|Z|^2\) keeping the values at \(L=N\) negative. The result is strictly subharmonic on \(C\). Thus there is a finite terminal in the closure with \(M\ne0\). It cannot be real by the two-sign and linear clearance argument of Proposition 348. This step uses no compactness of the whole slice and does not assume a global bound on its derivatives.

**Obtaining transversality on this very curve.** Near the terminal take the \(C^1\) extensions from Proposition 346 of \(F,T\) and use \((F,T,a)\) as real coordinates by \(J\ne0\). Shrink so that all limiting nonvanishings persist and the imaginary radius stays positive. In the plane \(F=T=0\) the points of \(C\) give an open set of the complex \(a\)-plane with the terminal in its boundary. Every local boundary point there comes from a touching circle. Indeed the limits avoid the open material, and at a free limit local closedness as proved above gives an interior point. The parametrization by \(a\) is holomorphic inside this open set and has the indicated limiting derivatives by implicit differentiation. The extension is only used to take real derivatives on the boundary.

Choose an interior point close enough to the terminal that its distance to the complement of this open set is less than half the distance to the edge of the chart. Take the open disk of that radius and a nearest boundary point \(a_*\). In the disk the function
\[
                  u=-\log(1+s/\delta),\qquad
                   s=\operatorname{dist}(\mathcal C_Z,\bar A)
\]
is negative subharmonic by the generating formula (4) of Proposition 282 for sufficiently small rolling radius \(\delta\). It is continuous up to the circle of the disk and zero at \(a_*\). If the disk has center \(a_c\) and radius \(R\), on the annulus with radii \(R/2,R\) compare with \(b\log(|a-a_c|/R)\) for sufficiently small \(b>0\). This harmonic comparator is at least \(u\) on both boundary circles by strict negativity on the inner one. Therefore for the inward unit radius \(e=(a_c-a_*)/R\),
\[
        s(a_*+he)\ \ge\ \delta b\,h/R,\qquad 0<h<R/2 .
\]
This elementary disk comparison applies to the minimum over **all** circle angles. Every touching point continued at fixed local angle has signed wall distance at least \(s\) on the radius and zero at \(a_*\). Its derivative along \(e\) is thus strictly positive, with the same lower bound for all touches.

**Filling the neighboring levels.** Keep \(F=0\) and now vary both \(T\) and \(a\) in the real implicit chart. The preceding strict derivative persists in a common neighborhood of the compact active angle set, and the remaining angles stay clear after shrinking. The same epigraph construction as in Proposition 346 shows that the free part is a single Lipschitz side in the direction \((e,0)\) in the coordinates \((a,T)\). Work in a graph box with connected side and connected slices at fixed \(T\). Since it contains reached points of the common graph, accessibility persists throughout that side on the chosen marking. There \(F=0\) gives the actual holomorphic graph, and \(G\) vanishes throughout by holomorphic identity from the open common patches at points of the disk. On \(T=0\) the side belongs to \(C\) by connectedness. Implicit differentiation now gives the asserted limiting derivatives also on the whole side. Its boundary gives the required terminal patch and arc, with uniform strict first variations after shrinking. For each further jet function nonzero at \(Z_0\), its restriction is not identically zero on the connected curve \(C\). Boundary uniqueness on a planar Lipschitz arc as proved in Proposition 346 shows that its boundary zeros here have length zero. This handles a countable list.

In particular the transverse slice is actually reached on the physical sheet even at a level specified in advance. Replacing almost every level by this level using just a three-dimensional area estimate would not justify that conclusion.

# Proposition 350. Exact critical arcs for a whole interval of physical quadratures

## statement

Let two distinct original bodies have the same prescribed complex column. After labeling them \(A,B\), there is an exposed regular patch of \(B\) in the own fluid of \(A\) and a nonempty open interval of real \(\theta\)'s with the following property **for every** \(\theta\) of that interval. Write
\[
          W_\theta=\frac{e^{-i\theta}F-e^{i\theta}G}{2i},
        \qquad \alpha=e^{-2i\theta}
\]
on the physical continuation of \(A\). These are quadratures of the same field. An arc on the real patch where \(W_\theta=dW_\theta=0\) continues inside the common graph on that exact critical level to a nonreal terminal arc as in Proposition 349. At both arcs and on a connecting open curve in between,
\[
           F=G=0,\quad dG=\alpha\,dF,\quad dF\cdot dF\ne0 .
\]
The Hessian of \(W_\theta\) has rank two with nonisotropic kernel tangent to this curve. Its two nonzero eigenvalues are opposite. In particular on the terminal arc it is the actual limiting critical jet of the specified quadrature.

One can take **one three-dimensional Lipschitz patch** of terminals for the entire interval. There the complex multiplier \(dG/dF\) is a coordinate transverse to the terminal arcs in the sense of Proposition 349, with its range containing an open neighborhood of the indicated unit-circle interval. If a jet function vanishes on a positive length subset of an arc at a given parameter, it vanishes on the corresponding connected critical curve, including the initial real arc. No condition on the ratio at the real contact foot is included.

## proof

At least one of the two boundaries has a relatively open patch outside the other closed solid accessible from the common end. For detail if the two closed solids differed without either having an open piece outside the other, their equality and one-sidedness would give equality of the bodies. Take an interior point of one outside the other, and label the former \(B\). In the connected exterior of \(A\) follow a path from far out to this point. At its first encounter with \(\bar B\), the small exterior half of a wall box is connected to the common end. Thus the asserted patch exists. On it \(F\) vanishes by equality in the end fluid by Rellich uniqueness and the true \(B\) boundary trace. Its conormal \(q\) there is nonzero on a smaller patch by zero Cauchy uniqueness. This is a regular real analytic zero patch since a suitable real scalar component is regular there. In particular it gives a complex common graph by the real parametrization as in Proposition 345.

Take a real transverse \(w\) with \(d\cdot w\ne0\) and write \(f=F_w,\ g=G_w,\ R=g/f\) near this graph. On the graph \(dG=R\,dF\), and on the real part \(R=\bar q/q\). This last function cannot be constant on any open patch. Otherwise one \(W_\theta\) has zero real Cauchy data there, so vanishes on the own exterior by the Helmholtz equation and continuation. Its real far behavior \(\sin(kd\cdot x-\theta)+O(1/|x|)\) excludes that possibility. Thus on a small patch there is a nonzero real tangential phase differential. We may require \(D D^\sharp\ne0\) by Proposition 348.

Let \(N=\nabla F\), and on the graph let
\[
      B_R=\nabla R-N\,\frac{N\cdot\nabla R}{N^2}.
\]
At the chosen real point \(B_R^2\ne0\) since the tangential derivative is a nonzero complex multiple of a real covector. Put \(\alpha\) equal to the value of \(R\) there. Apply Proposition 349 to \(T=g-\alpha f\), preserving nonvanishing of \(B_R^2\) by clearing its denominators, and working in the indicated component. The independence follows from \(dT=f\,dR\) on \(T=0\). Equivalently one can use \(R-\alpha\) locally as the coordinate on the graph. Indeed \(f\) is nonzero, and the change to this coordinate at the terminal sends the \(a\)-direction at \(T=0\) to the same \(a\)-direction. The positive derivatives for the contact inequalities therefore persist after shrinking in the new coordinates.

The same terminal graph works for all nearby complex \(\alpha'\) as far as the complex critical condition \(dG=\alpha' dF\) is concerned. To connect it with the specified real starts for \(\alpha'=e^{-2i\theta'}\), choose a short transverse real path on the initial regular patch parametrized by the real phase. In the free graph join the starting point to an interior point of the terminal box at \(R=\alpha\) within the regular connected curve of Proposition 349. Cover the compact path by a finite chain of parameter bidisks with \(R\) as one coordinate, keeping all strict inequalities. For \(R\) sufficiently close to \(\alpha\), successive overlaps still contain points on the new level by local submersion at the old overlap points. Each bidisk level is connected. This connects the moving real starts to the interior of the same terminal box. Shrinking the range to an interval proves the simultaneous assertion and the boundary uniqueness conclusion follows as in Proposition 349.

Finally at a level point differentiate the gradient relation along the graph. For each \(u\) with \(N\cdot u=0\),
\[
      (\nabla^2G-R\nabla^2F)u=N(B_R\cdot u).
\]
The symmetric matrix on the left has trace zero by Helmholtz and the common zero. It equals \(N\otimes B_R+B_R\otimes N\), since the difference kills the tangent plane and any multiple of \(N\otimes N\) of trace zero vanishes. The formula persists at all the limiting jets. Both factors have nonzero square and are orthogonal, so the matrix has rank two, opposite nonzero eigenvalues and nonisotropic kernel \((N,B_R)^\perp\). This is the level tangent line. The Hessian of \(W_\theta\) differs from it by the scalar \(-e^{i\theta}/(2i)\).

The terminal conclusion retains the full prescribed phase. It does not assert that either field is holomorphic across the terminal or that a whole open family of physical source anchors has any prescribed phase.
