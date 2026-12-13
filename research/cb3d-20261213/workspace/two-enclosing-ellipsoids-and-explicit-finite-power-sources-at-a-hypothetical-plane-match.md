# Finite-power monopole probes on enclosing surfaces at a single-plane collision

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p=e^{ikd\cdot x}\). Let \(A\ne B\) be original smooth connected CB sound-soft solids with complete connected smooth walls and connected own exteriors. Suppose their full complex far fields for this one prescribed plane agree. Fix a nonempty bounded comparison chamber as in the attached fixed-pair argument and write \(m\) for its complex Dirichlet multiplicity at \(k^2\).

For any smooth enclosing surface \(\Sigma=\partial C\) under consideration, \(\bar A\cup\bar B\Subset C\). The genuine free-space near-field operator \(N_\Sigma\) on \(L^2(\Sigma,dS)\) has kernel \(G_B^s(x,y)-G_A^s(x,y)\), with an outgoing monopole at \(y\in\Sigma\) and its scattered value observed at \(x\in\Sigma\). Sources and receivers use the **same** surface and same physical positions. Let \(\sigma_C\) be the material-outward normal derivative of the true total for incidence \(p\) on the solid comparison body \(C\) itself; it is a smooth ordinary monopole density on \(\Sigma\).

1. One has \(N_\Sigma\sigma_C=0\) on every enclosing original surface. Among **all enclosing spheres of arbitrary centers and radii**, at most \(m-1\) have \(N_\Sigma\overline{\sigma_C}=0\) as well. On every other enclosing sphere these two explicit smooth finite-power inputs give opposite exact outcomes: one matches and the other separates. In particular the two Hilbert kernels \(\ker N_\Sigma,\ker N_\Sigma^*\) are incomparable on such a sphere. The count is global, not per center.
2. Among **all distinct enclosing ellipsoids**, including arbitrary centers, orientations and semiaxes, at most one can fail the following test. There is a smooth ordinary density \(\sigma\) on its entire wall such that
\[
                 N_\Sigma\sigma=0,\qquad
                 N_\Sigma\bar\sigma\ne0 .
\]
The source is obtainable by synthesizing an angular incident law consisting of at most the two atoms at \(\pm d\) and a smooth density. Its conjugate exchanges the roles of \(N_\Sigma,N_\Sigma^*\). On every ellipsoid passing this test the two Hilbert kernels and the two actual ranges are incomparable. For any positive-area input and observation apertures there are also restricted incident density sequences giving vanishing response in one channel and convergence to a nonzero pattern in the other. On any common positive-area aperture the numerical range of the near-field difference contains an open disk centered at zero. The exact input in part 2 is a whole-surface density; the aperture sequences need not have bounded power.
3. More generally, two distinct smooth enclosing surfaces cannot both fail the whole-surface test if their own sound-soft obstacles distinguish every incident law \(\delta_d+g\,dS\) with smooth \(g\). This is the property of the auxiliary obstacles needed for the all-ellipsoid assertion. Accordingly if two distinct enclosing ellipsoids have even one-sided kernel inclusion for their physical near-field differences, the original candidates cannot be distinct with a common prescribed-plane column.

The near-field experiments here are consequences for the two candidate forward problems. The matching hypothesis concerns just the original plane. No agreement of the candidates' near fields for point sources is included as input.

## Proof

**Monopole synthesis and conjugation on a physical surface.** Let \(F_D\) be the physical FF4 operator and \(S_D=I+i\beta F_D\), \(\beta=k/(8\pi^2)\). For an angular law \(\mu\) write \(H\mu=\int e^{ik\omega\cdot x}\,d\mu(\omega)\), \(R\mu(\omega)=\overline{\mu(-\omega)}\) with the pushforward convention on measures. For any enclosing \(C\) set
\[
                  \sigma_C[\mu]=\partial_{\nu_C}U_C[\mu].
\]
Green's formula shows that the outgoing single layer with this density is exactly \(H\mu\) inside \(C\), and is minus the physical scattered field of \(C\) on its exterior. Indeed the piecewise function \(H\mu\) inside and \(-s_C[\mu]\) outside has equal Dirichlet traces, with interior-minus-exterior normal derivative \(\partial_\nu(H\mu+s_C[\mu])\). The single-layer jump and outgoing uniqueness give the claim, including interior resonances. With clearance from \(A,B\), this layer is the prescribed Herglotz incident on a neighborhood of both candidate walls. Its sources on \(\Sigma\) are ordinary smooth densities. Thus
\[
              N_\Sigma\sigma_C[\mu]=0
                 \quad\Longleftrightarrow\quad (F_B-F_A)\mu=0 .        \tag{1}
\]
For the reverse direction the outgoing difference of the two scattered fields has zero trace on \(\Sigma\); exterior Dirichlet uniqueness gives zero far field. In the forward direction a zero far difference makes the field zero on the unbounded common exterior, including \(\Sigma\).

