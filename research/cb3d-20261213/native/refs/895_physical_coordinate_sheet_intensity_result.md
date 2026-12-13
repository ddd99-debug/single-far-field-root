# Infinite rank of normal intensity profiles on a complete enclosing wall

## Statement

Let \(p(x)=e^{ikd\cdot x}\), \(k>0,\ |d|=1\), and let \(U=p+s\) be the true Dirichlet field of any nonempty original sound-soft body at this one illumination. Let \(\Gamma\) be a connected compact real analytic embedded wall enclosing the body, with the outer side fluid. The wall may be the body's own analytic boundary. When using an inward collar assume \(U\) is analytic on that collar, for example by strict enclosure or analytic Dirichlet continuation across its own analytic wall. Let \(n\) denote the outward unit normal and \(S=D_\Gamma n\), with positive curvatures on a convex sphere. Fix any positive real analytic \(\ell\) on \(\Gamma\), any real \(\beta\), and write
\[
 X(y,t)=y+t\ell(y)n(y),\qquad J(y,t)=\det(I+t\ell(y)S(y)).
\]
Consider a sufficiently thin connected product collar of \(\Gamma\) on which \(J>0\) and \(U(X(y,t))\) is defined and analytic. For **every** nonempty wall patch \(Y\) and open interval \(I\) in that collar, the real kernel
\[
                    H_\beta(y,t)=J(y,t)^\beta\,|U(X(y,t))|^2                \tag{1}
\]
has infinite separation rank on \(Y\times I\). No fixed finite number of arbitrary wall functions times arbitrary transverse profiles represents it. The angular parameter \(y\) is two-dimensional and need not be separable.

For every \(m\), the \(m\)-by-\(m\) evaluation determinant is nonzero on an open dense set of \(Y^m\times I^m\). On any open patch the transverse Taylor coefficients at any fixed level in the collar span an infinite-dimensional space of wall functions. On compact patch and interval closures with nonempty interiors, the integral operator defined by (1), with the ordinary surface and interval measures, has positive singular values of every finite index. In particular the obstruction gives a strictly positive, fixed-geometry approximation error at each prescribed finite rank.

For **any** real phase function \(\Phi(y,t)\), the complex kernel
\[
       J(y,t)^\beta e^{i\Phi(y,t)} U(X(y,t))
\]
also has infinite separation rank. The same holds with \(|U|\) in place of \(U\). There is no regularity assumption on the chosen phase function. Both stripping the unit incident phase and transporting arbitrary phase along the normals are permitted. The theorem applies to the outer analytic wall of any proposed strictly nested original pair. It also permits the inner wall to be drawn as a nonconstant normal graph of the outer wall through the positive thickness \(\ell(y)\), whenever such a graph exists.

## Proof

**A cap with escaping rays.** Enclose the region bounded by \(\Gamma\) in its circumscribing sphere about any interior center. At a point of contact with that sphere the tangent plane supports the entire region and touches it only at that point. The outward second fundamental form dominates that of the sphere there, by writing the surface as a graph at its point of maximum radius. A small open cap is strictly convex, its Gauss map is a local diffeomorphism, and all its tangent planes support the entire region. Indeed shrink a graph at the point until it is strictly concave as an upper graph; on a smaller graph patch all these support inequalities hold inside the first graph, and away from it the unique initial supporting plane had a uniform strict margin by compactness. Every forward normal ray from this cap therefore stays in the true exterior. Its Jacobian \(J(y,t)\) is positive for every \(t\ge0\).

The far field \(F\) is analytic on the real sphere. It is nonzero on an open dense set: an identically zero far field would give \(s=0\) in the connected exterior by Rellich, whereas on the actual obstacle boundary \(\partial D\) the Dirichlet condition forces \(s=-p\), and \(p\) is nowhere zero there. On the cap, \(F(n(y))\ne0\) on an open dense set. The nonnegative analytic function
\[
                       \lambda(y)=k\ell(y)(1-d\cdot n(y))                  \tag{2}
\]
is nonconstant on every open patch of \(\Gamma\). If constant on one, it would be constant on the whole connected analytic surface. The maximum and minimum of \(d\cdot y\) on the wall have outward normals \(d\) and \(-d\), respectively, so (2) takes both zero and positive values.

