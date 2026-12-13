# Bounds on translation factors read from one physical plane-wave measurement

## Statement

Fix \(k>0\), \(|d|=1\), and only the full complex far field \(F\) of the unit plane \(e^{ikd\cdot x}\) scattered by a nonempty bounded smooth sound-soft CB material. The material, full one-sided wall, and own exterior are connected; topology is arbitrary. Use the holomorphic continuation of this single observed function to \(X=\{\zeta\in\mathbb C^3:\zeta\cdot\zeta=1\}\).

For a real nonzero displacement \(b\) and a nonzero complex number \(\lambda\) put
\[
 L_{b,\lambda}(\zeta)=1-\lambda e^{ik(d-\zeta)\cdot b}.
\]
Let \(b_1,\ldots,b_J\) have pairwise nonparallel directions. For each \(j\), let \(m_j\) different nonzero gains \(\lambda\) have the property that \(F/L_{b_j,\lambda}\) extends holomorphically to \(X\). More generally, any fixed gain with order of divisibility \(s\) can be counted \(s\) times. For **every** compactly supported outgoing Helmholtz source realizing this same far field, let \(K\) be the convex hull of its support. Then
\[
      \sum_{j=1}^J m_j |a\cdot b_j|
          \ \le\ h_K(a)+h_K(-a)\qquad (|a|=1),                  \tag{1}
\]
or equivalently \(\sum_{j=1}^J m_j[-b_j,b_j]\subset K-K\), with Minkowski sum and \(h_K(a)=\max_{x\in K}a\cdot x\). In particular (1) holds for the convex hull of **every actual obstacle** giving the prescribed single column. The condition on divisibility can be checked by the measured zeros and their orders on the complex planar sections of \(X\) defined by \(L_{b,\lambda}=0\).

For one given displacement the number of distinct gains, counting such multiplicities, is finite and bounded above by the width in the displacement direction divided by its length, for every such carrier. If \(0<|\lambda|<1\), the infinite sequence of weighted spatial translates with far field
\[
                  \sum_{n\ge0}\lambda^n e^{ink(d-\theta)\cdot b} F(\theta)
\]
converges uniformly on the real sphere. A necessary condition for this sum to be any genuine obstacle column at the same input, or even to be the far field of any compact outgoing source, is precisely the stated entire-divisibility condition for that gain. Here “necessary” concerns divisibility; (1) gives a bound on all the gains satisfying it. No objective measuring a full far-field operator and no variation of the actual illumination is used.

In particular a true spherical sound-soft obstacle has **no** such gain for any \(b\ne0\), at any \(k,d\). More generally arbitrarily thin source carriers in some direction \(a\) force all the permitted displacements to be perpendicular to \(a\).

## Proof

A compactly supported distribution \(\mu\) giving \(F\) has \(F(\zeta)=\langle\mu(x),e^{-ik\zeta\cdot x}\rangle\) up to the fixed outgoing normalization. For the physical obstacle the signed physical normal derivative on its complete boundary is such a source, by the outgoing Green formula. One has \(F\not\equiv0\): otherwise Rellich, continuation in the own exterior and the full Dirichlet condition would make the nowhere-zero plane vanish on the wall. Local holomorphic coordinates on \(X\) restrict to totally real coordinates on the real sphere, so a holomorphic extension, when it exists, is unique. For arbitrary compact distributions the exponential estimate on a projected straight line can be used with \(K_\epsilon=K+\epsilon\overline B_1\) for every \(\epsilon>0\). Indeed a compact cutoff in that neighborhood equal to one near the support and the finite distribution order bound give
\[
 |F(\zeta)|\le C_\epsilon(1+|\zeta|)^N
                     \exp\!\left(kh_{K_\epsilon}(\operatorname{Im}\zeta)\right).
 \tag{2}
\]
We will let \(\epsilon\) decrease to zero.

The product \(P\) of all the stated factors with multiplicities divides \(F\) on \(X\). For each \(b\) its zero set is a locally finite union of plane sections \(b\cdot\zeta=\alpha\); different gains for the same \(b\) have disjoint zero sets. Two sections with real nonparallel normals intersect on a complex line with nonzero real direction \(b_j\times b_l\). This direction has nonzero bilinear square, so such a line meets \(X\) in at most two points. Thus the factors from different directions have no common local hypersurface components. Vanishing with the prescribed multiplicity at each divisor gives the product divisibility in the local holomorphic rings of the smooth surface \(X\) (regular convergent power series rings are factorial). Equivalently take the quotient away from the discrete intersections and extend across the isolated points by Hartogs. At the two poles of a tangent plane section the local quadratic factors are distinct; individual entire divisibility already includes all local branches. The same argument supplies the stated test by zeros with multiplicities.

