# How far can an obstacle with the same one-plane data extend?

## Statement

Fix any original CB sound-soft reference \(A\) in three dimensions and an origin. Thus the nonempty bounded open material, its entire compact one-sided embedded smooth boundary, and its own exterior are connected. Let \(B\) be any other such body. If their complete complex far fields agree at one prescribed \(k>0,d\in S^2\), for the incident wave \(p(x)=e^{ikd\cdot x}\) of coefficient one, then
\[
 \max_{\bar B}|x|\le C_A(1+k),\qquad
 \max_{\bar B}|\Pi_{d^\perp}x|\le C_A(1+\sqrt{k}).
\]
The constants are independent of \(B,k,d\).
Moreover, for any two fixed smooth CB templates \(A_0,B_0\), the ratios of their dilation factors in any matched pair of translated, independently rotated, positively dilated templates lie in \([C^{-1},C]\) for a constant depending only on the two templates. These bounds hold at every frequency, also for trapping templates. The shapes of arbitrary competitors in the first assertion have no a priori regularity bounds other than individual smoothness.

## Proof

Write \(s=U_A-p\). There is a fixed radius \(R\), enlarged to exceed 1, and a source \(f=f_{k,d}\) in \(B_R(0)\), such that for \(|x|>R\)
\[
 s(x)=\int_{B_R}\frac{e^{ik|x-y|}}{4\pi |x-y|}f(y)\,dy,\qquad
 \|f\|_{1}\le C_A(1+k).                                            \tag{1}
\]
For completeness, take Dirichlet conditions for the exterior Laplacian \(P=-\Delta\). Theorem 1.1, (1.5) of Cardoso and Vodev, *Uniform estimates of the resolvent of the Laplace–Beltrami operator on infinite volume Riemannian manifolds. II*, Ann. Henri Poincaré 3 (2002), 673–691, gives
\(\|\alpha(P-(k+i0)^2)^{-1}\beta\|_{2\to2}\le C_{\alpha,\beta}/k\)
for sufficiently large \(k\) when both smooth compactly supported cutoffs are supported sufficiently far out in the Euclidean end. In this specialization the radial metric is \(dr^2+r^2g_{S^2}\), the angular symbol is \(r^{-2}|\xi|^2\), and there is no second end. Fixed compact cutoffs absorb both radial weights. Complex conjugation interchanges the two resolvent boundary values. The compact core may trap. [Theorem 1.1](https://doi.org/10.1007/s00023-002-8631-8)

Choose \(\chi=1\) on a large core and zero beyond a larger radius, with all derivatives supported sufficiently far out for this estimate. The outgoing field \(w=s+\chi p\) has zero Dirichlet trace, with \((P-k^2)w=[P,\chi]p\) of norm \(O(1+k)\), uniformly in \(d\). Thus \(s=w\) is bounded in \(L^2\) on a fixed open annulus strictly outside \(\operatorname{supp}\chi\). On a slightly smaller annulus the Helmholtz interior energy estimate gives \(\|\nabla s\|_2\le C(1+k)\). Choose a second cutoff \(\eta\) zero inside and one outside, transitioning in this smaller annulus. Extend \(\eta s\) by zero inward. Its whole-space source \([P,\eta]s\) is supported there, has \(L^1\) norm at most \(C(1+k)\), and the outgoing free representation proves (1). For bounded positive \(k\), including \(k\downarrow0\), the fixed-obstacle exterior Dirichlet solution depends continuously on \((k,d)\) on compact free annuli through the decaying exterior Laplace solution. One way to see the endpoint is the combined potential \(D_k-iS_k\). At zero frequency its exterior trace has trivial kernel by exterior Laplace uniqueness, the layer jumps, and the imaginary-part identity for the interior impedance problem, and hence is invertible by the Fredholm alternative. The same argument works for positive real \(k\). The compact interval yields the required bounded annular norms. This establishes (1) without controlling the conormal on the physical wall.

Take a point \(x\) of greatest modulus on \(\bar B\), with \(|x|=r>2R\). The outward radial ray from \(x\) lies in the unbounded common fluid and an outer collar at \(x\) is accessible there. Rellich's lemma gives \(s(x)=-p(x)\). Hence \(1\le C\|f\|_1/r\). This gives the first bound, including \(r\le2R\).

Next choose \(x\in\bar B\) maximizing \(M=|\Pi_{d^\perp}x|\). The desired bound holds if \(M\le2R\), so take \(M>2R\). The plane at \(x\) normal to \(n=\Pi_{d^\perp}x/M\) supports all of \(B\). Near \(x\) the fluid immediately above its wall joins the open support half-space by short vertical segments and stays beyond \(B_R\). Thus \(s=-p\) on a whole wall patch, and \(d\) is tangent at \(x\). Differentiation gives \(\partial_d s(x)=ik s(x)\). For \(\hat x=x/r\), \(r=|x|>2R\), the free kernel satisfies
\[
 \left|(\partial_d-ik\,d\cdot\hat x)
     \frac{e^{ik|x-y|}}{4\pi|x-y|}\right|\le C(1+kR)r^{-2}
 \qquad (|y|\le R).
\]
Indeed \(|(x-y)/|x-y|-\hat x|\le C R/r\). Since \(|s(x)|=1\) and \(1-d\cdot\hat x\ge M^2/(2r^2)\), (1) gives \(kM^2\le C(1+kR)(1+k)\). For \(k\ge1\) this is the asserted transverse bound. For \(0<k\le1\) the already proved radial bound is uniform.

For the assertion about two fixed templates, suppose the dilation factor of \(B_0\) divided by that of \(A_0\) tends to infinity along exact matches. Use the scale and rigid motion of \(A_0\) to write the two bodies as \(A=A_0\), \(B_j=b_j+L_j Q_jB_0\), \(L_j\to\infty\). Similarity transforms the physical \(k,d\) to some \(k_j>0,d_j\in S^2\), and the common constant phase is canceled in normalizing the incidence. A fixed ball contains \(A\) and every source in (1). The closures of the two physical bodies must meet. To recall the argument, if the closures are disjoint their common complement is connected: Alexander duality gives \(\widetilde H_0(S^3\setminus(\bar A\cup\bar B))\cong\check H^2(\bar A\cup\bar B)=0\), by additivity for a disjoint union and the same duality for each individual connected exterior. Removing infinity preserves path connectivity for this open three-dimensional manifold. The two actual fields agree on that common complement and glue to an entire total field, because their exterior domains cover all of space. The entire outgoing field obtained after subtracting \(p\) is zero, contradicting the nonvanishing of \(p\) on the walls.

Pass to the unit coordinates of \(B_0\). Then \(-Q_j^Tb_j/L_j\) has a subsequence tending to \(y_*\in\bar B_0\) by contact of the closures with the fixed reference. The transformed support of (1) shrinks to this point and \(e_j=Q_j^T d_j\to e\) along a subsequence. Some unit \(n\perp e\) satisfies \(h_{B_0}(n)>n\cdot y_*\), since the orthogonal projection of \(B_0\) contains an open disk. Choose \(n_j\perp e_j\) tending to \(n\) and \(X_j\) maximizing \(n_j\cdot X\) on \(\bar B_0\). The gap to every transformed source and to all of the transformed \(A_0\) is bounded below by a fixed positive constant. In tangent coordinates write the surface near \(X_j\) as
\[
 X(v)=X_j+v_1 e_j+v_2 t_j+h_j(v)n_j,\qquad h_j(0)=0,\quad Dh_j(0)=0.
\]
The compact smooth template gives uniform chart radii, cylinder heights and derivative bounds. All points of a sufficiently small fixed patch are exposed to the unbounded common fluid via short upward segments and the open half-space above the support plane. In particular \(U_A(b_j+L_jQ_jX(v))=0\) there.

Set \(z=Q_j^T(y-b_j)/L_j\) for \(|y|\le R\). Uniformly in \(y,j\), \(|X(v)-z|\) is bounded above and below, and at \(v=0\) the unit direction \(\ell=(X_j-z)/|X_j-z|\) has \(\ell\cdot n_j\) bounded below by a positive constant. Hence \(\ell\cdot e_j-1\) stays strictly negative uniformly. After reducing the patch once, \(\partial_{v_1}(|X(v)-z|-e_j\cdot X(v))\le-c<0\) everywhere, with all required derivatives uniformly bounded. Integrate the wall identity \(1=-e^{-ik_jd_j\cdot x}s(x)\) over this patch using any smooth compactly supported weight of integral one in \(dv\). For each \(y\), repeated integration by parts in \(v_1\) in (1), or direct absolute bounds if \(k_j L_j<1\), bounds the resulting integrated kernel by \(C_N L_j^{-1}(1+k_j L_j)^{-N}\). The factor \(L_j^{-1}\) is the physical Green denominator, and the integration in \(dy\) is still over the fixed reference ball. Thus
\[
 1\le C_N(1+k_j)L_j^{-1}(1+k_jL_j)^{-N}\le C'_N/L_j
\]
for \(L_j\ge1\), \(N\ge1\), a contradiction. Interchanging the templates gives the reciprocal bound. The argument uses only this single true pair of far fields for each comparison.
