# A test for all planar distributional sources of an arbitrary physical far field

Fix \(k>0\) and the normalization in which the outgoing fundamental solution \(e^{ik|x|}/(4\pi|x|)\) has far field one. Let \(F\) be the far field of any compactly supported distribution in three dimensions. In particular this includes the scattered wave of every smooth sound-soft obstacle under the prescribed coefficient-one plane, via its actual compact boundary source. No symmetry or wall regularity beyond existence of some compact distributional source is required for the theorem.

Choose a real affine plane \(P=c+n^\perp\) with unit normal \(n\), and write \(x=c+y+hn\) in orthonormal coordinates. For \(\xi\in\mathbb C^2\), let \(\gamma^2=k^2-\xi\cdot\xi\), with the complex bilinear dot product, and put
\[
 \begin{split}
      M_\pm(\xi)&= e^{ic\cdot(\xi\pm\gamma n)}
                              F((\xi\pm\gamma n)/k),\\
      G(\xi)&=\tfrac12(M_++M_-),\qquad
      H(\xi)=\frac{M_+-M_-}{2i\gamma}.                                  \tag{1}
 \end{split}
\]
The positions on the complex shell use the uniquely continued far field of the single real datum. Equivalently \(G,H\) are first computed on the propagating disk \(\xi\in \mathbb R^2,\ |\xi|<k\) from two actual real viewing directions and then continued. The expressions at \(\gamma=0\) use their analytic limits.

**Theorem.** There exists an equivalent compactly supported distribution with support in \(P\) if and only if there are \(C,N<\infty\) such that
\[
                  |G(\xi)|+|H(\xi)|\le C(1+|\xi|)^N
                          \quad(\xi\in\mathbb R^2).                       \tag{2}
\]
In that case ordinary distributional Fourier inversion in two real variables gives unique compact planar distributions \(g,h_1\), with transforms \(G,H\), respectively. The canonical source is
\[
             \sigma_P=g\,\delta_P+\partial_n(h_1\,\delta_P),\qquad
             S=\operatorname{supp}g\ \cup\ \operatorname{supp}h_1
                       \quad\hbox{as a compact subset of }P.             \tag{3}
\]
Every equivalent compact support \(K\), anywhere in space, intersects every full affine line passing through any \(y\in S\). If \(y\in S\setminus K\), then
\[
                  \mathcal H^2(K\setminus P)
                         \ \ge\ 2\pi\,\operatorname{dist}(y,K)^2.          \tag{4}
\]
The least area \(\mathcal H^2(K)\) among all such supports is \(\mathcal H^2(S)\). Their area minimizers satisfy \(S\subset K\), \(\mathcal H^2(K\setminus S)=0\), and their intersection is exactly \(S\), even when \(S\) has isolated points or zero area. For nonzero \(F\), if there is any carrier plane, the set of all carrier planes is exactly the set of planes containing this same \(S\). Thus it is either one plane, the pencil through a line, or all planes through one point.

## Recovering the two planar distributions

Translate the original source into the coordinates centered at \(c\), writing it as \(\sigma\). Its Fourier transform restricted to the complex shell represents the continued far field in (1). This restriction is unique from its values on the real sphere, since the real sphere is a totally real uniqueness set of the connected complex quadric. The two combinations are
\[
 \begin{split}
       G(\xi)&=\langle\sigma,
               e^{-i\xi\cdot y}\cos(h\sqrt{k^2-\xi\cdot\xi})\rangle,\\
       H(\xi)&=-\langle\sigma,
               e^{-i\xi\cdot y}\sin(h\sqrt{k^2-\xi\cdot\xi})/
                                          \sqrt{k^2-\xi\cdot\xi}\rangle .
 \end{split}                                                             \tag{5}
\]
Both kernels are entire in \(\xi\) by their series in \(k^2-\xi\cdot\xi\). On a fixed compact source neighborhood all fixed-order \(y,h\) derivatives are bounded by a polynomial in \(1+|\xi|+|\gamma|\) times \(\exp(C(|\operatorname{Im}\xi|+|\operatorname{Im}\gamma|))\). For the quotient near \(\gamma=0\) use \(\sin(h\gamma)/\gamma=\int_0^h\cos(s\gamma)\,ds\). Since \(|\gamma|\le k+|\xi|\), the transforms in (5) are entire functions of finite exponential type. In particular the only unbounded real frequencies to test in (2) are the evanescent ones \(|\xi|>k\).