It suffices to prove (1) on a dense set of \(a\). Choose a unit \(\eta\in a^\perp\) with \(F(\eta)\ne0\), and take \(c\) real unit orthogonal to \(a,\eta\). The directions \(a\) for which this is possible are dense: given \(a_0\) choose any \(\eta_0\perp a_0\), approximate \(\eta_0\) by points where the nonzero analytic function \(F\) does not vanish, and project \(a_0\) onto the corresponding perpendicular planes and normalize. The property persists under small changes of \(a\). We can consequently also impose \(a\cdot b_j\ne0\) for every \(j\). Write \(v=a+ic\). The line \(\eta+zv\) lies in \(X\) since \(\eta\cdot v=v\cdot v=0\). Put \(f(z)=F(\eta+zv)\), \(p(z)=P(\eta+zv)\) and \(g(z)=f(z)/p(z)\). Both \(f\) and the entire quotient \(g\) are nonzero functions. We require the elementary fact that \(g\) has finite exponential type, even though only entire extension of the quotient was assumed.

For one factor \(1-\beta e^{wz}\) on the line, \(w=-ikv\cdot b_j\ne0\). Its zeros form a uniformly separated arithmetic progression; take small mutually disjoint disks of one fixed radius around them. Outside those disks, the factor's modulus is uniformly bounded below by a positive constant: for \(\operatorname{Re}(wz+\log\beta)\) large of either sign this follows directly, and on the intermediate strip it follows by periodicity in the imaginary variable. Thus the entire quotient by this one factor obeys an exponential-type upper bound off those disks and hence also inside by the maximum modulus principle, increasing only the multiplicative constant and polynomial bound. Dividing one factor at a time proves the assertion for \(g\), with no uniform separation requirement between zeros of different factors.

At \(z=it\), \(t\to+\infty\), (2) has exponential upper rate \(kh_{K_\epsilon}(a)\). Each denominator factor has exact rate \(k\max(a\cdot b_j,0)\), since its exponential has modulus \(|\lambda|\exp(kt a\cdot b_j)\). At \(-it\) one obtains \(kh_{K_\epsilon}(-a)\) and \(k\max(-a\cdot b_j,0)\). Oscillation is harmless here because the tested dot products are nonzero. Hence
\[
 \limsup_{t\to\infty}t^{-1}\log|g(\pm it)|
 \le k\left(h_{K_\epsilon}(\pm a)
             -\sum_j m_j\max(\pm a\cdot b_j,0)\right).          \tag{3}
\]

For completeness the two upper exponents of any nonzero entire function of finite exponential type in opposite directions cannot have negative sum. It is enough to treat finite strict upper bounds with negative sum, also covering an exponent of \(-\infty\). After multiplying by \(e^{i\gamma z}\) for a suitable real \(\gamma\), the two bounds are strictly negative. The rotated entire function \(u(z)=e^{i\gamma(iz)}g(iz)\) would be of finite exponential type and exponentially decreasing in both directions on the real line. By the one-dimensional \(L^2\) Paley–Wiener theorem its Fourier transform is supported in a bounded interval. The exponential decay also makes this Fourier transform holomorphic in a horizontal strip. It vanishes on an open real interval outside its support, so the identity theorem makes it zero everywhere. Fourier inversion contradicts \(g\ne0\). Applying this argument to (3), taking \(\epsilon\downarrow0\), and using continuity in \(a\) proves (1). The equivalent convex inclusion follows from the support functions of segments and of the difference body. Any finite list obeys the bound, which proves finiteness at a given nonzero displacement even if no a priori list of all gains has been chosen.

On the real sphere the displayed series sums to \(F/L_{b,\lambda}\) for \(|\lambda|<1\). The far field of a bounded physical obstacle, or of any compact outgoing source, extends to all of \(X\). Uniqueness of holomorphic continuation then requires \(F=L_{b,\lambda}G\) throughout \(X\). In fact \(\lambda=1\) is always excluded at the real forward direction for a true obstacle because \(F(d)\ne0\), by the optical identity.

For a ball centered at the origin with radius \(R>0\), the scattered spherical expansion has degree-\(l\) coefficient proportional to \((2l+1)i^l j_l(kR)/h_l^{(1)}(kR)\), multiplying \(h_l^{(1)}(kr)P_l(d\cdot\widehat x)\). The fixed-argument large-degree estimates \(j_l(t)=O(t^l/(2l+1)!!)\), \(h_l^{(1)}(t)=-i(2l-1)!!\,t^{-l-1}(1+O(1/l))\) show absolute local smooth convergence for every \(r>0\), including all compact annuli inside the ball. The polynomial factors from angular derivatives and fixed radial derivatives preserve this convergence. Thus the scattered solution continues as a homogeneous outgoing solution away from the center. Multiply it by any smooth cutoff zero near the center and one outside an arbitrarily small ball; applying \(-\Delta-k^2\) gives a smooth compact source there with the same measured far field. Translate for other centers. The right side of (1) can be made arbitrarily small in every direction, proving the last claim.

## Scope

A denominator of the specified form represents repeated translated copies of the same outgoing response, with its incident-plane phase accounted for. The bound uses the complete complex measurement of exactly one plane. Original equal-data obstacles need not admit any nontrivial translation factor. Thus the obstruction applies to testing a sequence-of-images construction, with the unrestricted pure-plane question still open.