**What the two physical waves give on each ray.** For \(y\) in the cap put
\[
 a(y)=\frac{F(n(y))}{4\pi\ell(y)}\,e^{ik(n(y)-d)\cdot y}.
\]
The physical far-field expansion, \(|y+t\ell n|=t\ell+n\cdot y+O(1/t)\), and smoothness of \(F\) give
\[
 |U(X(y,t))|^2
        =1+t^{-1}\{a(y)e^{i\lambda(y)t}+\bar a(y)e^{-i\lambda(y)t}\}
               +O_y(t^{-2}).                                                \tag{3}
\]
Because both cap curvatures are positive,
\[
 J(y,t)^\beta=t^{2\beta}b(y)\{1+c(y)/t+O_y(t^{-2})\},
 \quad b(y)=(\ell(y)^2\det S(y))^\beta>0,
 \quad c(y)=\frac{\beta\,\operatorname{tr}S(y)}{\ell(y)\det S(y)}.
\]
Choose any number \(m\) of points \(y_i\) on the cap with \(a_i\ne0\) and pairwise distinct positive \(\lambda_i\), possible by the previous paragraph. The \(m\) one-variable functions \(H_\beta(y_i,\cdot)\) are linearly independent on every common thin exterior interval. In fact any linear relation there continues along all \(t>0\) by real analyticity along each escaping ray. Divide it by \(t^{2\beta}\). The limit gives \(\sum l_i b_i=0\) for its complex coefficients \(l_i\). Multiplying the remaining identity by \(t\) gives
\[
 \sum_i l_i b_i\{c_i+a_i e^{i\lambda_i t}+\bar a_i e^{-i\lambda_i t}\}
                            =O(t^{-1}).                                     \tag{4}
\]
Multiplying by \(e^{-i\lambda_jt}\) and taking long-interval means leaves only \(l_j b_j a_j\), which must vanish. This proves independence. In particular, for the unweighted kernel, the long-interval normalized Gram matrix of the \(m\) real profiles \(t(|U(X(y_i,t))|^2-1)\), integrated on \([T,2T]\), tends to the positive diagonal matrix with entries \(2|a_i|^2\).

**Return to any collar patch.** Independence gives \(m\) evaluation times on the thin exterior interval making the evaluation matrix invertible: otherwise the vectors of evaluations at individual times would span a proper subspace of \(\mathbb C^m\). The determinant is jointly real analytic in \((y_1,\ldots,y_m,t_1,\ldots,t_m)\) on the connected product of the full wall and collar intervals. For a collar continued inward, connect it to a thin exterior interval using its analytic extension. The determinant is somewhere nonzero, so its nonzero set is open dense on every indicated product. This proves the arbitrary local rank statement. If the Taylor coefficients in \(t\) at a fixed level spanned dimension \(r\) on a patch, the Taylor series at that level for every \((r+1)\)-row evaluation vector would take values in an \(r\)-dimensional evaluation subspace. Local convergence and continuation in the times would kill all its determinants, a contradiction.

On compact subpatch and interval closures the continuous kernel is Hilbert–Schmidt. Finite operator rank would make its evaluation determinants vanish almost everywhere by an \(L^2\) finite-rank kernel representation. Continuity and full support of the measures then make them vanish identically on the interior. Thus all finite-index singular values are positive, and the \((r+1)\)-st bounds below the operator-norm error of every rank-\(r\) approximation. Independently, a rank-\(r\) complex kernel has squared modulus of rank at most \(r^2\), by multiplying its finite representation by its conjugate. Applying (1) with \(2\beta\) proves both assertions allowing arbitrary phase. For an explicit local supremum-norm obstruction, pick an invertible \((r^2+1)\)-point matrix of \(H_{2\beta}\); its distance from singular matrices is its least singular value in spectral norm. Thus at least one matrix entry of any rank-\(r^2\) approximant differs by at least this least singular value divided by \(r^2+1\). Squaring a uniform complex approximation incurs error at most \((2M+\epsilon)\epsilon\) if the target modulus is bounded by \(M\) and the original error is \(\epsilon\).

