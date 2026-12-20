# The two-cone physical estimate and its pressure-error versions

**Status.** Internal countertest of the physical ingredient of waist.md, together with a stronger estimate for approximate pressure fits. This is not a verification receipt. The argument uses only the unit-amplitude plane wave and the actual outgoing field. The trivial symmetric pair must be excluded from the matching assertion, since then \(Q\) is empty. No counterexample to (67) was found under the stated hypotheses.

## 1. Setup and conclusions

Normalize \(k=1,\ d=e_3,\ p=e^{iz}\), \(R(x,y,z)=(-x,-y,z)\). Let \(A,B=RA\) be legal smooth radial graphs between fixed positive radii \(a<b\), put \(O=A\cup B,\ E=\mathbb R^3\setminus\bar O\), \(Q=B\setminus\bar A\), and let \(\mathcal C\) be the open cone of positive radii through \(C\cup RC\) for a fixed nonempty open subset \(C\) of the unit sphere. The common fluid is connected. Write \(U_A,U_O\) for the true exterior totals and \(\beta=(\Delta+1)\widetilde U_O\) for the material-outward envelope pressure measure, with tilde denoting zero extension. For the exterior of the Lipschitz maximum graph use the weak Dirichlet solution.

Allow an arbitrary \(w\in H^1_0(Q;\mathbb C)\) with \((\Delta+1)w=0\) in \(Q\), with no upper bound on its size or eigenvalue multiplicity. Include \(w=0\). Let \(m=\|w\|_2\), \(L=\Delta+1\), and define \(r(w)\) by restriction of \(-L\widetilde w\) to the exposed face \(\Sigma=\partial B\cap G_A\), plus its \(R\)-copy on \(R\Sigma\). This is the outward conormal of the chamber on \(\Sigma\). Put
\[
       E_p=\|\beta-r(w)\|_{\rm TV},\qquad e_p=E_p/(1+m).
\]
The following assertions have constants independent of the wall derivatives, area, number of rooms and the dimension of the kernel.

