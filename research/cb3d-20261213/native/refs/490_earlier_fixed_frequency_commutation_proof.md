# The entire fixed plane, its regular angular corrections, and commutation at a physical coincidence

## Statement

Fix \(k>0\) and a real unit direction \(d\) in three dimensions. For \(g\in L^1(S^2,d\sigma;\mathbb C)\) let
\[
  h(z)=e^{ikd\cdot z}+\int_{S^2}g(\omega)e^{ik\omega\cdot z}\,d\sigma(\omega),
  \qquad z\in\mathbb C^3 .
\]
Its real zero set contains no nonempty smooth embedded two-dimensional patch. There is no smallness, reality, symmetry or angular support assumption on \(g\).

For a nonempty admissible sound-soft obstacle \(D\) in the original CB class, denote by \(T_D\) the far-field operator on \(L^2(S^2)\) in the convention \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). Its action on an angular distribution is the far field of the exterior Dirichlet response to the corresponding distributional Herglotz incident field. Then \(T_D\delta_d\notin T_D(L^2(S^2))\), and the distributions
\[
  \delta_d,\ T_D\delta_d,\ T_D^2\delta_d,\ \ldots
\]
are linearly independent over \(\mathbb C\).

For any two original CB obstacles \(A,B\) whose full far-field operators at \(k\) commute, equality of their complete complex far fields for the single prescribed unit plane implies \(A=B\). This comparison theorem also has a fixed-pair necessary form without assuming commutation. If a distinct pair does match that plane, let \(V\) be any nonempty component of \(G_j\setminus\overline{G_\infty}\), with \(G_j\) one own exterior and \(G_\infty\) the unbounded connected component of \(G_A\cap G_B\). Some such \(j,V\) exist. Write \(m=\dim_\mathbb C\ker(-\Delta_{V,\mathrm{Dir}}-k^2)\). Then \(m\ge1\) and there is an integer \(0\le l<m\) with
\[
   [T_A,T_B]\,T_A^l\delta_d\ne0,\qquad [T_A,T_B]=T_AT_B-T_BT_A .
\]
This last comparison uses one physical incidence for the assumed coincidence. Commutation is an additional hypothesis in the sufficient condition. General CB remains open.

## Proof

### Entire fields and their two vertical half-lines

Choose orthonormal real coordinates in which \(d=e_3\), and write \(z=b+\lambda d\), \(b\in d^\perp\simeq\mathbb R^2\), \(\lambda=s+it\). Both \(h\) and \(h^\sharp(z)=\overline{h(\bar z)}\) are entire, by integration on the compact sphere. For \(t=-T\), \(T\ge0\), the absolute error in \(e^{-kT}h(b+(s-iT)d)\) from \(e^{iks}\) is at most
\[
 \int_{S^2}|g(\omega)|\,e^{-kT(1-\omega\cdot d)}\,d\sigma(\omega).
\]
The exceptional direction \(\omega=d\) has surface measure zero. By dominated convergence this bound decreases to zero, uniformly in the real \(b,s\). Thus \(h\) has no zero on those whole real translates once \(T\ge T_0\), and \(h^\sharp\) has no zero on the opposite translates \(t\ge T_0\).

On the strip \(|t|\le T_0\) set \(g_t(\omega)=g(\omega)e^{-kt\,\omega\cdot d}\). This is a compact family in \(L^1(S^2)\), by continuity in the compact parameter. For each fixed \(v\in L^1(S^2)\), \(\int v(\omega)e^{ik\omega\cdot x}\,d\sigma\to0\) uniformly as \(|x|\to\infty\). One proof approximates \(v\) in \(L^1\) by finite spherical harmonic sums. The integral of each spherical harmonic decays uniformly as \(O(|x|^{-1})\), by the plane-wave expansion and the fixed-order spherical Bessel asymptotics. The \(L^1\) error bounds the error uniformly in \(x\). A finite \(L^1\) net gives the same decay to zero uniformly over \(v=g_t\). The plane term has modulus at least \(e^{-kT_0}\) on the strip. Consequently the simultaneous zero set
\[
 C=\{(b,\lambda)\in\mathbb R^2\times\mathbb C:
           h(b+\lambda d)=h^\sharp(b+\lambda d)=0\}
\]
is compact. It is closed, and the estimates bound \(t\), \(|b|\) and \(|s|\).

