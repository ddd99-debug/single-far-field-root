# Exact identification against all solids at a dense two-mode resonance

## Statement

Fix \(k>0\), a real unit \(d\), and the single incident field \(p=e^{ikd\cdot x}\) of coefficient one. Use sound-soft totals \(U_A=p+s_A\) in the full own exterior, and \(s_A=e^{ikr}F_A(\theta)/(4\pi r)+O(r^{-2})\) outgoing. All original solids have bounded nonempty connected open material, connected compact smooth embedded one-sided complete wall and connected own exterior. Arbitrary topology and hidden common fluid are allowed.

Let \(D=B_R(c)\) be a ball and choose \(b\in\Gamma=\partial D\) where its physical pressure \(q=\partial_n U_D\) is nonzero and \(\bar q/q\) has nonzero differential on the wall. Put \(H=B_{R-t}(c)\), \(\Sigma=\partial H\) with \(t>0\) sufficiently small and fixed. The following conditions suffice.

* The original solids \(A_j\subset H\) may touch \(\Sigma\). With Dirichlet eigenvalues counted with multiplicity,
\[
                      \lambda_2(D\setminus\bar A_j)\ge k^2.                 \tag{A}
\]
* The traces \(g_j=U_{A_j}|_\Sigma\) from outside \(H\) satisfy (2)–(4) of the local array theorem in Appendix I. Explicitly \(g_j\,dS\) converge weak star as complex measures to \(f\,dS\), the continued sphere total on \(\Sigma\). Near \(x_*=b-tn(b)\) the traces are supported on clusters of radius \(O(h^2)\), separated at scale \(h=h_j\to0\). Each cluster has variation \(O(h^2)\). One center \(x_0\to x_*\) has complex mass \(|M_0|\ge c_0h^2\), and
\[
       \lim_{a\downarrow0}\limsup_j
       \sum_{0<|x_l-x_0|<a}
       \frac{|\bar M_l-(\bar M_0/M_0)M_l|}{|x_l-x_0|^2}=0                \tag{B}
\]
for the net complex masses \(M_l\).

Then, for all sufficiently large \(j\), **each \(A_j\) is identified against every original solid by its own single column**. No hypothesis on a rival's shape, size, topology or convergence is required.

For every fixed \(k,d\) these conditions occur for actual smooth connected solids. More precisely, the dense three-room construction of R848 reproduced in Appendix IV can be chosen so that all these conclusions hold, while
\[
 \begin{gathered}
 \lambda_2(D\setminus\bar A_j)=\lambda_3(D\setminus\bar A_j)=k^2,\qquad
 \liminf_j\min\{k^2-\lambda_1,\lambda_4-k^2\}>0,\\
  {\rm dist}(\bar A_j,\Gamma)\ge t,\qquad
  0<\|F_{A_j}-F_D\|_{L^2(S^2)}\longrightarrow0,\qquad
  F_{A_j}\longrightarrow F_D\quad\text{in }C^\infty(S^2),\\
  \inf_{\beta\in\mathbb R}
     \|\Re(e^{i\beta}U_{A_j})\|_{L^2(D\setminus\bar A_j)}
                                             \longrightarrow\infty .
 \end{gathered}                                                           \tag{C}
\]
Thus the exact multiplicity, the complete conormal approximation in R848 and both large physical quadratures coexist with uniqueness against even a moving competitor. This result does not settle unrestricted CB.

## Proof

**An analytic compactness fact.** We first prove a more general statement that controls even zero patches of vanishing diameter near multiple zeros. Let \(O\) be a connected open subset of real three-space. Suppose \(V_i\) are Helmholtz fields converging to a nontrivial Helmholtz field \(V\) there locally on complex neighborhoods, including their conjugate continuations. Suppose every real analytic two-dimensional zero patch of \(V\) lies on one connected regular embedded real analytic hypersurface \(S\), relatively closed in \(O\), on which \(V=0\). Let \(C\) be the set in \(O\) of limits of points on smooth real two-dimensional zero patches of \(V_i\) along subsequences tending to infinity. Then
\[
                         C=\varnothing\quad\text{or}\quad C=S.           \tag{D}
\]
If there are no such limit-field patches at all, \(C=\varnothing\).

Here are details. \(C\) is relatively closed by diagonals. At \(x\in C\), \(V(x)=0\). Choose a real line direction \(e\) on which the first nonzero Taylor part of \(V\) is nonzero, transverse to \(S\) if \(x\in S\). In coordinates \((z,w)\) centered at \(x\), \(w\) along \(e\) and \(z\) transverse, form monic polynomials in \(w\) for the roots of the two holomorphic functions \(V_i^+\), \(V_i^-\) continuing \(V_i,\bar V_i\), in a small fixed disk. Use a circle on which the limit functions have no zeros at \(z=0\), enclosing only \(w=0\) there. Shrink the complex bidisk in \(z\). The polynomials have a fixed degree and holomorphic coefficients converging to those of the limiting pair by the argument principle for power sums and Newton's identities. For real \(z\) the two root sets are conjugate. Along the selected subsequence their resultant is identically zero: any smooth real zero patch in this box contains an open portion projecting diffeomorphically to a real open set. Otherwise the rank would be constantly one, giving a positive-dimensional vertical fiber in conflict with the finite root count. The identity theorem then applies in the connected bidisk. The limit resultant also vanishes identically.

We give the real-factor argument at this multiple point. The common monic divisor of the limit polynomials of greatest degree over the field of meromorphic germs in \(z\) has coefficients holomorphic there. Indeed the roots of the monic polynomials are integral over the convergent power-series ring, which is integrally closed, so the coefficients of the monic divisor also belong to it. Equivalently this follows by boundedness of the elementary symmetric functions of the selected roots away from the poles and removable singularities. Conjugation interchanges the polynomials and fixes the monic greatest common divisor, so its coefficients are real on real bases. It has positive degree, all roots at \(z=0\) equal to zero, and divides both functions in the local analytic ring by Weierstrass preparation.

For any real nonunit common divisor \(G\) vanishing at the point, its first nonzero homogeneous part \(P\) changes sign. In fact take a nontrivial real quadrature of \(V\); its leading term \(L\) is a nonzero harmonic homogeneous polynomial by the equation. We have \(L=P T\) with \(T\) a nonzero real homogeneous polynomial of smaller degree than \(L\). If \(P\) were semidefinite, \(\int_{S^2}P T^2\ne0\), contrary to the orthogonality of \(L\) to lower degrees. Thus \(G\) takes both signs arbitrarily near the point. In each sufficiently small ball its zero set contains a real analytic surface patch. For example, take a segment with opposite signs at its endpoints. All nearby parallel segments have a zero. By real analytic stratification of the zero set, dimension at most one could not project onto an open subset of a plane. This also works for arbitrarily small balls on which the factorizations hold.

It follows that \(x\in S\), and the real monic greatest common divisor is divisible by the local defining function of \(S\). Indeed the zero patches just obtained must belong to \(S\), and vanishing on a relative open piece extends throughout a small connected chart of \(S\). Division by a regular defining function is analytic. There is no remaining nonunit factor: the real quotient would again vanish on \(S\) by the same argument, so a square of the defining function would divide \(V\), contrary to Cauchy uniqueness. Thus the monic greatest common divisor is just \(w-\psi(z)\) where \(w=\psi(z)\) represents \(S\). This last inference also follows by Weierstrass uniqueness, since all the roots at the central base are zero.

On a dense open set of nearby real bases, the remaining polynomial factors in the limit have no common root, by their nonzero resultant. We can also require that the limit gradient be nonzero at the graph point: otherwise the Helmholtz Cauchy data would vanish on an open patch. For such a base, both polynomials have a simple root at the real graph point and no other common root anywhere in the disk. Along the subsequence a common root always exists. It has to tend to that point. Locally it is the unique root of each polynomial in a smaller disk around the point for large indices, since the other roots stay separated from it. The two roots agree on a smaller base neighborhood, as the full resultant vanishes identically and there are no common roots outside the smaller disk there, by compactness. For real bases the common root is real by conjugation and uniqueness. This gives real analytic zero patches of \(V_i\) accumulating on the indicated dense open set of \(S\). By relative closedness \(C\) contains the local chart after shrinking. It is thus open and closed in \(S\), proving (D). Only the existence of a common root was inherited by taking a limit of resultants; reality near multiple roots was proved separately.

**From the exterior limit to all competing solids.** Apply (D) on \(O=\mathbb R^3\setminus\bar H\). The convergence here follows from (2) by the combined layer representation and bounded weak convergence of its densities proved in Appendix I. On each compact real subset the kernels are holomorphic in a fixed complex neighborhood away from the source plate. The limiting field is the physical ball total analytically continued into the collar, as it is outgoing after subtraction of the incident plane and has the given trace. Its only real analytic zero patches there are on \(\Gamma\). For clarity Appendix II gives the ball input. In its notation off the polar axis the map to \((k|x-c|,(x-c)\cdot d/|x-c|)\) has one-dimensional fibers, so along some analytic curve on a putative real patch it is nonconstant. Both continued angular functions vanish on the complexified curve by the identity theorem. The positive-radius germ conclusion P2 applies and gives \(|x-c|=R\) throughout the patch, first off the axis and then by continuity. This use needs no prescribed global shape of the real patch.

By Appendix I a neighborhood of \(b\) misses all smooth real zero patches for large \(j\). Hence (D) rules out accumulation on *any* compact set in \(O\). Also, the combined densities for the differences have uniformly bounded variation, so \(|U_{A_j}-p|\le C/|x-c|\) at large distances uniformly. If a rival \(B_j\) has the same column and a farthest boundary point with distance at least \(R-t/2\) from \(c\), that point and a smooth wall neighborhood are exposed. Indeed the ray farther out misses both solids, and a sufficiently small exterior half-chart of the rival misses \(\bar H\) and belongs to the unbounded joint component. By Rellich uniqueness and the rival trace, this is a real zero patch of \(U_{A_j}\). The uniform bound at infinity and (D) contradict this along any infinite subsequence. We conclude that every rival for all large indices lies compactly inside \(D\), with a uniform margin. The same argument works with any fixed positive excess over \(R-t\).

Fix such an index and write \(A=A_j\). Suppose first that the rival \(B\) has material outside \(\bar A\). Write \(E\) for the unbounded joint fluid and \(W=G_A\setminus\bar E\), where \(G_A\) is the own exterior. Then \(W\) is nonempty and is contained in \(D\setminus\bar A\), missing a whole outer collar there. Indeed both solids have positive clearance from \(\Gamma\). The true \(U_A\) is zero on all of \(\partial W\): on \(\partial A\) directly, and in \(G_A\) since each such boundary point is approached by \(E\) at a wall point of \(B\). No equality in a bounded common fluid component has been used. Both real components restricted to \(W\) belong to \(H^1_0(W)\), by compactly supported signed truncations at positive levels and the bounded local energy of the smooth physical field. Both solve the weak Dirichlet equation there and are independent, since any real relation on this open set would extend to \(G_A\) and contradict the unit incident plane at infinity. Hence \(\lambda_2(W)\le k^2\).

