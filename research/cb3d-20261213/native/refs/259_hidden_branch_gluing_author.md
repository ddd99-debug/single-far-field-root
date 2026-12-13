# Hidden-chamber continuation and the physical conormal of a complete wall

Let \(A,B\) be original smooth three-dimensional CB materials, \(G_A,G_B\) their own connected exteriors, \(E\) the unbounded component of \(G_A\cap G_B\), \(k>0\), and \(p(x)=e^{ikd\cdot x}\). The angle and wave number are fixed. For true equal-data fields, Rellich and unique continuation give equality on \(E\). Three facts locate the additional information needed in a bounded component.

1. The fixed real-source Hankel kernels on the two walls cannot all be continued along a common source-cone-free complex path from \(E\) to any real hidden chamber. This holds for every geometry.
2. On the complete open exteriors one can prescribe **independently any Helmholtz solution in each hidden chamber** as the difference of two analytic fields with the same prescribed unit incident plane, the same outgoing field at infinity, and hence exactly the same full complex far field. The construction does not impose homogeneous Dirichlet traces. When the separating surfaces can be placed strictly in the materials, the individual fields can be analytic through their complete own walls and can have smooth single-layer representations there.
3. If the density in each such layer equals the outward conormal of its own total field, the possible nonzero trace is finite dimensional. Away from the interior Neumann spectrum this equality already enforces the complete physical Dirichlet condition. At resonance finitely many bounded trace measurements on any chosen nonempty wall patch suffice. A norm estimate gives both conclusions quantitatively.

## Real components of the complex source-cone complement

For compact real \(K\subset\mathbb R^3\), put \(Q_y(z)=(z-y)\cdot(z-y)\) with bilinear product, and \(D_K=\{z\in\mathbb C^3:Q_y(z)\ne0\text{ for all }y\in K\}\). For \(z=x+iv\) its real characteristic locus is
\[
 C(z)=\{y\in\mathbb R^3: |y-x|=|v|,\ (y-x)\cdot v=0\}.
\]
It is a circle when \(v\ne0\) and the singleton \(\{x\}\) when \(v=0\). It is compact and connected and depends continuously in Hausdorff distance on \(z\). For \(v\ne0\) choose a local orthonormal frame of \(v^\perp\). At \(v=0\) the radius tends to zero. If \(z\in D_K\), its entire \(C(z)\) belongs to one open component of \(\mathbb R^3\setminus K\). That component label is locally constant on \(D_K\) because the compact circle has positive distance from the complement of its real component.

Consequently the real trace of the connected component of \(D_K\) containing any real \(x\notin K\) is exactly the real component of \(x\) in \(\mathbb R^3\setminus K\). The converse inclusion uses paths in the real open component. Take \(K=\partial A\cup\partial B\). The unbounded and hidden joint fluids are different real complementary components, so no path as in part 1 exists. Even the connectedness of \(K\) at intersecting complete walls, which would make any returned root sign common to both layers, cannot produce this path.

