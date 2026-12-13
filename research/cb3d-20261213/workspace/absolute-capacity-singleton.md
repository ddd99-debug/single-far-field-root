# One small-capacity obstacle against all competitors, without a diameter bound

## Statement

There exists a universal numerical constant \(c>0\) such that for every \(k>0\), \(d\in S^2\), and original three-dimensional sound-soft CB obstacle \(A\) satisfying
\[
                        k\,\operatorname{cap}_N(\bar A)<c ,
\]
its complete complex far field for the coefficient-one plane \(e^{ikd\cdot x}\) uniquely determines \(A\) among **all** original CB obstacles \(B\). Here \(\operatorname{cap}_N(E)\) is Newtonian capacity with test energy \(\int_{\mathbb R^3}|\nabla\varphi|^2\), \(\varphi\ge1\) on a neighborhood of the compact set \(E\). CB requires nonempty bounded path-connected open material, a one-sided embedded smooth compact connected complete boundary, and connected own exterior. Arbitrary allowed handles and bounded components of the common fluid are included. The far-field convention is \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). The same \(c\) works for unbounded values of \(k\operatorname{diam}(A)\), with no cap, diameter, regularity constants or prescribed housing for the competitor beyond CB. The size condition on the reference is genuine; the unrestricted conjecture is open.

## Proof