The larger shell \(D\setminus\bar A\) is connected. Each point can be connected within it to the inner side of the outer collar by following a path to infinity in \(G_A\) up to that collar. The collar itself is connected. Strict domain monotonicity gives \(\lambda_2(D\setminus\bar A)<\lambda_2(W)\). Indeed if equality held, in the span of the first two eigenfunctions of \(W\) extended by zero one could select a nonzero vector orthogonal to the first eigenfunction of the shell. The min-max equality makes it a shell eigenfunction, although it vanishes on an open collar. This contradicts unique continuation and proves the strict inequality, violating (A).

Otherwise \(B\subset A\) by regular openness. For distinct solids this inclusion is strict with disjoint walls. To justify the latter point the whole own exterior of \(A\) is the unbounded joint exterior. Any wall contact would have equal normals by nesting and would propagate to equality of the two connected complete walls by the exposed contact theorem in Appendix III. The bounded interiors would agree. Thus \(\bar B\subset A\). Now \(U_B\) is real analytic across the whole connected analytic plate \(\Sigma\) and agrees with \(U_A\) outside \(\bar H\). Its trace on the plate vanishes on an open patch, because (3) leaves open gaps between the radius \(C h^2\) clusters. For instance take a small annulus at fixed fractions of \(c h\) around the central point inside the given local chart. The trace must vanish on the whole sphere by analytic continuation. This contradicts \(M_0\ne0\). These cases include every possible rival.

**Ensuring the trace hypotheses for physical resonators.** We now specify the additional choices in the construction of Appendix IV and verify the plate estimates for its actual single-plane response. In the notation there take the large ball \(D\), its inner ball \(K=H\) and \(S=D\setminus\bar H\). First choose the room and a large enough ball with clearance. Then take \(b\) as in (1) of Appendix I and \(t\) sufficiently small for that appendix and for the mixed ground energy of the collar in Appendix IV. The fixed \(f\) is smooth on \(\Sigma\) and nonzero near \(x_*\).

Choose a maximal \(h\)-separated net \(z_m\) on \(\Sigma\) including \(x_*\), with Voronoi areas \(A_m\) between \(c h^2\) and \(C h^2\) and cell diameters at most \(2h\). Use chord distance. These facts follow from disjoint half-radius disks and the covering by radius \(h\) disks. Choose \(h=h_j\) as small as needed at each stage for the finite quadrature requirements there. The three samples \(z_{lm}\) for a given \(m\) are taken distinct within \(h^2/4\) of \(z_m\), and the corresponding room entrance points within \(h^2\) of the selected three marks on the flat patches. This is a finite routing problem before any width is chosen. All mouth radii can be taken arbitrarily small. We will retain the original plate as hard web on the complement of these small mouth neighborhoods.

We detail the trace consequence on \(\Sigma\) of the window law in Appendix IV. Write \(\phi_{1,j},\phi_{2,j}\) for its two real orthonormal shell states and \(\alpha_j=\epsilon_j^3\). Put
\[
      \boldsymbol\sigma_j=
      \alpha_j^{-1}(\phi_{1,j},\phi_{2,j})|_\Sigma\,dS,\qquad
      \boldsymbol f=(\Re f,\Im f).
\]
We claim that the choices may ensure support in disjoint unions \(E_m\subset B_{h^2}(z_m)\) of the three mouth neighborhoods for each cell, and
\[
 \|\boldsymbol\sigma_j\|_{{\rm TV}(E_m)}\le C h^2,\qquad
 \boldsymbol\sigma_j(E_m)= A_m\boldsymbol f(z_m)+O(h^3)                 \tag{E}
\]
uniformly in \(m\). The measure is taken on the plate, without any smoothing kernel.

For a fixed mesh, in the auxiliary separated tube system each unit point driver at \(y_i\), \(i=(l,m)\), gives a nonnegative trace on \(\Sigma\) with total mass \(m_i\) as in the proof of (5) in Appendix IV. Divided by \(m_i\) this is a probability measure \(\pi_i\). Its mass off the corresponding mouth tends to zero as the tube radius tends to zero, before \(\epsilon\) is selected. Make all these errors below \(h^5\), say, and the mouths lie well inside the stated neighborhoods. The relative control holds even for arbitrarily small positive \(m_i\). Now freeze the tubes, including the values \(m_i\). With the prescribed \(r_i^3=A_m w_l(z_m)/(c_* m_i)\), the vector trace of the two fitted states, divided by \(\epsilon^3\), tends in \(L^1(\Sigma)\) at this fixed layout to the density of
\[
               \sum_{i=(l,m)} A_m w_l(z_m)
                                      [-\boldsymbol\beta(y_i)]\,\pi_i.   \tag{F}
\]
Here and below the frame is the one transported from the real room doublet. To see the norm convergence, use (7) of Appendix IV on the entrance traces. On the tube side the map of entrance point position on a smaller flat patch to the Poisson trace on \(\Sigma\) is continuous in \(L^1\) with fixed layout. For example take a local half-space Helmholtz Dirichlet Poisson solution for the point datum and cut it off away from its singularity before reaching \(\Sigma\). Its resulting smooth volume residual depends smoothly in \(L^2\) on that position, with support separated from the point. The gapped tube-side inverse maps it into \(H^1\) with continuous trace on the collar side of \(\Sigma\). This proves the claimed continuity even at the distal mouth rims, in the trace norm needed here. The total normalized entrance variation is bounded at this fixed layout by (7). Replacing the kernels by their central values thus has vanishing \(L^1\) cost and gives (F), exactly as for the conormal calculation but before applying the collar map. Constants in this limit need not be uniform over different layouts.

The variation of (F) in one cell is \(O(h^2)\), since \(w_l,\boldsymbol\beta\) are bounded and the sum of the weights is bounded, with total misplaced variation \(O(h^5)\). Its vector mass there is \(A_m\boldsymbol f(z_m)+O(h^4)+O(h^5)\), by \(|y_i-y_l|\le h^2\), smoothness of the conormals on the marks and the exact identity \(\sum_l w_l p_l=\boldsymbol f\). Choose the total \(L^1\) errors at the fixed layout below \(h^4\) in the subsequent limits.

Here are details concerning smoothing with the plate retained. At the outer mouths choose the auxiliary tubes normal to the sphere in a short collar, meeting it transversely. Smooth the lip by removing a vanishingly small amount of material inside \(H\), joining the spherical part to the bore in that collar, leaving \(\Sigma\) unchanged outside a slightly enlarged mouth disk. In the local smooth quadrant coordinates of the material this rounds the corner inside the quadrant by a smooth arc tangent to both rays to all orders at its ends, revolved in collar coordinates around the bore. Such arcs can be made by integrating a unit tangent turning monotonically through a right angle, with smooth curvature supported away from the ends, then translating and scaling. At the fixed layout the rounding is arbitrarily small also relative to each mouth radius. Thus the hard body stays in \(H\), the whole collar \(S\) is unchanged as a subset of the fluid, and the plate neighborhoods can have total surface area as small as prescribed before the entrance-window limit, by the choice of the tube radii. All other smoothing and screen thickening may be done as in Appendix IV. These lip changes preserve the topology by the local corner charts.

For clarity this one-sided choice at the lip allows a tiny *increase* of fluid there. At fixed mesh and window radii the Dirichlet space convergence used in the smoothing argument of Appendix IV still holds. Compactly supported interior tests are retained. Weak \(H^1_0(D)\) limits of zero extensions vanish in the solid interior, giving zero trace on its Lipschitz faces. They have zero trace on every compact subpatch of the limiting screens away from their rims, by the thickening there. The finitely many smooth edges and rims have zero \(H^1\)-capacity in three dimensions, by the logarithmic transverse cutoff about a smooth curve (integrating the squared radial derivative costs \(O(1/|\log a|)\) for a transition between radii \(a^2,a\)). Thus these are precisely zero-trace functions on the limiting chamber including the screens. More explicitly, first truncate a bounded approximation to such a function, cut away the edges by these cutoffs, then use ordinary zero-trace approximation in the remaining smooth charts, on each bank of an interior screen. This proves the weak-limit property as well as recovery, also for the moving room controls transported by diffeomorphisms away from the mouths. Spectral projections converge as in the appendix. On any converging sequence of fits at a fixed layout and fixed \(\epsilon\), the corresponding orthonormal states converge strongly in \(H^1_0(D)\) after zero extension and transport of the frame, by \(L^2\) convergence and equality of the limiting Dirichlet energies. The trace on the fixed \(\Sigma\) then converges strongly in \(L^1\). We can therefore preserve the additional accuracy in (F) through positive smoothing by the same degree and compactness argument as in Appendix IV, even after division by the already fixed \(\epsilon^3\). These choices prove (E) and preserve all original conormal error tolerances.

It remains important to use the actual total, which contains a complementary extension besides these two states. With the notation of the last part of Appendix IV it is, on the shell,
\[
    U_{A_j}= u^{\rm reg}_j+\sum_{\ell=1}^2 c_{\ell,j}\phi_{\ell,j},
              \qquad \alpha_j(c_{1,j},c_{2,j})\longrightarrow(1,i).      \tag{G}
\]
The regular part has uniformly bounded \(H^1\) norm after zero extension into \(A_j\) within \(D\). Indeed the boundary data on \(\Gamma\) tend to zero in \(H^{1/2}\). The fixed cutoff collar lift there is bounded in \(H^1\) and its volume residual is bounded in \(L^2\). The complementary spectral inverse takes this residual into uniformly bounded Dirichlet energy by the gap in (C), using \(\sup_{\lambda\ {\rm off\ cluster}}\lambda/|\lambda-k^2|^2<\infty\). The removed projections also have bounded energy. In particular its plate trace has uniformly bounded \(L^2\) norm and is supported in the mouth neighborhoods. Make their total area \(O(h^{10})\) at the tube and lip choices. The regular part then contributes \(O(h^5)\) to the entire trace variation.

By (E)–(G), \(g_j\,dS\) has variation \(O(h^2)\) per cluster and its masses are
\[
 M_m=A_m F_j(z_m)+O(h^3),\qquad
 F_j(z)=\alpha_j c_{1,j}\Re f(z)+\alpha_j c_{2,j}\Im f(z).
\]
These functions converge smoothly to \(f\); no rate of convergence for the two coefficients is needed. The central lower bound follows from \(f(x_*)\ne0\). The variation bound and the cell quadrature give (2) against every continuous test, and (5) of Appendix I yields (B). Finally the exact fitted eigenvalues, the conormal approximation, the convergence at infinity and the divergence in (C) follow from Appendix IV. Strict positivity of the far-field difference for large indices follows also from the just-proved identification since \(A_j\ne D\). Omitting any finite prefix gives the announced sequences.

