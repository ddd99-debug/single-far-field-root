# The focal ellipse is the scattering support and determines all compact source carriers

Let \(F\) be the physical sound-soft far field of a solid ellipsoid \(a_1\ge a_2>a_3>0\) at any prescribed \(k>0\) and any coefficient-one real incident plane. Write \(\Sigma\) for the closed elliptical focal disk in its principal plane, \(L=\partial\Sigma\) for its rim and \(f_i=\sqrt{a_i^2-a_3^2}\) for its positive semiaxes. For a compact \(K\subset\mathbb R^3\) put \(O_K=\operatorname{comp}_\infty(\mathbb R^3\setminus K)\) and \(\operatorname{fill}(K)=\mathbb R^3\setminus O_K\).

**Theorem.** A compact \(K\) contains the support of an equivalent distributional source for \(F\) if and only if
\[
       L\cap O_K=\varnothing,\qquad
       \operatorname{lk}(\gamma,L)=0\pmod2
           \quad\hbox{for every closed curve }\gamma\subset O_K .         \tag{1}
\]
Whenever (1) holds there also exists an equivalent distribution whose support is exactly \(K\). In particular every compact smooth orientable spanning surface for \(L\) can carry the datum. The scattering support and the convex scattering support are respectively
\[
     \bigcap_{\sigma\ {\rm equivalent}}
                     \operatorname{fill}(\operatorname{supp}\sigma)=L,
     \qquad
     \bigcap_{\sigma\ {\rm equivalent}}
                     \operatorname{conv}(\operatorname{supp}\sigma)=\Sigma .
                                                                            \tag{2}
\]
The least Hausdorff distance between \(L\) and any equivalent compact source support is exactly \(f_2\), attained by \(\Sigma\). For any smoothly bounded original sound-soft solid \(B\) with this far field, the entire \(L\) lies strictly in the material and its class vanishes in \(H_1(B;\mathbb F_2)\).

The definition on the left of (2) fills bounded holes before intersecting supports. Kusiak and Sylvester use it in their Definition 4. Their Theorem 5 realizes sources in arbitrary neighborhoods of the convex scattering support. Immediately after the proof they discuss the possible failure of this neighborhood property for the scattering support in Definition 4. The present ellipsoid has a positive sharp threshold for that failure in three dimensions. [Kusiak and Sylvester, *The Scattering Support*, §3, Definitions 3–4 and Theorem 5](https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf)

## A global real two-sheeted continuation

Set \(f=f_1,\ b=(f_2/f)^2>0,\ \alpha=1-b,\ q=kf\). In the principal frame about \(c\) define the real analytic map on \(M=\mathbb R\times S^2\)
\[
     X(t,\omega)=c+f\bigl(\sqrt{1+t^2}\,\omega_1,
                    \sqrt{b+t^2}\,\omega_2,t\omega_3\bigr),\qquad
     \iota(t,\omega)=(-t,\omega_1,\omega_2,-\omega_3).                    \tag{3}
\]
Then \(X\iota=X\). For \(t>0\), the map is a real analytic diffeomorphism onto \(\mathbb R^3\setminus\Sigma\). Every point in the relative interior of \(\Sigma\) has the two nonsingular preimages with \(t=0,\ \omega_3\ne0\), distinguished by the sign of \(\omega_3\). The sole preimage of a rim point has \(t=\omega_3=0\). These facts follow from the level equation and the face Jacobians in [the focal-disk and sheet-source theorem](resume-ellipsoid-focal-disk-recovery-10.md). Since \(|X-c|\ge f|t|\), the map is proper. Off \(X^{-1}(L)\) it is a two-sheeted covering onto \(\mathbb R^3\setminus L\), with deck involution \(\iota\).

The actual physical scattered field lifts from \(t>0\) to a single real analytic \(\mathcal S\) on all of \(M\). To include every finite negative \(t\), use the exact joint angular expansion of C142 §§1–3 (proof blob **c466ae4eac3653b03fb737d5d8f8d77c54ec2354**) and equation (3) of the disk theorem. With \(z=\sqrt{1+t^2},\ \sigma_j=\sqrt{1+\lambda_j}\), the off-diagonal entries of the scaled radial system are
\[
         \frac{\sigma_j}{z\sqrt{b+t^2}}, \qquad
         \frac{\lambda_jz^2-\beta_j-q^2z^4}{\sigma_j z\sqrt{b+t^2}} .
\]
For each finite real interval containing the true positive wall parameter and any desired negative parameter, these coefficients are holomorphic on a complex neighborhood of the interval and bounded by \(C_I(n+1)\) in cluster \(n\). Gronwall from the physical wall gives radial growth at most \(C_I(n+1)e^{C_I(n+1)}\). The measured-mode construction at that wall gives incident coefficients bounded by \(C B^n/n!\), angular multiplicity \(2n+1\), and angular complex growth \(C_Q(n+1)B_Q^n\) on each fixed compact of its complex quadric. Thus the full analytic sum and all its fixed derivatives converge normally near every compact real interval and real angular patch. This is the same analytic germ throughout, including the rim preimages. In particular both branches are bounded above every compact physical set, since \(X\) is proper.

