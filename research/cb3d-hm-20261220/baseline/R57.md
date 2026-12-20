# One-plane uniqueness for spatially separated material of unbounded total capacity

## Statement

Fix the original \(k>0,d\in S^2\). For a reference obstacle \(A\) put \(E=k\bar A\) in a Cartesian coordinate system, and let \(\operatorname{cap}_N\) denote three-dimensional Newtonian capacity with test energy \(\int|\nabla\varphi|^2\) for real compactly supported cutoffs at least one near the compact set. Define
\[
 c_i=\operatorname{cap}_N(E\cap\overline{B(i,2)}),\qquad
 \alpha=\sup_{x\in\mathbb R^3}\sum_{i\in\mathbb Z^3}\frac{c_i}{1+|x-i|}.
\]
There is a universal constant \(\alpha_0>0\) such that \(\alpha<\alpha_0\) implies that the complete complex far field of \(A\) for the single unit plane \(p=e^{ikd\cdot x}\) determines \(A\) against **every** original CB competitor. An original CB body has nonempty bounded path-connected material, compact connected full smooth one-sided embedded wall, and connected own exterior, of any allowed topology. Each scattered field is outgoing and normalized as \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). A competitor need not satisfy the displayed inequality, share a housing, or have connected common fluid with \(A\).

At fixed \(k,d\) the reference class includes connected smooth bodies for which both \(k\,\operatorname{cap}_N(\bar A)\) and \(k\operatorname{diam} A\) tend to infinity. Thus the conclusion is not confined to bodies of bounded total capacity. An arbitrary CB body can have large \(\alpha\); the unrestricted problem remains open.

## Proof

Dilate \(x\mapsto kx\), which multiplies both full far fields by \(k\), so take \(k=1\) and \(E=\bar A\). Constants are universal. Let \(Y=e^{-|x|}/(4\pi |x|)\), \(G=1/(4\pi |x|)\), \(G_+=e^{i|x|}/(4\pi |x|)\), and \(L=G_+-Y\). Use \(\|\cdot\|_*\) for the dual of the homogeneous norm \(\|\nabla\cdot\|_2\). Fix nonnegative translated smooth cutoffs \(\chi_i\) supported in \(B(i,2)\) forming a partition of unity, with fixed derivative bounds.

**A positive comparison potential.** Let \(V=1\) on \(E\), and solve \((-\Delta+1)V=0\) in the exterior, with trace one and decaying at infinity. The maximum principle gives \(0<V\le1\). The global distribution \(\lambda=(-\Delta+1)V\) is a positive finite measure supported on \(E\): it equals volume measure in \(A\) and \(-\partial_\nu V\,dS\) on the smooth wall for the normal pointing into the exterior. The sign follows from the maximum principle. Thus \(V=Y*\lambda\). These assertions can also be obtained by minimizing the screened Dirichlet energy \(\int(|\nabla V|^2+V^2)\) with \(V=1\) on \(E\). Set \(P=G*\lambda\); it is continuous, nonnegative, superharmonic on all of real space, and \(P\ge V\).

The mass of \(\lambda_i=\mathbf1_{B(i,2)}\lambda\) is at most \(C c_i\). On its support the Newtonian kernel is at most \(e^4\) times the screened kernel between any two source points. Therefore
\[
 I_G(\lambda_i)=\int (G*\lambda_i)\,d\lambda_i
 \le e^4\int V\,d\lambda_i\le e^4\|\lambda_i\|_{\mathrm{TV}}.
\]
Testing its potential against capacitary cutoffs gives \(\|\lambda_i\|_{\mathrm{TV}}^2\le c_i I_G(\lambda_i)\) by homogeneous energy duality. It follows for every \(j\) that
\[
 \|V\|_{L^2(B(j,4))}\le C s_j,\qquad
 s_j=\sum_i e^{-c|i-j|}c_i,\qquad
 \sup_{x}\|P\|_{L^2(B(x,4))}\le C\alpha .                \tag{1}
\]
For near lattice sites integrate the kernel against their masses and use its uniformly bounded local \(L^2\) norm, since \(1/r\in L^2_{\rm loc}\) in three dimensions. For distant sites the screened and unscreened kernels are bounded by the indicated exponential or reciprocal-distance weights, respectively. A nonnegative partition or a disjoint partition subordinate to the balls avoids double counting; using their sum as an upper bound also suffices.