**Dependency guide.** Appendix I is the local theorem in full. Appendix II is the positive-radius part of the spherical calculation C139 (Git blob fa0f19f0edd7bb0c12aa9c95128b6c926b7b0b87), with its internal numbering. Only P1 and P2 are used, as in R321. Appendix III is R17, needed only for the equal-normal contact of nested bodies. Appendix IV is R848, including the original order of choices and physical recovery. Only its partial construction and the estimates used in (E)–(G) are needed. Historical verdicts are not mathematical premises. Numbering and notation restart within each appendix.


# Appendix I — Local array theorem

# A local array of ports prevents even a moving second zero patch

## Statement

Use any fixed \(k>0\), any real unit \(d\), incident \(p=e^{ikd\cdot x}\), and outgoing radiation with \(s=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). An original solid has bounded nonempty connected open material, connected compact embedded smooth one-sided wall and connected own exterior, with no genus restriction. Let \(D\) be any real analytic original solid, \(\Gamma=\partial D\), \(U=p+s_D\) its sound-soft total, \(n\) the material outward normal and \(q=\partial_n U\). Take any \(b\in\Gamma\) with
\[
             q(b)\ne0,\qquad d_\Gamma(\bar q/q)(b)\ne0.                 \tag{1}
\]
Such points exist on every open patch. For any sufficiently small fixed \(t>0\) let \(\Sigma\) be the inner parallel at depth \(t\), \(H\) its solid, \(x_*=b-t n(b)\), and \(f\) the trace on \(\Sigma\) of the analytic continuation of \(U\).

Take a sequence \(V_j=p+\) outgoing solving Helmholtz outside \(\bar H\), with Dirichlet traces \(g_j\in H^{1/2}(\Sigma)\), and suppose
\[
                     \mu_j=g_j\,dS \ \overset{*}{\rightharpoonup}\ f\,dS        \tag{2}
\]
as finite complex measures. The following assumptions concern just a fixed neighborhood of \(x_*\). Write \(h=h_j\downarrow0\) and suppress \(j\) on local data. There \(\mu_j\) is a sum of measures \(\mu_l\) in clusters about centers \(x_l\in\Sigma\), with
\[
\begin{split}
 |x_l-x_m|&\ge c h\quad(l\ne m),&
 {\rm supp}\,\mu_l&\subset B_{C h^2}(x_l),&
 \|\mu_l\|_{\rm TV}&\le C h^2,\\
 x_0&\longrightarrow x_*,&
 M_l&=\int d\mu_l,& |M_0|&\ge c h^2 .
\end{split}                                                               \tag{3}
\]
One may restrict the decomposition to all centers in a fixed small ball and allow arbitrary remaining measures supported outside a smaller fixed ball. With \(r_l=|x_l-x_0|\), \(\rho_j=\bar M_0/M_0\), require
\[
 \lim_{\epsilon\downarrow0}\limsup_j
        \sum_{0<r_l<\epsilon}
        \frac{|\bar M_l-\rho_j M_l|}{r_l^2}=0 .                            \tag{4}
\]
There is no phase condition *within* a cluster. In particular (4) holds for sampled data
\[
    M_l=A_l F_j(x_l)+O(h^{2+\alpha}),\qquad
    0\le A_l\le C h^2,\quad A_0\ge c h^2,                                \tag{5}
\]
where \(\alpha>0\), and \(F_j\) are uniformly bounded and uniformly Hölder with \(\inf_j |F_j(x_0)|>0\). The functions may include any common bounded real-linear recalibration of the two real components that retains these bounds.

Then there is a neighborhood of \(b\) containing **no point of any smooth two-dimensional zero patch of \(V_j\)** for all sufficiently large \(j\). Neither patch sizes nor their geometries are controlled in advance.

In particular if \(V_j=U_{A_j}\) for original solids in \(H\) (wall contact with \(\Sigma\) is allowed), no exact original match can have an exposed second wall patch through points tending to \(b\). This excludes, in particular, every sequence of matching enclosing walls converging to \(\Gamma\) in Hausdorff distance. More locally the same conclusion applies whenever the fields in (2) are the continued common total on the indicated real zero patches. The result does not give a general CB decision. Its obstruction acts on moving real zeros even for traces that reproduce the complete limiting complex field off the plate.

## Proof

**The real reference and a complex displacement.** Analytic boundary regularity for the homogeneous Dirichlet problem, followed by local analytic continuation, supplies a common collar of \(\Gamma\). On any open patch \(q\) cannot vanish identically by Cauchy uniqueness. If \(\bar q/q\) is constant on a smaller patch with \(q\ne0\), some nonzero real quadrature of \(U\) has zero Cauchy data there. It would vanish in the whole own exterior, impossible by the incident plane and the decay of the scattered field. This proves the assertion on (1). The parallel is smooth and analytic for small \(t\) by the tubular neighborhood theorem. All constants may depend on the chosen fixed \(t\).

Use the holomorphic pair \(Y^+,Y^-\) continuing \(U,\bar U\) from the real collar. In a complex neighborhood of \(b\) both vanish on the complexified wall, each simply there, since both divide by the same real analytic defining function with nonzero quotients. On this hypersurface the ratio of their differentials, minus over plus, is the holomorphic extension of \(P=\bar q/q\). Let \(v\) run in a small closed arc of unit tangents at \(b\) where \(|\partial_v P(b)|\) is bounded below. At the real foot \(x_*\), write
\[
                 Z=x_*+s n(b)+\lambda(n(b)+iv),\quad 0\le s\le t.        \tag{6}
\]
The complexified wall has a unique nearby simple root
\[
        \lambda_*(s,v)=t-s+O((t-s)^2),\qquad
        Z_*(s,v)=b+i(t-s)v+O((t-s)^2)
\]
by the implicit function theorem. At that root
\[
 \frac{\partial_\lambda Y^-}{\partial_\lambda Y^+}
       =P(b)+i(t-s)\partial_vP(b)+O((t-s)^2).
\]
Since \(|P|=1\) on the real wall and the derivative is nonzero, the modulus differs from 1 by at least \(c_1(t-s)\), for \(t\) sufficiently small. In particular for \(s\) near 0 every row \(Y^--\rho Y^+\), \(|\rho|=1\), has a simple zero there. This is where a genuine variation of the exterior pressure phase is needed.

Suppose contrary to the claim that real smooth zero patches pass through \(b_j\to b\), after subselection. Pass also to \(\rho_j\to\rho\). Use (6) based now at \(x_0\), with the outward normal \(n_0\) to \(\Sigma\) and corresponding unit tangent \(v\) in a smoothly transported arc (the same angle label is used for limits). Denote these targets by \(Z_j(s,\lambda,v)\). We will keep \(s>0\), eventually as small as
\[
                              \delta=h^{3/2}.                            \tag{7}
\]
For the limiting feet choose a single closed disk \(L\) centered at \(t\) of radius, say, \(t/4\), and \(0<s_1<t/16\). After decreasing \(t\) if needed, and then reducing the disk radius and \(s_1\) if needed, the row \(Y^--\rho Y^+\) on (6) has exactly one zero in \(L\), simple and uniformly away from its boundary for \(0\le s\le s_1\) and all angles in the arc. More explicitly, one may first take a small disk centered at \(\lambda_*(0,v_*)\) for one interior angle \(v_*\), inside \(|\lambda-t|<t/4\), then shrink the angle arc and \(s_1\) by continuity. We use this latter choice of \(L\). All estimates on this range also hold on a slightly larger disk inside \(|\lambda-t|<t/4\).

**Exterior continuation from the plate.** Here and below the squared length of a complex vector uses the bilinear dot product. With \(y\in\Sigma\), \(r=|y-x_0|\), put \(Q=(Z_j-y)^2\). The exact formula is
\[
 Q=r^2+s^2+2s\lambda-2(s+\lambda)n_0\cdot(y-x_0)
                  -2i\lambda v\cdot(y-x_0).
\]
The uniform estimate \(|n_0\cdot(y-x_0)|\le C r^2\) holds on the whole compact plate, with constants bounded for small parallel depths. Taking the real part after division by \(\lambda\), then using the imaginary part, gives, for \(0<s\le s_1,\lambda\in L\),
\[
                |Q|\ \ge\ c_t(s+r^2+|v\cdot(y-x_0)|).                  \tag{8}
\]
Indeed \(\Re(1/\lambda)\gtrsim 1/t\) absorbs the normal term in \(Q/\lambda\). This argument applies along the straight segment of parameters from 0 to \(\lambda\) except at 0, where the target is real and exterior. It selects the square root positive on real targets. On the remaining path \(s_1\le s\le t\), at \(\lambda=\lambda_*(s,v)\), \(Q\) also misses zero, uniformly for large \(j\), and the same is true on small disks following this path. To see this use the same argument for \(s<t\) since \(\lambda_*/(t-s)=1+O(t-s)\), and the real exterior point at \(s=t\), then compactness. The segments from zero give compatible germs on overlaps. The collar continuation of the reference at these targets agrees with its layer continuation, by following the segments in the complex neighborhood of \(b\).

For clarity we give the layer estimates needed up to (7). Write \(\Phi^\pm(Z,y)=e^{\pm ik\sqrt Q}/(4\pi\sqrt Q)\) and
\[
    B^\pm(Z,y)=\partial_{n_y}\Phi^\pm(Z,y)\mp i\eta\Phi^\pm(Z,y),
    \qquad \eta>0.
\]
For the continued pair \(Y_j^+,Y_j^-\) of \(V_j,\bar V_j\), one can use the reference plus the corresponding combined layers on \(\Sigma\) with data \(g_j-f,\overline{g_j-f}\). Indeed the incident parts cancel. The exterior boundary operator is \(\tfrac12 I+T^\pm\), where \(T^\pm\) has the above kernel on the wall away from the diagonal. We spell out some bounds to avoid requiring any uniform Sobolev control of the traces.

