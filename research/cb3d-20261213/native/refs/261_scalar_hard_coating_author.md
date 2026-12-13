# A thin repulsive scalar coating or a thin connected hard construction must become a complete opaque sphere

**Status.** Author-side theorem. It tests the removal of the common anisotropic layer from [the two-wall construction](resume-passive-double-wall-08.md). Part H concerns actual homogeneous-fluid CB obstacles. The fully opaque limit remains possible under the necessary conditions proved here. General CB is OPEN and NOT_LEAN_FORMALIZED.

Fix the prescribed \(k,d\) and take \(d=e_z\) by rotation. There are radii \(0<a<b<R\) with the following properties.

**S. Real nonnegative scalar potentials.** Suppose \(V_j\ge0\) are smooth real scalar potentials, supported in \(\{R-\epsilon_j<r<R+\epsilon_j\}\), with \(\epsilon_j\downarrow0\). Their heights, angular oscillations and masses are unrestricted. Use the same \(V_j\) for the two sound-soft balls \(B_a,B_b\) in \((\Delta+k^2-V_j)U=0\). If their original unit-plane full complex far fields agree for every \(j\), then both totals, extended by zero in their cores, converge strongly in \(H^1\) on bounded balls to
\[
   U_*=\begin{cases}0&r<R,\\ U_R^0&r>R,\end{cases}                     \tag{1}
\]
where \(U_R^0\) is the ordinary sound-soft radius-\(R\) sphere's field. Their far fields converge uniformly to that sphere's pattern. For either total \(\int V_j|U_j|^2\to0\). For every nonempty open angular cap \(C\subset S^2\),
\[
       \int_{\{\widehat x\in C\}} V_j(x)\,dx\longrightarrow+\infty.    \tag{2}
\]
The associated quadratic forms converge in the Mosco sense to the Dirichlet form with a complete hard sphere \(\partial B_R\), in addition to the original fixed core. In particular the fixed nonzero inner field and fixed exterior of packet 08 admit no arbitrarily thin flat-Laplacian repulsive scalar replacement.

**H. Actual connected hard bodies in homogeneous air.** Let \(D_{a,j},D_{b,j}\) be original smooth CB materials with \(\overline{D_{a,j}}\Subset D_{b,j}\). Suppose for \(c=a,b\) that
\[
 B_c\subset D_{c,j},\qquad
 \overline{D_{c,j}}\subset
   \overline B_{c+\epsilon_j}\ \cup\
   \{R-\epsilon_j\le r\le R+\epsilon_j\}\ \cup\ T_{c,j},               \tag{3}
\]
where \(T_{c,j}\) are compact subsets of one fixed housing ball with Newtonian capacity tending to zero. Different outer structures and different connecting solids are allowed. If the full far fields for the original single plane agree for every \(j\), (1) and the far-field convergence hold for both true totals. The zero-extended hard energy spaces converge in the Mosco sense to the form with their respective central core and the **entire** Dirichlet sphere \(\partial B_R\). In particular no open angular window of fixed size can persist through the outer layer along a matching subsequence even on one side, apart from the vanishing-capacity sets in (3). The materials and their own fluids may be connected at every finite stage.

## The homogeneous chamber and the choice of radii

