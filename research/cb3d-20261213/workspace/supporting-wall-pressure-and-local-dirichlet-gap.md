# A thin hidden layer forces exponential loss of the true pressure at a supporting point

## Statement

Fix an original equal-data pair \(A,B\), its prescribed \(k,d\), and the unbounded common fluid \(E\). Let \(x\in\partial B\cap G_A\) be a point in a supporting plane of \(\bar A\cup\bar B\), and \(q_B(x)=\partial_{\nu_B}U_B(x)\) for the unit plane. Let \(W\) be the component of \(G_A\setminus\bar E\) containing the \(B\)-material side just inside \(x\). For each \(R>0\) write \(\lambda_R=\lambda_1^D(W\cap B_R(x))\) and \(\ell=\min(R/16,1/k)\). Universal constants \(C,c>0\) give
\[
 |q_B(x)| \le C\ell^{-5/2}
 \exp[-cR\sqrt{(\lambda_R-k^2)_+}]\,
       \|U_A\|_{L^2(W\cap B_R(x))}.                                      \tag{1}
\]
No curvature, interior or exterior rolling ball, limit geometry or ratio between the two wall distances is needed. The supporting plane may touch other portions of either body. If the pair is strictly nested, any supporting point of the outer body qualifies.

Two explicit forms of the exponent follow. For \(v=|W\cap B_R(x)|\), one can replace \(\sqrt{(\lambda_R-k^2)_+}\) by \(\sqrt{(c_0v^{-2/3}-k^2)_+}\) with the Faber–Krahn constant \(c_0\). If the slices of \(W\cap B_R(x)\) along lines in any one fixed direction have open interval components of length at most \(t\), one can instead take \(\sqrt{(\pi^2/t^2-k^2)_+}\). Thus even a layer with a variable number of components on a slice has exponential attenuation at a wavelength-subcritical thickness over a large patch.

For a sequence of exact original pairs in one fixed bounded housing, fixed \(R,k\), and supporting points as above with \(|q_{B_j}(x_j)|\ge q_0>0\), any \(t_j\to0\) satisfying that slice condition forces an actual pole of the inner-side obstacle \(A_j\) within \(C\exp(-c'/t_j)\) of the prescribed real wavenumber. For \(v_j\to0\) the corresponding upper bound is \(C\exp(-c'v_j^{-1/3})\). Thus such a degeneration cannot occur in a family with uniformly bounded own resolvent. The pressure is evaluated on the outer exposed wall, and the resonant obstacle whose amplification would be required is the other original body. No conclusion of a full scattering collision is inferred from a nearly real pole.

## Proof

The open half-space beyond the supporting plane lies in \(E\); any point there has a free ray to infinity. A small ball about \(x\) misses \(\bar A\), and the smooth wall of \(B\) separates it locally. Its exterior side is attached to the stated half-space and lies in \(E\); its material side belongs to \(W\). The two true total fields coincide on that exterior side, by Rellich and continuation. The field \(u=U_A|_W\) has zero trace at \(x\), and its normal derivative from \(W\) there equals \(q_B(x)\), since the first field is smooth across this local wall. The normal to the supporting plane agrees with the material-outward normal there. The whole chamber \(W\) is contained in the closed inner half-space.

The restriction \(u\) belongs to \(H^1_0(W)\) and satisfies the Dirichlet eigenfunction equation there. To recall why, every boundary point of \(W\) within \(G_A\) on \(\partial E\) is a point of the competing wall, with zero total field by equality approached from \(E\); the other points have the physical zero trace on \(\partial A\). Boundary points within \(G_A\) cannot be inside the open \(G_A\setminus\bar E\) because its open components are locally path connected. A point of \(\partial\bar E\) is in \(\partial E\), so this list suffices. All chambers are bounded inside the common enclosing ball. The physical solution is smooth up to its own smooth wall and continuous up to the chamber boundary with zero values. For example truncate the real and imaginary quadratures separately to their positive and negative parts above a level \(\epsilon>0\); their support stays in a compact subset of \(W\) and truncation converges in \(H^1\) as \(\epsilon\downarrow0\). The equation on \(W\) follows by restriction and density in \(H^1_0(W)\).

