# The true field of the intersection material controls the moving-envelope objective

This author proof for CR VI concerns the one-room mirror geometry of G1. It supplies a quantitative test when the exposed arm is released. One can keep the buried arm fixed and recompute the entire pressure objective for different exposed arms. Up to bounded factors this amounts to evaluating one actual incident-plus-outgoing field on the new test face. The intersection material used for that field is an auxiliary Lipschitz obstacle, with a \(3\pi/2\) exterior angle. The proof handles the missing edge regularity for the operator estimate.

## K1. Result

Work at \(k=1\), with \(M(x,y,z)=(-x,y,z)\) and unit incident field \(p=e^{iz}\). Use exactly the assumptions, domains and signs of G1 in the two-sided trace proof. Put
\[
         D=A\cap B,\qquad G_D=\mathbb R^3\setminus\overline D .
\]
Its boundary is \(I\cup MI\cup\Gamma\). Indeed away from the seam the partition and the definition of the buried face give precisely these two open boundary pieces, and the crossing has one quadrant of intersection at the seam. Locally the closure of the open intersection is the intersection of the closures, by transversality there and by the smooth sides elsewhere. The exterior consists of \(E,Q,MQ,\Sigma,M\Sigma\), with the two open faces joining the respective adjacent open pieces. In particular it is connected. The boundary is Lipschitz, with exterior angle \(3\pi/2\). We use its genuine sound-soft total \(Y\), defined using the exact same incident plane and the Sommerfeld condition. It satisfies \(Y\circ M=Y\) by uniqueness. No smoothness condition on this auxiliary material beyond those stated is needed.

Write \(X=L^2(\Sigma;\mathbb C)\). For \(h\) smooth and compactly supported on the open face, solve the **outgoing, zero-incident** problem on \(G_A\) with value \(h\circ M\) on \(M\Sigma\) and zero value on \(I\). Define \(P h\) as its trace on \(\Sigma\). The map extends boundedly to \(X\), and
\[
       \|P\|_{\rm ess}\le 1/\sqrt 2,\qquad
       \mathrm{Id}-P:X\longrightarrow X
                     \text{ has a bounded inverse}.                    \tag{K1}
\]
The physical trace \(\chi_c=U_A|_\Sigma\) satisfies
\[
        \chi_c=(\mathrm{Id}-P)Y|_\Sigma,\qquad
        K^{-1}\|Y|_\Sigma\|_2\le\sqrt\Phi
                          \le K\|Y|_\Sigma\|_2 .                         \tag{K2}
\]
The objective uses the current envelope total \(Z\), its true conormal, and both room problems of G1, including all Dirichlet resonances. The constants are uniform on compact smooth families with fixed positive margins as in G7, using a continuous bounded coercive impedance prescription after surface pullback. In particular a fixed choice \(C=i\,\mathrm{Id}\) is available. If the buried arm and its mirror are unchanged then the auxiliary obstacle \(D\) and its total \(Y\) are unchanged. Both inequalities hold for every such exposed-arm change retaining the hypotheses. In contrast the envelope \(O\), the surface \(\Sigma\), the operator \(P\), and the actual pressure used in \(\Phi\) generally change.

## K2. The one-sided transfer at the seam

