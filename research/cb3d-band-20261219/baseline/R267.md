# Angular concentration at a true single plane: fixed pairs and the cost of changing the obstacles

## Statement

Use the original free-space three-dimensional Dirichlet obstacles with connected full walls and own exteriors. For a finite complex Borel measure \(\alpha\) on \(S^2\), write \(H_k\alpha(x)=\int e^{ik e\cdot x}\,d\alpha(e)\). It is an auxiliary illumination. The original coefficient-one plane is exactly \(\alpha=\delta_d\). All far fields below are the actual complete complex outgoing patterns; a finite spherical projection is explicitly indicated when used.

1. Fix any distinct pair \(A,B\) and any compact positive frequency band \(I\). There is \(\rho(A,B,I)>0\) such that a nonzero finite-measure illumination supported in any spherical cap of radius \(\rho\), giving identical far fields at any \(k\in I\), is necessarily a single point mass at an actual matching plane for that frequency. In particular, a nonzero integrable angular density supported in such a cap cannot give equality. The atoms allowed by this result are exactly the unresolved single-plane collisions for this fixed pair. No positivity or norm bound on the complex measure is imposed.

2. Fix two distinct concentric balls with positive radii, a nonempty bounded open calibration ball \(V\) anywhere in space, and a compact positive band \(I\). For each nonnegative integer \(m\) there are a finite harmonic degree \(L_m\), constant \(C_m\), and a smooth wall neighborhood of the fixed ordered pair such that the following holds. Take any pair \(A',B'\) in this neighborhood, any \(k\in I\), any center \(d\in S^2\), and any finite complex measure supported in the cap of radius \(0<\rho\le1/4\) about \(d\). If \(D_{A',B'}(k)\alpha\) denotes the difference of its two actual far fields, then
\[
 \|H_k\alpha\|_{L^2(V)}
 \le C_m\left(\|\Pi_{\le L_m}D_{A',B'}(k)\alpha\|_{L^2(S^2)}
                       +\rho^{m+1}\|\alpha\|_{\rm TV}\right).             \tag{1}
\]
In particular if the shapes tend smoothly to those balls, \(\rho_j\to0\), the full measured difference vanishes, and their nonzero local illumination is normalized by its \(L^2(V)\) norm, then for **every** finite \(M\ge0\),
\[
      \rho_j^M\,\frac{\|\alpha_j\|_{\rm TV}}{\|H_{k_j}\alpha_j\|_{L^2(V)}}
          \longrightarrow+\infty .                                     \tag{2}
\]
This applies to a unit atom plus any signed or complex corrections in the same shrinking cap, including corrections whose total mass cancels most of the atom. Merely reducing the angular support of a mixed nested-wall illumination near a two-sphere seed cannot provide a locally nonvanishing, polynomially bounded approximation to the original prescribed plane with equal data.

More generally (1) with its order \(m\) holds near any one fixed smooth ordered pair for which no nonzero angular distribution of order at most \(m\) supported at a single \(d\) has matching far fields anywhere on \(I\times S^2\). The proof only uses this finite-dimensional test at the limiting pair. None of these statements decides whether an arbitrary fixed pair can match the pure plane.

## Proof

**Fixed geometry, without angular norm bounds.** Fix a nonempty comparison chamber \(Q\) of one side of the pair. It exists as in Schiffer's comparison argument: the unbounded common exterior misses an open material portion in the own fluid of the other object, unless the two materials are equal. At any matched incident law its true total field on the chosen side restricts to a Dirichlet eigenfunction at \(k^2\) on \(Q\). Zero boundary values follow at the own wall and at the unbounded common exterior by Rellich; compact level truncations give \(H^1_0(Q)\) for each quadrature. This restriction map is complex linear and injective on the space of all matching finite measures. A zero restriction would give zero total field in the connected own exterior by unique continuation. Then the entire \(H_k\alpha\) would be an outgoing field outside a ball, so would vanish identically by the entire outgoing uniqueness theorem. Its Fourier transform as a tempered distribution is, up to a nonzero normalization, the pushforward of \(\alpha\) to \(|\xi|=k\); hence \(\alpha=0\).

Only finitely many frequencies of \(I\) are possible since the bounded open \(Q\) has compact Dirichlet resolvent. At each such frequency the vector space \(E\) of matching finite measures has dimension at most the corresponding finite eigenvalue multiplicity. We use a finite-dimensional support observation. If the conclusion failed, some nonzero non-singleton measures in \(E\) would have supports in caps of radii tending to zero. Their centers tend along a subsequence to \(d_*\), so the supports are eventually contained in every fixed neighborhood of \(d_*\). The descending linear subspaces
\[
        E_n=\{\alpha\in E:\operatorname{supp}\alpha\subset
                                \overline{B}_{S^2}(d_*,1/n)\}
\]
stabilize by finite dimension. Their intersection is contained in the one-dimensional span of \(\delta_{d_*}\). For the stabilizing \(n\) all sufficiently late measures thus have singleton support, a contradiction. Finitely many frequencies give one \(\rho\). The argument applies even to nonsmooth comparison chambers with arbitrary hidden fluid.

