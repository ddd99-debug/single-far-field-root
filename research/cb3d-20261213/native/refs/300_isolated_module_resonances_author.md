# Energy concentration and isolated-module scattering resonances in an exact single-plane reconnection

## Statement

Use the original three-dimensional sound-soft CB assumptions, including connected material, connected full smooth embedded wall, connected own exterior and arbitrary topology. For each \(j\) take distinct obstacles \(C_{1j},C_{2j}\) in one fixed housing ball with identical complete complex far fields for the coefficient-one plane at \(k_j\to k>0,\ d_j\to d\). Write \(E_j\) for their unbounded common fluid and \(W_{ij}=G_{ij}\setminus\bar E_j\). Fix finitely many disjoint compact sets \(H_a\) with connected joint exterior \(V=\mathbb R^3\setminus\bigcup_a H_a\), and disjoint bounded open balls \(O_a\) with \(H_a\Subset O_a\). Suppose
\[
 |L\cap(W_{1j}\cup W_{2j})|\to0\quad(L\Subset V),\qquad
 L_*\cap(\bar C_{1j}\cup\bar C_{2j})\ne\varnothing
              \quad\text{for some fixed compact }L_*\Subset V\text{ and every }j.  \tag{1}
\]
The second condition in particular holds, after extraction if necessary, whenever one connected material visits two separate \(H_a\). For the first condition it suffices that on every compact subset of \(V\) the total surface area of the two physical walls tends to zero. There is no smallness or convergence assumption whatsoever on the obstacles or fields in the \(H_a\), nor an upper bound on capacities in \(V\).

1. The sum of the true squared spatial \(L^2\) norms inside a ball enclosing the housing with clearance tends to infinity. Divide both fields by the square root of that sum. Each subsequence has a further subsequence along which both zero extensions converge strongly in \(L^2\) in the ball and strongly in \(H^1_{\rm loc}(V)\) to zero on \(V\); the limit mass inside \(\bigcup H_a\) is one. More precisely the \(L^2\) limits on the whole ball are supported on \(\bigcup H_a\). On some side \(i\) and module \(a\) this gives compactly supported Dirichlet quasimodes of nonvanishing norm and residual tending to zero at \(k_j^2\) in the true fluid, cut off inside \(O_a\).

2. Physically **isolate** each module by retaining just the compact hard set \(K_{iaj}=\bar C_{ij}\cap\overline{O_a}\) in otherwise empty space. Use its ordinary variational exterior Dirichlet resolvent, including any nonsmooth cut edge. Its complement is connected. Along every sequence as above,
\[
 \min_{i,a}\operatorname{dist}\bigl(k_j,\operatorname{Res}(K_{iaj})\bigr)\longrightarrow0.       \tag{2}
\]
Here \(\operatorname{Res}\) denotes the outgoing complex wavenumbers of the actual isolated exterior Dirichlet problem. The poles tending to \(k\) have strictly negative imaginary parts. The condition concerns the isolated obstacle wave equation, and imposes no nontrapping hypothesis on the complete connected bodies.

3. In particular (1) is impossible if, in each \(O_a\) on each side, there is a point \(z_{iaj}\) in one fixed bounded set with
\[
       (x-z_{iaj})\cdot\nu_{C_{ij}}(x)\ \ge 0
                \quad (x\in O_a\cap\partial C_{ij}) .                \tag{3}
\]
No lower bound on that product, uniform regularity of the walls, bound on the module diameter relative to wavelength, or sign on the connecting structures away from these balls is required. This rules out exact reconnection around any finite array of such locally star-shaped modules even with changing shapes and positive-capacity connecting material of locally vanishing surface area away from the array. The results are necessary obstructions for the original problem. They do not settle its unrestricted cases.

## Proof

**Compactness in the accessible fluid.** Let \(D\) be a ball with positive clearance around the housing, all \(H_a\) and \(\bar O_a\). Actual fields \(U_{ij}\) are extended by zero inside their own closed materials. The weak problem on \(D\) has outgoing spherical Dirichlet-to-Neumann map \(T_{k_j}\) and boundary load \(\partial_\nu p_j-T_{k_j}p_j\), uniformly bounded in \(H^{-1/2}(\partial D)\). The real parts of the spherical outgoing DtN eigenvalues are nonpositive at positive real wavenumbers (equivalently the squared spherical Hankel modulus is a sum of positive inverse powers of the radius). Testing by the total and using the trace inequality yields
\[
 \|\nabla U_{ij}\|_{L^2(D)}\le C(1+\|U_{ij}\|_{L^2(D)}).
\]
Equivalently one may use the uniform upper bound for the real DtN quadratic form on \(L^2(\partial D)\) and the trace inequality with an arbitrarily small coefficient of the interior Dirichlet energy. Thus bounded spatial norms imply weak \(H^1(D)\) and strong \(L^2(D)\) compactness. Exterior continuations converge weakly on each larger fixed annulus using the outgoing exterior ball solution and the convergent incident planes. The same statements apply after common normalization when norms grow.