Use the smooth physical wall of \(A\), its outward material normal \(N\), and the solution map \(\mathscr P_A\) of B3 from arbitrary wall values to the interior test trace. We recall the ingredients of B3. For a smooth wall value \(f\), the outgoing solution with this value has trace on \(\Sigma\)
\[
       \mathscr P_A f=2\mathscr D f|_\Sigma-2\mathscr P_A K_A f,
 \qquad
       \mathscr D f(X)=
         \int_{\partial A}\partial_{N(Y')}\!
         \left(\frac{e^{i|X-Y'|}}{4\pi |X-Y'|}\right)f(Y')\,dS_{Y'} .
\]
Here \(K_A\) is the double layer boundary integral, with trace from \(G_A\) equal to \(\frac12\mathrm{Id}+K_A\). Its kernel is bounded by a constant times reciprocal distance on the smooth two-dimensional wall. Cutting it off at distance \(\delta\) discards an operator of norm \(O(\delta)\) by Schur's inequality and leaves a Hilbert-Schmidt operator. Thus \(K_A\) is compact. B3 proves \(\mathscr P_A\) bounded on \(L^2\) by the transverse Schur bounds and the smooth-wall Dirichlet estimate of G4. Equivalently, pairing against an outgoing solution with surface density \(h\delta_\Sigma\) and zero wall trace, its normal derivative on the wall is bounded by \(K\|h\|_2\) by the free layer and smooth Dirichlet correction. This yields precisely the bounded extension by duality. We use these results with \(f|_{M\Sigma}=h\circ M,\ f|_I=0\). The map \(h\mapsto f\) is an isometry.

Write \(X(s,\theta)\in\Sigma\) in intrinsic distance from the seam and seam arclength, and \(Y'(v,\varphi)=MX(v,\varphi)\). At each seam point the two unit inward face directions are orthogonal, with the one into \(\Sigma\) equal to \(N\) of \(A\). The edge direction is orthogonal to both. In particular close to the diagonal on the seam, with \(z\) the signed short arclength difference and \(r=(s^2+v^2+z^2)^{1/2}\),
\[
  |X-Y'|^2=r^2+O(r^3),\qquad N(Y')\cdot(X-Y')=s+O(r^2).
\]
The arclength interval can be taken periodic. After unitary conversion to \(ds\,d\theta\) and \(dv\,d\varphi\) the area factors differ from one by \(O(r)\). The kernel of \(2\mathscr D\) on this collar therefore differs from
\[
                        \frac{s}{2\pi(s^2+v^2+z^2)^{3/2}}               \tag{K3}
\]
by \(O(1/r)\). This error has square integrable kernel since \((s,v,z)\) have three dimensions. Outside any such common collar and small arclength difference the two surfaces are separated except where the cutoff is already one near the seam diagonal. The remaining kernels there are square integrable. We may use a fixed cutoff between zero and one on (K3), identically one near that diagonal. Consequently \(P=P_0+P_1\), with \(P_1\) compact and \(P_0\) this cutoff kernel in the unitary collar coordinates.

Integrating in \(z\) on the entire real line bounds the integral of the nonnegative kernel by \(s/(\pi(s^2+v^2))\). With Schur weights \(s^{-1/2},v^{-1/2}\) the two constants are
\[
     \frac1\pi\int_0^\infty\frac{t^{-1/2}}{1+t^2}\,dt
        =\frac1\pi\int_0^\infty\frac{t^{1/2}}{1+t^2}\,dt
        =\frac1{\sqrt2}.
\]
For example substitution \(t=u^2\) in the first integral reduces it to the integral of \(2/(1+u^4)\) on the positive half-line, evaluated by the two real quadratic factors of \(1+u^4\). The second follows by inversion. Hence \(\|P_0\|\le1/\sqrt2\). In particular \(\mathrm{Id}-P\) has Fredholm index zero by factoring out the invertible \(\mathrm{Id}-P_0\) and using the Fredholm alternative for a compact operator. It remains essential to prove injectivity for the \(L^2\) extension.

## K3. The potential of an \(L^2\) fixed point

Suppose \(Ph=h\). Approximate \(h\) in \(L^2\) by \(h_j\) smooth with compact support on the face, and let \(W_j\) be the outgoing solutions on \(G_A\) defining \(P h_j\). They converge in \(L^2\) on every bounded part of this exterior, including up to its wall. In fact
\[
 \|W_j\|_{L^2(G_A\cap B_R)}\le K_R\|h_j\|_2.
\]
For smooth compactly supported volume tests \(a\), this follows by the bilinear Green formula against the zero-Dirichlet outgoing solution of \(L V=a\) on \(G_A\), \(L=-\Delta-1\), since \(\|\partial_N V\|_{L^2(\partial A)}\le K_R\|a\|_2\) by the smooth-boundary \(H^2\) estimate. The outgoing sphere pairing cancels. Apply the bound to differences. Write \(W\) for the limit. Interior regularity gives smooth convergence on compact interior sets. The exterior of a large sphere is still outgoing by continuity of the exterior representation from the sphere and local smooth convergence there. On the open buried wall \(I\) the limit is smooth up to the boundary with zero value by local homogeneous Dirichlet estimates, since all \(W_j\) have zero trace there. On the open interior test face \(\Sigma\) the value of \(W\) is \(h\) almost everywhere by interior convergence and \(P h_j\to h\) in \(L^2\).

The following small tube bound will be needed. If \(T_r\) is the part of \(G_A\) within distance \(r\) of \(\Gamma\), then
\[
                      \|W\|_{L^2(T_r)}\le K r^{1/2}\|h\|_2 .            \tag{K4}
\]
Indeed take volume tests \(a\) supported there. They have dual norm at most \(K r\|a\|_2\) on the truncated exterior \(H^1\) space with zero wall trace. In wall normal coordinates integrate each zero-trace test function in the normal direction using its first derivative, since the tube lies within distance \(r\) of the physical wall. Thus \(\|V\|_{H^1}\le K r\|a\|_2\) by the truncated zero-boundary inverse, and locally \(\|V\|_{H^2}\le K\|a\|_2\) at the wall. The elementary multiplicative trace estimate
\[
  \|\nabla V\|_{L^2(\partial A)}^2
     \le K\|V\|_{H^1}\|V\|_{H^2}
\]
with the right side on a fixed collar follows by integrating the derivative of a cutoff times \(|\nabla V|^2\) along wall normals. This gives (K4) by the same pairing and passage to the limit.

On \(E\) the field \(W\) is symmetric. To see this without assuming an \(H^1\) trace solution for \(h\), use the difference \(W_j-W_j\circ M\) there. Its traces are \(P h_j-h_j\) on \(\Sigma\) and the reflected negative on \(M\Sigma\). These tend to zero in \(L^2\). Pair against the zero-Dirichlet outgoing solution in \(E\) with arbitrary smooth compact interior volume test as right side. Its wall normal derivative is \(L^2\) by the right-angle \(H^2\) estimate of G2. The boundary pairing tends to zero and the outgoing sphere term vanishes. Thus \(W=W\circ M\) in \(E\). Define \(\mathcal W\) on \(G_D=G_A\cup G_B\) using \(W\) on \(G_A\) and \(W\circ M\) on \(G_B\). These definitions agree on the open overlap \(E\), so this is an outgoing homogeneous solution there and throughout \(G_D\). It has zero trace and smoothness up to each of \(I,MI\) away from \(\Gamma\). It obeys (K4) on the whole edge tube of \(G_D\), up to a fixed factor, by reflection. At this point ordinary energy uniqueness on \(G_D\) would require justification because \(\mathcal W\) has only a bulk estimate near the edge.

## K4. Decay of energy tests in the reentrant exterior

Let \(V\) now be the energy solution on \(G_D\) with zero boundary trace and compact smooth interior right side \(a\), outgoing at infinity. It exists by the Lipschitz exterior inverse. For any fixed \(\beta\) with \(1/2<\beta<2/3\) and sufficiently small \(r\) depending on the support of \(a\), it satisfies
\[
 \|\nabla V\|_{L^2(\operatorname{dist}(\cdot,\Gamma)<r)}
   +r^{-1}\|V\|_{L^2(\operatorname{dist}(\cdot,\Gamma)<r)}
                              \le K_a r^\beta .                        \tag{K5}
\]
We give the energy argument. Use simultaneous coordinates for the two smooth crossing walls, with transverse axes their signed distances and last coordinate the arclength of the nearest point on \(\Gamma\). At the seam the differential is orthogonal. These coordinates are smooth in a sufficiently small tube by the inverse function theorem with compactness. The exterior is a fixed sector of angle \(3\pi/2\) times the periodic edge, because both material wall equations give exact signed coordinate planes. In transverse polar coordinates \((t,\varphi)\) write \(\nabla_0=(\partial_t,t^{-1}\partial_\varphi,\partial_\theta)\). With \(w\) the pullback of \(V\), the transformed integrated gradient form has matrix \(A_0=\mathrm{Id}+O(t)\) in this frame, and the volume density for the lower order term is \(b_0=1+O(t)\), with product measure \(d\mu=t\,dt\,d\varphi\,d\theta\). Write
\[
                 J(r)=\int_{t<r} |\nabla_0 w|^2\,d\mu .
\]
The angular Dirichlet Poincaré inequality gives \(\|w(r,\cdot)\|_2\le(3/2)\|\partial_\varphi w(r,\cdot)\|_2\) on almost every section, by the interval length and the first sine eigenfunction. It gives \(\int_{t<r}|w|^2\,d\mu\le (9/4)r^2 J(r)\).

For almost every small \(r\) the homogeneous equation on this tube yields
\[
 \int_{t<r} ( \overline{\nabla_0 w}\cdot A_0\nabla_0 w-b_0|w|^2 )\,d\mu
       =\Re\int_{t=r}\overline w\,(A_0\nabla_0 w)_t\,r\,d\varphi\,d\theta .
\]
Use a cutoff approximating the characteristic function of \(t<r\) times \(w\) as weak test and apply differentiation of the section integrals. There is no removal at the edge, since \(V\) is the energy solution. The left side is at least \((1-Kr)J(r)\). At the section, the leading product is bounded by
\[
     \frac32 r\,\|r^{-1}\partial_\varphi w\|_2
                      \|\partial_t w\|_2\le \frac34 r J'(r)
\]
with section norms taken in \(r\,d\varphi\,d\theta\). The coefficient error is bounded by \(K r^2 J'(r)\) by the same Poincaré inequality. Consequently \(r J'(r)\ge 2\beta J(r)\) for sufficiently small radii. Monotonicity of \(r^{-2\beta}J(r)\) gives \(J(r)\le K_a r^{2\beta}\). Together with the interior tube Poincaré estimate and equivalence to the physical distance this proves (K5).

## K5. Removing the edge, invertibility and the true trace

Choose \(\eta_r\) smooth, zero within distance \(r\) of \(\Gamma\), equal to one beyond \(2r\), with derivatives through order two bounded by \(K r^{-j}\) at order \(j\). A cutoff of the radial distance in the smooth normal tube has these properties. In the Green identity on \(G_D\) pair \(\mathcal W\) against \(\eta_r V\). Both have zero values on the two open boundary pieces where the test is active, and the sphere term cancels by outgoing radiation. The cutoff avoids the only edge. Thus for sufficiently small \(r\)
\[
    \left|\int_{G_D}\mathcal W a\right|
       \le K\|\mathcal W\|_{L^2(T_{2r}^D)}
          \left(r^{-1}\|\nabla V\|_{L^2(T_{2r}^D)}
                       +r^{-2}\|V\|_{L^2(T_{2r}^D)}\right)
       \le K_a\|h\|_2 r^{\beta-1/2}
\]
where \(T_{2r}^D\) is the full tube in \(G_D\). Here only the commutator of \(L\) with the cutoff occurs. The last exponent is positive. Hence \(\mathcal W=0\) by arbitrary tests and \(h=0\) by its trace on the open \(\Sigma\). This proves (K1).

Now \(Y-U_A\) on \(G_A\) is outgoing with zero incident term and value zero on \(I\). On \(M\Sigma\) its trace is \((Y|_\Sigma)\circ M\) by symmetry. This is valid in the energy trace sense on the whole wall since the restriction of \(Y\) to \(G_A\) is locally \(H^1\) up to that wall. The \(L^2\) extension of the solution-trace map agrees with the energy solution on this datum. Indeed approximate the entire wall datum in \(H^{1/2}(\partial A)\) by smooth wall values, use continuity of the energy inverse and of the \(H^1\) trace on the interior test face by restriction to \(Q\), and use the \(L^2\) continuity of the full wall map \(\mathscr P_A\). The approximating wall values need not be supported on a single arm. We obtain \((Y-U_A)|_\Sigma=P(Y|_\Sigma)\), proving the identity in (K2). The two bounds follow from (K1) and (G1), using the actual \(Z,g,C\) of the configuration under test.

## K6. Uniformity on moving compact families

Here are details ensuring uniform invertibility in (K1). Use a convergent sequence of the smooth geometries with the stated margins. Identify the faces and walls by smooth maps with unitary area weights. Near the seam use geodesic face distances and a common edge coordinate \(\theta\) from a fixed reference. If its arclength density for the current geometry is \(c(\theta)\), the transformed leading kernel in (K3) becomes
\[
      \frac{c(\theta)s}
          {2\pi(s^2+v^2+c(\theta)^2 z^2)^{3/2}} .
\]
Indeed the two square-root area weights multiply to \(c(\theta)+O(r)\), and the arclength difference equals \(c(\theta)z+O(z^2)\). These identifications can be continued to the remaining faces by a smooth chart change in the ordinary collar. For example near a limiting geometry, a \(C^\infty\)-small discrepancy of two collar maps is interpolated to zero on a fixed intermediate collar using the exponential chart of the limiting face, with small \(C^1\) error and hence preserving invertibility. The wall identification uses the same signed geodesic distances on its two halves. In these coordinates the error kernel in K2 is uniformly \(O(1/r)\) and converges in Hilbert-Schmidt norm by dominated convergence. The leading kernels converge in operator norm since their difference is bounded by a constant times the sup difference of the arclength densities times (K3), with a uniform positive lower bound for the densities. The separated portions also converge in Hilbert-Schmidt norm.

The compact operators \(K_A\) in K2 converge in norm by the uniform \(O(\delta)\) estimate and convergence of the kernels off the diagonal. The maps \(\mathscr P_A\) are uniformly bounded by the transverse argument of B3. They converge strongly on smooth wall tests by continuity of the pulled-back smooth exterior solutions in \(H^1\) using the truncated form, followed by the trace on the transported room. Equivalently use smooth ambient identifications carrying the walls and test faces for this argument. Any change between convergent coordinate identifications acts strongly continuously on \(L^2\) by approximation with smooth functions. Thus the convergence holds on all fixed wall tests by uniform boundedness. Composition on the right by a fixed compact operator upgrades strong to norm convergence, by finite-rank approximation. This proves norm convergence of the compact correction \(\mathscr P_A K_A\) after the isometric extension from the positive arm. Altogether \(P\) converges in norm to the operator of the limit. The bounded inverse of \(\mathrm{Id}-P\) at that limit persists by the Neumann series. Subsequence compactness and G7 give the asserted uniform version of (K2).

## K7. Scope of the test

Holding the buried arm fixed, any vanishing limit of the actual pressure error on a controlled family forces the full exposed test face of the limit to lie in the two-phase zero set of **one** actual \(Y\). An open patch on which the modulus of \(Y\) has a positive lower bound over the swept patch gives a uniform obstruction whenever the swept areas are bounded below and the constants in (K2) are controlled. These statements apply to movements of the envelope and use its recomputed pressure in the objective. The upper bound in (K2) also certifies strict improvement if the new value norm relative to the old is below the reciprocal product of the comparison constants. It does not imply monotonic decrease from an arbitrary reduction of that norm. The auxiliary domain \(D\) has a reentrant corner and has only been used as an auxiliary scattering problem. No proposed change may replace either of the two required smooth physical materials by \(D\).