**Directional jets at two true balls.** At any fixed \(d,k\), the finite-dimensional space \(J_d^m\) of complex distributions supported at \(d\) of order at most \(m\) is spanned by derivatives up to order \(m\) of that point mass in a two-dimensional local chart. Their incident fields are entire true Helmholtz fields. The difference of the far-field operators of two concentric balls is diagonal in spherical harmonics when the origin is their common center. The radial coefficient for degree \(l\) is a nonzero normalizing factor times the difference of the Dirichlet scattering ratios \(j_l(ka)/h_l^{(1)}(ka)\), \(j_l(kb)/h_l^{(1)}(kb)\) for \(0<a<b\). Equality of ratios is the vanishing real endpoint determinant for \(j_l,y_l\) (outgoing Hankel denominators have no positive real zeros). It would give a nonzero degree-\(l\) radial solution in \(a<r<b\) zero at both endpoints, hence
\[
 k^2\int_a^b r^2|R|^2
    =\int_a^b\left(r^2|R'|^2+l(l+1)|R|^2\right).
\]
Therefore the difference coefficient cannot vanish for \(l(l+1)> b^2\max(I)^2\). The formula on every fixed degree holds on distributions as well by differentiating the smooth plane kernels, or by testing against each observation harmonic. If such a point jet gave matching far fields, it would have no harmonics above a fixed degree, so would be a smooth finite harmonic sum. No nonzero smooth density is supported at one point. Translation of the common center multiplies the incoming distribution by a nonvanishing smooth phase and multiplies outgoing observations by another such phase; injectivity on jets therefore persists for balls with any common center.

**Uniform finite measurements.** Equip each jet fiber with any continuous rotation-invariant norm, for example the Euclidean norm of coefficients of covariant angular derivative evaluations with symmetric Taylor tensors in tangent frames, using geodesic normal coordinates. The unit sphere bundle of jets over the compact \(I\times S^2\) is compact. For a fixed smooth pair, the map from this bundle to the full far-field difference is continuous. This follows from smooth dependence of the incident plane and all its direction derivatives as boundary data of the fixed outgoing problem. If all fiber maps are injective, every unit jet has some nonzero observation harmonic. The open sets where the projection through degree \(L\) is nonzero increase with \(L\); by compactness some finite \(L_m\) works everywhere. The norm of that projection then has strictly positive minimum on the bundle. The bound persists uniformly in a sufficiently small smooth wall neighborhood of the pair. Indeed the exterior solutions for the finitely many bounded orders of angular derivatives depend continuously in \(L^2(S^2)\) on smooth normal graphs, \(k\), and the tangent frame. This follows from the smooth compact-boundary combined-field equation by pullback, local uniform invertibility and the smooth far-field kernel; the derivatives in direction act solely on the known incident data. This also proves the analogous estimate for general fixed pairs in the statement.

**Taylor expansion in a cap.** In a normal chart about \(d\), form the jet \(\beta\in J_d^m\) whose evaluations on test functions are their order-\(m\) Taylor polynomials at \(d\) integrated against \(\alpha\) in those chart coordinates. Rotating the tangent frame gives equivalent norms and uniform constants. Taylor's theorem for \(e\mapsto e^{ik e\cdot x}\), with its order-\((m+1)\) derivatives uniformly bounded for \(x\in V,\ k\in I\), gives
\[
       \|H_k(\alpha-\beta)\|_{L^2(V)}
                         \le C\rho^{m+1}\|\alpha\|_{\rm TV}.
\]
Taylor's theorem for the \(L^2(S^2)\)-valued plane far-field difference gives the same bound for \(\|\Pi_{\le L_m}D_{A',B'}(k)(\alpha-\beta)\|_2\), uniformly near the fixed pair. Bounds on that next directional derivative follow from the same boundary equations. The preceding uniform jet estimate bounds \(\|\beta\|_{J_d^m}\) by a constant times \(\|\Pi_{\le L_m}D_{A',B'}(k)\beta\|_2\). Also \(\|H_k\beta\|_{L^2(V)}\le C\|\beta\|_{J_d^m}\) uniformly. Combining these inequalities gives (1).

For each fixed \(M\), take integer \(m\) with \(m+1>M\). The smoothly converging shapes eventually lie in its neighborhood. If the measured differences vanish, (1) gives \(\rho_j^M\|\alpha_j\|_{\rm TV}/\|H_{k_j}\alpha_j\|_{L^2(V)}\ge C_m^{-1}\rho_j^{M-m-1}\to\infty\). A nonzero measure cannot have zero local norm on any open ball, by analytic continuation and Fourier injectivity as above. All incident directions other than the stated single plane enter only the auxiliary concentration test.