Each \(T\) is compact on \(L^1(\Sigma)\) with kernel \(O(|y-z|^{-1})\) and first tangential derivatives \(O(|y-z|^{-2})\), by smoothness, normal quadratic contact and truncation of the diagonal. The adjoint kernel acts continuously on continuous functions. The inverse of \(\tfrac12 I+T\) exists on \(L^1\). Indeed an element of its kernel equals \((-2T)^3\) applied to itself and is continuous by the convolution estimates below. The combined layer vanishes outside by exterior Dirichlet uniqueness. The jump relations inside give homogeneous impedance data with nonzero imaginary coefficient, hence the interior field is zero by Green's identity and Cauchy uniqueness, and the density is zero. Here one may first use that \(T\) maps bounded functions to \(C^\gamma\) for every \(0<\gamma<1\) by splitting at the separation of the two evaluation points. The null density thus has \(H^{1/2}\) regularity and the energy jump relations apply. Fredholm theory gives the asserted inverse. For \(H^{1/2}\) data the resulting layer agrees with the usual exterior solution (equivalently use the same combined-field argument on \(H^{1/2}\), with the order minus one smooth-wall layer operators). All these arguments work with the conjugate sign as well.

If \(\nu\) denotes one of the two difference data measures \(\mu_j-f\,dS,\bar\mu_j-\bar f\,dS\), the corresponding density, written as a measure, is
\[
 \varphi\,dS=2\nu+R_j\,dS,\qquad
 R_j=-4T\nu+8T^2\nu-8T^3(\varphi\,dS).                                \tag{9}
\]
Here integral operators on measures produce functions, identified with their surface densities when iterated. The measures \(\varphi\,dS\) have bounded variation by (2) and invertibility, and converge weak star to zero. In fact any weak limit solves the homogeneous equation on measures, by continuity of the adjoint on continuous tests. It is absolutely continuous since \(T\) takes measures into \(L^1\), and so is zero.