For any common real projection \(u_{ij}\) of the fields and \(w_{ij}=\mathbf1_{W_{ij}}u_{ij}\) the verified full-wall Kato inequality is
\[
 |(\Delta+k_j^2)u_{ij}|\le(\Delta+k_j^2)(2|w_{ij}|+|w_{3-i,j}|).
\]
See the exact proof in [the hidden-volume theorem](hidden-common-fluid-volume-and-core-field-recovery.md). Upon bounded normalization, the right-hand side tends to zero distributionally on \(V\), by (1), local \(L^2\) boundedness and testing against a fixed smooth cutoff. Both field limits consequently solve free Helmholtz on \(V\). With the unit incident normalization both limiting fields are nontrivial on the connected set \(V\): in the exterior annulus they have the form of the limiting plane plus an outgoing field; the plane cannot be outgoing. If the physical norms had a bounded subsequence, the [local clearance theorem](exact-local-clearance-through-limiting-nodal-sets.md), applied after this strong \(L^2_{\rm loc}\) extraction, would put \(L_*\) entirely in \(E_j\) for large \(j\), contrary to (1). This proves divergence.

Now divide by \(M_j=(\sum_i\|U_{ij}\|_{L^2(D)}^2)^{1/2}\). The incoming boundary load tends to zero. The imaginary Green identity on \(D\) gives \(\Im\langle T_{k_j}\gamma(U_{ij}/M_j),\gamma(U_{ij}/M_j)\rangle\to0\). In every spherical harmonic the imaginary part of the outgoing eigenvalue is strictly positive, by the radial Wronskian; nonnegativity and convergence at each fixed degree force the weak limiting Dirichlet trace to be zero. The exterior continuation then has limit zero, hence by unique continuation the free limit vanishes throughout \(V\). No limit equation inside \(H_a\) is being used. Local compactness on larger annuli and the strong \(L^2(D)\) limits give total mass one supported on the \(H_a\). Testing the individual normalized equation with the square of a local cutoff times the normalized total gives the usual interior Caccioppoli estimate for its zero extension, regardless of wall shape. Consequently it tends strongly to zero with its gradient on compacts of \(V\). Pick a side and one module with strictly positive limit mass. Choose a real smooth cutoff \(\eta=1\) near \(H_a\), compactly supported in \(O_a\). Then \(v_j=\eta U_{ij}/M_j\) is compactly supported, norm bounded below, and on the exterior of \(K_{iaj}\) satisfies
\[
  (-\Delta-k_j^2)v_j=f_j,\qquad
 f_j=-2\nabla\eta\cdot\nabla(U_{ij}/M_j)-(\Delta\eta)U_{ij}/M_j,\qquad
                              \|f_j\|_2\longrightarrow0 .            \tag{4}
\]
This is the variational equation also against tests crossing the cutting sphere: the support of \(\eta\) is strictly inside it and there the compact obstacle agrees with the original one. The \(H^1\) bound is uniform.

For the area sufficiency, the boundary of \(E_j\) is contained in the two full physical walls. Hence its local perimeter on any open set is bounded by the sum of their local surface areas (the perimeter is bounded by the Hausdorff surface measure of the topological boundary). Local BV compactness and vanishing variations force every subsequential local \(L^1\) limit of \(\mathbf1_{E_j}\) on the connected \(V\) to be constant. It equals one beyond the common housing, proving (1)'s volume condition. If a connected solid meets two separate compact modules, use the boundary of a sufficiently small fixed neighborhood of the first that avoids all the modules to obtain a compact \(L_*\).

**From a localized quasimode to a pole of the isolated cluster.** We give the compactness argument because a general nonnormal inverse need not have spectrum close to every quasimode. Take a ball \(B\) enclosing \(\bar O_a\) with clearance, write \(\Gamma=\partial B\), and let \(X_j\subset H^1(B)\) be the closed subspace with zero trace quasi-everywhere on \(K_{iaj}\) in the Sobolev sense. Inside \(B\), use the coercive Hermitian form
\[
 a(u,v)=\int_B(\nabla u\cdot\nabla\bar v+u\bar v)-\langle T_{\mathrm i}\gamma u,\gamma v\rangle .
\]
The exterior modified Helmholtz map \(T_{\mathrm i}\) at imaginary wavenumber is negative self-adjoint, so the form norm is uniformly equivalent to \(H^1(B)\) on every \(X_j\). On \(Y=L^2(B)\oplus L^2(\Gamma)\) set \(Ju=(u,\gamma u)\); \(J:H^1(B)\to Y\) is compact. Define \(Q_j y=Ju\) where \(u\in X_j\) satisfies \(a(u,w)=\langle y,Jw\rangle_Y\) for every \(w\in X_j\). These positive self-adjoint compact \(Q_j\) have an operator-norm convergent subsequence. Indeed images of all unit balls lie in the same relatively compact image of a bounded \(H^1\) ball. For any \(\epsilon>0\) project onto a fixed finite-dimensional space approximating this image within \(\epsilon\). Self-adjointness gives the same norm control for the complementary projection on the input side, giving norm precompactness. Write \(Q\) for the limit.