The two analytic functions \(\mathcal S\) and \(\mathcal S\circ\iota\) are distinct on the connected \(M\). Otherwise the two face continuations across \(\Sigma^\circ\) would agree everywhere. The disk theorem ruled this out from actual nonzero scattering, local boundedness and removability of a smooth codimension-two rim once both face germs glue. Therefore the two functions have distinct *germs* over every regular coordinate neighborhood. Their numerical values or a finite number of their derivatives can agree at particular points.

The parity of a closed path in this double cover is its mod-two linking number with \(L\). Perturb a path disjoint from \(L\) to meet the flat spanning disk transversely in its relative interior and in finitely many points. Away from the disk the lifts have labels \(t>0\) and \(t<0\). At an interior crossing, the selected lift has \(\omega_3\ne0\) and the physical height is \(ft\omega_3\). The label flips exactly once. The total parity is therefore the intersection number with the spanning disk modulo two, which computes the indicated linking number.

## Characterization of all compact carriers

Suppose \(K\) carries an equivalent source. Its outgoing potential \(v\) is analytic throughout \(O_K\) and agrees with the physical germ at infinity. The open set \(O_K\setminus L\) is path connected. Indeed any compact piecewise smooth path in \(O_K\) joining prescribed endpoints off the smooth curve can be perturbed within the open set to avoid that curve in three dimensions. Analytic continuation of the equality at infinity along such paths identifies \(v\) with the appropriate lifted germ of \(\mathcal S\) at their endpoints. If any loop in \(O_K\setminus L\) had odd linking, its continuation would identify the two deck germs on an open neighborhood, contrary to their proven distinction. If \(O_K\) contained a rim point, a small meridian circle inside a ball about that point would yield just such a loop. This proves the first condition of (1), and the same continuation proves its second condition.

Conversely suppose (1). Over \(O_K\) all loops have trivial cover monodromy. Lifting paths from a fixed physical basepoint at infinity therefore gives a well-defined section of the cover on \(O_K\). It is real analytic because \(X\) is a local analytic diffeomorphism there. Compose with \(\mathcal S\) on this section and call the resulting function \(v\). It solves Helmholtz on \(O_K\), by projection in local regular charts and analytic continuation from the initial germ. It agrees with the measured outgoing solution in the far exterior. Extend \(v\) by zero on \(\mathbb R^3\setminus O_K\). This defines a locally bounded measurable function, because both lifts are uniformly bounded over physical compact sets. On every bounded component of \(\mathbb R^3\setminus K\) it now solves the free equation as the zero function. Hence the distribution \(\sigma=-(\Delta+k^2)v\) has compact support in \(K\); its outgoing solution is \(v\) and has the datum \(F\).

To attain \(K\) itself as support, choose a finite positive measure \(\mu\) with one positive atom at each member of a countable dense subset of \(K\). Its compact nonradiating source \(\tau=-(\Delta+k^2)\mu\) has support exactly \(K\). In fact if it vanished on an open set meeting \(K\), elliptic regularity would make \(\mu\) smooth there, contradicting a positive atom. On each member of a countable open basis meeting \(K\), cancellation of \(\sigma+\lambda\tau\) identically there excludes at most one scalar \(\lambda\). Choose \(\lambda\) outside this countable union to obtain exact support with the same far field. The nonzero physical \(F\) already precludes \(K=\varnothing\).

Every smooth compact orientable surface with boundary \(L\) has zero mod-two intersection with loops in its complement. These loops therefore link \(L\) evenly. The rim is contained in the surface, so (1) applies.

## The two supports and the size of the gap

Necessity in (1) gives \(L\subset\operatorname{fill}K\) for every carrier. For \(y\notin\Sigma\), take \(K=\Sigma\), whose complement is connected. For \(y\in\Sigma^\circ\), move a small disk around \(y\) into one open half-space with a smooth bump supported away from the rim. The resulting spanning disk \(K_y\) misses \(y\) and is ambiently isotopic to \(\Sigma\), so its complement is connected. The criterion supplies a compact source there. This proves the first equality in (2). Its convex counterpart can also be deduced here: \(\operatorname{fill}K\subset\operatorname{conv}K\) for every compact \(K\), so all such convex hulls contain \(\operatorname{conv}L=\Sigma\); the planar disk carries \(F\) itself.