Time reversal of a real hard scattering problem gives
\[
        \overline{U_C[\mu]}=U_C[R S_C\mu],\qquad
        \overline{\sigma_C[\mu]}=\sigma_C[J_C\mu],\quad J_C=R S_C .
 \tag{2}
\]
For example conjugation exchanges the incoming and outgoing spherical coefficients and conjugates their antipodal directions. This first proves (2) for smooth incident measures, and then for distributions by the smooth-kernel identities (or approximating the angular laws on compact spatial sets). In more detail the scattered conjugate is incoming. Subtracting its entire Herglotz wave with matching incoming coefficient leaves an outgoing correction. The new incident law is \(R\mu+R(i\beta F_C\mu)=R S_C\mu\). The zero real wall trace and exterior uniqueness identify the physical total. The map is an antilinear involution by \(R S_C R=S_C^*\) and unitarity. Acoustic near-field reciprocity follows from the bilinear Green identity for the two point-source totals, integrating outside the wall and removing their poles. In particular \(G_C^s(x,y)=G_C^s(y,x)\); hence \(N_\Sigma^*=\mathcal C N_\Sigma\mathcal C\) for plain complex conjugation \(\mathcal C\) of surface densities.

Let \(\mathcal W=\mathbb C\delta_d+\mathbb C\delta_{-d}+C^\infty(S^2)dS\) and \(L=\ker(F_B-F_A)|_\mathcal W\). The attached fixed-pair proof bounds its dimension by \(m\), including hidden components. It contains \(\delta_d\), and every \(J_C\) preserves \(\mathcal W\). In particular (1) at \(\delta_d\) proves the first assertion for any \(C\).

**All balls, for the specified source.** We require linear independence of the one prescribed plane's columns for any finite collection of distinct balls. For a ball at the origin of radius \(a\), the scattered field has zonal partial waves with outgoing radial factor \(h_l^{(1)}(kr)\) and wall coefficient proportional to
\[
                 -(2l+1)i^l\,j_l(ka)/h_l^{(1)}(ka).
\]
The common outgoing coefficient of \(h_l^{(1)}\) at infinity for a fixed \(l\) is nonzero. For fixed \(x>0\),
\[
 j_l(x)=\frac{x^l}{(2l+1)!!}(1+O(1/l)),\qquad
 h_l^{(1)}(x)=-i\,\frac{(2l-1)!!}{x^{l+1}}(1+O(1/l)).
\]
Consequently for two radii \(0<a<b\) the ratio of their degree-\(l\) wall coefficients is \((a/b)^{2l+1}(1+O(1/l))\) as \(l\to\infty\). A linear combination of balls centered at the same point cannot have zero far field unless the coefficient of its largest radius vanishes, and then the same argument removes the rest. The fixed translation of a common center multiplies all these patterns by the same nonvanishing phase; it does not change the conclusion.

Each individual outgoing field has a free Helmholtz continuation to all real space except its center. Indeed on any compact radial annulus bounded away from zero the displayed ratios times \(h_l^{(1)}(kr)\) are bounded by a factorially summable series, also after any fixed derivatives. Now suppose the total combination from several centers has zero far field. Rellich and continuation in the complement of the finitely many centers give zero there. At each center the combined contribution of all balls at that center consequently agrees on a punctured ball with a smooth Helmholtz field from the other centers. Its singularity is removable. This group of contributions is now entire and outgoing, so has zero far field, impossible by the concentric independence unless all its coefficients vanish. This proves independence for the whole collection.

For each ball satisfying \(N_\Sigma\bar\sigma_C=0\), (1) and (2) put
\[
        J_C\delta_d=\delta_{-d}-i\beta\,R(F_C\delta_d)\,dS \quad\text{in } L
\]
where \(R\) on the smooth pattern includes conjugation. These measures are linearly independent over any finite selection of distinct balls by the just-proved independence of their smooth parts, also after the antilinear map \(R\). Together with \(\delta_d\) they are independent since their singular support is at \(-d\), and that of \(\delta_d\) at \(d\). The dimension bound gives at most \(m-1\). Where (1) separates \(\bar\sigma_C\), reciprocity separates \(N_\Sigma^*\sigma_C\) exactly. Taking the conjugate density reverses the two outcomes.