**Attenuation in the chamber.** If \(\lambda_R>k^2\), put \(a=\sqrt{\lambda_R-k^2}\). For every real Lipschitz cutoff \(\eta\) supported strictly inside the spatial ball \(B_R(x)\), testing by \(\eta^2 u\) gives
\[
 (\lambda_R-k^2)\int_W\eta^2|u|^2
 \ \le\ \int_W (|\nabla(\eta u)|^2-k^2|\eta u|^2)
 \ =\ \int_W|\nabla\eta|^2|u|^2 .
\]
For a radial cutoff from one to zero across a layer of thickness \(4/a\) this bounds the inner \(L^2\) norm by at most half the outer one. Starting at \(3R/4\), iterate inward until reaching a radius at least \(R/3\), taking the integer number of full layers available. Consequently \(\|u\|_{L^2(W\cap B_{R/3})}\le C e^{-cRa}\|u\|_{L^2(W\cap B_R)}\), with constants handling the floor and the case of no full layer. For \(\lambda_R\le k^2\) use the same formula with \(a=0\).

**Pressure without an inner-wall trace estimate.** Introduce a fourth real coordinate \(s\) and \(H(y,s)=e^{ks}|u(y)|\) in \(W\times\mathbb R\), zero elsewhere. It is nonnegative subharmonic: the complex field \(e^{ks}u(y)\) is harmonic in that cylinder, and its modulus is subharmonic. The zero extension preserves this fact locally; \((e^{ks}|u|-\epsilon)_+\) vanishes near the chamber boundary on every compact region and its zero extension is subharmonic, then pass to the increasing limit. In the four-dimensional ball of radius \(2\ell\) about \((x,0)\), the mean-value inequality applied on slightly larger balls gives
\[
       \sup H\le C\ell^{-3/2}\|u\|_{L^2(W\cap B_{4\ell}(x))}.
\]
Indeed the four-dimensional \(L^2\) mean bound costs \(C\ell^{-2}\) and integration in \(s\) restores \(C\ell^{1/2}\), with \(e^{4k\ell}\le e^4\). The entire support is on the inner side of a flat hyperplane through \((x,0)\), and \(H\) vanishes on its flat face. In the inner half-ball of radius \(\ell\), compare \(H\) to its above supremum times the harmonic function having boundary values one on the hemisphere and zero on the flat disk. This comparison is justified also on the edge by the vanishing of \(H\) there and the nonnegativity of the harmonic function. Near the center the latter is at most \(C\) times the distance to the plane divided by \(\ell\), by odd harmonic reflection across the disk and the interior gradient bound. Evaluate along the inward normal ray, divide by the normal distance and let the distance tend to zero. This gives \(|q_B(x)|\le C\ell^{-5/2}\|u\|_{L^2(W\cap B_{4\ell}(x))}\). Since \(4\ell<R/3\), (1) follows.

The volume bound is Faber–Krahn on this open Dirichlet set. For the directional bound first integrate the one-dimensional Dirichlet Poincaré inequality over every interval component and then over transverse lines for compactly supported test functions, and use density. If \(R,k\) are fixed and the observed pressure has the lower bound in the statement, (1) forces \(\|U_{A_j}\|_{L^2(W_j\cap B_R)}\) to grow at least as \(c e^{b/t_j}\) or \(c e^{b/v_j^{1/3}}\) respectively for small parameters. The chamber is contained in the same fixed enclosing ball for every pair. The [uniform physical resolvent theorem](bounded-hard-feedback-resonance-distance-v2.md), part 2, bounds that norm by \(C(1+\operatorname{dist}(k,\operatorname{Res} A_j)^{-m})\), with finite uniform \(m\); one may enlarge \(m\) to at least one when necessary. This proves both asserted resonance bounds.