**Local norm of the actual source.** Use the actual compact smooth wall measure \(\sigma=-\partial_\nu U_A\,dS\). The globally continuous extension of \(s_A\) by \(-p\) in \(A\) equals \(G_+*\sigma\). Indeed \((\Delta+1)\tilde U_A=-\sigma\) for the zero extension of the total field, and the difference of the two proposed scattered fields is entire and outgoing. Put
\[
 u=Y*\sigma,\qquad h=-p-L*\sigma,\qquad M=\|h\|_{W^{1,\infty}(\mathbb R^3)} .
\]
Then \(u=h\) on \(\partial A\), and \(M\) is finite for this fixed physical body because \(L\) is globally bounded and Lipschitz and \(\sigma\) has finite total variation. No bound for that variation is assumed. The screened maximum principle, applied to all real parts of constant unit multiples of \(u\), gives \(|u|\le M V\) in the exterior and in the material. In the material the constant \(M\) is a supersolution and \(V=1\).

Put \(b_j=\|\chi_j\sigma\|_*\) and \(a_j=\sum_{|i-j|\le8}c_i\). The following uniform estimate retains the individually small source patches:
\[
 b_j\le C\|u\|_{H^1(B(j,2))}\le C M\big(\sqrt{a_j}+s_j\big).       \tag{2}
\]
For the first part test \((-\Delta+1)u=\sigma\) with \(\chi_j\varphi\); the \(H^1\) norm of this test is bounded by \(C\|\nabla\varphi\|_2\) by the local three-dimensional Sobolev inequality and the fixed cutoff. For the other part, subadditivity and the ball cover give \(\operatorname{cap}_N(E\cap\overline{B(j,4)})\le a_j\). Take a near-optimal real cutoff for this compact set, clip to \([0,1]\), and multiply by a fixed cutoff supported in \(B(j,6)\) and one near \(\overline{B(j,4)}\). Its \(H^1\) norm is at most \(C\sqrt{a_j+\delta}\) by \(\dot H^1\hookrightarrow L^6\). Multiplying by \(h\) gives a lift \(g_j\) with \(H^1\) norm at most \(CM\sqrt{a_j+\delta}\) and trace \(h\) on the wall in \(\overline{B(j,4)}\). Test the screened equation with \(\zeta^2\overline{(u-g_j)}\), where \(\zeta\) is a fixed cutoff in \(B(j,4)\) equal to one on \(B(j,2)\). The wall-source pairing is zero by its trace. Expand the two gradient products, absorb one half of \(\|\zeta\nabla u\|_2^2\) by Cauchy–Schwarz, and bound the order-zero terms. This gives \(\|u\|_{H^1(B(j,2))}\le C(\|g_j\|_{H^1}+\|u\|_{L^2(B(j,4))})\). Use (1), \(|u|\le M V\), and send \(\delta\) to zero.

For any Lipschitz function \(f\) on \(B(i,3)\),
\[
 \left|\int f\,d(\chi_i\sigma)\right|\le C\sqrt{c_i}b_i
                                  \|f\|_{W^{1,\infty}(B(i,3))}.   \tag{3}
\]
Use a clipped capacitary cutoff, now for \(E\cap\overline{B(i,2)}\) with support in \(B(i,3)\), in homogeneous duality against \(f\). This cutoff equals one near the localized measure and has \(H^1\) norm bounded by \(C\sqrt{c_i+\delta}\), as above. Use the continuous representatives and let \(\delta\) decrease to zero.

**Uniform control of the outgoing correction.** The local expansion of \(L\) at zero has a constant term, a term proportional to \(|x|\), and a smooth radial power series in \(|x|\) of higher order. Its weak Hessian is locally \(O(1+1/|x|)\) and square integrable. At distance at least one all its derivatives through order two are bounded by \(C/(1+|x|)\). For a target \(x\), the near sites \(|x-i|\le8\) therefore contribute at most \(C\sum_{\rm near}b_i\) to the \(W^{1,\infty}\) estimate for \(L*\sigma\). In fact the kernel and each of its first target derivatives, locally cut off in the source at that site, have uniformly bounded \(H^1\) norms. Energy duality bounds the values and weak derivatives, equivalently first use mollification. There are boundedly many such sites. By (2), \(a_i\le C\alpha,\ s_i\le C\alpha\). For the far sites apply (3) to the kernel and to its first target derivatives. Their contribution is bounded by
\[
 C\sum_i\frac{\sqrt{c_i}\,b_i}{1+|x-i|}
 \le CM\sum_i\frac{c_i+a_i+\sqrt{\sup c_i}\,s_i}{1+|x-i|}
 \le CM(\alpha+\alpha^{3/2}).                                  \tag{4}
\]
In this computation \(2\sqrt{c_i a_i}\le c_i+a_i\). A finite lattice translate of the reciprocal weight costs only a bounded factor. An exponential convolution costs only a bounded factor too, since \(1+|x-l|\le(1+|x-i|)(1+|i-l|)\) and the exponential has summable first moment. These facts give the last inequality directly from the definition of \(\alpha\).