1. There is a fixed smaller double cone \(\mathcal C'\) with angular closure in \(\mathcal C\) and a constant \(c>0\), depending only on \(a,b,C\), such that for **every** real \(\alpha\)
\[
 \|\Re(e^{i\alpha}w)\|_{L^2(Q\cap\mathcal C)}
     +\|\Re(e^{i\alpha}(\beta-r(w)))\|_{{\rm TV}(\mathcal C')}
                                  \ge c .                             \tag{P1}
\]
Only the indicated real pressure error on the selected part of the wall is needed, even if the other pressure component or the rest of the fit is uncontrolled.
2. There is \(C_b\) depending on the fixed housing such that
\[
   \|U_A-w\|_{L^2(Q)}\le C_b E_p,\qquad
                m\le C_b(1+E_p).                                      \tag{P2}
\]
Consequently for sufficiently small fixed \(\epsilon_*>0\), \(e_p\le\epsilon_*\) implies a uniform \(H^1\) bound on \(\widetilde w\) and a positive lower bound in (67) for the **same** \(w\) and every real projection. In particular, even with arbitrarily high full-kernel multiplicities the normalized error cannot tend to zero while a real quadrature of that mode tends to zero on the cone pair.
3. At a true distinct match with the transverse seams of waist.md one has \(E_p=0\) for \(w=U_A|_Q\). This gives (67). If needed, the local cone assertion for an actual match can be proved without any uniform estimate on the family of envelope solutions by using \(E_p=0\), the true smooth-wall bound and the local measure estimate directly, as in that manuscript.

## 2. Uniform bounds for the absolute-pressure statement

Here are details to avoid assuming a uniform Lipschitz character of the maximum graphs. In a fixed ball containing the housing and a fixed enlargement the total fields of **smooth** radial graphs have uniformly bounded \(H^1\) norm after zero extension. Indeed for an outgoing solution \(z\) of \(Lz=F\) with zero trace on a smooth star-shaped wall and compact source in a fixed ball, the multiplier
\[
           Mz=X\cdot\nabla z+(1-i\max(|X|,T))z
\]
for fixed \(T\) beyond the sources gives
\[
    \|z\|_{H^1(G_A\cap B_T)}\le C_T\|F\|_2 .
\]
In the divergence identity for \(2\Re(\overline{Mz}\nabla z)+X(|z|^2-|\nabla z|^2)\), the bulk terms other than the source pairing are \(|\nabla z|^2+|z|^2\) inside \(T\), and \(|\nabla z-i\hat Xz|^2\) outside. The flux at infinity tends to zero. The inner fluid boundary flux is \(-(X\cdot\nu_A)|\partial_{\nu_A}z|^2\le0\), using the normal out of the material, so Cauchy–Schwarz proves the estimate. No lower bound on \(X\cdot\nu_A\) is required. For the total field add a fixed radial cutoff times the incident plane to the scattered field to produce such a compactly forced outgoing solution agreeing with the total throughout the tested housing.

For any real zero-trace Helmholtz solution \(f\) on a side, \(L\widetilde{f_+}\) and \(L\widetilde{f_-}\) are positive distributions. Test the equation with \(\chi F_\epsilon'(f)\) for a nonnegative compact test \(\chi\), using a smooth convex approximation of the positive part zero for negative arguments and with zero derivative at zero. The lower error is the uniformly vanishing difference \(F_\epsilon(f)-fF_\epsilon'(f)\). Apply also to \(-f\). These tests are justified in the zero-trace form space, including for arbitrary open \(Q\) and \(f\in H^1_0(Q)\). The two positive measures give
\[
     |L\widetilde f|(K)\le \|L\chi\|_\infty
                     \int_{\operatorname{supp}\chi}|\widetilde f|,\qquad
     \chi\ge0,\quad \chi=1\ \text{near }K.                                  \tag{P3}
\]
The same estimate summed over the two real components controls complex pressure variation. In particular \(\|r(w)\|_{\rm TV}\le C_b m\).

For the absolute-pressure variant a uniform bound on \(\|\beta\|_{\rm TV}\) follows by smooth outer approximation. For radial functions \(f_A,f_B\) replace their maximum by
\[
    f_\epsilon=\tfrac12(f_A+f_B+
                   \sqrt{(f_A-f_B)^2+\epsilon^2}).
\]
These smooth graphs converge to the maximum from above, lie below \(b+1\) for small \(\epsilon\), and have the same star sign. Apply the uniform smooth-wall bound and (P3). For each fixed original pair, any subsequential weak \(H^1\) limit of the zero-extended totals vanishes in \(O\), has zero trace by the Lipschitz property of \(O\), and solves the equation on \(E\) by compact inclusion. The bounded pressure measures have a weak-* subsequential limit supported on the maximum graph. The total fields equal \(p-S\beta_\epsilon\) with \(S\) convolution by \(e^{i|X|}/(4\pi|X|)\), by the distribution equation and entire outgoing uniqueness. Passing to the limit in distributions is justified by testing the layers against smooth compact volume tests, for which the convolved kernels are continuous. Thus the limit has the true radiation condition, and exterior uniqueness identifies it with \(U_O\). This gives
\[
                 \|\beta\|_{\rm TV}\le C_b,\qquad
                         S\beta=p\quad\text{inside }O.                     \tag{P4}
\]
The estimates survive the approximation with no family-uniform regularity constant of the ridges. The same proof works for a Lipschitz radial envelope by smooth radial majorants.

## 3. Real phases on any open subset of directions

For any fixed nonempty open cone \(\mathcal K\), the whole family of true envelope pressures in (P4) obeys
\[
        \inf_{O,\alpha}\|\Re(e^{i\alpha}\beta)\|_{{\rm TV}(\mathcal K)}>0 .     \tag{P5}
\]
Indeed otherwise take a sequence with this variation tending to zero, and phases tending modulo \(2\pi\) to \(\alpha_0\). Extract real weak-* limits \(\mu,\nu\) of the two rotated components in the compact annulus \(a\le |X|\le b\). The first measure has no support inside \(\mathcal K\), by testing with compact continuous tests there. The exact core identity on \(|X|<a\) is
\[
     \cos(z+\alpha_0)=
           \frac{\cos|\cdot|}{4\pi|\cdot|}*\mu
                -\frac{\sin|\cdot|}{4\pi|\cdot|}*\nu .
\]
The minus sign is required by the complex outgoing convention. The sine kernel extends smoothly through the origin by its even power series and is an entire Helmholtz solution in real space. The cosine kernel has no source inside the core or the cone. Continue this identity from the core into the cone, or just its nonempty connected component of interest, which meets the core. Both potentials are \(O(1/|X|)\) at infinity because the measures are finite and compactly supported. The left side cannot decay on any ray in the cone with nonzero vertical component; such a ray exists since the cone is open. This proves (P5). One cannot drop the fixed positive core without replacing the initial identity on an open set. An arbitrary real projection of a purely decaying incident field would also defeat the last contradiction.

Choose a nonempty smaller angular patch with closure inside \(C\) and let \(\mathcal C'\) include its rotated copy. Apply (P3) to \(f=\Re(e^{i\alpha}w)\), with a fixed cutoff supported inside \(\mathcal C\), equal to one on the smaller angular closure throughout the fixed annulus. Such a cutoff exists because \(a>0\). Rotation preserves \(\mathcal C'\), so
\[
   \|\Re(e^{i\alpha}r(w))\|_{{\rm TV}(\mathcal C')}
                 \le C_{a,b,C}\|f\|_{L^2(Q\cap\mathcal C)}.
\]
Now (P1) follows from (P5) and the triangle inequality. This is why the two cones are needed for a mode on \(Q\). For \(\beta\) itself any single angular cone suffices. The proof controls the two real components separately and does not infer a phase from an absolute value.

At a genuine match, radial visibility gives a connected common exterior. By Rellich, the two fields coincide there and are the true solution for the maximum graph. The own field of \(A\) vanishes on each open outer face of \(Q\) by the other wall's Dirichlet condition and on the inner faces by its own trace. With the stated transverse geometry these give a Dirichlet mode on the whole chamber. The pressure from \(E\) on \(\Sigma\) is its outward conormal, since those face points are interior to \(G_A\). The other face pressures are the rotated copy. The positive measures used in (P3) are locally \(H^{-1}\) and charge no smooth compact edge curve, by the logarithmic distance cutoffs with squared gradient cost \(O(1/|\log\epsilon|)\). Thus \(\beta=r(w)\) as measures including all interfaces. This last identification would require further care for an arbitrary positive-area contact set; the approximate statement (P1) itself does not need that identification.

## 4. A bound for the normalized TV error by transposition

For completeness there is a direct estimate on the smooth own exterior \(G_A\) which does not require a prior uniform estimate for the envelope. Let \(F\in C_c^\infty(G_A\cap B_{b+1})\) and solve \(Lz=F\) on \(G_A\), \(z=0\) on \(\partial A\), with outgoing radiation. In addition to the \(H^1\) bound in §2 one has
\[
                        \|z\|_{L^\infty(G_A\cap B_{b+1})}
                                      \le C_b\|F\|_2.                      \tag{P6}
\]
To prove it apply the Laplacian to \((|z|^2+\epsilon^2)^{1/2}-\epsilon\) on the fluid side. This convex expression and its first derivative vanish on the zero wall. Its zero extension has no interface term, and the convex Hessian and the equation give in the limit
\[
                    -\Delta|\widetilde z|\le|\widetilde z|+|\widetilde F|
\]
in distributions. Take the Newton potential \(N\) of the right side restricted to \(B_{b+3}\), using \(1/(4\pi|X|)\). On that ball \(\|N\|_\infty\le C_b\|F\|_2\) by the fixed \(L^2\) bound and local square integrability of the kernel in three dimensions. The function \(|\widetilde z|-N\) is subharmonic there. Its mean-value upper bound on balls of radius one is at most \(C_b\|F\|_2\) in \(B_{b+1}\), since \(N\ge0\). This proves (P6) all the way to the wall without a family-uniform boundary derivative estimate.

Use the global zero extensions and put
\[
             V=\widetilde U_A-\widetilde U_O-\widetilde w .
\]
The plane parts cancel outside the housing, so \(V\) is outgoing. It belongs to \(H^1_{\rm loc}\) and has zero trace on \(\partial A\) since it is zero in \(A\). Its distributional source is
\[
                    LV=q_A\,dS-\beta-L\widetilde w .
\]
Here \(q_A\) is taken in the material-outward convention. The measure \(L\widetilde w+r(w)\) is supported on \(\partial A\): the restriction on \(\Sigma\) cancels, the rotated copy is on \(\partial A\), and the rest of \(\partial Q\) is in \(\partial A\). This support calculation does not need a lower bound on the opening angle. With **bilinear** pairing, Green's identity gives
\[
          \int_{G_A} V F\,dX
                  =\langle LV,\widetilde z\rangle
                  =\int \widetilde z\,d(r(w)-\beta).                      \tag{P7}
\]
One justification is to use a smooth radial cutoff equal to one on a ball of radius \(R_0\) containing the sources and zero beyond \(2R_0\). Pair \(LV\) with the cutoff times \(\widetilde z\) and \(L\widetilde z\) with the cutoff times \(V\). The first pairing agrees with measure integration since for each smooth wall and smooth load \(\widetilde z\) is continuous and locally \(H^1\), admitting simultaneous compact uniform and \(H^1\) approximation after cutoff. For the second, the extra smooth wall density of \(L\widetilde z\) pairs to zero against the zero trace of \(V\). The cutoff terms involve \(\nabla\chi_{R_0}\cdot(V\nabla z-z\nabla V)\); the outgoing-outgoing radial Wronskian is \(O(R_0^{-3})\) on the outer annulus, so their integral tends to zero. This proves (P7) without requiring classical normal derivatives of the glued field at a ridge.

By (P6), (P7) and duality,
\[
                   \|V\|_{L^2(G_A\cap B_{b+1})}\le C_b E_p .
\]
In the chamber \(V=U_A-w\), which proves both inequalities of (P2) by the smooth-star bound. A related estimate for the modes alone follows by using \(\widetilde w\) instead of \(V\) in this transposition:
\[
                         m\le C_b\|r(w)\|_{\rm TV}.
\]
No denominator involving an interior spectral gap occurs. In particular, if \(e_p=E_p/(1+m)\) is sufficiently small, (P2) gives \(m\le C_b+C_b e_p(1+m)\) and hence \(m\le C_b'\). Now \(E_p\le(1+C_b')e_p\). Taking \(e_p\) smaller if necessary and using (P1) proves the normalized version of the cone estimate. The global gradient norm of \(w\) equals \(m\) by the Dirichlet equation. In this normalized-error version one can also bypass the uniform smooth approximation in §2: the bound on \(m\) just proved gives \(\|\beta\|_{\rm TV}\le E_p+C_b m\), enough for the compactness argument.

## 5. Scope and possible misuse

The restriction to distinct actual matches is essential, and the cone estimate concerns \(Q\) **together with** the reflected directions. It does not assert that both quadratures are bounded below on a chosen individual component of \(Q\). For the two real component functions, (P1) at small error says that the \(2\times2\) real mass Gram matrix on the cone pair has a uniformly positive smallest eigenvalue. This implies linear independence there; it does not prescribe signs, nodal components, absence of vortices or any pointwise phase gradient. In the normalized small-error case Sobolev's inequality and the uniform \(H^1\) bound also give a positive volume lower bound for \(Q\cap\mathcal C\). None of these constants is claimed uniform as the angular aperture tends to zero or as the inner radius tends to zero.

The argument establishes the physical input (67) even under a small normalized full-pressure error. Any further spectral conclusion requiring the room equation at eigenvalue one remains conditional on \(w\) being an exact Dirichlet mode as assumed here. A near-eigenvalue or a merely discretized pressure fit is not covered by these estimates.

## 6. Additional result: exclusion at the exact half-annulus threshold and on a neighborhood

This is a further author argument using the previously derived physical estimates and the variational conclusion \(\limsup\lambda_3(Q^\pm)\le1\) of waist.md. It does not use any unproved part of the full CB question.

Fix \(a>0\) and let \(b_*=b_4(a)\) be the critical outer radius in §6 of waist.md, so the third odd-under-\(R\) Dirichlet level of the half-annulus \(a<r<b_*,\ \pm z>0\) equals one. Then **no sequence** of the indicated star-graph pairs, with lower radius \(a\) and upper bounds \(b_j\to b_*\), can have all of
\[
        e_{p,j}\longrightarrow0,\qquad
        \limsup_j\lambda_3(Q_j^+)\le1,\qquad
        \limsup_j\lambda_3(Q_j^-)\le1.                                    \tag{P8}
\]
Here each \(w_j\) in \(e_{p,j}\) is an actual chamber Dirichlet mode at one. No shrinking-waist assumption is needed in (P8). In particular, conditional only on the variational counting result of waist.md under pinching, the critical endpoint itself is excluded. In fact there exists a fixed positive tolerance \(\delta_*(a)\) such that no exact matched sequence with a shrinking waist can remain in \(a\le r\le b_*+\delta_*(a)\). The same claim holds for vanishing normalized pressure errors with exact room modes if the variational argument uses (P1)–(P2) in place of (67). The tolerance is not evaluated numerically.

### 6.1. Saturation in the two odd half-annuli

Suppose (P8) holds. In each half separately take the first three section eigenvectors of \(Q_j^\pm\) variationally, with multiplicity, and extend by zero. The odd extension by subtraction of the rotated copy doubles squared norm and energy, since \(Q_j\) and \(RQ_j\) are disjoint and on each radial line at most one of the two strict orderings can hold. Select a combination \(u_j\) from this three-dimensional span so that
\[
       v_j=u_j-u_j\circ R,\qquad
       \|v_j\|_2=1,\qquad
       \int |\nabla v_j|^2\le\lambda_3(Q_j^\pm),
\]
and \(v_j\) is perpendicular to the first two real odd-under-\(R\) eigenvectors of the **fixed limiting** half-annulus, extended by zero. These are just two linear constraints; the map into the odd space is injective. The \(u_j\) are auxiliary trial functions, unrelated to the physical \(w_j\).

By compactness in a larger fixed ball, a subsequence of \(v_j\) converges strongly in \(L^2\) and weakly in \(H^1\) to an odd unit vector \(v\) supported in the closure of the limiting half-annulus. It belongs to its Dirichlet form domain by the Lipschitz zero-extension characterization. Orthogonality gives energy at least the third odd level, one. The upper bound in (P8) therefore gives equality, **strong** \(H^1\) convergence and a limiting eigenfunction at one. The two lower modes occupy the lower eigenspace at the stated threshold; alternatively the Rayleigh equality in their orthogonal complement suffices. In particular \(v\ne0\) almost everywhere inside the open half-annulus by analytic interior regularity and connectedness. This conclusion can also be read from the separated degree-four eigenspace.

Do this simultaneously for both halves, retaining a common subsequence. The part of each limiting half-annulus omitted by \(Q_j\cup RQ_j\) has volume tending to zero. Indeed on the omitted set \(v_j=0\); its intersection with \(\{|v|\ge t\}\) has volume at most \(t^{-2}\|v-v_j\|_2^2\), and the remaining volume tends to zero with \(t\downarrow0\). Since \(O_j\) contains both difference regions and the entire inner ball, the envelope converges in volume to \(B(0,b_*)\). The upper radius bound controls any excess outside that ball. This use of both halves is important; saturation of just one hemisphere need not create a full spherical envelope.

### 6.2. Actual exterior limit and a clear test direction in the weak equation

The true envelope totals, extended by zero, are uniformly bounded in \(H^1\) on every fixed enclosing ball by §2. Their pressure measures have uniformly bounded variation. Pass to a subsequence strongly convergent in local \(L^2\) and weakly in local \(H^1\), with weak-* convergence of their pressures. The total-field limit vanishes inside \(B(0,b_*)\) by volume convergence and the uniform \(L^6\) bound. The limit outside is the unique true unit-plane total \(U_*\) of the radius-\(b_*\) ball: it has the zero trace from the interior, is Helmholtz outside by the upper bounds, and the outgoing representation follows from (P4) and compactness of the pressure measures. Any pressure support retained in the inner ball by the weak-* limit is irrelevant for exterior uniqueness.

The zero-extended true own totals \(U_{A_j}\) have the same local compactness. Write \(U\) for a subsequential limit. It vanishes on \(|X|<a\). For exact matches \(U=U_*\) on \(|X|>b_*\) by the exterior identity. For the near-pressure version, (P2) gives \(m_j=O(1)\) and \(E_{p,j}\to0\). The proof of (P7) on any fixed larger ball gives
\[
                  \widetilde U_{A_j}-\widetilde U_{O_j}
                                -\widetilde w_j\to0
                    \quad\text{in }L^2_{\rm loc}.
\]
Indeed take the support radius of the test sources larger if needed. Since \(w_j=0\) outside the housing, \(U=U_*\) on \(|X|>b_*\) follows in this case as well.

We next show that \(U\) satisfies the homogeneous equation in some angular cone all the way from \(a\) to infinity. Volume convergence alone would be insufficient; fine spikes of material could otherwise contribute a surviving capacity obstruction.

Use the upper-half sequence above. Extract \(u_j\to u\) strongly in \(L^2\), weakly in \(H^1\), and almost everywhere, and likewise \(v_j\to v\) almost everywhere. Pointwise \(u_j\) is either \(v_j\) or zero. In any connected open coordinate cylinder \(I\times P\) of radius and direction with compact closure inside the upper half-annulus and \(|v|\) bounded below by a positive number, \(u/v\) belongs locally to \(H^1\) and takes only values zero and one. It is constant there, by the zero weak gradient of a Sobolev function on its level sets. Since \(v=u-u\circ R\) and is odd, reflection gives a cylinder where \(u=v\) if the initial one has \(u=0\).

Choose a small connected angular disk \(P\) and a radius \(r_0\in(a,b_*)\) with \(v(r_0,\omega)\ne0\) on its closure. For the argument below we need radii arbitrarily close to \(a\). This can be arranged using separation of variables: at the critical radius \(v\) has the form
\[
                   v(r,\omega)=\rho_4(r)Y_4(\omega)
\]
on the upper half-annulus, where \(\rho_4(r)\) is the first degree-four radial state, strictly positive for \(a<r<b_*\), and \(Y_4\) is a nonzero degree-four harmonic in the marked parity space. This uses the strict ordering of the first degree-four and second degree-two radial levels given in waist.md §6. Choose \(P\) with \(|Y_4|\) bounded below there. On the connected product \((a,b_*)\times P\), \(u/v\) is locally \(H^1\) and hence is the same zero or one throughout. After reflecting \(P\) if needed, \(u=v\) on that product.

On every smaller closed cylinder there, \(u_j\to v\) strongly in \(H^1\). For the gradient statement use \(\nabla u_j=\mathbf 1_{Q_j^+}\nabla v_j\) almost everywhere, by the disjoint supports of the two extended terms and zero gradient on their zero sets. The complement of \(Q_j^+\) in this smaller cylinder has measure tending to zero by strong \(L^2\) convergence of \(u_j\) and the lower bound on \(|v|\). Strong convergence of \(\nabla v_j\) and absolute continuity of the squared integral of \(\nabla v\) give the assertion.

Fix a smooth test \(\phi\) compactly supported in \(\{r>a,\omega\in P\}\). Choose a closed interval \(I\Subset(a,b_*)\) lying strictly below all radii in its support and a smooth radial weight \(\eta\) supported inside \(I\) of integral one. On a smaller angular disk containing the support use the multiplier
\[
                     h_j(\omega)=\int_I
                             \eta(s)\frac{u_j(s\omega)}{v(s\omega)}\,ds .
\]
It tends to one strongly in angular \(H^1\) on this smaller disk by the cylinder convergence. It can be cut off outside a slightly enlarged disk inside \(P\) without changing the product \(\phi h_j\). This product is a valid compactly supported \(H^1\) test inside \(G_{A_j}\). In fact if the inner radius of \(A_j\) along a direction exceeds \(\max I\), then \(u_j\) on that entire interval vanishes, so \(h_j=0\) there almost everywhere. By continuity of the radial graph, the support of the product lies in directions where the radius of \(A_j\) is at most \(\max I\), and the tested radial variables are strictly larger. Each such test is supported a positive distance from the own material for that index, even though there need not be a common clearance. It tends to \(\phi\) strongly in \(H^1\). Pass to the limit in the homogeneous physical equation of \(U_{A_j}\) against \(\phi h_j\). Weak \(H^1\) convergence now gives
\[
                  LU=0\quad\text{on }\{r>a,\ \omega\in P\}.                \tag{P9}
\]
The passage is a weak test argument using the star geometry, not a claim that any fixed open tube is eventually in every true fluid.

### 6.3. A spherical total cannot supply the inner trace

The prescribed-plane exterior solution \(U_*\) for the sphere continues as a Helmholtz field to all \(r>0\). To verify this without a general analyticity-radius assumption, project onto spherical harmonic degree \(l\). The incident trace and its radial derivative on \(r=b_*\) have degree-\(l\) \(L^2(S^2)\) norms bounded by \(C^{l+1}/(l-1)!\) for \(l\ge1\), by the exponential Taylor series and orthogonality to lower-degree polynomials. For the scattered solution the Dirichlet trace is minus the incident trace. The fixed-sphere outgoing Dirichlet-to-Neumann map is bounded \(H^{1/2}\to H^{-1/2}\), by the fixed exterior Dirichlet estimate and Green's formula, and preserves each degree by separation. Thus its output costs at most \(C(1+l)\) in degree-\(l\) \(L^2\) norm relative to the input. The sphere total therefore has factorially decaying Cauchy coefficients at \(b_*\). For the radial equation
\[
     f_l''+\frac2r f_l'+\big(1-l(l+1)/r^2\big)f_l=0
\]
the system for \(f_l,f_l'/(1+l)\) has norm at most \(C(1+l)\) on any fixed compact positive radial interval. Continuing inward costs at most \(e^{C'(1+l)}\), absorbed by the factorial. The series converges in every fixed Sobolev order on compact annuli by this estimate and the equation, giving an analytic Helmholtz field there.

It agrees with \(U\) on the entire cone of (P9) by continuation from the exterior portion. But \(U\in H^1_{\rm loc}\) is zero inside the ball of radius \(a\), hence the continued spherical field has zero trace at \(r=a\) on an angular patch. Analyticity forces zero trace on that entire sphere. Together with zero trace at \(b_*\), every radial mode with \(l(l+1)>b_*^2\) must vanish on the shell, by its radial energy identity with the positive centrifugal surplus. By ODE uniqueness it vanishes in the exterior as well. This is impossible for the prescribed incident plane: the incident field has infinitely many nonzero degrees (a finite axisymmetric harmonic sum is a polynomial in \(\cos\theta\) and not \(e^{ib_*\cos\theta}\)). For any such nonzero high degree the asserted zero total would make an entire regular incident component outgoing on the exterior, contradicting whole-space outgoing uniqueness. This proves the obstruction (P8).

Finally, if no uniform strict neighborhood above \(b_*(a)\) were excluded at small waist, one could select examples at successively smaller waist with \(b_j\le b_*+1/j\), and if considering the approximate version require \(e_{p,j}\le1/j\). Use \(b_*+1/j\) as the enclosing upper bounds and the variational conclusions on that one uniformly housed sequence. This gives (P8), a contradiction. Here the waist closes toward the fixed circle or zero-capacity compact set of the statement, or more generally through sets admitting the vanishing cutoff costs used there. The direct assertion about (P8) itself does not require that any waist be specified.