### Projecting common zeros without a global factorization

Let \(P\subset\mathbb R^2\) be the projection of \(C\). It is compact. We show that it has empty interior. At every real \(b_0\) the two entire one-variable functions of \(\lambda\) are individually nonzero as functions, by the two half-line estimates. Choose \(R>\max(\{|\lambda|:(b,\lambda)\in C\}\cup\{0\})\) so that neither slice has a zero on \(|\lambda|=R\). This is possible since their zeros are discrete. The two functions remain nonvanishing there for \(b\) in a connected complex neighborhood of \(b_0\) in \(\mathbb C^2\). For either slice the contour integrals
\[
 \frac{1}{2\pi i}\oint_{|\lambda|=R}
       \lambda^j\,\frac{\partial_\lambda h(b+\lambda d)}
                         {h(b+\lambda d)}\,d\lambda
\]
and the corresponding integrals for \(h^\sharp\) give the power sums of its interior roots counted with multiplicity. Their zeroth counts are locally constant and their higher values holomorphic in \(b\). Newton's identities give two monic polynomials in \(\lambda\) with holomorphic coefficients and precisely the respective interior roots. A root-free slice gives the constant polynomial \(1\). The resultant is holomorphic in \(b\) and its zero set on this real neighborhood is precisely \(P\), since all real-base common roots lie inside the disc. With a constant polynomial \(1\), the resultant is \(1\).

If the interior of \(P\) were nonempty, every point in the closure of its interior would itself be interior. Indeed its local resultant would vanish on an open set of real bases, hence identically on a connected real ball about that point by analyticity. Its interior would therefore be open and closed in \(\mathbb R^2\). This contradicts compactness. On a real zero patch \(M\) of \(h\), \(h^\sharp\) also vanishes. A point where the projection \(M\to d^\perp\) has rank two would put an open subset inside \(P\). Otherwise the constant vector \(d\) is tangent to \(M\) everywhere. The local flow of this tangent vector contains a nonempty straight segment in \(M\), and \(h\) would vanish identically on its complex \(d\)-line by the identity theorem. The negative half-line estimate excludes this. The first assertion follows.

### The angular orbit of one physical obstacle

For a smooth bounded sound-soft obstacle the outgoing Dirichlet problem gives a smooth two-angle far-field kernel, by smooth dependence of the plane boundary data on the incidence and the Green representation in the observation direction. The same representation, exterior solution continuity on smooth boundary data, and distributional differentiation or integration in the angle give the operator described in the statement. It maps distributions to smooth functions. If \(T_D(\delta_d+g)=0\) for \(g\in L^1(S^2)\), Rellich's lemma and exterior unique continuation make the scattered wave zero in the connected own exterior. The resulting entire incident \(h\) vanishes on the complete smooth Dirichlet boundary, contrary to the first assertion. This gives the stated range exclusion, since \(L^2(S^2)\subset L^1(S^2)\).

We recall the normalization and normality used below. On smooth angular inputs the incoming and outgoing coefficients of the incident Herglotz wave, with a common factor \(2\pi/(ik)\) and the antipodal argument on its incoming side, are \(-g(-\omega)\) and \(g(\omega)\). These follow by stationary phase on the sphere, including by applying the same expansion to the radial derivative. The Dirichlet Green flux of the total field on the full fluid exterior therefore gives
\[
              \|S_D g\|_2=\|g\|_2,\qquad
              S_D=I+\frac{ik}{8\pi^2}T_D .
\]
This extends by density. \(S_D\) is an isometry and is identity plus compact, hence onto by the Fredholm index zero. Unitarity implies \(T_D\) is normal. In particular \(\ker T_D=\ker T_D^*\), and \(\ker T_D^j=\ker T_D\) on \(L^2\) for \(j\ge1\). Moreover \(T_Dw\) is orthogonal to this kernel even when \(w\) is an angular distribution. Indeed the inner pairing against a kernel vector is obtained by testing \(w\) against the conjugate of the smooth function \(T_D^*\psi=0\).