Every source support \(K\) meets the normal line through the center \(c\), by the two-face consequence in [the line-intersection theorem](resume-focal-disk-source-blocking-10.md). Every point on this line has distance at least \(f_2\) from \(L\). Conversely every point of \(\Sigma\) lies at distance at most \(f_2\) from \(L\), by using a nearest endpoint on its chord parallel to the minor axis. Its center has distance exactly \(f_2\). Thus both the infimum of \(\sup_{x\in K}\operatorname{dist}(x,L)\) and the infimum of \(d_H(K,L)\) equal \(f_2\), attained by \(\Sigma\). Any equivalent support inside the closed \(f_2\)-tube about \(L\) contains \(c\), since \(c\) alone on the normal line attains that distance.

## Strict burial in a smooth genuine obstacle

Suppose a smooth original \(B\) has the same far field. Its physical source is carried by \(\overline B\), whose complement is the connected own exterior. Thus (1) puts \(L\subset\overline B\). Let \(y\in L\cap\partial B\), and choose a smooth local defining function \(\psi\) positive in the physical exterior, with \(d\psi(y)\ne0\). Along \(L\), \(\psi\le0\) near \(y\) and \(\psi(y)=0\), so its differential annihilates the rim tangent.

Near the unique lift of \(y\), write \(v=\omega_3\) and \(\omega_1=\sqrt{1-v^2}\cos(\phi_0+u),\ \omega_2=\sqrt{1-v^2}\sin(\phi_0+u)\). Put \(X_i=(X-c)\cdot e_i\). The physical functions \(\rho=X_1^2/f^2+X_2^2/(f^2b)-1,\ w=X_3/f\) have independent transverse differentials, so \(d\psi(y)=A\,d\rho(y)+B_1\,dw(y)\) with \((A,B_1)\ne(0,0)\). At \(u=0\), (3) gives
\[
 \psi(X(t,v,0))
       =A(K_0t^2-v^2)+B_1tv+O((t^2+v^2)^2),
       \qquad K_0=\cos^2\phi_0+b^{-1}\sin^2\phi_0 .
\]
Here \(X(t,v,0)-y=O(t^2+v^2)\), so the quadratic remainder in the physical Taylor formula contributes fourth order in these variables. The displayed quadratic form has determinant \(-A^2K_0-B_1^2/4<0\). In all three signed coordinates the linear Taylor term is zero, since the only nonzero first differential of \(X\) is along the rim. The full quadratic form therefore has a strictly positive direction already in the slice \(u=0\). There exists an open cone of signed-coordinate directions with vertex the branch preimage, its nonzero short segment mapping into the physical exterior.

The actual scattered field of \(B\) is smooth up to its smooth Dirichlet wall. Take any \(C^\infty\) extension \(V\) from its exterior side across \(y\). By (1) and the lifted-path identification, on one connected open such cone either \(\mathcal S\) or its deck translate equals \(V\circ X\). The matched branch has the same complete Taylor series at the vertex as \(V\circ X\): a first nonzero homogeneous Taylor difference would not vanish on an open cone of directions. The complete jet of \(V\circ X\) is invariant under \((t,v,u)\mapsto(-t,-v,u)\), since \(X\) is exactly invariant. Thus every Taylor coefficient of the analytic difference \(\mathcal S-\mathcal S\circ\iota\) at that rim preimage vanishes. This contradicts their distinct analytic germs on connected \(M\). It follows that \(L\Subset B\).

Finally every closed curve in the physical exterior links this interior \(L\) evenly by (1). The mod-two Alexander linking pairing between \(H_1(\overline B;\mathbb F_2)\) and \(H_1(S^3\setminus\overline B;\mathbb F_2)\) is nondegenerate, by Alexander duality and universal coefficients. Adding or removing the point at infinity does not affect \(H_1\) here. The class of \(L\) is therefore zero in \(\overline B\), and hence in its collar-equivalent interior \(B\).

The earlier [Dirichlet screen rim theorem](planar-screen-rim-burial-and-homology.md) uses a singular physical screen with zero traces on both faces, odd reflection and a crack-edge blow-up theorem. The present incidence scatters from a smooth positive-volume ellipsoid. Its generally nonzero focal-sheet traces come from the measured field and the complete real cover. The original rigidity theorem C142 already identifies such an ellipsoid among all smooth CB obstacles. Assertions (1)–(2), arbitrary compact carriers and their sharp distance concern the inverse source geometry of that single measurement. The unrestricted original uniqueness statement remains **OPEN / NOT_LEAN_FORMALIZED**.