**An exact two-wall construction in nonregular cyclidic coordinates.** Prus and Sym give a non-Stäckel separation distinct from the classical eleven orthogonal systems. In their ellipse–hyperbola coordinates \(u,v,w\), \(w\) is signed distance between parallel Dupin cyclides. For \(a>b>0,\ c^2=a^2-b^2\) put \(A=c\cos u,\ B=a\cosh v\). On \(A<w<B\) their Helmholtz solutions have the form
\[
 U_{\rm loc}=\frac{E(u)V(v)W(w)}{\sqrt{(w-A)(B-w)}},\qquad
 E''+E/4=0,\quad V''-V/4=0,\quad W''+k^2W=0 .
\]
This is an actual source-free local Helmholtz family with two independently varying real quadratures and two prescribed smooth zero sheets. For example choose \(a-c>\pi/k,\ c<w_0<w_0+\pi/k<a\) and take \(E=e^{iu/2},\ V=e^{v/2},\ W=\sin(k(w-w_0))\). Both sheets are regular on nonsingular coordinate patches. The formula and signed-distance interpretation are given in [Prus–Sym, Theorem 1 and equations (4)–(7)](https://arxiv.org/pdf/nlin/0402035).

For any finite superposition in the same chart, multiplying the intensity by \(J\) leaves at most the three transverse profiles \(1,\cos(2kw),\sin(2kw)\), up to an angular factor and a constant shift or reversal of \(w\). To see the Jacobian equality, the Cartesian parametrization is affine in \(w\). The \(u\)-direction derivative vanishes at \(w=B\), where the position on the focal hyperbola is independent of \(u\). The \(v\)-direction derivative vanishes at \(w=A\), where the position on the focal ellipse is independent of \(v\). Their two tangent vectors are therefore multiplied by \((B-w)/(B-w_*)\) and \((w-A)/(w_*-A)\) from a fixed regular base level \(w_*\). Their product is exactly \(J\). Consider a proposed strictly nested original pair whose actual outer wall has a regular open patch coinciding with the coordinate sheet \(w=w_*\), and whose true total field on an open collar of this very patch has the intensity of such a finite superposition in these same coordinates. On this patch the signed-distance coordinate curves are the straight Euclidean normals to the actual outer wall, up to orientation, so their coordinate increment is the physical normal parameter in (1) with \(\ell=1\). The preceding product is exactly the physical wall Jacobian. Its finite rank would contradict (1). A different nodal sheet of a finite superposition need not be a level of \(w\). Strict nesting gives complete outer-wall analyticity by the project's smooth analytic nodal-wall theorem, as recorded in the [strict-nesting spectral theorem](third-spectral-threshold-and-two-enclosed-nodal-domains.md).

There is also a direct scalar single-valuedness test wherever a complete regular \(u\)-circle lies in the collar. For \(c<w<a\), the Cartesian parametrization is \(2\pi\)-periodic in \(u\) and the displayed positive square root is periodic as well. Every solution of \(E''+E/4=0\) changes sign after \(2\pi\). The displayed local fields and all their finite sums are antiperiodic. On any open tube containing these full loops, an analytic single-valued scalar continuation would have to vanish. This excludes completion of the concrete local example even before testing its prescribed incident and outgoing components. It does not exclude every possible infinite expansion on a cyclidic shell.

The incident plane alone has constant intensity. A standing spherical Helmholtz wave has rank-one intensity in concentric collars and complete spherical zero walls. The \(t^{-1}\) interference term in (3) is what distinguishes the physical test from both examples. Two arbitrary levels of an infinite-rank kernel can still vanish identically. Infinite rank by itself does not rule out a general distinct equal-data pair.