There is also a holomorphic obstruction to a universal extension of all fixed kernel functions from such a component. At its first finite boundary point a path hits \(Q_y=0\) for some \(y\in K\), by compactness. The function \(1/Q_y\) genuinely has a pole there. On either continued physical sheet the Helmholtz point kernel \(e^{ik\sqrt{Q_y}}/(4\pi\sqrt{Q_y})\) has nonremovable leading singularity \(1/(4\pi\sqrt{Q_y})\). A particular integrated density can have a continuation across such a locus through cancellation or deformation of its source integration surface. That continuation uses information beyond simultaneous avoidance by the fixed real kernels. The pointwise square-root signs and the entire function obtained by reversing a complete wall were derived in the [physical root calculation](./physical-root-parity.md). The harmonicity-cell construction for isotropic cones goes back to [Aronszajn](https://www.numdam.org/item/AST_1973__2-3__5_0.pdf).

## Independent analytic jumps on arbitrary open exteriors

Let \(V\) be any smooth solution of \(L V=(\Delta+k^2)V=0\) on \(G_A\cap G_B\) that is zero on \(E\). On each other open connected component it may be any solution, chosen independently, without a bound across its boundary. There exist analytic solutions \(U_A^*,U_B^*\) on the full \(G_A,G_B\) with
\[
             U_A^*-U_B^*=V\quad\hbox{on }G_A\cap G_B,
             \qquad U_j^*=p+s_j,\quad s_j\ \hbox{outgoing}.
                                                                    \tag{1}
\]
They have a shared field at infinity. This statement concerns actual homogeneous Helmholtz solutions on the indicated open sets. Their boundary behavior in this general construction is unrestricted.

Set \(Y=G_A\cup G_B=\mathbb R^3\setminus(\bar A\cap\bar B)\), a connected noncompact open manifold. Choose a smooth partition of unity \(\chi_A+\chi_B=1\) on \(Y\) subordinate to the two open sets. On \(G_A\) use \(v_A=\chi_B V\), extended by zero off the overlap. On \(G_B\) use \(v_B=-\chi_A V\), with the corresponding extension. Both are smooth on their whole respective domains since each partition function has support closed in \(Y\) and contained in its indexed open set. Their difference on the overlap is \(V\), so \(L v_A,L v_B\) define a single smooth \(f\) on \(Y\).

By Malgrange's global elliptic solvability theorem there is a smooth \(w\) on \(Y\) with \(Lw=f\). Its hypotheses apply because \(Y\) is connected and noncompact and \(L\) is scalar elliptic with analytic coefficients and formally equal to its transpose, hence the transpose has unique continuation. Thus \(v_A-w,v_B-w\) solve \(L=0\) on the full exteriors and have the required difference. Their common far exterior value \(v\) may initially have any growth. Choose a smooth radial cutoff which is one outside a large ball and zero on a smaller ball enclosing both solids. Its product with \(v\), extended by zero in the smaller ball, is a smooth function \(b\) on \(\mathbb R^3\) with \(Lb\) compactly supported. With \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\), put \(s=-\Phi_k*(Lb)\). Then \(Ls=Lb\), \(s\) is outgoing, and \(b-s\) is an entire homogeneous solution. Subtract this last solution from both preliminary fields and add \(p\) to both. At infinity they are precisely \(p+s\). This proves (1), including for infinitely many components, since \(V\) was defined on an open union. A nonzero specified jump forces a nonzero shared far field by Rellich on each connected own exterior. [Malgrange, Chapter III, Theorem 5](https://aif.centre-mersenne.org/item/10.5802/aif.65.pdf)

For comparison, the ordinary Mayer–Vietoris sequence of the open cover \(Y=G_A\cup G_B\) embeds \(H^0(G_A\cap G_B;\mathbb R)\) modulo the globally constant vectors into \(H^1(Y;\mathbb R)\). Both sets in the cover are connected, so their difference of degree-zero restrictions consists exactly of constants. In particular if \(m\) different hidden components exist then \(\dim H^1(Y;\mathbb R)\ge m\). Analytic uniqueness along paths entirely in each individual own fluid is consistent with the independent choices in (1).

## Smooth true-wall layer supports and finite observations

There is a stronger construction if finitely many pockets admit disjoint smooth bounded enclosing regions \(O_i\), each containing its specified pocket, whose whole boundary \(S_i\) is compactly contained in \(A\cup B\) and whose interior misses \(E\). Other pockets in the same \(O_i\) receive the same assigned entire field there. Take arbitrary entire Helmholtz fields \(V_i\). With normal out of \(O_i\), the ordinary Green formula with sources on \(S_i\) gives
\[
   G_i(x)=\int_{S_i}
    \{\Phi_k(x-y)\partial_\nu V_i(y)-V_i(y)\partial_{\nu_y}\Phi_k(x-y)\}\,dS_y
    =\mathbf1_{O_i}(x)V_i(x)\qquad (x\notin S_i).
\]
Split each integrand by a smooth partition of unity on the compact \(S_i\) with its two supports strictly inside \(A,B\), respectively. Let \(s_A\) be the sum of the \(A\) integrals and \(s_B\) the negative sum of the \(B\) integrals. Both are outgoing fields analytic across their own complete physical walls since their corresponding supports lie strictly inside their materials. Their difference on the open joint fluid is the assigned sum of pocket jumps. The [quadratic-shear geometry](./resume-hidden-aperture-02.md) supplies an explicit enclosing surface by rounding its two joined disks inside the overlap belt, with clearance to the pocket and the unbounded common fluid.

At \(k^2\) outside the interior Dirichlet spectrum of each fixed body these branches have representations \(U_j^*=p-S_{\partial j}\sigma_j\) on their own exterior with \(\sigma_j\) a smooth density on the **actual complete wall** of \(j\). In fact solve the homogeneous interior Dirichlet problem with the smooth trace of the trial total. Glue this interior solution continuously to the trial exterior total. The only distributional Helmholtz source is the jump of the outward normal derivatives, supported on the actual wall. The single-layer representation follows by whole-space outgoing uniqueness after subtraction of \(p\). This step gives the locations and smoothness of the sources. Their equality to the exterior conormals is examined below.

For completeness assume \(A\cap B\) contains an open ball \(D\) with closure in both materials. Then these trial fields can satisfy any finite set of zero wall-jet tests and their common FF4 can approach any given physical FF4 in any prescribed finite \(C^r(S^2)\) norm, with the single-plane optical identity exact. For a point belonging to both walls require the prescribed jumps to have zero jets there to the requested order. One can always choose nonzero entire \(V_i\) satisfying these finitely many homogeneous constraints, by taking sufficiently many linearly independent plane waves. The preceding partition keeps \(S_i\) away from such a joint-wall point.

Add to both branches arbitrary finite complex linear combinations of point sources \(\Phi_k(x-y)\) with \(y\in D\). This does not change the jumps. Their joint values consisting of the FF4 and the finite full compatible Helmholtz jets at distinct wall test points \(x_j\) are dense in \(C^r(S^2;\mathbb C)\times\prod_j J_j\), where \(J_j\) is the finite jet space of regular homogeneous Helmholtz germs. Indeed an annihilating complex-linear functional is an angular distribution \(\Lambda\) and linear jet operators \(P_j\). The function
\[
   \langle\Lambda,e^{-ik\theta\cdot y}\rangle+
                 \sum_j P_j(\partial_x)\Phi_k(x_j-y)
\]
vanishes in \(D\) and hence in the connected complement of the finite test points. The first term is an entire Helmholtz solution. Its equality to an outgoing solution outside a ball implies it is zero, by the whole-space flux identity and Rellich. Injectivity of Fourier transformation on distributions supported on the frequency sphere gives \(\Lambda=0\). The remaining multipole sum, viewed as a distribution in \(y\), is supported on the \(x_j\). Test its Helmholtz image against a cutoff of an arbitrary regular solution germ at a single \(x_j\), equal to that germ near the chosen point and zero near all other points. Moving \(L\) onto the test gives zero since the sum is supported on the points. Moving it onto the kernels gives, up to a common sign, the action of \(P_j\) on the germ. Therefore each \(P_j\) vanishes on \(J_j\). Hahn–Banach gives density. Jet evaluation is surjective because its target is finite dimensional. A fixed right inverse in a finite span of controls corrects all jet errors while preserving far-field convergence.

Thus one can set the specified trial total jets exactly to zero and approximate a physical target \(F_*\). To impose \(\Im F(d)=k\|F\|_2^2/(16\pi^2)\) exactly, the derivative of this real scalar constraint at \(F_*\) is nonzero on some zero-jet common-source variation \(H\). Indeed a smooth bump of value \(i\) at \(d\) and small \(L^2\) norm gives nonzero derivative, and use the density with zero jets just proved. For each sufficiently accurate approximation \(F_n\), a real scalar \(t_n\to0\) solves the constraint at \(F_n+t_nH\) by the scalar implicit function theorem. This retains all wall jets and jumps and the target accuracy. Each new field still has smooth complete-wall layer sources at the stated nonresonant Dirichlet frequencies.

## Full physical conormal criterion on either wall

Let \(D\) be any fixed smooth original body and let
\[
     U^*(x)=p(x)-S_{\partial D}\sigma(x),\quad
     q^*=\partial_\nu^+U^*,\quad f=U^*|_{\partial D},
     \quad r=q^*-\sigma ,
\]
where \(\sigma\) is smooth and \(\nu\) points from material to fluid. Use the continuous trace of this same single layer on the two sides. The jump formula \(\partial_\nu^+S\sigma-\partial_\nu^-S\sigma=-\sigma\) gives the exact identity \(r=\partial_\nu^-U^*\). In particular \(r=0\) precisely when the interior restriction of \(U^*\) belongs to the interior Neumann eigenspace \(N_D(k)\) of \(-\Delta\) at \(k^2\), including its zero vector. Thus \(f=0\) automatically if \(N_D(k)=0\). At resonance, fix a smooth nonnegative cutoff \(\chi\) supported in any nonempty chosen open wall patch and positive on a smaller open set. For a basis \(\psi_1,\ldots,\psi_m\) of \(N_D(k)\), write \(\tau_i=\operatorname{Tr}\psi_i\) and \(\ell_i(f)=\int_{\partial D}\chi f\bar\tau_i\,dS\). The Gram matrix \(\int\chi\tau_j\bar\tau_i\) is invertible. A zero quadratic form would give an interior Neumann eigenfunction with both Cauchy data zero on an open patch and hence the zero eigenfunction. It follows that \(r=0\) and these \(m\) zero moments suffice for \(U^*\) to be the exact original sound-soft field. This criterion uses one wall at a time and does not depend on the connectivity of a pair's common fluid.

In fact for some constant depending only on \(D,k,\chi\) and the chosen basis,
\[
 \|f\|_{H^{1/2}(\partial D)}
  +\|F^*-F_D^{\,p}\|_{L^2(S^2)}
 \ \le C\left(\|r\|_{H^{-1/2}(\partial D)}
                       +\sum_{i=1}^m|\ell_i(f)|\right).                  \tag{2}
\]
On \(H^1(D)\) the weak form of \(-\Delta-k^2\) with natural Neumann boundary is Fredholm, as a coercive shifted form plus a compact volume term. Its value on the interior restriction of \(U^*\) is exactly the boundary functional with data \(r\). The bounded inverse on the complement of its finite-dimensional kernel yields an \(e\in N_D(k)\) with \(\|U^*|_D-e\|_{H^1(D)}\le C\|r\|_{H^{-1/2}}\). The trace theorem bounds \(f-\operatorname{Tr}e\), and the invertible local Gram matrix bounds the coefficients of \(e\) by the right side of (2). This controls \(\|f\|_{H^{1/2}}\). The exterior difference from the true Dirichlet solution is outgoing with trace \(f\), so boundedness of the exterior Dirichlet solution and far-field maps proves the second bound. The same argument controls the exterior difference in \(C^s\) on every fixed compact subset of the own fluid.

For fixed \(A,B\), the infimum of the sum of the two right-side defects in (2) over all pairs of smooth single-layer densities with exactly equal trial far fields is zero **if and only if** the actual original far fields are equal. In one direction apply (2) and the triangle inequality. In the other direction take the two true conormals, which give zero defects and the equal data. At any hidden-fluid compact set, a sequence with vanishing defects converges there to the respective true fields, so its trial jump must converge to their actual difference. For the [explicit separated crossing bodies](./resume-hidden-meridian-03.md), the strict positive true far-field discrepancy forces a strictly positive combined defect for every pair of common-pattern trial sources, including the finite-jet constructions above.

The open-exterior construction disproves universal continuation from the PDE, one prescribed incident plane, and agreement in the unbounded common fluid alone. The conormal criterion retains the full physical constraints of the original problem. It does not decide if both exact conormals can give a nonzero hidden difference. Original CB OPEN and NOT_LEAN_FORMALIZED. This note has status AUDIT_FINDING_ONLY.