In a putative linear relation among the orbit vectors, the coefficient of \(\delta_d\) vanishes because all positive powers are smooth. Select the least remaining positive index \(r\) with nonzero coefficient. Factoring \(T_D^r\) gives \(T_D^r w=0\) with \(w=a\delta_d+g\), \(a\ne0\), \(g\) smooth. If \(r=1\) this is the range contradiction above. If \(r>1\), \(T_Dw\) is a smooth member of \(\ker T_D^{r-1}=\ker T_D\), as well as of its orthogonal complement. Hence \(T_Dw=0\), with the same contradiction. This proves linear independence.

### The entire equality space for two physical obstacles is finite dimensional

Here is the difference-domain argument, to keep the comparison result independent of an archived label. For distinct \(A,B\), some material contains an open ball disjoint from the closure of the other. Otherwise both regular open materials would coincide, since a bounded one-sided smooth domain is the interior of its closure. Such a ball lies in \(G_j\setminus\overline{G_\infty}\) when \(j\) labels the other material. Each component \(V\) of this open difference is bounded since the common exterior includes everything outside a sufficiently large ball.

Write \(K=\ker_{\mathcal D'(S^2)}(T_A-T_B)\). For \(w\in K\) let \(u_j(w)\) be the physical total field for its entire distributional Herglotz incidence. Rellich gives equality of the two total fields on \(G_\infty\). The boundary of \(V\) is contained in \(\partial G_j\cup(\partial G_\infty\cap G_j)\). Indeed the boundary of any component of an open subset of Euclidean space is outside that open subset, and \(\partial\overline{G_\infty}\subset\partial G_\infty\). A point of \(\partial G_\infty\) lying in \(G_j\) is on the other wall: it is approached from common fluid and cannot itself lie in the open common fluid, whose small connected balls lie inside single components. Thus \(u_j(w)\) vanishes continuously on \(\partial V\), on its own wall by Dirichlet data and on the other part by carrying equality from \(G_\infty\). This uses no equality in a hidden bounded common component.

The restriction belongs to \(H_0^1(V)\) even for an irregular \(V\). It belongs to \(H^1(V)\) by physical smoothness up to the original smooth wall on bounded sets. For each real component \(v\) the truncations \((v-\epsilon)_+-(-v-\epsilon)_+\) are supported in compact subsets of \(V\), by continuous vanishing on the compact boundary. They converge in \(H^1(V)\) as \(\epsilon\downarrow0\), using the a.e. vanishing of the Sobolev gradient on \(\{v=0\}\). Interior mollification puts them in \(H_0^1(V)\). Testing the Helmholtz equation first on compactly supported smooth tests and then by density places the restriction in the Dirichlet eigenspace at \(k^2\). This eigenspace has finite dimension \(m\), by compactness of \(H_0^1(V)\hookrightarrow L^2(V)\), which follows by zero extension into a containing ball.

The map \(w\mapsto u_j(w)|_V\) is injective. A zero field on \(V\) vanishes throughout \(G_j\) by connectedness and unique continuation. The entire incident field would then be outgoing outside a large ball, hence zero by the whole-space uniqueness theorem (equivalently the real Green flux on a ball followed by Rellich). The angular distribution itself is zero, since the Fourier transform of its compact pushforward to the radius-\(k\) sphere is the zero function. We have proved \(\dim_\mathbb C K\le m\).

### Consequence at the prescribed incidence

At a coincidence \(\delta_d\in K\). Write \(w_j=T_A^j\delta_d\). The \(m+1\) independent vectors \(w_0,\ldots,w_m\) cannot all be in \(K\). The first departure has some index \(1\le j\le m\). Since \(T_Aw_{j-1}=T_Bw_{j-1}\), it gives
\[
   0\ne (T_A-T_B)w_j=(T_AT_B-T_BT_A)w_{j-1}.
\]
An operator commutator which is zero on \(L^2\) is zero on distributions here, since the two products have smooth kernels and smooth inputs are distributionally dense. This proves both assertions for two obstacles. The proof does not supply the missing commutation or invariance for a general matched pair.