A compact distribution on the plane is a finite sum \(\sum_{l=0}^m u_l\,\partial_n^l\delta_P\) with compact tangential distributions \(u_l\). This follows by Taylor expansion in the normal variable to an order bounding the distribution order, or the distribution structure theorem on a submanifold. Its Fourier transform on the shell reduces every pair of normal differentiations using \((i\gamma)^2=\xi\cdot\xi-k^2\). Thus its canonical \(g,h_1\) are the sums
\[
          g=\sum_{r\ge0}[-(\Delta_P+k^2)]^r u_{2r},\qquad
          h_1=\sum_{r\ge0}[-(\Delta_P+k^2)]^r u_{2r+1},                 \tag{6}
\]
ending when the indicated coefficient vanishes above order \(m\). Their Fourier transforms are precisely (1), so (2) is necessary. Conversely, entire functions of finite exponential type which are polynomially bounded on the real space are the Fourier transforms of compactly supported distributions by the Paley–Wiener–Schwartz theorem. Applying this to the two functions in (5) under (2) gives \(g,h_1\). On the real shell (3) has the required transform \(G+i\gamma H\). Uniqueness follows by the two signs on the open propagating disk and identity of entire functions there. [R. E. Edwards, *On functions whose translates are independent*, §6, p. 53, stating the real-polynomial-growth corollary of Schwartz's theorem](https://www.numdam.org/article/AIF_1951__3__31_0.pdf)

## Line tests without regularity of the screen

Write \(s_P\) for the outgoing distributional potential of (3). It is analytic off \(S\). Suppose a line of transverse direction \(v\), meeting \(P\) at \(y\in S\), is disjoint from some equivalent \(K\). Its positive distance from \(K\) gives an open tube of parallel lines missing \(K\), with central section a neighborhood of \(y\) in \(P\). The other outgoing potential \(s_K\) is analytic throughout this tube. Each open half-tube avoids \(P\) and reaches the far exterior. Rellich's lemma and unique continuation give equality of \(s_P,s_K\) in both open halves. The difference of the two distributions in the tube is therefore supported on the central plane section.

Locally away from the tube boundary a distribution \(w\) supported on the plane has a finite expansion \(\sum_{l=0}^m w_l\,\partial_n^l\delta_P\) with unique coefficients. If \(w\ne0\), there is a smaller neighborhood on which a highest coefficient is nonzero, and \(-(\Delta+k^2)w\) has nonzero coefficient \(-w_m\) at order \(m+2\). For \(w=s_P-s_K\), its source in the tube is (3), of normal order at most one. Hence \(w=0\) there. This forces \(g=h_1=0\) near \(y\), contrary to \(y\in S\). No values or normal traces of these arbitrary distributions have been presumed. To include a line through \(y\) parallel to the plane, perturb its direction to a transverse one. Distance of the line from the compact \(K\) varies continuously. This proves
\[
                  \pi_vK\supseteq \pi_vS\qquad(v\in S^2),                \tag{7}
\]
where \(\pi_v\) is orthogonal projection to \(v^\perp\).

For (4), let \(\delta=\operatorname{dist}(y,K)>0\) and radially project \(K\setminus P\) from \(y\) to \(S^2\). This map has Lipschitz constant at most \(1/\delta\). Indeed for \(r,s\ge\delta\) the identity
\(|ru-sv|^2=(r-s)^2+rs|u-v|^2\) holds for all \(u,v\in S^2\). The union of the radial image and its antipode covers every non-tangent direction by (7). The omitted equator has zero area. At least \(2\pi\) of spherical area belongs to the radial image. This proves (4). In particular every equivalent support of Hausdorff dimension less than two, or with zero \(\mathcal H^2\)-measure off \(P\), contains all of \(S\).

The area bound follows by (7) with \(v=n\); it is attained by (3). We recall why equality forces \(\mathcal H^2(K\setminus P)=0\) for an arbitrary compact planar \(S\). In [the all-directions area argument](resume-focal-disk-source-blocking-10.md), equations (3)–(6) use projections of the planar measure \(\mu_0=\mathcal H^2|_S\), the shadow inclusion (7), and equality of total areas. The argument works for every compact planar set: the projected planar measure has constant Jacobian \(|n\cdot v|\) for oblique \(v\), the normal projection has at least one point in every fiber over \(S\), and no assumption on its relative interior enters the measure calculation. In detail, the excess of the oblique projection of \(\mathcal H^2|_K\) over \(|n\cdot v|(\pi_v)_\#\mu_0\) is positive of mass \((1-|n\cdot v|)\mathcal H^2(S)\). Differentiation of the Fourier transforms at \(v=n\) gives zero projected first height moment. The fiber-counting bound \(\int_P\#(K\cap\pi_n^{-1}q)\,dq\le\mathcal H^2(K)\) and equality of masses make the normal fiber a singleton almost everywhere on \(S\). Its height is thus zero almost everywhere, so \(\mathcal H^2|_K=\mu_0\). When \(S\) has area zero the same measure equality is immediate. Now (4) excludes any point of \(S\setminus K\), including every possible zero-area component. This proves the entire minimizer statement.

If another carrying plane \(P'\) exists, its canonical support \(S'\) is another equivalent compact support. Two disjoint parallel planes are impossible for nonzero \(F\), since a line in \(P\) through \(y\in S\) would miss \(P'\). For distinct nonparallel planes, any point \(y\in S\setminus P'\) lies on a line parallel to \(P'\) and missing \(S'\), again impossible. Thus \(S\subset P\cap P'\) and by symmetry \(S'\subset P\cap P'\). If the two compact subsets of this line differed, a transverse line through any point belonging to only one would miss the other, violating (7). Consequently \(S'=S\). Conversely every plane containing \(S\) carries the original compact distribution (3), regardless of its derivative directions. This proves the plane classification.

## True positive and negative instances

For each strictly triaxial or oblate sound-soft ellipsoid, its true one-plane data have the positive-area focal disk as their canonical support by [the focal-disk theorem](resume-ellipsoid-focal-disk-recovery-10.md). Its plane is therefore the unique plane passing (2).

For a sound-soft ball with center \(x_0\) and radius \(a>0\), the scattered wave extends analytically throughout \(\mathbb R^3\setminus\{x_0\}\). This follows directly from the usual complete series with degree factor \(j_l(ka)h_l^{(1)}(kr)/h_l^{(1)}(ka)\), which converges on every compact positive-radius region by its factorial tails (also C142 §9). If a plane carried a canonical source, its two open-side potentials would agree there with the punctured-space solution by continuation in each half-space with \(x_0\) removed. The highest-normal-order argument above shows that this canonical source would vanish off \(x_0\). A compact distribution at \(x_0\) has a far field equal to a translation phase times a polynomial on the real sphere. The centered ball far field has nonzero degree-\(l\) projection for every sufficiently large \(l\): \(j_l(ka)\sim(ka)^l/(2l+1)!!\), the real-axis \(h_l^{(1)}(ka)\) is nonzero, and the degree-\(l\) incident zonal factor is nonzero. This contradicts the polynomial form. Hence (2) fails for every plane for every genuine sound-soft ball. At planes through \(x_0\), this occurs even though the convex scattering support is just \(\{x_0\}\), as follows from compact cutoffs in arbitrarily small balls about \(x_0\) and nonzero far field.

The round-torus nonattainment result gives another physical instance of the distinction between a planar convex scattering support and an actual planar source. [Arbitrary-incidence round-torus support theorem](round-torus-planar-annulus-and-support-nonattainment.md)

This work characterizes planar equivalent sources and determines their minimum area for any given physical datum. The hypotheses of the original inverse problem allow both signs of the plane test, as the ellipsoid and ball show. General uniqueness of the original smooth sound-soft obstacle from one prescribed plane at one frequency remains **OPEN / NOT_LEAN_FORMALIZED**.