Together these estimates give
\(\|L*\sigma\|_{W^{1,\infty}}\le CM(\sqrt\alpha+\alpha+\alpha^{3/2})\).
Because \(h=-p-L*\sigma\) and the unit plane has bounded unit-frequency \(W^{1,\infty}\) norm, universal smallness of \(\alpha\) gives \(M\le C\), followed after a further decrease by \(\|L*\sigma\|_\infty\le1/2\). These are estimates on the true conormal, independent of the total capacity and the diameter.

**Comparison with an arbitrary physical body.** If \(B\) has the same full far field, let \(G_\infty\) be the unbounded common-fluid component, and \(H=\mathbb R^3\setminus G_\infty\). Equality of the two total fields in \(G_\infty\) follows from Rellich and unique continuation. Every point of the outer boundary \(\partial H\) lies on one of the two walls. By equality on its visible side, the zero-extended \(A\)-total field vanishes at every such point. Thus \(|G_+*\sigma|=1\) there. Since \(G_+*\sigma=u+L*\sigma\), on \(\partial H\) we have \(P\ge V\ge |u|/M\ge c>0\), with \(c\) universal (if \(M=0\) that boundary equality is already impossible). The global superharmonicity and continuity of \(P\) imply \(P\ge c\) on the whole compact \(H\) by the minimum principle on each bounded interior component. This is the step controlling filled and hidden fluid using a positive real potential. Thus (1) gives
\[
                       \sup_x |H\cap B(x,4)|\le C\alpha^2.        \tag{5}
\]

If the bodies differ, some \(G_j\setminus\overline{G_\infty}\) has a nonempty bounded component \(W\subset H\): two unequal regular open materials cannot each be contained in the other's closure. On \(\partial W\), the restriction of \(U_j\) has continuous zero values, either from its own wall or from the other wall approached from \(G_\infty\). This nonzero field is in \(H^1_0(W)\): separately truncate positive and negative real and imaginary parts away from zero to get compactly supported \(H^1\) functions in \(W\) converging in \(H^1\), then mollify. It is nonzero by unique continuation in the connected own exterior and the prescribed plane at infinity. Its zero extension \(w\) satisfies \(\|\nabla w\|_2^2=\|w\|_2^2>0\) by testing the interior Helmholtz equation.

On each unit cube use Hölder, (5), and the \(H^1\to L^6\) inequality after multiplication by a translated cutoff in the concentric ball of radius three. Summing with bounded overlap yields
\[
 \|w\|_2^2\le C\alpha^{4/3}\big(\|\nabla w\|_2^2+\|w\|_2^2\big).
\]
This contradicts the preceding energy equality for universal small \(\alpha\), and proves the uniqueness assertion.

**Unbounded total capacities in this class.** In unit-frequency coordinates, fix very small \(r>0\), take \(N\) balls of radius \(r\) on a line with integer spacing \(N^2\), and preserve those balls inside a smooth material connected along the line. The material may be chosen inside the union of the \(2r\)-balls and an arbitrarily thin tube about the finite connecting segment, for example by smoothing a positive surface-of-revolution profile inside these margins. It has one compact smooth wall and connected exterior. The enlarged balls alone contribute at most \(Cr(1+\log(2+N)/N^2)\) to the lattice test: each meets boundedly many lattice balls, and after the closest center the \(h\)-th center from a given point has distance at least a fixed multiple of \(hN^2\), up to shifting that index by a bounded number. The finite connecting segment has zero Newtonian capacity. One proof uses a cutoff logarithmic between transverse radii \(\epsilon\) and \(\sqrt\epsilon\), with tangential cutoff one on the segment and supported on a fixed longer interval: its transverse energy is \(O(1/|\log\epsilon|)\) times that fixed length and its longitudinal energy tends to zero with the cross-sectional area. At each fixed \(N\), only finitely many lattice sites meet a fixed bounded tube. Continuity of capacity from above as the tube shrinks, or the same cutoff, makes their combined capacity contribution at most \(r\). Subadditivity therefore gives \(\alpha\le Cr\) uniformly in \(N\). Choose \(r\) below the absolute threshold.

Finally the probability measure formed by averaging the individual unit-mass spherical equilibrium distributions of these \(N\) balls has Newtonian energy at most \(C/(Nr)+C/N^2\): the first term is the self energy and all cross distances are at least \(N^2-2r\). Energy duality bounds the capacity of their containing body below by the reciprocal of this energy. Both capacity and diameter grow without bound. Dilation back to \(k,d\) gives the statement.