For \(z\) near \(k\) and in a connected neighborhood joining it to \(\mathrm i\) with no exterior *ball* DtN pole, set
\[
 D(z)=\operatorname{diag}((z^2+1)I,T_z-T_{\mathrm i}),\qquad P_j(z)=I-Q_jD(z).
\]
The boundary difference is bounded and holomorphic on \(L^2(\Gamma)\). Indeed on the degree \(l\) spherical harmonic the multiplier of \(T_z\) is \(z(h_l^{(1)})'(zR)/h_l^{(1)}(zR)=-(l+1)/R+O((l+1)^{-1})\) locally uniformly for complex \(z\ne0\) away from the finitely relevant ball poles, by the large-order Hankel expansion (or its recurrence and adjacent-order ratio). Paths can be taken in the positive imaginary half-plane and a small disk across \(k\). Thus \(P_j\to P=I-QD(z)\) locally uniformly in operator norm. These pencils are identity minus compact holomorphic families and \(P(\mathrm i)=I\). By (4), \(P_j(k_j)Jv_j=Q_j(f_j,0)\to0\), while \(Jv_j\) has a convergent subsequence with nonzero norm. Hence \(P(k)\) has a nonzero kernel. Analytic Fredholm theory isolates its singularity at \(k\); on any sufficiently small circle centered there the operator is invertible. Analytic Fredholm Rouché on that circle gives at least one noninvertibility of \(P_j\) inside for all sufficiently large \(j\): the total characteristic multiplicity is the positive kernel multiplicity counted algebraically by the local Fredholm factorization. Equivalently one may use a fixed finite-dimensional Schur complement at \(\ker P(k)\) and the ordinary scalar Rouché theorem on the resulting determinants. See [Gohberg and Sigal](https://doi.org/10.1070/SM1971v013n04ABEH003702).

The nonzero vectors in \(\ker P_j(z)\) are exactly \(Ju\) for nontrivial variational Dirichlet waves in \(B\setminus K_{iaj}\) with \(\partial_\nu u=T_z\gamma u\). Continuing across \(\Gamma\) by the outgoing spherical Hankel expansion gives exactly the isolated obstacle's nontrivial outgoing solutions. They are poles of its cut-off outgoing resolvent: for instance the inverse variational volume-source solution on \(B\), analytically continued from the upper half-plane, is \(P_j(z)^{-1}Q_j(f,0)\) after applying \(J\). At a singular \(z_0\), at least one volume load fails the adjoint solvability condition, since a nonzero homogeneous adjoint variational solution has nonzero volume \(L^2(B)\) norm. This last assertion also follows directly on \(X_j\) by the Fredholm alternative for the form \(a(u,w)-\langle D(z)Ju,Jw\rangle\). Thus the singularity is seen by some compactly supported spatial load; one can take smooth loads compactly supported in the open fluid by density there. An \(L^2\) variational wave is zero on the compact material (including a null-volume hard part with its trace understood), so a nontrivial adjoint wave does have nonzero volume in the open fluid. The complement of \(K_{iaj}\) is connected: from any fluid point inside the cutting ball follow a path in the original connected own exterior until it leaves that ball, and outside it there is no isolated material. Points on the cutting sphere in the open complement can move to the outside. Positive real wavenumbers admit no nonzero outgoing wave by the Green flux identity, Rellich and connectedness. Nor are there poles with positive imaginary part and positive real part by self-adjointness of the Dirichlet Laplacian. Letting the circles shrink gives poles tending to \(k\) in the lower half-plane. Applying this argument to any subsequence on which (2) allegedly fails proves (2) for the whole sequence.

**Local star-shaped exclusion.** This also has a direct proof independent of the passage to poles. On the original smooth own exterior use the compactly supported \(v_j\) in (4), the real multiplier vector \(X=x-z_{iaj}\), and \(D_X=X\cdot\nabla+3/2\). Integration by parts gives
\[
 \Re\int_{G_{ij}} f_j\overline{D_Xv_j}
 =\int_{G_{ij}}|\nabla v_j|^2-\tfrac12\int_{\partial G_{ij}}
                                   (X\cdot\nu_{G_{ij}})|\partial_\nu v_j|^2 .
\]
The \(k_j^2\) term contributes zero by the Dirichlet trace. The outward fluid normal is minus the material normal. Since \(v_j\) is supported in \(O_a\), (3) makes the right side at least \(\|\nabla v_j\|_2^2\). The left side tends to zero by (4), its uniform \(H^1\) bound and the bounded multiplier on this fixed support. Testing (4) against \(v_j\) also gives \(\|\nabla v_j\|_2^2=k_j^2\|v_j\|_2^2+o(1)\), bounded below strictly since \(k>0\). This contradiction proves part 3.