Scaling \(x'=kx\) gives unit frequency, leaves the incident plane with unit coefficient and direction \(d\), scales Newtonian capacity by \(k\), and multiplies both FF4 patterns by the same factor \(k\). We prove a uniform unit-frequency assertion. All constants below depend only on Euclidean dimension and on one fixed unit-scale lattice partition.

Write \(E=\bar A,\ \eta=\operatorname{cap}_N(E)\), \(G(x)=1/(4\pi |x|)\), \(G_+(x)=e^{i|x|}/(4\pi |x|)\), and \(L=G_+-G\). Use the homogeneous Sobolev spaces with \(\|u\|_{\dot H^1}=\|\nabla u\|_2\) and its dual norm \(\|\cdot\|_*\). For a compact smooth surface density \(\sigma\) the Newtonian potential has energy
\[
 \|\sigma\|_*^2=\int \overline{d\sigma}\,(G*\sigma)
                 =\|\nabla(G*\sigma)\|_2^2.
\]
This is the inverse of \(-\Delta\) on these homogeneous energy spaces, or follows by regularization and the Fourier transform. All source densities used below are finite smooth surface measures on a fixed body or their smooth localizations; their energy norms are finite by the trace theorem. No estimates on their total variation are used.

**Localization by the capacity of the entire material.** Fix a smooth partition \(\sum_{i\in\mathbb Z^3}\chi_i=1\), with nonnegative translates supported in \(B(i,2)\) and bounded derivatives. Put \(E_i=E\cap\overline{B(i,2)}\), \(c_i=\operatorname{cap}_N(E_i)\). We claim that for all sufficiently small \(\eta\)
\[
                             \sum_i c_i\le C\eta .                 \tag{1}
\]
Let \(\lambda,\lambda_i\) be the Newtonian equilibrium measures of \(E,E_i\), respectively, of masses \(\eta,c_i\). We use their standard energy characterization: their potentials are at most one everywhere and equal one quasi-everywhere on the respective compact sets, and finite-energy measures charge no capacity-zero set. For \(x\in E_i\), the contribution to \(G*\lambda(x)\) from outside \(B(i,4)\) is at most \(C\eta\) because the distance is at least two. Integrate the remaining potential against \(\lambda_i\) and interchange the positive integrals. This gives
\[
 (1-C\eta)c_i\le\int_{B(i,4)}(G*\lambda_i)\,d\lambda
                 \le\lambda(B(i,4)).
\]
Finite overlap proves (1), including when \(E\) meets arbitrarily many lattice balls.

For a source \(\sigma\) on the wall put \(\sigma_i=\chi_i\sigma\), \(b_i=\|\sigma_i\|_*\). Then
\[
 \sum_i b_i^2\le C\|\sigma\|_*^2,\qquad
 \left|\int h\,d\sigma_i\right|
       \le C b_i\sqrt{c_i}\,\|h\|_{W^{1,\infty}(B(i,3))}.       \tag{2}
\]
For the first inequality, pair with arbitrary smooth test functions \(u_i\) and use
\(\|\nabla\sum_i\chi_i u_i\|_2^2\le C\sum_i\|\nabla u_i\|_2^2\).
Finite overlap, the product rule, and \(\|u_i\|_{L^2(B(i,2))}\le C\|\nabla u_i\|_2\) by the three-dimensional Sobolev inequality give this estimate. Duality gives the first part. For the second, take a near-optimal cutoff for \(E_i\), clip it to \([0,1]\) and multiply by a fixed translate of a cutoff in \(B(i,3)\) equal to one near \(\overline{B(i,2)}\). Its local \(H^1\) norm is at most \(C\sqrt{c_i+\delta}\) by the same Sobolev inequality. It still equals one near \(E_i\). Test against its product with \(h\) and send \(\delta\) to zero. Lipschitz functions are taken in their continuous representatives.

**Outgoing correction at unit frequency.** Globally \(L(x)=(e^{i|x|}-1)/(4\pi |x|)\) is bounded and Lipschitz. On every fixed-size ball about zero its weak second derivatives are \(O(1+1/|x|)\), in \(L^2\). At distance at least one, its derivatives up to order two are uniformly bounded. Equations (1)–(2) then imply
\[
 \|L*\sigma\|_\infty\le C\sqrt\eta\,\|\sigma\|_*,
 \qquad
 \left|\int\overline{d\sigma}\,(L*\sigma)\right|
                 \le C(\sqrt\eta+\eta)\|\sigma\|_*^2.          \tag{3}
\]
For the sup bound, apply (2) to \(L(x-\cdot)\) for every \(i\), and sum by Cauchy–Schwarz. For the form, split the pairs \(i,j\) into \(|i-j|\le8\) and the rest. On \(B(j,3)\) in a near pair, \(\|L*\sigma_i\|_{W^{1,\infty}}\le C b_i\). Indeed for the kernel and each of its target first derivatives, the source \(H^1\) norm after multiplication by a fixed cutoff equal to one on \(B(i,2)\) is uniformly bounded, by the local square integrability of the Hessian. This bounds both the function and its weak first derivatives by energy duality; one may first mollify the kernel. The near pair contribution is therefore at most \(C b_j\sqrt{c_j} b_i\) by (2). Summing uses finite neighbor count and \(c_j\le\eta\). For a far pair the kernel and each target first derivative have uniformly bounded source \(W^{1,\infty}(B(i,3))\) for all targets in \(B(j,3)\). Now (2) first gives \(\|L*\sigma_i\|_{W^{1,\infty}(B(j,3))}\le C\sqrt{c_i}b_i\) and then bounds the pair by \(C\sqrt{c_j}b_j\sqrt{c_i}b_i\). Sum using (1)–(2). This proves (3) with no constant depending on the diameter, number of pieces, or separation.

Use the actual complete physical conormal \(\sigma=-\partial_\nu U_A\,dS\) with material-outward normal. Zero-extend \(U_A\) through its material. The resulting globally continuous scattered extension \(\tilde s_A=\tilde U_A-p\) equals \(G_+*\sigma\), since \((\Delta+1)\tilde U_A=-\sigma\), \((\Delta+1)G_+=-\delta\), and the difference is entire and outgoing. In particular \(G_+*\sigma=-p\) on \(\partial A\). Equations (1)–(2) applied to \(p\), which has unit modulus and bounded unit-frequency first derivatives, give \(|\int\overline{d\sigma}\,p|\le C\sqrt{\eta}\|\sigma\|_*\). Testing the actual boundary identity by \(\bar\sigma\) and using (3), we obtain
\[
 \|\sigma\|_*^2
 \le C\sqrt{\eta}\|\sigma\|_*+C(\sqrt\eta+\eta)\|\sigma\|_*^2 .
\]
For an absolute small threshold, absorb the last term. The two bounds that will detect the competitor are
\[
 h=G*\sigma,\qquad \|\nabla h\|_2^2\le C\eta,\qquad
                         \|\tilde s_A-h\|_\infty\le C\eta .    \tag{4}
\]
Both potentials in (4) are continuous, including across the smooth source wall.

**The visible boundary of the filled union.** Suppose an admissible \(B\) has the same full far field. Let \(G_\infty\) be the unbounded component of \(G_A\cap G_B\), and let \(H=\mathbb R^3\setminus G_\infty\), a compact set including both materials and every bounded common-fluid component. Rellich and unique continuation give \(U_A=U_B\) in \(G_\infty\). Every point of \(\partial H\) belongs to at least one physical wall. At an \(A\)-wall point \(\tilde U_A=0\); at a \(B\)-wall point approachable from \(G_\infty\) this same vanishing follows by continuity and equality there. Thus \(|\tilde s_A|=1\) on the entire \(\partial H\). Equation (4) gives \(|h|\ge1-C\eta\ge1/2\) there after one further absolute decrease of the threshold. Therefore
\[
                              \operatorname{cap}_N(H)\le C\eta . \tag{5}
\]
For detail, clip \(3|h|\) to one outside \(H\) and set the test equal to one throughout \(H\). Continuity and compactness give a neighborhood of \(\partial H\) in which the clipped test is already constant. The glued test has Dirichlet energy at most \(9\|\nabla h\|_2^2\), belongs to \(\dot H^1\) and equals one on a neighborhood of \(H\). Truncation at spatial infinity and smooth approximation preserve admissibility in the capacity bound: a large smooth cutoff equals one near \(H\) and its gradient error tends to zero by \(h\in L^6\) and the uniform \(L^3\) norm of the cutoff gradients, then mollify inside the constant-neighborhood margin. This argument requires no boundary regularity of the filled union.

If \(A\ne B\), some \(j\in\{A,B\}\) has a nonempty component \(V\) of \(G_j\setminus\overline{G_\infty}\). Indeed two unequal regular open materials cannot each be contained in the other's closure; a point in one material strictly outside the other's closure has a ball disjoint from \(G_\infty\). The bounded \(V\subset H\) carries the nonzero Dirichlet Helmholtz field \(U_j|_V\). Its boundary lies in \(\partial G_j\) or \(\partial G_\infty\). In the latter case the same physical wall trace argument applies from within \(G_j\). It has zero trace in the strong form \(U_j|_V\in H^1_0(V)\): it is continuous on \(\bar V\), vanishes on \(\partial V\), and its real and imaginary parts separately have positive and negative truncations away from zero compactly supported in \(V\). These converge in \(H^1\) by the Sobolev truncation rule and can be mollified. It is nonzero by unique continuation in the connected own exterior and the nonzero incident plane at infinity. Testing its equation therefore gives \(\|\nabla U_j\|_{L^2(V)}^2=\|U_j\|_{L^2(V)}^2>0\).

If \(S\) is a constant for \(\|u\|_6\le S\|\nabla u\|_2\), the zero extension from \(V\) yields \(1\le S^2|H|^{2/3}\) by Hölder. The same Sobolev inequality for any capacity test of \(H\) gives \(|H|^{1/3}\le S^2\operatorname{cap}_N(H)\). Consequently \(\operatorname{cap}_N(H)\ge S^{-3}\), contradicting (5) for universally small \(\eta\). This proves the claim.

The historical C043 phase031(B) used the reference's containment in a fixed ball and allowed its threshold to depend on that radius. The unit-scale cap sum and the outgoing-minus-Newtonian form estimate above provide the diameter-independent bound. No smallness of the measured far field alone has been used.