**Two arbitrary enclosing probes.** Call an enclosing surface exceptional in this paragraph if \(J_C L\subset L\). If it is not exceptional, take \(h\in L\) with \(J_Ch\notin L\); (1) and (2) give the required exact pair of finite-power densities. If two surfaces with solids \(C_1,C_2\) are exceptional, their involutions send \(L\) onto \(L\). The unitary
\[
                        V=J_{C_1}J_{C_2}=S_{C_1}^*S_{C_2}
\]
preserves this finite-dimensional space containing \(\delta_d\). The operator \(K=V-I\) is compact normal with smooth kernel. The vector \(K\delta_d\) is smooth and belongs to a finite cyclic space for \(K\), since all \(V^j\delta_d\) lie in \(L\). It is orthogonal to \(\ker K^*\), by pairing that distribution with \(K^*v=0\). If nonzero, the compact normal spectral theorem puts it in finitely many nonzero-eigenvalue spaces of \(K\), all smooth. Dividing those components by their eigenvalues gives a smooth density \(g\) with \(Kg=K\delta_d\). If zero take \(g=0\). Thus \(S_{C_1}(\delta_d-g)=S_{C_2}(\delta_d-g)\). If the two probe obstacles distinguish every such one-atom-plus-smooth incidence, this is impossible. This proves part 3 for a pair of probes and, using the attached full result that distinct ellipsoids distinguish all measures with a singular angular component, proves the at-most-one assertion in part 2. It needs no commutation or common center for the auxiliary bodies. A one-sided Hilbert kernel inclusion on one surface implies equality of its two kernels by reciprocity. In view of (1)–(2) it in particular implies \(J_C L\subset L\).

If \(\ker N_\Sigma,\ker N_\Sigma^*\) are incomparable with witnesses as above, the two actual ranges are incomparable as well: an inclusion implies the reverse inclusion of orthogonal kernels. For input restrictions to any positive-area patch, apply the adjoint annihilator to the pair \((N_\Sigma,N_\Sigma^*)\). The adjoint outputs are analytic on the enclosing analytic surface, so their sum vanishing almost everywhere on the patch implies global vanishing. As a result the exact witness output pairs on the full surface lie in the closure of the restricted pairs. The same nonzero analytic outputs remain nonzero on arbitrary positive-area observation apertures.

For a Hermitian part \(H=\operatorname{Re}(e^{i\alpha}N_\Sigma)\) the two test vectors \(\sigma,H\sigma\) give an indefinite form on the full surface: \(N_\Sigma\sigma=0,\ N_\Sigma^*\sigma\ne0\), so its first diagonal value is zero and its mixed value is \(\|H\sigma\|^2>0\). The kernel of \(N_\Sigma\) is jointly real analytic, including on the diagonal since the free-space point-source singularity cancels from the scattered difference. This follows also by the analytic dependence of the incident source trace on its point on the enclosing surface, bounded exterior Dirichlet solution operators, and the outgoing formula at positive distance. On an ellipsoid the affine angular parametrization of the sphere, with the positive analytic square root of its surface Jacobian for the \(L^2\) change of variables, yields a uniformly analytic kernel on the sphere. For such a selfadjoint kernel \(\operatorname{Ran}|H|^{1/2}\) consists of real-analytic functions. Briefly its outputs have spherical harmonic coefficients \(O(e^{-cl})\) uniformly on the unit input ball, by Cauchy estimates on a fixed complex tube and integrating by parts with the spherical Laplacian. The same holds for \(|H|=H\operatorname{sgn}H\), giving half the exponential rate for \(|H|^{1/2}\) by the identity \(\||H|^{1/2}Y_{lm}\|^2=\langle Y_{lm},|H|Y_{lm}\rangle\). The convergent continued spherical harmonic series is analytic on a smaller tube. Hence \(|H|^{1/2}L^2(I)\) is dense in the feature range closure for every positive-area \(I\), by annihilation and analytic continuation. Both strict global signs occur on \(I\). This holds for each phase, and convexity of the numerical range gives zero in its interior.

## Relation to the original problem

The sources used in the comparison are ordinary monopoles distributed on a genuine exterior measurement surface. The known free plane inside that surface, and conjugation of its physical surface density, give exact tests on the original candidates without imposing wall symmetries. The extra source responses need not be known from the originally measured column. The result requires them to differ in the stated configurations if a distinct original matching pair exists.