We record details of the kernel estimates used in (9). A convolution of two inverse distances on our compact surface is bounded by \(C(1+|\log |y-z||)\) near the diagonal. With one power \(3/2\) instead of 1 it is bounded by \(C(1+|y-z|^{-1/2})\). Split into disks of radius \(|y-z|/2\) at both endpoints, their remaining neighborhood of radius \(2|y-z|\), and dyadic annuli farther away, using area \(O(R^2)\) in radius \(R\). By the first derivative bound and the size bound,
\[
 |T(y,z)-T(y',z)|\le C |y-y'|^{1/2}
                  (|y-z|^{-3/2}+|y'-z|^{-3/2}).
\]
Consequently the kernel of \(T^2\) satisfies this same estimate, as does \(T\), with size at most \(C/|y-z|\). The kernel of \(T^3\) is jointly continuous, uniformly Hölder of order \(1/2\) in either variable. For example integrate the preceding difference against the logarithmic bound for \(T^2\), uniformly finite by Hölder's inequality, and use the transposed estimate for the other variable. In particular the last term of (9) tends uniformly to zero.

The following local version will be useful. For each sign there are constants \(c_j\to0\) such that near \(x_0\)
\[
 |R_j(y)-c_j|\ \le\ C\left[
        r^{1/2}+h^{1/2}
        +\sum_{|x_l-y|\le C_0 h}\int |y-z|^{-1}\,d|\mu_l|(z)
                               \right].                                \tag{10}
\]
For the first two terms of (9) applied to the discrete clusters use as constant their values at \(x_0\) omitting centers within \(C_0h\), with \(C_0\) a fixed large number. Use the full values for the smooth subtracted data, distant measures and the last term. To check convergence of the constants, centers in an annulus of radius \(R\gtrsim h\) have total variation \(O(R^2)\) by separation. The retained kernel contribution from a ball of radius \(\epsilon\) about \(x_0\) is thus \(O(\epsilon)\) for \(\epsilon\gg h\). Away from the ball use a continuous cutoff and weak convergence. For (10), centers at distance larger than \(C'(r+h)\) from \(x_0\) contribute at most \(C r^{1/2}\) to the difference by the kernel difference bound and the annular count. Remaining centers outside distance \(C_0h\) of the evaluation point contribute \(O(r+h)\) at that point by the same count about it, and the corresponding retained constants are \(O(r+h)\). The integrals in (10) bound everything closer. Smooth data obey the same Hölder bound directly. This proves (10).

**Angular control down to the chosen scale.** Use normalized length measure on the fixed angle arc. Let
\[
                 W(v,y)=(\delta+r^2+|v\cdot(y-x_0)|)^{-3/2}.
\]
For \(r\) small and nonzero the tangential projection has length comparable to \(r\). Integrating the inverse power near the two zeros of the cosine gives
\[
 \langle W\rangle_v \le C\min\{\delta^{-3/2},\,
                 1/(r\sqrt{\delta+r^2})\}\le C/r^2.                     \tag{11}
\]
In particular the surface integral of the angular average on a fixed small disk is \(O(1+|\log h|)\). For \(r>\delta\) use \(C/r^2\) and for \(r\le\delta\) the first bound.

All estimates below on the small-\(s\) portion are uniform for
\(\delta\le s\le s_1,\lambda\in L\), with suprema taken *before* angular integration. The kernels have the decomposition
\[
 B^\pm(Z_j,y)=K(Z_j,y)+O(1+|Q|^{-1/2}),\qquad
 K(Z_j,y)=\frac{(Z_j-y)\cdot n_y}{4\pi Q^{3/2}}.                         \tag{12}
\]
Indeed \(e^{\pm ik\sqrt Q}(1\mp ik\sqrt Q)=1+O(Q)\). In a small disk the leading kernel is bounded by \(C W\). The single inverse power remainder has bound \(C(1+(\delta+r^2)^{-1/2})\). Away from that disk all kernels are smooth with compact parameter bounds also at \(s=0\).

First,
\[
      \left\langle \sup_{s,\lambda}
           \left|\int_\Sigma B^\pm(Z_j,y) R_j(y)\,dS_y\right|
                                                   \right\rangle_v=o(1).       \tag{13}
\]
To treat the constants in (10), the action of \(B^\pm\) on constant density is bounded uniformly, without an absolute value inside the integral. In (12) localize near \(x_0\) and differentiate \(Q\) along a real smooth surface direction equal at \(x_0\) to \(v\). The derivative is \(-2i\lambda\) there and stays bounded away from zero on a fixed small disk. Writing \(Q^{-3/2}\) via the derivative of \(Q^{-1/2}\) and integrating by parts on the surface with a smooth cutoff gives a bound by \(C\int(1+1/r)\,dS\), uniform by (8). Now subtract \(c_j\). Outside any fixed smaller disk the action tends uniformly to zero with a smooth cutoff by weak convergence of the remainder measures and compactness of the test family. In a disk of radius \(\epsilon\), the \(r^{1/2}\) and \(h^{1/2}\) bounds in (10) cost \(O(\epsilon^{1/2}+h^{1/2}(1+|\log h|))\) by (11). For each spike term in (10) its unweighted integral over \(|y-x_l|\le C_0h\) is \(O(h^3)\), by (3) and integration of the inverse distance. The boundedly many centers within \(2C_0h\) of \(x_0\) thus cost \(O(h^3\delta^{-3/2})=O(h^{3/4})\). For the other centers use \(C/r_l^2\) and sum by annuli, at cost \(O(h(1+|\log h|))\). This proves (13) on first taking the upper limit and then \(\epsilon\downarrow0\).

Second, the \(O(1+|Q|^{-1/2})\) kernels in (12), individually with either difference datum in (9), give \(o(1)\) uniformly. Indeed their cost near \(x_0\) is \(O(\epsilon+h^2/\sqrt\delta)\) by the annular count, including the central cluster, and the kernels themselves away from \(x_0\) converge against the difference measures uniformly in all parameters. Throughout, this use of weak convergence is justified by uniform approximation of compact continuous test families by finite nets and the uniform variation bound.

Third, in the leading kernel on all the local clusters we may replace each by its mass at the center with angular average of the supremum of the error \(o(1)\). The change in \(Q\) on the cluster is \(O(h^2)=o(\delta)\), and the numerator in (12) changes by \(O(h^2)\). The continuous branch therefore gives an absolute kernel difference at most \(C(h^2/\delta) W(v,x_l)\). The central error costs
\(O((h^2/\delta)h^2\delta^{-3/2})=O(h^{1/4})\).
The rest cost \(O((h^2/\delta)(1+|\log h|))\) by (11) and separation. The same computation with a fixed smooth cutoff near the foot is valid, with constants allowed to depend on that cutoff.

It follows that for the row eliminating the central mass,
\[
 \left\langle\sup_{s,\lambda}
 \left| (Y_j^- -\rho_j Y_j^+)(Z_j)
             -(Y^- -\rho_j Y^+)(Z_j)\right|\right\rangle_v=o(1).         \tag{14}
\]
Indeed after (9), (12), (13) and the replacements, the leading row is twice the layer with masses \(\bar M_l-\rho_j M_l\) minus the corresponding smooth reference row. The central mass vanishes. The local cost of the others tends to zero in the iterated limit by (11) and (4). For the smooth reference, \(\bar f(x_*)-\rho f(x_*)=0\). To see this, for every fixed small \(\epsilon\), test against continuous functions supported in \(B_\epsilon(x_*)\) with norm at most one, replacing the clusters by their masses, now just by uniform continuity. By (4) the variation of the limiting row on this disk is \(o(\epsilon^2)\) as \(\epsilon\downarrow0\). Continuity gives the assertion. Also \(f(x_*)\ne0\) since \(f(x_*)=-tq(b)+O(t^2)\). For a possible slow convergence of the row at \(x_0\), subtract its constant value there with a fixed smooth cutoff equal to one near the foot. That term tends uniformly to zero by the integration by parts just used for constants. What remains in the small disk is \(O(r)\) and costs \(O(\epsilon)\). Away from the disk the difference terms cancel in the limit by (2). This gives (14) without a rate in (2).

In contrast, the plus component alone obeys
\[
 \left\langle\sup_{\lambda\in L}
       |Y_j^+(Z_j(\delta,\lambda,v))-2 M_0 K(Z_j(\delta,\lambda,v),x_0)|
                                      \right\rangle_v=O(1+|\log h|).    \tag{15}
\]
For this estimate sum the absolute bounds \(C h^2/r_l^2\) for noncentral masses, integrate the smooth reference data by (11), and use (13) and the preceding error estimates. All terms away from the small disk are bounded. At \(s=\delta\) the isolated term in (15) has modulus
\[
       \frac{2|M_0|\,|\delta+\lambda|}
            {4\pi|\delta^2+2\delta\lambda|^{3/2}}
                         \ \ge\ c_2 h^2\delta^{-3/2}=c_2 h^{-1/4}.       \tag{16}
\]
In particular by Markov's inequality we can choose one angle for each large \(j\) with the supremum in (14) tending to zero and the supremum in (15) less than half of (16)'s lower bound. Thus the row is uniformly close at that angle throughout the small-\(s\) range, yet at its endpoint the plus component has no zero anywhere in \(L\).

**Following the common zero.** On the part \(s_1\le s\le t\) both components converge to the reference pair uniformly in complex neighborhoods of the indicated path, for all angles, by the layer representation, bounded weak convergence and compactness. This also holds in a fixed complex neighborhood of \(b\). There \(Y_j^+\) has a simple graph over a connected complex bidisk in tangential coordinates, after shrinking to fixed boxes. The real two-dimensional zero patch at \(b_j\) projects onto a real open set: the real normal direction is excluded from its tangent space by the nonzero normal derivative. The minus component therefore vanishes identically on that graph by the holomorphic identity theorem in the two coordinates. This conclusion does not use any lower bound for the size of the real patch.

Along (6) at the chosen angle the plus component consequently has a common root near \(\lambda_*(s,v)\) from \(s=t\) to \(s=s_1\). More explicitly, the simple reference zeros have a uniform isolating radius along the compact interval by their nonzero derivative and bounded second derivatives. The perturbed simple branches agree on overlaps by uniqueness, and the minus component evaluated on them vanishes along the interval by analytic continuation in \(s\), starting in the box around \(b\). At \(s=s_1\) this common zero is inside \(L\). On \(\delta\le s\le s_1\), (14) at the chosen angle, convergence of the reference frames and \(\rho_j\to\rho\) give exactly one simple zero in \(L\) of \(Y_j^--\rho_jY_j^+\), by Rouché's theorem with a uniform boundary margin. It continues the preceding common zero. In detail the row root is locally holomorphic in \(s\) even at the two endpoints since \(s>0\). At \(s_1\) its germ agrees with the previous root, which makes both fields vanish. By the identity theorem the plus component vanishes on this row root down to \(s=\delta\), contradicting (15)–(16).

Finally (5) implies (4): the absolute discrepancy at center \(l\) is bounded by \(C h^2(r_l^\gamma+h^\alpha)\) for some \(\gamma>0\), using the central lower bound. Summing on dyadic annuli gives \(O(\epsilon^\gamma+h^\alpha(1+|\log h|))\). For actual matches Rellich uniqueness gives the common exterior equality, and the second Dirichlet trace yields the real zero patches wherever exposed in the exterior of \(H\). If the complete walls tend to \(\Gamma\) in Hausdorff distance, the maximum in a small outward normal graph box need not itself be a graph. Exposure near \(b\) still follows when the walls enclose \(H\): the ray from \(b\) along its outward normal may meet distant parts of the solid, so instead use the normal segment from depth \(t/2\) to a fixed small positive offset, joining the latter through the exterior of a thin outer parallel of \(D\) to infinity. The initial endpoint lies on the inner side, being connected to \(H\) within the inner parallel solid at a smaller depth than \(t\), away from the converging walls. The final endpoint lies on the unbounded side. The last intersection on the segment is therefore exposed and tends to \(b\), with \(H\) at positive distance. For strict nesting of actual solids with \(\bar A_j\subset B_j\), exposure also holds on all of \(\partial B_j\) directly since the own exterior of \(B_j\) is connected. This proves the conclusions.


# Appendix II — Ball continuation and common analytic germ

# C139 — B_all: full physical closure and explicit predecessor interface

Complete author candidate for a new independent review. No C139 correct return exists at this freeze. The mathematical proof below uses the exact full-mode sphere field and the audited intermediate C138 positive-radius law; it does not apply the narrower final theorem T_sph as a black box. The full original C138 and C059 texts accompany this proof in the review packet with byte bindings.

## 1. Field, notation and exact imported statements

Let k>0, d∈S², a>0 and c∈R³. Put A=ka, r=|x-c|, t=kr, μ=(x-c)·d/r and z=tμ. Let j_l,y_l be the spherical Bessel functions with j_0(t)=sin(t)/t, y_0(t)=-cos(t)/t and the usual recurrence v_{l+1}=(2l+1)v_l/t-v_{l-1}; let h_l=j_l+i y_l and let P_l be the Legendre polynomial normalized by P_l(1)=1. Define

    a_l(A)=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (w/2)^m,
    B_A(t,z)=sum_{l=0}^∞ a_l(A) Q_l(i/t)P_l(z/t),
    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    W_A(t,μ)=V_A(t,tμ).                                      (1)

All sums retain every nonnegative angular degree. The Wronskian j_l y_l'−j_l' y_l=t^{-2} implies h_l(A)≠0 for every real A>0. On real t>0 the same function is

    W_A(t,μ)=sum_{l=0}^∞ (2l+1)i^l
        [j_l(t)−j_l(A)h_l(t)/h_l(A)]P_l(μ).                  (2)

The mathematical continuation of the ball's total field is

    Ũ_B(x)=exp(ik d·c) W_A(k|x-c|,(x-c)·d/|x-c|), x≠c.     (3)

The constant factor in (3) restores exactly p(x)=exp(ik d·x), with coefficient one. It does not change the incident data.

**P1 (complete response and continuation).** For every A>0, (1) is holomorphic on C*×C, (2) converges with every finite derivative on compact punctured real sets, and (3) is a real analytic solution of (Δ+k²)Ũ_B=0 on R³\{c}. Its restriction to r>a is the actual total field of the sound-soft ball. It is invariant under rotations about c+R d and equals p+O(1/r) in the real far region. In particular it is not identically zero. Define

    W_A^sharp(t,μ)=overline(W_A(overline(t),overline(μ))).      (4)

This is holomorphic on C*×C and equals the complex conjugate of W_A at real arguments.

P1's exact source is C138_PROOF_PACKET_002.md §§1–2, together with C059_P.md/C059_P_BODY.md §§1–2 and §6 for the real smooth convergence, outgoing condition and physical identification. These are all supplied in full. Their fixed commits, full paths and hashes are in DEPENDENCIES.md and SOURCE_CHECK_001.json. This is a scoped mathematical dependency, not an inference from their acceptance labels.

**P2 (positive-radius common-germ classification).** Fix any A>0. If a nonconstant holomorphic curve germ γ:(Δ,0)→C*×C satisfies W_A∘γ=W_A^sharp∘γ=0 and its t-coordinate at 0 is a positive real number b, then b=A. There is no upper bound assumed on b. There is no hypothesis concerning an obstacle, its position, its center, a proper coordinate projection, global sheet number, a single-valued radial graph, or removability at t=0.

P2 is precisely the intermediate conclusion of C138_PROOF_PACKET_002.md §§3–9, reconstructed below to check the claimed range. C138's separate physical §§10–11 and its final strictly nested T_sph are not imported for C139's physical comparison.

## 2. Reconstruction and scope audit of P1/P2

### 2.1 Full-mode estimates and the two phases

The elementary radial formulas used in the supplied proofs are

    j_l(t)=t^l/(2l+1)!! sum_{m≥0}
       (-1)^m t^{2m}/[2^m m! product_{r=1}^m(2l+2r+1)],
    h_l(t)=(-i)^{l+1}exp(it)Q_l(i/t)/t.                       (5)

The first follows by the radial ODE and the second by the recurrence and the l=0,1 initial values. Rodrigues' formula and integration by parts give exp(itμ)=Σ(2l+1)i^l j_l(t)P_l(μ), yielding (2). The finite expression for h_l gives the positive identity

    |h_l(A)|²=sum_{m=0}^l
      (2m)!(l+m)!/[4^m(m!)²(l-m)!] A^{-2m-2}.                (6)

For example, writing |A h_l(A)|²=Σb_m A^{-2m} in the differentiated radial ODE gives b_0=1 and b_m=(2m−1)[l(l+1)−m(m−1)]b_{m-1}/(2m), which proves (6). Its last term and the absolute series for j_l imply

    |a_l(A)|≤A exp(A²/6)(A²)^l/(l!)².                       (7)

For T=|t|>0 and M=2|z/t|+1, the Legendre recurrence gives |P_l(z/t)|≤M^l. The finite polynomial satisfies |Q_l(i/t)|≤(1+l/T)^l≤2^l[1+(l/T)^l] for l≥1. Using Σx^l/(l!)²≤exp(2√x) and Σx^l l^l/(l!)²≤exp(ex), including l=0, gives

    |B_A(t,z)|≤K_A(T,M),
    K_A(T,M)=A exp(A²/6)
       [exp(2√2 A√M)+exp(2e A² M/T)].                       (8)

These majorants sum uniformly on compact subsets of C*×C, so the series is holomorphic with all local holomorphic derivatives. The real composition in (3) is analytic even on the rotation axis away from c, since r is real analytic there. The separated summands satisfy Helmholtz, and compact derivative convergence passes the equation to the sum.

For physical identification, C059's full outgoing estimate uses (5): on r≥a, the term m=l−p in Q_l(i/(kr)) relative to its top absolute term at kr=A is bounded by (2A)^p/p!. Combined with (7) or the sharper double-factorial estimate, this gives a summable factorial majorant for r times every scattered mode, with any fixed derivatives gaining only polynomial factors in l. The series obeys radiation and cancels the whole trace at r=a. Exterior Dirichlet uniqueness identifies it with the ball field. On real t→∞, |μ|≤1, (8) also gives the uniform scattered bound O(1/t). Thus P1 retains the full outgoing response, including the infinite tail.

Define B_A^sharp by conjugating coefficients and replacing i/t with −i/t; the corresponding V_A^sharp is exp(−iz)−i exp(−it)B_A^sharp(t,z)/t. At a common zero of W_A and W_A^sharp, with g=(μ−1)t, their two equations give exactly

    exp(ig)=−i B_A(t,tμ)/t,
    exp(−ig)= i B_A^sharp(t,tμ)/t.                            (9)

Neither equation divides by an angular coefficient or by a derivative. Since each exponential is nonzero, both B factors are nonzero at that point. Taking the larger modulus in (9) gives

    T exp(|Im((μ−1)t)|)≤K_A(T,2|μ|+1).                       (10)

For |μ|≤R, this yields |t|≤H_A(R), where

    H_A(R)=max{1,A exp(A²/6)[exp(2√2 A√(2R+1))
                                  +exp(2e A²(2R+1))]}.

Indeed use T≥1 in (10), and otherwise T<1. Taking logarithms when T≥1, and using |(μ−1)t|≤1+|μ| when T<1, also gives

    |Im((μ−1)t)|≤L(1+|μ|),
    L=1+|log(2A)|+A²/6+4A+4e A².                            (11)

These bounds apply to every complex common zero, with no lower bound on |t|.

### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.

### 2.3 Compact comparison including arbitrary center ends

For any bounded μ-disk Ω, take

    K=closure in C² of { (μ,t)∈C : μ∈closure(Ω) }.

The local bound H_A makes K compact. Every point of K with t≠0 belongs to C by its relative closedness in M; only t=0 points can have been added. Suppose F is holomorphic on a neighborhood of the indicated nonzero portion of C, continuous on K, zero at all its added t=0 points, and |F|≤b_0 on C over ∂Ω. Then |F|≤b_0 over Ω.

To prove this, if |F(p)|>b_0 choose b'>b_0 with 0<b'<|F(p)|. Let N bound |μ|²+|t|² on K and choose ε>0 with εN<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+ε(|μ|²+|t|²), with log 0=−∞,

attains a finite maximum on K. It cannot attain it at a zero of F, a center end or over ∂Ω. Hence a maximum occurs at a nonzero point of C over Ω. On a nonconstant local branch through that point, log|F| is harmonic nearby and the squared-norm term has Laplacian 4ε times the sum of the squared coordinate derivatives. The pullback is subharmonic and has a local maximum, so would be constant. Its Laplacian is not identically zero on a neighborhood, since the branch is nonconstant. This contradiction proves the comparison. A ramified branch may have zero derivative at its origin; nonconstancy still makes the squared derivative nonzero somewhere arbitrarily nearby, which is all that the argument requires.

No sequence escapes to |t|=∞ over this disk. All t→0 limits are included, with no asserted continuation of W_A through them. This is the precise compactness used below.

### 2.4 Uniform radius bound

On |μ−1|≤R set L_R=L(R+2), g=(μ−1)t and

    F_R(μ,t)=tanh(πg/(8L_R))/(μ−1),
    F_R(1,t)=πt/(8L_R).                                     (12)

Equation (11) implies |Im g|≤L_R. The tanh argument has imaginary part at most π/8, so it has no pole on a neighborhood of this curve set and its modulus is at most 1, by

    |tanh(x+iy)|²=(sinh²x+sin²y)/(sinh²x+cos²y).

The apparent singularity at μ=1 is removable. In fact F_R=t ψ_R(g) with ψ_R holomorphic near 0. Thus F_R tends to zero at every added center point, including μ=1. On the base circle |F_R|≤1/R. The preceding comparison yields this bound throughout C over the disk. Fix a point of C and let R→∞. Using tanh w=w+O(w³) if μ≠1, or the displayed value in (12) if μ=1, gives

    |t|≤8L/π everywhere on C.                               (13)

This is a uniform bound without a proper projection or a global finite covering.

### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.

### 2.6 The positive constant equals A

For a common germ starting at t=b>0, the preceding argument makes t≡b on its carrying curve. The germ is nonconstant, hence its μ-coordinate is nonconstant; its image contains an open subset of C. The entire function W_A(b,μ) vanishes on that subset, so is identically zero.

For every fixed real s>0, (5) and the singular Frobenius series give

    j_l(s)=s^l/(2l+1)!! [1+O_s(1/l)],
    y_l(s)=−(2l−1)!! s^{−l−1}[1+O_s(1/l)].                   (14)

To retain the whole tail for the second assertion, its exact relative series is Σ_{m≥0}(−1)^m(s²/4)^m/[m!(1/2−l)_m]. For 1≤m≤floor(l/2), the absolute denominator product is at least (l/2)^m, so the sum after 1 is O_s(1/l); for larger m every half-integer factor has modulus at least 1/2, and the tail is bounded by Σ_{m>floor(l/2)}(s²/2)^m/m!=o_s(1/l). The analogous estimate for j_l follows immediately from (5).

For fixed A,b>0 and all sufficiently large l, the ratios are nonzero and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
       =(A/b)^{2l+1}[1+O_{A,b}(1/l)].                        (15)

If b≠A, its modulus tends to zero or infinity. Therefore the lth Legendre coefficient

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)−j_l(A)/h_l(A)]             (16)

cannot vanish for all sufficiently large l. Uniform convergence on μ∈[−1,1] and Legendre orthogonality contradict W_A(b,·)≡0. At b=A all coefficients vanish by (2). Thus b=A, proving P2 for the entire range b>0. Neither b<A nor c∈D occurs anywhere in this reconstruction. In the old C138 proof those assumptions enter only its separate physical use and final contradiction.


# Appendix III — Exposed contacts

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.


# Appendix IV — Two physical modes and dense hard mouths

# Dense physical hard ports approximate the entire complex conormal of a fixed outer obstacle

## Statement

Fix \(k>0,\ d\in S^2,\ p=e^{ikd\cdot x}\). There exist a fixed smooth outer ball \(D\), a fixed \(h>0\), and connected smooth sound-soft inner solids \(\bar C_n\subset D\) at distance at least \(h\) from \(\partial D\). Each complete wall and own exterior is connected. With \(W_n=D\setminus\bar C_n,\ \Gamma=\partial D,\ q=\partial_{\nu_D}U_D[p]\), one has
\[
\begin{gathered}
 \lambda_2(W_n)=\lambda_3(W_n)=k^2,\qquad
          \inf_n\min\{k^2-\lambda_1(W_n),\lambda_4(W_n)-k^2\}>0,\\
 \alpha_n^{-1}\partial_{\nu_D}\phi_{1,n}\longrightarrow\Re q,\qquad
 \alpha_n^{-1}\partial_{\nu_D}\phi_{2,n}\longrightarrow\Im q
                         \quad\text{in } C^\infty(\Gamma),             \tag{1}
\end{gathered}
\]
for some \(\alpha_n\downarrow0\) and a real \(L^2(W_n)\)-orthonormal basis of the *actual* double eigenspace. Thus the complete conormal projection residual tends to zero in every fixed smooth norm on the entire wall. It is strictly positive in \(L^2(\Gamma)\) at each finite stage. The physical inner traces on \(\Gamma\) tend to zero in \(H^{1/2}(\Gamma)\), and their complete far-field columns tend to \(F_D[p]\) in \(C^\infty(S^2)\). For both real quadratures the physical inner pressure blows up in the comparison shell, with
\[
     \inf_{\beta\in\mathbb R}
        \|\Re(e^{i\beta}U_{C_n}[p])\|_{L^2(W_n)}\ \ge c/\alpha_n .
                                                                    \tag{2}
\]
One fixed room ball lies in every \(W_n\).

The same approximation argument applies to a fixed analytic outer solid which has a sufficiently large interior core for the room device and the indicated collar continuation. A ball of sufficiently large radius suffices for every prescribed \(k\), and ensures strict inequality at every finite stage by the established sphere uniqueness theorem. The construction does not produce an exactly equal original pair. It removes the positive conormal separation of sparsely fed or successively isolated wall patches by placing a positive-thickness common fluid collar between a dense set of mouths and the measured complete wall. For any other fixed incident field the limiting trace is determined by the compressed outgoing boundary equation in the proof; in general it is nonzero.

## Proof

**The outer collar and a tunable interior room.** Choose a large ball \(D\) and a concentric slightly smaller ball \(K\). Write \(S=D\setminus\bar K,\ \Sigma=\partial K\). Choose the collar thickness sufficiently small that its mixed ground energy with zero condition on \(\Gamma\) and natural condition on \(\Sigma\) is above \(2k^2\), by the normal-direction Poincaré inequality. The physical sphere total continues analytically across \(\Gamma\) throughout this fixed thin collar, by analytic boundary regularity and Cauchy continuation. Put \(f=U_D[p]|_{\Sigma}\). If \(T\) maps the Dirichlet input on \(\Sigma\), with zero on \(\Gamma\), to the outward conormal on \(\Gamma\) of the free collar solution at \(k\), then
\[
                               Tf=q .                                \tag{3}
\]
Its Schwartz kernel \(K_S(x,z)\) on \(\Gamma\times\Sigma\) is real and smooth because these boundaries are separated. The functions \(\Re q,\Im q\) are linearly independent: a vanishing real combination on the exterior wall implies vanishing Cauchy data and a zero standing-wave quadrature in the whole exterior, impossible at infinity.

In the interior of \(K\), at a positive distance from \(\Sigma\), put three equal smooth rooms with fixed small *positive* connecting passages in a cyclically symmetric arrangement. Their union \(\Omega\) with the passages is a smooth connected regular neighborhood of a finite graph. Arrange that \(k^2\) is its double first excited Dirichlet energy and that the ground and fourth energy are strictly separated. Here is one construction: start with three disjoint congruent ball-type rooms with flat wall patches, join cyclically with slender positive-radius tubes, and permute the rooms by a rotation of order three. As the radii tend to zero the first three-dimensional spectral cluster converges to the three simple separate room ground states. This follows by strong \(L^2\) compactness of zero extensions and recovery of compact tests in each room. The simple positive ground state is invariant; the real nontrivial two-dimensional representation is the remaining summand and its energy is double. The fourth level stays separated. Freeze one small positive connection radius, and scale the whole connected room so its double energy is exactly \(k^2\). Thus even its *lower* spectral gap is now fixed and positive. Take \(D\) large enough to contain it.

In an orthonormal real basis \(u_1,u_2\) of this eigenspace write \(\boldsymbol\beta(y)=(\partial_\nu u_1(y),\partial_\nu u_2(y))\) on the room wall, with its outward normal. Choose a point \(y_1\) in a flat patch of one room where \(\boldsymbol\beta\ne0\); otherwise both states would have zero Cauchy data on that patch. Choose its two rotated copies \(y_2,y_3\). The three vectors \(p_j=-\boldsymbol\beta(y_j)\) have equal nonzero length and successive angles \(120^\circ\), up to the orientation of the real basis. In particular \(\sum p_j=0\) and \(\sum p_jp_j^T=\tfrac32|p_1|^2 I\). On the same three orbits, but clear of the future entry windows, reserve three disjoint smooth normal controls. For sufficiently small equal rotated bump supports around three points with conormals close to these vectors, their Hadamard matrices \(-\int h\,\boldsymbol\beta\boldsymbol\beta^T\) span \(\operatorname{Sym}_2(\mathbb R)\), since the three squares of the equiangular linear forms do. Denote their small independent parameters by \(t\), and the resulting domain by \(\Omega_t\); all entrance patches stay fixed. The spectral matrix of its isolated two-space, transported orthogonally to the reference two-space, has invertible three-variable derivative at \(t=0\).

**Positive sampling of the two prescribed real traces.** Write \(F(z)=(\Re f(z),\Im f(z))\). The smooth functions
\[
       w_j(z)=M+\frac{2}{3|p_1|^2}p_j\cdot F(z)
\]
are strictly positive for a fixed large \(M\) and obey \(\sum_j w_jp_j=F\) pointwise. At mesh index \(n\) choose a finite Riemann quadrature \(A_m>0,z_m\in\Sigma\) of sufficiently fine mesh. For every term use three distinct outgoing mouth locations \(z_{jm}\) very near \(z_m\), all distinct throughout the finite list, and three distinct entry locations \(y_{jm}\) in the small flat patches near \(y_j\). Make their displacements from the marked locations tend to zero with \(n\). Choose the mesh and displacements so the vector sum
\[
             \sum_{jm} A_m w_j(z_m)
                     [-\boldsymbol\beta(y_{jm})]\,K_S(\cdot,z_{jm})    \tag{4}
\]
approximates \((\Re q,\Im q)\) in each fixed \(C^a(\Gamma)\) as \(n\to\infty\). Indeed (3) and smoothness of the separated kernel give this convergence by ordinary surface quadrature. There are only two scalar target profiles, but every point on the outer observation wall is retained.

For the rest of the construction first fix one finite mesh. Label its entries by \(i=(j,m)\). Inside \(K\setminus\bar\Omega\), route disjoint smooth thin tubes from the flat room patches at \(y_i\) to the indicated distinct mouths \(z_i\) on \(\Sigma\). Finitely many arcs with these endpoints can be embedded disjointly in the connected three-dimensional complement by perturbing interiors, and can be straight near their endpoints. Avoid the three shape controls. Give the tubes very small positive widths of order \(\eta\), each with a flat *closed* entrance cap coincident locally with its room's planar patch and with an open distal mouth on \(\Sigma\) of radius \(O(\eta)\). At this comparison step a Dirichlet screen separates the two fluids at each coinciding flat cap. Let \(B_\eta\) be the exterior collar \(S\) with all these dead-end tubes included as fluid, but still sealed from \(\Omega\). All tube radii here are chosen at the fixed mesh before the smaller entrance windows below. The domains can be taken Lipschitz; the entry and observation regions are smooth, and smooth rounding away from them leaves the estimates unchanged. As \(\eta\to0\), the Dirichlet ground energy of \(B_\eta\) tends to \(\lambda_1(S)>k^2\), by weak-limit compactness, vanishing extra volume and recovery on \(S\). In particular its Green and Poisson solutions are positive for nonzero nonnegative boundary data at \(k^2\).

**The real response of one physical tube.** Denote by \(K_{B,i}(x)\), \(x\in\Gamma\), the normal derivative of the solution on \(B_\eta\) with a unit positive Dirichlet point distribution at its flat entrance \(y_i\) and zero boundary data elsewhere. It is smooth on the remote \(\Gamma\). There exist \(m_i>0\), possibly extremely small, such that at this fixed mesh
\[
                K_{B,i}/m_i\ \longrightarrow\ K_S(\cdot,z_i)
                                      \quad\text{in } C^\infty(\Gamma)
                                      \quad(\eta\to0).                 \tag{5}
\]
For detail restrict this positive Poisson solution to \(S\). Its nonnegative traces \(g_l\) on the small *open* mouths \(A_l\subset\Sigma\) give its complete input there. Put \(M_l=\int_{A_l}g_l\), \(M_{\rm tot}=\sum_l M_l>0\). At another mouth \(l\ne i\) the attached tube has homogeneous boundary conditions back to its sealed cap. Its real Dirichlet-to-Neumann operator \(Y_l\) on its mouth is nonnegative: with the mouth free, the thin tube has mixed ground above \(k^2\) by transverse Poincaré (bounded curvature, small radius, fixed scaled terminal rounding). Equivalently the rescaled short end pieces have positive mixed ground and the long thin part has the transverse estimate. Match its derivative to that of the collar, using opposite outward normals. If \(T_{lm}\) are the compressed blocks of the collar DtN on the inner plate \(\Sigma\) with zero upper data, the equation reads
\[
                (T_{ll}+Y_l)g_l=-\sum_{m\ne l}T_{lm}g_m .
\]
The off-diagonal kernels are bounded on these separated patches at this fixed mesh. The compressed \(T_{ll}\) has quadratic form at least \(c\eta^{-1}\|g_l\|_{L^2}^2\) for small \(\eta\). Indeed it is the elliptic order-one Dirichlet-to-Neumann form with positive principal symbol \(|\xi|_{\Sigma}\), up to an \(L^2\)-bounded lower-order contribution in local smooth charts; the fractional Poincaré inequality on traces supported in a disk of radius \(C\eta\) supplies \(c/\eta\). The latter follows by scaling the \(H^{1/2}\) difference integral against points outside a larger disk. Uniform smooth coordinates preserve the estimate. The mixed positivity of the whole thin collar is also available here. Consequently
\[
                      M_l\le C\eta^3 M_{\rm tot}\quad(l\ne i).
\]
Indeed the right side has \(L^2(A_l)\) norm at most \(C\eta M_{\rm tot}\), the inverse costs at most \(C\eta\), and another \(C\eta\) passes from \(L^2\) to mass. The traces at passive mouths lie in the zero-extended \(H^{1/2}\) trace space by local finite energy away from the driving point. One may first use smooth positive approximate point data at the active entrance and take their Poisson limit; on the remote mouths and \(\Gamma\) there is local regularity. Set \(m_i=M_{\rm tot}\). The normalized positive mouth measure has all but \(O(N\eta^3)\) of its mass within \(O(\eta)\) of \(z_i\), where \(N\) is the fixed number of tubes. Acting on it with the smooth kernel of \(T\) proves (5). Choose \(\eta\) small enough for the errors in (4), (5) with the finite positive weights to be below \(1/n\) in \(C^n\). It can also make the total added tube volume below \(1/n\). Freeze these real physical tube dimensions and their positive gains \(m_i\).

**Small window law and exact spectral fitting.** Open a circular window of radius \(a_i=\epsilon r_i\) in the previously closed flat interface at each \(y_i\). At fixed mesh the \(r_i>0\) are finite constants, to be specified. Initially allow the residual interface to be a zero-thickness Dirichlet screen; it will be replaced by positive smooth material at each finite stage. Let \(W_{\epsilon,t}\) be the open connected fluid chamber made of \(\Omega_t,B_\eta\) and these windows. Its Dirichlet spaces converge as \(\epsilon\to0\) to the direct sum of the two separated Dirichlet spaces. In a flat chart the traces from either side of the limiting screen vanish except possibly at one of the finitely many limiting window points, which has zero capacity. Equivalently, weakly bounded zero extensions in \(H^1_0(D)\) have zero traces on every fixed screen subpatch away from the centres, hence zero on the full interface. Compactly supported tests in either limiting fluid give recovery. The common parts outside the screens have fixed boundaries. Compact embedding on \(D\) then gives norm convergence of the compact Dirichlet resolvents after zero extension. This argument also applies to \(t\) converging, by fixed smooth charts.

The isolated double spectral cluster near \(k^2\) therefore has a continuous real \(2\times2\) matrix in moving orthogonal frames. For any sufficiently small fixed parameter ball about zero, the matrix minus \(k^2I\) converges uniformly on its boundary to that for \(\Omega_t\). One may construct its frame by projecting a continuous reference orthonormal frame and applying its positive Gram inverse square root. The degree of the limiting matrix map is nonzero by the three reserved controls. Hence one can select \(t_\epsilon\to0\) giving the exact matrix \(k^2I\); use successively smaller balls and smaller \(\epsilon\) if needed. The cluster remains first excited since \(B_\eta\) has no lower level and the adjacent gaps in \(\Omega\) are fixed. Choose its real orthonormal basis \(\phi_1,\phi_2\) tending in \(L^2\) to \(u_1,u_2\) on the fixed reference rooms.

We compute the conormal of these physical eigenfunctions to relative leading order. Use outward normals of \(\Omega_t\) and \(B_\eta\) at the windows. For a chosen eigenfunction \(\phi\) let \(a\) be its orthogonal projection, on \(\Omega_t\), onto the *two-state cluster of \(\Omega_t\)* near \(k^2\). Its conormal is smooth on each flat entry chart; for \(\phi_j\) this conormal tends there in smooth norms to \(\partial_\nu u_j\). Let \(g\) be the trace on the windows extended by zero on the rest of the two face boundaries. The exact interface equation, tested on those windows, is
\[
             (\Lambda_{\Omega_t}^{\perp}(k^2)+\Lambda_{B_\eta}(k^2))g
                                      =-\partial_\nu a .              \tag{6}
\]
Here the first operator gives the conormal of the solution with input \(g\), orthogonal to the selected two-state cluster, whose interior residual projects to zero on the orthogonal complement. The restriction \(\phi-a\) is exactly that solution. This definition stays regular even when \(k^2\) is a reference room eigenvalue. On the other side the ordinary Dirichlet problem is nonresonant.

In the fixed flat coordinates of the windows the operator in (6) is \(2|D_{y'}|\) on each local zero-extended trace, plus a jointly \(L^2\)-bounded remainder, including all interactions between distinct fixed patches. Here \(|D_{y'}|\) is the full two-dimensional Fourier multiplier. For clarity, the negative-energy reference DtN has the stated single-side principal part: the flat half-space Poisson solution for \(-\Delta+1\) has multiplier \(\sqrt{1+|\xi|^2}\), differing from \(|\xi|\) by a bounded multiplier. Localizing inside the flat region gives smoothing errors on a smaller patch separated from the cutoff derivatives, by the local Poisson parametrix. Equivalently its inverse Fourier Poisson kernel is smooth away from the source diagonal, and correcting the cut solution's distant residual with the bounded volume inverse gives a smooth error on the observed flat patch. Changing to \(k^2\) with the two-state cluster removed adds an \(L^2\)-bounded map there: from the negative-energy Poisson solution \(P_{-1}g\), remove its cluster projection and apply the bounded complementary volume inverse at \(k^2\) to \((1+k^2)P_{-1}g\). The negative-energy Poisson operator on these protected patches maps \(L^2\) boundary data to bounded \(L^2\) volumes, by the local half-space representation and distant correction, and the complementary volume inverse has \(L^2\) conormal locally on the smooth patches by boundary regularity. The same argument on \(B_\eta\) uses the full, bounded inverse. Remainder constants can depend on the finite mesh and its fixed tubes but are uniform for \(t\) near zero and \(\epsilon\) small.

There is a positive constant \(c_*\), the same for every circular window, such that
\[
      \epsilon^{-3}\int_{|y-y_i|<a_i}g(y)\,dy
                     = -c_* r_i^3\,\partial_\nu a(y_i)+o(1),
      \qquad \|g\|_{L^1(\mathrm{all\ windows})}=O(\epsilon^3).        \tag{7}
\]
Indeed set \(g(y_i+a_i v)=a_i G_i(v)\), with \(G_i\) zero extended from \(B_1^{(2)}\). The compressed multiplier scales to \(2|D_v|G_i\). The inverse of its Dirichlet trace form on the unit disk is bounded on \(L^2\), by the fractional Poincaré inequality. Before scaling, its direct sum on the physical windows costs \(O(\max_i a_i)\) in \(L^2\), so the \(L^2\) remainder in (6) is absorbed by a Neumann estimate. Equivalently the weighted product after scaling differs from the diagonal disk equations by \(O(\epsilon)\) at this fixed mesh, since all \(r_i\) are fixed positive constants. The smooth right side tends to its central value uniformly on each patch. Thus \(G_i\to-\partial_\nu a(y_i)(2|D|_{B_1})^{-1}1\) in \(L^2(B_1)\), in the sense of a norm error tending to zero for the varying coefficients displayed. Its integral constant \(c_*=\langle1,(2|D|_{B_1})^{-1}1\rangle\) is strictly positive by positivity of this invertible energy form. This proves (7).

On \(B_\eta\) the field is exactly the Poisson response to \(g\). Pair (7) with the real kernel from the separated windows to the full \(\Gamma\); smoothness bounds the replacement of a window by its centre in every fixed observation norm. It follows that, for the orthonormal eigenbasis,
\[
    \epsilon^{-3}(\partial_\nu\phi_1,\partial_\nu\phi_2)|_\Gamma
          \ \longrightarrow\
            \sum_i -c_*r_i^3\,\boldsymbol\beta(y_i)\,K_{B,i}
                        \quad\text{in }C^\infty(\Gamma)               \tag{8}
\]
at this fixed layout. Set \(r_{jm}^3=A_m w_j(z_m)/(c_*m_{jm})\). These positive numbers are chosen *after* the tube gains were fixed. The smallness of the true windows can be chosen arbitrarily far below all fixed scales, irrespective of these radii multipliers. Combining (4), (5) and (8) gives the desired full conormal convergence. At each index choose \(\epsilon=\epsilon_n\downarrow0\) small enough for error below \(1/n\) in the fixed \(C^n\) requirements, and put \(\alpha_n=\epsilon_n^3\). The room geometry perturbations and spectral fits can be made arbitrarily small at each fixed layout.

**Positive smooth material at every stage.** Here are details for returning from the auxiliary windows to ordinary obstacles without loosening the precise spectral equation. At fixed finite layout and holes, the hard complement in \(\bar K\) consists of a connected bulk with the perforated flat cap diaphragms connected to it along their outer rims. Smoothly thicken these screens to positive thickness, with rounded window passages, and round any remaining edges outwards into the fluid by arbitrarily small amounts. This can also be done by shrinking the room and pipe slightly off either side of the screen, passing through each positive-radius window by a short smaller smooth channel. Take smooth hard neighborhoods from outside, with all compact subsets of the old open fluid eventually retained. There is positive clearance from \(\Gamma\); all rounding near \(\Sigma\) can stay, for example, inside the inner half of the outer collar. Every such finite body is connected. Before rounding, removing the rooms and open pipes from the inner ball amounts to removing a regular neighborhood of a connected finite embedded graph with some ends on the sphere; its solid complement is connected in three dimensions, as seen by perturbing paths off the graph and pushing them to the boundary of its regular neighborhood. The room walls and outer core wall are connected through the first open bore, and each further bore attaches along two boundary disks in their connected wall. Additional finite handles in the interior room preserve connectedness. Rounding and sufficiently small diaphragm thickening preserve the passages and these properties. The ambient fluid outside the resulting hard body communicates with the entire room through the open pipes. Its wall is one-sided, smooth, compact and connected. The outer detector remains the *same ball*.

At fixed mesh, fixed \(\epsilon\), the Dirichlet spaces of these smooth chamber approximations converge to the formal screen chamber. Indeed the smaller fluid spaces are contained in its \(H^1_0\) space (also on its screens), and every compact interior test eventually fits. Similar constructions for the control family are obtained by the same diffeomorphisms away from all entrances. One can combine smoothing directly with the preceding degree: on a small control ball the matrix for sufficiently small \(\epsilon\) and sufficiently thin positive screens has the same nonzero degree as that of \(\Omega_t\). To preserve (7) and (8), at the already fixed layout first choose a small control ball about zero, then take \(\epsilon\) small enough for the window estimates uniformly on that ball whenever its two-cluster is fitted at \(k^2\), and a small positive smoothing with the same degree. More precisely, at fixed \(\epsilon\) every accumulating sequence of smoothed fitting parameters in the closed ball as smoothing tends to zero gives an exact formal window fit; norm spectral convergence and the common smooth exterior collar give convergence of its two normalized conormals on \(\Gamma\). For all small \(\epsilon\) these formal fits have \(t\to0\) on shrinking control balls and satisfy (8) with uniform error by (6)–(7). One may therefore choose a sufficiently thin *positive* smoothing and an exact fit whose normalized conormal error from (8), including the factor \(\epsilon^{-3}\), is as small as required at that stage. Bases are identified by the orthogonal transport of the reference projections. This diagonal argument needs no inverse bound at a multiple zero of an already smoothed parameter map. The fourth and first gaps persist by spectral convergence. The embedded room has a common interior ball throughout, and all inner bodies stay at least one half of the fixed collar thickness from \(\Gamma\).

**Recovering the physical column from the full conormal fit.** We include this step because an interior resolvent of the physical smaller obstacle can be large. On the final smooth shells the zero-extended Dirichlet resolvents at energy \(-1\) converge in norm to the direct sum for \(\Omega\) and \(S\). The weak-limit property follows from local vanishing outside the closures of these two disjoint fixed open sets: the added pipe fluid has total volume tending to zero, the room controls tend to zero, and smoothing can be chosen with vanishing excess volume. For a bounded-energy sequence strong spatial \(L^2\) compactness rules out residual mass on those vanishing-volume sets. The two smooth limiting walls identify the zero-trace spaces, and compact tests in either retained region give recovery. Norm convergence follows by applying this argument also to weakly convergent unit volume loads and using Rellich compactness. The two-mode projections converge to those of \(\Omega\), and the Dirichlet inverses at \(k^2\) restricted to their orthogonal complements converge in volume operator norm to the gapped inverses on \(\Omega^\perp\) and \(S\), by the spectral calculus and the uniform two-sided gap.

Let \(L_n:H^{1/2}(\Gamma)\to H^{-1/2}(\Gamma)\) be the shell's regularized DtN on \(\Gamma\): use the extension orthogonal to the two selected shell eigenstates whose volume residual projects to zero on their orthogonal complement. Let \(L_S\) be the ordinary collar DtN with zero trace on \(\Sigma\), for input on \(\Gamma\). Then \(L_n\to L_S\) in this operator norm. For a verification use the fixed collar solution for each input on \(\Gamma\), cut off before the inner half of \(S\). Its residual is a smooth volume source supported a fixed positive distance from \(\Gamma\), bounded in \(L^2\) by the input \(H^{1/2}\) norm. Subtract the complementary inverse of this residual, and remove the two-state projection of the initial extension. This gives the stated regularized extension. The volume inverse and projection convergences above are uniform on the bounded inputs. In the common neighborhood of \(\Gamma\) the difference from the limiting construction has zero trace; its volume equation may have the residual projection onto the two-state cluster, whose \(L^2\) norm tends uniformly to zero since the initial residual is supported in \(S\) and the limiting projection vanishes there. Local boundary regularity yields convergence of conormals. The limiting construction is precisely the actual collar solution, proving the assertion.

Write \(b_{j,n}=\partial_\nu\phi_{j,n}|_\Gamma\), \(\mathcal B_n=\operatorname{span}_{\mathbb C}\{b_{1,n},b_{2,n}\}\), and let \(P_n\) be the \(L^2(\Gamma)\)-orthogonal projection onto its annihilating complement. By (1), the projections converge in both \(H^{1/2}\) and \(H^{-1/2}\) operator norms to \(P\), the corresponding projection for \(\operatorname{span}\{\Re q,\Im q\}\). Indeed use the two normalized smooth functions and their invertible limiting Gram matrix in the finite projection formula. Let \(T^+\) be the outgoing DtN on the exterior of \(D\), with normal pointing out of \(D\). For \(g_n=U_{C_n}[p]|_\Gamma\) the compatibility condition for shell Dirichlet data and continuity of the conormal give exactly
\[
    P_n g_n=g_n,\qquad
    P_n(L_n-T^+)g_n=P_n q .                                          \tag{9}
\]
For the first equation test the homogeneous interior solution against either shell eigenfunction with zero boundary values. For the second, its general conormal is \(L_ng_n+\sum c_j b_{j,n}\), whereas the physical exterior conormal is \(q+T^+g_n\).

The limiting compressed map \(P(L_S-T^+) : P H^{1/2}\to P H^{-1/2}\) is invertible. It is Fredholm of index zero: on the uncompressed spaces the positive elliptic principal symbol is \(2|\xi|\), the difference of interior and exterior real principal symbols with the chosen common normal. A coercive order-one reference with the same symbol and its compression have index zero by the positive form on the finite-codimension space; the lower-order difference is compact. If the compressed image vanishes, pair with its input \(g=Pg\). The real self-adjoint collar DtN contributes no imaginary part, so the outgoing flux of \(T^+g\) is zero. Rellich gives \(g=0\). This proves invertibility. Norm convergence of \(P_n,L_n\) transports the bounded inverse to the nearby compressed spaces, identifying them by the near-identity projection isomorphisms (or stabilizing both maps by the identity on their smooth two-spaces). Since \(P_n q\to0\), (9) gives \(g_n\to0\) in \(H^{1/2}\). The exterior of the fixed ball maps that norm continuously into every fixed far-observation \(C^a\) norm, giving convergence of the full physical column.

In the unprojected conormal equation \(\sum c_{j,n} b_{j,n}=q-(L_n-T^+)g_n\to q\) in \(H^{-1/2}\). The independent normalized limits in (1) imply \(\alpha_n(c_{1,n},c_{2,n})\to(1,i)\). These coefficients are those of the actual inner pressure on the orthonormal shell states, because the regularized extension is orthogonal to them. Orthogonal projection to those states gives (2). For any other fixed incident field, the same norm-convergent inverse in (9), with its own \(q_D\), gives limiting exterior trace \(g\in P H^{1/2}\) satisfying \(P(L_S-T^+)g=Pq_D\); in particular \(g=0\) if and only if \(q_D\in\operatorname{span}_{\mathbb C}\{\Re q,\Im q\}\). Finally the fixed ball is uniquely determined against every original obstacle by this single plane, including at arbitrary \(k\), by [the hard ellipsoid realization theorem](./ellipsoid-hard-realizers-and-convex-stability-v2.md). Our \(C_n\) lie a fixed positive distance inside it, hence their columns differ strictly. If \(q\) belonged to \(\mathcal B_n\), gluing the corresponding shell eigenfunction to the physical exterior solution would give exact equality. The finite-dimensional range is closed, so its conormal distance is strictly positive at every index, as asserted.