Let \(a>0\) be sufficiently small, and \(b\) the first zero beyond \(a\) of the real degree-one radial solution \(L\) with \(L(a)=0,L'(a)=1\). Choose \(a\) so \(kb\) is below the first positive zero of \(j_2\). Indeed the determinant \(j_1(kr)-[j_1(ka)/y_1(ka)]y_1(kr)\) converges to \(j_1(kr)\) on positive compact radial intervals as \(a\downarrow0\). Its sign change near the first simple positive zero of \(j_1\) gives an upper bound on \(b\) strictly below the first zero of \(j_2\), since the first angular radial eigenvalue increases strictly with angular degree by the centrifugal term and the min-max principle. No identification of the first moving zero beyond this upper bound is required.

Only degree one can occur in a homogeneous Helmholtz solution of the Dirichlet shell \(a<r<b\). For \(\ell\ge2\), extension of a radial mode by zero into the full ball and the degree-\(\ell\) first radial Rayleigh bound exclude eigenvalue \(k^2\). Degree zero would require \(k(b-a)\in\pi\mathbb Z\), which contradicts the degree-one determinant, as calculated from \(j_1,y_1\) at the end of packet 08. Thus the solution on the shell is \(L(r)v_1\cdot\omega\) for some \(v_1\in\mathbb C^3\). If a connected free annulus around \(r=b\) is also present, this explicit field continues across it by uniqueness on a connected open set.

Choose \(R\) strictly between \(b\) and the next zero of \(L\), and such that \(k^2\) belongs to neither Dirichlet spectrum of \(c<r<R,\ c=a,b\). This is possible because in each angular order the real radial solution with an initial zero at \(c\) has a discrete sequence of zeros in \(R>c\), and there are countably many orders. This fixes the geometry before choosing \(V_j\) or the bodies.

## Energy and the limiting angular current

All fields in the proof are zero-extended through their own soft solids. Fix a ball \(B_T\) enclosing all structures with clearance. The truncated true total has the usual inhomogeneous outgoing Dirichlet-to-Neumann condition on \(\partial B_T\) for \(p\). In S use the energy norm squared \(\|u\|_{H^1(B_T)}^2+\int V_j|u|^2\); in H omit the potential term. These norms of the totals are bounded uniformly in \(j\), even before using pair equality.

Otherwise divide by norms tending to infinity. A subsequence has a weak \(H^1\), strong \(L^2\) limit, also strongly convergent in \(L^2\) on the fixed outer sphere by compact trace. On \(r>R\) the limit is a homogeneous outgoing solution. Indeed all obstacles are contained below \(R+\epsilon_j\) except for the sets \(T_{c,j}\) in H. For any smooth compact test supported off the central core and \(\partial B_R\), replace the test by \(\varphi(1-\eta_j)\), where \(0\le\eta_j\le1\) equals one near \(T_{c,j}\) and \(\|\eta_j\|_{H^1(B_T)}\to0\). Such cutoffs follow from Newtonian capacity and the three-dimensional Sobolev inequality. The modified test tends strongly to the desired one and misses all hard walls. An identical argument works for tests up to \(\partial B_T\) because \(T\) exceeds the housing radius by a fixed positive margin. In S all tests away from the shrinking annulus see the free equation directly. The outgoing boundary condition passes to the normalized limit by boundedness of the fixed sphere map; its inhomogeneous term tends to zero.

The imaginary part of the variational identity shows that the imaginary outgoing flux on \(\partial B_T\) tends to zero. To identify its limit, the traces and radial derivatives converge smoothly on a sphere between the fixed housing and \(\partial B_T\), by free local elliptic regularity. The flux there equals zero for the total fields at every \(j\), by real coefficients and homogeneous soft walls. The normalized limit is purely outgoing, so Rellich gives zero everywhere outside \(R\). On \(c<r<R\) it is free Helmholtz, by the preceding cutoff tests. It has zero traces on \(r=c,R\) by its global \(H^1\) regularity and zero values in \(B_c\) and outside \(R\). Nonresonance gives zero inside too. The real energy identity now forces the normalized energy norm to zero. Here one can use \(\Re\langle\Lambda_T g,g\rangle\le C\|g\|_{L^2(\partial B_T)}^2\), from the outgoing sphere eigenvalues \(k h_\ell^{(1)\prime}(kT)/h_\ell^{(1)}(kT)=-(\ell+1)/T+O(1)\). This contradicts normalization.

Extract subsequential weak limits \(u_a,u_b\) of the unnormalized bounded true fields. They are free in their respective \(c<r<R\) annuli and in \(r>R\), with the true plane plus outgoing condition outside. They agree for \(b<r<R\) and \(r>R\). In S, equality of far fields, Rellich and continuation through the common smooth potential in \(G_{B_b}\) give equality there already for finite \(j\). In H, strict nesting similarly gives equality on the whole connected exterior of \(D_{b,j}\). On compact subsets off the limiting core and outer sphere only \(T_{b,j}\) can interfere, of volume tending to zero by Sobolev and capacity. The differences supported there converge to zero locally in \(L^2\) by the uniform \(H^1\) bound and Hölder. Thus equality passes to both free regions. As \(u_b=0\) in \(B_b\), \(u_a\) has zero trace on \(r=b\). The chamber calculation shows that throughout \(a<r<R\),
\[
      u_a=L(r)f(\omega)/L(R),\qquad f(\omega)=v\cdot\omega .
\]
The outer field must be \(u_o=U_R^0+W_1(r)f\) by uniqueness for the outgoing Dirichlet trace \(f\) of \(u_o-p\) after accounting for the plane; equivalently add the outgoing Dirichlet lift of \(f\) to the zero-total-trace solution \(U_R^0\). Here \(W_1=h_1^{(1)}(kr)/h_1^{(1)}(kR)\).

For every real compactly supported smooth \(\psi\), the actual inner total satisfies \(\int \Im(\overline{U_{a,j}}\nabla U_{a,j})\cdot\nabla\psi=0\). This is the imaginary part of its equation tested against \(\psi\overline U_{a,j}\); in H zero extension gives the same identity across every true hard surface. Weak gradient convergence and strong \(L^2\) convergence suffice to pass this distributional identity to \(u_a\). Its interior radial current vanishes pointwise, since \(L,L'\) are real. The current has no jump in its normal component across \(r=R\), by integration on the two smooth sides. With \(q_R=\partial_rU_R^0(R,\cdot)\), this gives
\[
        \Im(\bar f q_R(\omega_z))+\Im(W'_1(R))|f|^2=0
                       \qquad \text{on }S^2 .                           \tag{4}
\]
The coefficient of \(|f|^2\) is strictly positive by the outgoing Wronskian. On the equator \(\omega_z=0\), apply (4) at \(\omega,-\omega\) and add. The linear terms cancel whereas the quadratic terms agree. Hence \(v_x=v_y=0\). If \(f=c\omega_z\) with \(c\ne0\), (4) implies \(\Im(\bar c q_R(\mu))= -\Im(W'_1(R))|c|^2\mu\) on \([-1,1]\). All Legendre coefficients of \(\bar c q_R\) in orders \(\ell\ge2\) must consequently be real. Its order-\(\ell\) complex coefficient before multiplying by \(\bar c\) is
\[
       -\frac{ik}{(kR)^2}\frac{(2\ell+1)i^\ell}{h_\ell^{(1)}(kR)} .
\]
It is nonzero. Consecutive coefficients cannot have a real ratio for all large \(\ell\). For fixed \(x=kR>0\), \(j_\ell(x)\sim x^\ell/(2\ell+1)!!\) and \(y_\ell(x)\sim-(2\ell-1)!!/x^{\ell+1}\), by the fixed-argument Bessel power series. The argument of \(h_\ell^{(1)}(x)\) thus tends to \(-\pi/2\), while the factor between consecutive incident phases is \(i\). This contradicts the required reality, so \(v=0\). Every subsequential limit equals (1).

On an intermediate sphere outside the fixed housing the true Cauchy data converge smoothly by free interior elliptic regularity, and the far fields converge uniformly by the outgoing representation. Integrating the real energy identity there, its outer boundary term converges to that of \(U_R^0\), and the volume \(L^2\) term to that of (1). Equality of the limiting energy and weak lower semicontinuity give strong gradient convergence and, in S, \(\int V_j|U_j|^2\to0\). Larger fixed balls use the exterior representation. These arguments hold for both totals.

## The complete hard limit and ordinary hard replacements

For either approximating form let \(w_j\in H^1_0(B_T)\) have bounded energies and converge weakly in \(H^1\) to \(w\), extending by zero in the actual hard sets. On a small neighborhood of the limiting sphere test the actual equation by \(\psi\bar w_j\) for arbitrary smooth \(\psi\) supported there. In S its potential term tends to zero by
\[
       \left|\int V_j U_j \psi\bar w_j\right|
                 \le\|\psi\|_\infty
                       \left(\int V_j|U_j|^2\int V_j|w_j|^2\right)^{1/2}.
\]
In H the test already respects the complete actual wall. The strong \(H^1\) convergence of \(U_j\) just proved gives
\(\int_{\partial B_R}q_R\psi\,\operatorname{Tr}\bar w=0\) after integrating by parts in the outer region of (1). The axisymmetric \(q_R\) is real analytic on the sphere and not identically zero, by its explicit nonzero coefficients. Its zero set has area zero. Thus \(w\) has zero trace on the full sphere. It vanishes also in its fixed core \(B_c\). This proves the lower Mosco inequality, with the ordinary lower semicontinuity for the Dirichlet integral. A bounded-energy sequence converging weakly only in \(L^2\) has the required weak \(H^1\) subsequence by coercivity of the shifted forms.

Conversely every energy function vanishing in \(B_c\) and with zero trace on \(\partial B_R\) can be strongly approximated in \(H^1_0(B_T)\) by smooth functions supported away from \(\bar B_c\) and \(\partial B_R\), by Dirichlet density on the two smooth domains. Each fixed such function misses the shrinking layer and core thickening eventually. In H multiply it by \(1-\eta_j\) to remove the tethers with vanishing \(H^1\) cost. A diagonal subsequence of approximants gives recovery along the full sequence. This proves the stated Mosco limits.

For (2), fix a smooth \(\psi\) supported over the given cap near \(r=R\) such that \(\int_{\partial B_R}\psi q_R\ne0\), using nonvanishing on some subpatch. In S the unweighted volume terms in the true weak equation converge to this nonzero wall source up to sign. Thus \(\liminf|\int V_jU_j\psi|>0\). The Cauchy–Schwarz bound just displayed with \(w_j=1\) on the support shows that the mass on the cap must diverge. In H an open radial window through the shrinking outer material on any fixed cap, except for vanishing-capacity sets, would admit smooth tests with nonzero limiting trace there by the same cutoff argument. This contradicts the lower Mosco condition.

There is also an exact fixed-geometry restriction, independent of thinness or potential sign. Retain the complete homogeneous annulus about \(a<r<b\). If scalar or anisotropic additions separated from this annulus leave a connected **homogeneous open passage** from it to an unbounded free exterior neighborhood, the finite spherical-mode germ \(L(r)v_1\cdot\omega\) in the annulus continues as that same explicit solution all along the passage. This solution is defined on all \(r>0\) and decays as \(O(r^{-1})\) at infinity. A unit plane plus an outgoing scattered field cannot equal it there. In particular a common ordinary outer Dirichlet assembly separated from the two spherical cores cannot replace the coating while retaining connected complete fluid and both intact zero spheres. A physical material connector crossing the comparison annulus destroys that exact free annulus; assertion H treats such connectors of vanishing capacity without imposing the finite-mode equation on the individual perforated chambers.

These conclusions give an obstruction with arbitrary nonnegative scalar heights and actual connected hard competitors. They leave open scalar coatings of finite thickness without a homogeneous passage, degenerating hard layers with a completely opaque limit, and changes of the central zero-wall geometry.
