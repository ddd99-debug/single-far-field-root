# The complementary trace on each nearly spherical real nodal wall

## Statement

Use the two enclosing walls, genuine rotated total field \(e^{i\beta}U_C=u+iv\), bands of width \(\varepsilon\), and \(t=\log(s/\varepsilon)\) in the appended radiation-cost theorem. For \(M_i=\|v\|_{L^\infty(S_i)}\), every such sequence obeys
\[
              \liminf_{\varepsilon\downarrow0}
                  \frac{\log(1+M_i)}{t}\ \ge\ 1,\qquad i=1,2.                 \tag{1}
\]
This applies even when either wall is not a radial graph. At the prescribed radial zeros \(n\pi/k\) outside the three-room housing of that theorem there exist single physical obstacles with both upper limits at most one, simultaneously with the sharp far-field upper bound. Any fixed finite list of these radii has the same simultaneous realization. In particular there is a positive band width, depending only on \(a,b,k\), in which no such true experiment has even one of the two selected walls as a complete complex zero wall. More specifically no two original obstacles, whose complete walls respectively lie in those bands and enclose the center, have equal full columns for a single common incident plane. Directions, shape derivatives, wall topology and the interior physical seeds are unrestricted.

## Proof

Work in the centered, rotated spherical expansion of the appended proof, with plane coefficients \(A_{\ell m}\), outgoing coefficients \(c_{\ell m}\), \(X=\|c\|_{\ell^2}\). We establish, for either selected wall separately and for some \(C_0,C_1\) independent of its geometry and phase,
\[
      \left(\sum_m |c_{\ell m}|^2\right)^{1/2}
             \le C_0(1+M_i)\exp(-\ell\log\ell+C_1\ell),\qquad \ell\ge1.       \tag{2}
\]

Here are the uniform exterior estimates behind (2). Fix \(q\in\{a,b\}\). For smooth enclosed domains \(B_{q-\varepsilon}\subset D\subset B_{q+\varepsilon}\), the outgoing solution of \((\Delta+k^2)z=f\) with homogeneous Dirichlet data on \(\partial D\), for \(f\in L^2\) supported in a common ball, satisfies \(\|z\|_{H^1(B_T\setminus\bar D)}\le C_T\|f\|_2\) for small \(\varepsilon\), where \(B_T\) strictly encloses the sources and all these domains. Otherwise take a sequence \(\varepsilon\to0\) and normalized solutions with unit \(H^1\) norm and forcing tending to zero. Extend them by zero across \(D\). Extract weak \(H^1(B_T)\) and strong \(L^2(B_T)\) limits; their traces on the fixed sphere converge strongly in \(L^2(\partial B_T)\) by compactness. The limit vanishes on \(B_q\). Test the truncated variational equation against smooth functions vanishing in a neighborhood of \(\bar B_q\), with arbitrary outer traces. The radiation condition is the bounded \(H^{1/2}\to H^{-1/2}\) spherical outgoing Dirichlet-to-Neumann map \(T^+\); weak convergence of the traces suffices. Such tests are dense in the subspace of \(H^1(B_T)\) vanishing on \(B_q\), by smoothness of the sphere. Hence the limit solves the exterior homogeneous outgoing problem of a sound-soft ball; it is zero by exterior uniqueness. Finally \(\Re\langle T^+g,g\rangle\le C\|g\|_{L^2}^2\), because the real parts of \(k(h^{(1)}_\ell)'(kT)/h^{(1)}_\ell(kT)\) are bounded above by their fixed-argument large-degree asymptotic and the finitely many remaining terms. Testing with the normalized solution now gives \(\|\nabla z\|_2\to0\), a contradiction. For existence on each finite smooth domain one uses the ordinary unique exterior Dirichlet resolvent.

For smooth Dirichlet data \(g\) on \(\partial D\), first solve the harmonic Dirichlet problem between this surface and a fixed larger sphere, with outer data zero. The harmonic lift \(H\) satisfies \(\|H\|_\infty\le\|g\|_\infty\) by testing all real phase projections. Cut it off to zero in a fixed round annulus away from both walls, keeping it equal to \(H\) near \(D\). Its Helmholtz residual is bounded in \(L^2\) by \(C\|g\|_\infty\), since the derivatives of the cutoff are supported where the harmonic interior gradient bound is uniform. Subtract the outgoing homogeneous-boundary forced solution for that residual. This gives the outgoing solution with data \(g\); its \(L^2\) trace on a fixed sphere outside the cutoff and inside \(B_T\) is at most \(C\|g\|_\infty\) by the preceding resolvent estimate and the fixed trace theorem. We never need a uniform \(H^1\) bound on the harmonic lift near the moving wall. Continuous traces can be obtained by uniform approximation if needed.

Apply this to the true rotated scattered field exterior to \(D_i\). Its data \(g=e^{i\beta}(U_C-p)\) there have \(\|g\|_\infty\le 1+M_i\), since \(u=0\). Choose the same fixed observing sphere of radius \(R_*>b+s\) outside both possible cutoffs. Its degree-\(\ell\) trace has norm \(|h_\ell^{(1)}(kR_*)|\|c_{\ell\cdot}\|_2\). The large-degree lower bound on the Hankel factor proves (2).

For a single true body conservation of outgoing minus incoming flux gives
\[
                     X^2=-\sum_{\ell,m}\Re(\bar A_{\ell m}c_{\ell m}).          \tag{3}
\]
One can compute on any enclosing sphere by the spherical Wronskian, first on angular truncations, then pass to the convergent trace pairings. The incident and outgoing pieces of the pure plane individually have infinite coefficient norm; in (3) their equal diagonal flux terms cancel at each fixed degree before the sum. The series remaining is absolutely convergent by (2) for each individual configuration.

Suppose for one \(i\) there is a sequence with \(1+M_i\le\exp(\alpha t)\), where \(0<\alpha<1\). At degrees larger than \(J=\lceil(\alpha+2)t/\log t\rceil\), (2) makes the tail of the right side of (3) \(o(1)\). Indeed each degree is bounded by \(C\sqrt{\ell+1}\exp(\alpha t-\ell\log\ell+C_1\ell)\); starting at this \(J\) it decreases geometrically for large \(t\) and is \(O(e^{-t})\) at the first term. Up to \(J\), Cauchy–Schwarz and \(\|A_{\le J}\|_2=\sqrt{4\pi}(J+1)\) yield \(X^2\le C(J+1)X+o(1)\), so \(X=O(t/\log t)\). By (5) in the appended proof, \(J_{\ell0}=\Re A_{\ell0}+\Re c_{\ell0}=o(1)\) uniformly for \(\ell_0\le\ell\le \lfloor t/\log t\rfloor\). Choose between the latter degree and the previous one so that \(|\Re A_{\ell0}|\ge\sqrt{2\pi(2\ell+1)}\). Thus \(|c_{\ell0}|\) grows at least proportionally to \(\sqrt\ell\), whereas (2) there gives \(\exp\{(\alpha-1+o(1))t\}\to0\). This proves (1).

For the upper limit, take the finite multipole models in the appended construction, cut at \(L=(1+o(1))t/\log t\) with one correcting degree at most \(L+2\). On every selected fixed closed radial tube, the full model including the incident field has sup norm \(\le\exp(L\log L+C_2L)\). This follows from its polynomially bounded coefficients, polynomial spherical harmonic sup bounds and the fixed-argument large-order estimate for \(y_\ell\) on a compact interval of positive radii. After fixing the model, choose a single physical approximation with full complex \(C^1\) discrepancy on all tubes smaller than one and small enough to place the actual graphs within the prescribed bands, also keeping far-field discrepancy below one. Then \(\log(1+M_i)\le(1+o(1))t\) on every selected graph. The previous optimal far-field upper bound is preserved.

If the additional assertion about a complete complex wall were false for arbitrarily small widths, \(M_i=0\) along a subsequence for one fixed \(i\), contradicting (1). For an equal-column pair in the two disjoint bands, the outer body encloses the inner one by the ball sandwiches. Rellich's lemma identifies both totals outside the outer body. The inner total therefore vanishes on both complete walls; use it for \(U_C\). This contradiction proves the last assertion.



# Dependency: complete radiation cost argument and physical realization

# Radiation cost of two nearly concentric zeros of one physical quadrature

## Statement

Fix \(k>0\), \(0<a<b\), and a center \(o\in\mathbb R^3\). Put \(s=\min(a,b-a,k^{-1})/10\), \(t=\log(s/\varepsilon)\), \(Q=t/\log t\) for small \(\varepsilon>0\). Use spherical area and the convention \(U_C=p+e^{ikr}F_C/(4\pi r)+O(r^{-2})\) at infinity, with the genuine coefficient-one plane \(p=e^{ikd\cdot x}\). A physical obstacle \(C\) is a bounded, nonempty connected open sound-soft body, with connected complete compact embedded smooth one-sided boundary and connected own exterior.

Suppose two smooth connected closed embedded surfaces \(S_1,S_2\) enclose \(o\), with bounded interiors \(D_1,D_2\). They lie in \(\big||x-o|-a\big|\le\varepsilon\) and \(\big||x-o|-b\big|\le\varepsilon\), respectively. Assume \(\bar C\subset\bar D_1\), and that the trace of \(u=\Re(e^{i\beta}U_C)\) vanishes on both surfaces for a single constant phase \(\beta\). Physical Dirichlet traces on portions coinciding with the obstacle wall are allowed. Then, along **every** such sequence as \(\varepsilon\downarrow0\),
\[
  \liminf \frac{\|F_C\|_{L^2(S^2)}}{Q}
        \ \ge\ \frac{4\pi\sqrt{2\pi}}{k}.                                      \tag{1}
\]
The direction and the phase may vary with the sequence. There are no surface derivative, area, or genus bounds. In particular a physical quadrature cannot vanish on two exact concentric enclosing spheres, and the optical theorem forces the forward imaginary far field to diverge at least quadratically in \(Q\).

For the converse take a ball \(K=B_R(o)\) that can contain three separated closed balls of radius \(\pi/k\) with positive clearance. Let \(a=n_1\pi/k,\ b=n_2\pi/k\), where \(R<a<b\) and \(n_1,n_2\) are positive integers. Fix any \(d,\beta\). For every sufficiently small \(\varepsilon\) one actual obstacle \(\bar C\Subset K\) realizes regular analytic radial zero graphs in both prescribed bands with
\[
   \limsup_{\varepsilon\downarrow0}
   \frac{\|F_C\|_2}{Q}\ \le\ \frac{4\pi\sqrt{2\pi}}{k}.                       \tag{2}
\]
The same upper bound works simultaneously at any fixed finite number of such distinct radii. The positive construction uses the appended three-room physical realization and its compact near-field consequence. The lower bound uses only the original exterior problem. These statements concern a real quadrature of a single fixed physical experiment.

## Proof

Write \(r=|x-o|\), and take real orthonormal spherical harmonics with polar axis \(d\), with \(Y_{\ell0}\) positive at that pole. The rotated total, outside \(B_{a+\varepsilon}(o)\), has radial components
\[
    A_{\ell m} j_\ell(kr)+c_{\ell m}h_\ell^{(1)}(kr),\qquad
    A_{\ell m}=e^{i(\beta+kd\cdot o)}i^\ell\sqrt{4\pi(2\ell+1)}\,{\bf1}_{m=0}.
\]
Here and below that expansion is for the full complex field; use \(J_{\ell m}=\Re A_{\ell m}+\Re c_{\ell m}\), \(N_{\ell m}=-\Im c_{\ell m}\) for the coefficients of \(u\) in the real \(j_\ell,y_\ell\) basis. Write \(X=\|c\|_{\ell^2}=k\|F_C\|_2/(4\pi)\); translation and the phase rotation preserve this norm. These identities follow by separation of variables and the large-radius outgoing asymptotic in each fixed mode. For every single finite physical body all series are smooth on each compact spherical shell outside the containing ball.

Jordan separation gives \(B_{a-\varepsilon}(o)\subset D_1\subset B_{a+\varepsilon}(o)\), and the corresponding inclusions at \(b\), with immaterial changes of open endpoints. Let \(\Omega=D_2\setminus\bar D_1\). Its two smooth disjoint walls have zero real trace. Thus \(u|_\Omega\in H^1_0(\Omega)\) solves \(-\Delta u=k^2u\); its zero extension \(w\) to all space satisfies
\[
                      \|\nabla w\|_2=k\|w\|_2.                                  \tag{3}
\]
The zero extension is used for the energy and comparison estimates, not as a homogeneous global Helmholtz solution.

We first bound \(\|w\|_2\le C(1+X)\) uniformly. Outside the middle band \(I_\varepsilon=[a+2\varepsilon,b-2\varepsilon]\) the support of \(w\) lies in two layers of thickness \(3\varepsilon\). In each layer its squared \(L^2\) norm is bounded by \(C\varepsilon^2\|\partial_r w\|_2^2\) by radial integration from its zero side, since \(r\) there is bounded above and below by positive constants. On the middle band the degrees \(\ell>J\) contribute at most \((b+\varepsilon)^2\|\nabla w\|_2^2/((J+1)(J+2))\), by the spherical Dirichlet form. For fixed large \(J\) the modes through \(J\) on this band have squared norm at most \(C_J(1+X)^2\) by their displayed radial expansion and uniform boundedness of the finitely many radial functions on \([a,b]\). Choose \(J\) first and then \(\varepsilon\) small to absorb the two multiples of (3).

There is a uniform bound \(\|w\|_\infty\le C\|w\|_2\). For clarity, \(|w|\) satisfies \(-\Delta |w|\le k^2|w|\) distributionally in all space. This follows by testing the positive and negative parts inside \(\Omega\) with truncations of their signs times nonnegative smooth test functions, passing to the zero extension; the gradient term from the sign cutoff has nonnegative sign. Consequently \(e^{kz}|w(x)|\) is nonnegative subharmonic on \(\mathbb R^4_{x,z}\). Its unit-ball mean-value bound and Cauchy–Schwarz give the asserted estimate (or use any fixed radius). At each of the two ends of \(I_\varepsilon\) one has the stronger estimates
\[
 \|u(a+2\varepsilon,\cdot)\|_\infty+
 \|u(b-2\varepsilon,\cdot)\|_\infty\le C\varepsilon(1+X).                     \tag{4}
\]
Indeed \(-\Delta |w|\le k^2\|w\|_\infty\). In the round annulus \([a-\varepsilon,a+s]\) compare with \(\|w\|_\infty P(r)\), where \(-\Delta P=k^2\), \(P(a-\varepsilon)=0,\ P(a+s)=1\). The weak maximum principle applies on this fixed-annulus type domain. The radial solution is a linear combination of \(1,r^{-1},r^2\) with bounded coefficients as \(\varepsilon\to0\). This gives \(P(a+2\varepsilon)\le C\varepsilon\). At the other end use \([b-s,b+\varepsilon]\) and the reversed boundary values. Neither estimate differentiates a moving surface.

Set \(\rho=a+2\varepsilon,\ \sigma=b-2\varepsilon\). For all sufficiently large \(\ell\), uniformly in these radii,
\[
  |J_{\ell m}|
  \le C\varepsilon(1+X)\exp\{\ell\log\ell+C_0\ell\}.                           \tag{5}
\]
To see this solve the two equations \(u_{\ell m}(r)=J_{\ell m}j_\ell(kr)+N_{\ell m}y_\ell(kr)\) at \(\rho,\sigma\) by eliminating \(N_{\ell m}\). On compact positive argument intervals
\(j_\ell(z)=(1+O(1/\ell))z^\ell/(2\ell+1)!!\) and
\(y_\ell(z)=-(1+O(1/\ell))(2\ell-1)!!/z^{\ell+1}\). These estimates follow from the fixed-argument Bessel series or large-order asymptotics. Thus the determinant after division by \(y_\ell(k\rho)\) has modulus at least \(j_\ell(k\sigma)/2\), since the competing ratio is at most \(C(\rho/\sigma)^{2\ell+1}\). The numerator is controlled by (4) and the unit \(L^2\) norm of the spherical harmonic. The lower bound for \(j_\ell(k\sigma)\) gives (5). The underlying series and large-order formulas are given in NIST DLMF §§10.19 and 10.53, https://dlmf.nist.gov/10.19 and https://dlmf.nist.gov/10.53.

To prove (1), only subsequences with \(X/Q\) bounded need be tested. On them \(X=O(Q)\). Put \(L=\lfloor t/\log t\rfloor\). For all degrees from a fixed sufficiently large \(\ell_0\) through \(L\), the right side in (5) tends to zero uniformly, since \(L\log L+C_0L\le t-(\log\log t-C_0)t/\log t\) for large \(t\). The zonal coefficients therefore satisfy \(\Re c_{\ell0}=-\Re A_{\ell0}+o(1)\) throughout this range. The exact alternating even and odd weights give
\[
     \sum_{\ell=\ell_0}^L|\Re A_{\ell0}|^2=2\pi L^2+O(L+1)
\]
uniformly in the combined phase, by \(\cos^2 v=(1+\cos(2v))/2\) and the alternating sum of \(2\ell+1\). The \(\ell^2\) norm of the \(o(1)\) errors is \(o(\sqrt L)\). This yields \(\liminf X/Q\ge\sqrt{2\pi}\). Exact spheres would satisfy the hypotheses for every positive \(\varepsilon\) with the same finite \(F_C\), an impossibility. The flux identity for each true body gives \(\Im F_C(d)= k\|F_C\|_2^2/(16\pi^2)\).

For (2) first construct a finite outgoing multipole field, with the same incident plane. Work in the rotated basis above. For \(1\le\ell\le L\) take \(c_{\ell0}=-\Re A_{\ell0}\) real. Set \(c_{00}=\sqrt{4\pi}-\Re A_{00}\) real. All unused coefficients are zero. Each of the first group has zero flux contribution \(|c|^2+\Re(\bar A c)\); denote by \(D\) the contribution of the zeroth mode, bounded uniformly in phase. Choose one \(l=L+1\) or \(L+2\) with \(|\Re A_{l0}|\ge\sqrt{2\pi(2l+1)}\). A real root \(x=O((1+|D|)/\sqrt l)\) of \(x^2+(\Re A_{l0})x=-D\) exists for large \(L\); use it for \(c_{l0}\). The Hankel Wronskian gives total outward flux \(k^{-1}\sum(|c|^2+\Re(\bar A c))=0\). The coefficient norm is \(\sqrt{2\pi}L(1+o(1))\).

On fixed tubes about the chosen radii the real part of this rotated model equals \(j_0(kr)\) plus an error bounded in \(C^1\) by \(\exp(-L\log L+C_1L)\). This follows by summing the incident regular tail above \(L\) and the one extra real correction, using the fixed-argument estimate for \(j_\ell\), its derivative recurrence and the polynomial bounds for spherical harmonic derivatives. Take
\[
       L=\left\lceil \left(1+\frac{3\log\log t}{\log t}\right)
                           \frac{t}{\log t}\right\rceil .
\]
Then the error is \(o(\varepsilon)\). The simple radial zeros of \(j_0\) give one transverse radial zero graph in each tube lying within \(\varepsilon/2\) of its prescribed radius for small \(\varepsilon\).

The model unrotated has a smooth trace on \(\partial K\) and one physical incident plane with a finite outgoing correction and zero flux. The three-room construction stated in the appended dependency approximates that target simultaneously in the far field and in \(C^1\) on the fixed exterior compact tubes. In detail the selected true trace measures with bounded total variation converge weakly to the prescribed trace times surface area, so the smooth exterior Poisson kernels for both observations converge on the same diagonal sequence. The total-variation bound may depend on the fixed model; one chooses \(L\) first. Take the far-field error less than one and the tube \(C^1\) error small enough to keep the simple graphs in their prescribed bands. Every resulting finite true material has all the original connectivity and smoothness properties. Dividing the far-field norm by \(Q\) gives (2).



# Dependency: simultaneous physical realization on exterior compact sets and in the far field

# Local density of one true quadrature and arbitrarily many exact enclosing nodal walls

## Statement

Fix any \(k>0\) and any coefficient-one incident plane with prescribed direction \(d\). Let \(K=B_R(0)\) be a fixed ball large enough to contain three separated closed balls of radius \(\pi/k\), with clearance. For \(R\le R_1<R_2\le\infty\), the restrictions to \(R_1<|x|<R_2\) of the real parts of the true total fields of original smooth sound-soft obstacles \(\bar C\Subset K\) are dense in all real solutions of \((\Delta+k^2)v=0\) there, in the \(C^\infty_{\rm loc}\) topology. The physical plane does not vary.

For any \(M\ge1\), prescribe \(M\) distinct radii \(r_i=n_i\pi/k>R\), mutually disjoint sufficiently small radial tubes about those spheres, a finite \(m\), and a positive tolerance. There is one original body compactly inside the same \(K\) such that within the union of these tubes the actual zero set of \(\Re U_C\) is exactly the union of \(M\) regular real analytic embedded spheres. There is one radial graph in each tube, enclosing \(\bar K\) and \(C^m\)-close to the corresponding prescribed sphere within the tolerance. These selected graphs are strictly nested. The exterior may contain additional zero sets outside the selected tubes. The actual \(\Im U_C\) takes both signs on each of them. Each of these complete real nodal walls therefore contains zeros of the full complex physical field without being a complete complex zero wall. The true walls of \(C\), its material and its own fluid are connected as in the original problem.

## Proof

We first detail a near-field consequence of the three-room construction. For any smooth Dirichlet datum \(t\) on \(\partial K\) for which the field \(U_K+P_K^+t\) has zero total flux, that construction approximates this very complex field in \(C^\infty\) on every compact subset of the exterior of \(K\). For independent \(\Re t,\Im t\) the construction writes \(t\,dS=\sum_{i=1}^3 z_i\rho_i\) with positive probability measures, and the localized true exterior trace is
\[
             \gamma w\,dS=\sum_i \xi_i\sigma_i + (\gamma v)\,dS .
\]
At fixed atomic array, the signed probability approximants \(\sigma_i\) have total variation one and converge weakly to the selected positive atomic profiles. The complementary field satisfies \(\|v\|_{H^1(K)}\le C|\Sigma|^{1/2}(1+|\xi|)\), by its bounded inverse and the mixed cross-term estimate, hence \(\|\gamma v\|_1\le C|\Sigma|(1+|\xi|)\). On the subsequent array diagonal \(\xi_i\to z_i\), since the finite radiation Gram matrices are uniformly positive for this fixed target. Choose the finite widths to secure weak convergence of the actual traces to \(t\,dS\) with bounded total variation (test a countable dense list in \(C(\partial K)\)). The exterior Dirichlet Poisson kernel and all its spatial derivatives are smooth in the source-wall variable on each fixed exterior compact, uniformly in the receiving point. Thus the actual exterior fields and every fixed derivative converge uniformly there. The per-index inward perturbation can be chosen small enough also for these compact near-field seminorms by smooth fixed-body forward dependence.

For dependent traces with \(Bt\ne0\), approximate \(t\) smoothly on the wall by traces with independent real and imaginary parts. For a nearby trace \(\tilde t\), multiply by \(-\operatorname{Im}\int\overline{\tilde t}\,q_K(d)/(b\|B\tilde t\|^2)\), a positive real number tending to one, to restore zero flux; take a diagonal limit. If \(Bt=0\), its injectivity gives \(t=0\), recoverable by smooth inward approximations of \(K\). These arguments apply to any prescribed fixed finite list of physical compact sets. Here \(B\) is the Poisson far-field operator and \(b=k/(16\pi^2)\). The complete three-room estimates are included as a dependency.

Choose real orthonormal spherical harmonics with axis \(d\). The plane expansion is \(p=\sum a_{\ell m}j_\ell(kr)Y_{\ell m}\). Only \(m=0\) occurs, with \(a_{\ell0}=i^\ell\sqrt{4\pi(2\ell+1)}\), using harmonics positive at the incident pole. For a finite outgoing multipole sum \(s=\sum c_{\ell m}h^{(1)}_\ell(kr)Y_{\ell m}\), its total \(p+s\) has outward flux
\[
          k^{-1}\sum_{\ell,m}
                 \big(|c_{\ell m}|^2+\operatorname{Re}(\bar a_{\ell m}c_{\ell m})\big).       \tag{1}
\]
Indeed \(j_\ell=(h^{(1)}_\ell+h^{(2)}_\ell)/2\), the outgoing coefficient is \(a/2+c\) and the incoming coefficient is \(a/2\). Their fluxes from the spherical Wronskian are \(\pm1/k\) for unit radial coefficients in the stated orthonormal basis. The unmodified plane modes contribute zero. The trace of \(p+s\) on \(\partial K\) is smooth and its outgoing correction has sources only at the origin, so it equals \(U_K+P_K^+t\) outside \(K\) for this trace \(t\).

Let \(v\) be a real Helmholtz solution on the annulus. On any smaller closed subannulus its spherical series in the real radial basis \(j_\ell,y_\ell\) converges with all derivatives. Indeed project its smooth angular data, which converge with all derivatives on compact radial intervals by spherical elliptic estimates; the scalar radial ODE supplies the two real coefficients for each harmonic. For indices through \(L\) take \(c_{\ell m}\) so that the \(j_\ell,y_\ell\) coefficients in \(\Re(p+s)\) equal the corresponding two real coefficients of \(v\): these are \(\Re a_{\ell m}+\Re c_{\ell m}\) and \(-\Im c_{\ell m}\). The omitted incident partial waves tend to zero uniformly with all fixed derivatives on the closed subannulus. This fits any required finite seminorm for large \(L\). The number \(D=\sum_{\ell\le L,m}(|c|^2+\operatorname{Re}(\bar a c))\) can have either sign.

At one even degree \(l>L\) use the real harmonic \(m=0\), for which \(a=a_{l0}\) is real with \(|a|\to\infty\). The equation for an extra *real* outgoing coefficient \(x\) is \(x^2+a x=-D\). For all sufficiently large even \(l\) there is a root of magnitude \(O_D(1/|a|)\) by the quadratic formula (take zero when \(D=0\)). This cancels the complete flux exactly. Its change in the real part on the observation annulus is only \(x j_l(kr)Y_{l0}\), tending to zero in every fixed seminorm for increasing \(l\), by the factorial decay of \(j_l\) on bounded \(kr\) and polynomial angular derivative bounds. The imaginary companion \(x y_l(kr)Y_{l0}\) is allowed to be large. All choices at this step involve a finite sum, hence a smooth wall trace. Apply the near-field consequence to approximate its real quadrature by a true original body. Exhausting the given annulus by compact subannuli proves the density statement.

For the exact closed walls it is helpful also to control the second quadrature. Use the explicit zero-flux model with \(c_{\ell0}=-a_{\ell0}\) at even \(2\le\ell\le L\), and zero for all other modes. Each summand in (1) vanishes. Its real quadrature equals \(j_0(kr)\) plus the tail of the even incident modes above \(L\), while its imaginary quadrature is \(\sin(kd\cdot x)\) plus a finite even function under reflection in \(d^\perp\). On fixed disjoint thin tubes about the chosen radii this real field converges in every fixed derivative order to \(j_0\) as \(L\to\infty\). Its radial derivative has one strict sign through each tube for all sufficiently large \(L\), and its two end values have opposite signs. Hence each ray from the origin has one simple zero in each tube, giving an analytic sphere graph by the implicit function theorem. The graphs are even under the stated reflection and invariant under rotations about \(d\).

Each of these model graphs has a pair of reflected points with \(d\cdot x=\pm\pi/(2k)\): along a path from the equatorial circle to the positive pole this follows by continuity since its radius near the pole exceeds \(\pi/(2k)\). The two values of the imaginary field differ by two, by the evenness of the outgoing correction. On each graph its imaginary part therefore has absolute value at least one somewhere. Fix this finite model before approximating it. Apply full complex near-field approximation throughout the tubes, using sufficiently small error relative to this model's finite derivative bounds, including any large imaginary derivatives. The real part of the actual total then has the same unique regular analytic zero graph in each tube, and its imaginary part is nonzero somewhere on each actual graph. The implicit function theorem gives the required \(C^m\) closeness to the selected spheres by first choosing \(L\), then the actual obstacle.

Finally the imaginary flux of the actual total across each such graph is zero, by Green's identity between it and the enclosed sound-soft material. Put \(u=\Re U_C,\ v=\Im U_C\). On the graph \(u=0\), so this flux is \(-\int v\,\partial_\nu u\). The outer normal derivative \(\partial_\nu u\) has strict constant sign by radial transversality and the radial graph description. Thus \(v\), continuous and nonzero somewhere, assumes both signs there. This verifies explicitly which part of the physical complex wall condition still fails at each complete added surface.



## Three chamber and small-aperture proofs

# Three separate resonant rooms and the closure of genuine one-plane far fields

### Dependency statement

Fix \(k>0\), \(d\in S^2\), the unit plane \(p=e^{ikd\cdot x}\), and \(b=k/(16\pi^2)\). Use surface area on \(S^2\) and the outgoing normalization \(e^{ikr}F(\theta)/(4\pi r)\). Let \(K\) be any prescribed bounded original smooth body which can contain three disjoint closed balls of radius \(\pi/k\), separated from each other and from its complete boundary \(\Gamma\) by positive distances. Its material, complete boundary and exterior are connected; its topology is arbitrary. Then the \(C^\infty(S^2)\) closure of the true single-plane columns of original smooth sound-soft bodies compactly inside \(K\) is exactly
\[
       \{F\in C^\infty(S^2;\mathbb C):
               \operatorname{Im}F(d)=b\|F\|_{L^2(S^2)}^2\}.          \tag{1}
\]
Every target can also be approached by bodies formed from \(K\) by opening three fixed limiting rooms to its wall. The net area of the apertures tends to zero, and the rest of the exterior wall equals \(\Gamma\) before an arbitrarily small final inward deformation. The three room interiors do not connect to one another within \(K\). Their physical coupling takes place through the ordinary exterior of the same sound-soft obstacle. Each finite material, entire smooth one-sided boundary and own exterior is connected.

In particular every genuine fixed-plane column of another smooth original obstacle, at this same \(k,d\), can be approximated in all observation derivatives. The zero column also belongs to this closure. It is never the exact column of a nonempty original body because the incident plane has no zeros. For a smooth original \(\bar A\Subset K\) with \(F_A\ne F_K\), exact matches to \(A\), or to references converging smoothly to \(A\), are impossible at infinitely many indices of the constructed approximations. The closure in (1) does not determine injectivity of the original exact map.

### Dependency proof

**The outgoing wall source and its flux.** Write \(q(x,e)=\partial_{\nu_K}U_K(x;e)\) in the material-outward normal. For a finite real measure \(\rho\) on the smooth wall set \(Q_\rho(e)=\int q(x,e)\,d\rho(x)\), \(B\rho(\theta)=Q_\rho(-\theta)\). Extend \(B\) complex linearly. This is the Dirichlet Poisson far-field operator, by Green's identity with the physical plane of direction \(-\theta\); its kernel is smooth in both variables. Distributional boundary traces and exterior uniqueness make \(B\) injective. For wall densities the outgoing Dirichlet-to-Neumann map is \(\Lambda^+=R+iI\), with \(R\) real symmetric and \(I=bB^*B\) real symmetric. The flux of an outgoing field proves the last factorization by polarization; incoming and outgoing maps are interchanged by both adjoint and conjugation. Inner products are linear in the second variable.

For any complex smooth density \(t\) relative to \(dS\), add its outgoing Poisson field to \(U_K\). The trace is \(t\), derivative \(q(\cdot,d)+\Lambda^+t\), far field \(F_K+Bt\). The imaginary flux through a large sphere is
\[
 \operatorname{Im}\int_\Gamma\bar t\,q(\cdot,d)+b\|Bt\|^2
             = b\|F_K+Bt\|^2-\operatorname{Im}(F_K+Bt)(d).         \tag{2}
\]
The cross flux of the incident plane and an outgoing field of amplitude \(V\) is \(-\operatorname{Im}V(d)\), from the bilinear plane-wave Green identity, and the pure outgoing flux is \(b\|V\|^2\). This proves (2), including its sign. Every original column satisfies the optical identity by zero wall trace, proving the necessity in (1).

**Three positive profiles.** First let \(t\) satisfy the zero-flux condition that the left side of (2) vanish. Suppose \(\Re t,\Im t\) are linearly independent as real functions. Let \(\omega_i\) be the three cube roots of unity. Choose a smooth real \(h>1+\|t\|_\infty\) outside their real linear span, where the span meant is that of \(\Re t,\Im t\). Set
\[
  w_i=h+\tfrac23\Re(\bar\omega_i t),\qquad
  c_i=\int_\Gamma w_i\,dS,\quad z_i=c_i\omega_i,\quad \rho_i=w_i\,dS/c_i .
\]
Each \(\rho_i\) is a strictly positive probability and \(t\,dS=\sum_i z_i\rho_i\). The three real densities are linearly independent, since the three coefficient rows of \(1,\Re\omega_i,\Im\omega_i\) are independent. Define
\[
       g_i=Q_{\rho_i}(d),\qquad G_{ij}=b\langle B\rho_i,B\rho_j\rangle .
\]
Here \(G\) is real symmetric positive definite by the preceding reality and injectivity. By (2), \(\Im[z^*(g+iGz)]=0\). There is a real symmetric matrix \(T_0\) with \(T_0z=g+iGz\). In fact its values on \(x=\Re z,\ y=\Im z\) must be \(\Re(g+iGz),\Im(g+iGz)\), and these assignments on the independent real vectors \(x,y\) are symmetric on their span precisely by that scalar imaginary-part condition. Complete to a symmetric matrix on \(\mathbb R^3\) by its transpose entries and an arbitrary complementary diagonal. The positive vector \(n_i=1/c_i\) is orthogonal to both \(x,y\). Therefore \(T_0-Lnn^\top\) has the same action on \(z\) for every \(L>0\), and all three of its off-diagonal entries tend to \(-\infty\). The sign and the ability to shift all three entries together will be used in the actual geometry.

**Prescribing exterior interactions using pairs of nearby outlets.** On distinct wall points use the real symmetric kernel \(R(x,y)\) relative to surface area. This kernel is smooth away from the diagonal. Near the diagonal its leading term is strictly positive of order \(\operatorname{dist}(x,y)^{-3}\), uniformly in the direction. In surface coordinates the principal symbol is \(-|\xi|_g\) in the chosen outward normal. The inverse Fourier kernel of this symbol off the diagonal has positive leading coefficient, as for the normal derivative of the half-space Poisson kernel. Terms of order zero contribute \(O(\operatorname{dist}^{-2})\). This is the same kernel sign used in the single-ground-room proof. [Dirichlet-to-Neumann principal symbol](https://doi.org/10.4171/JST/399)

Approximate each \(\rho_i\) weakly by finite probabilities on distinct wall points, with all three supports disjoint. At this finite stage choose three further distinct centers on \(\Gamma\), disjoint from these original atoms, one center per unordered pair \(\{i,j\}\). Use disjoint small neighborhoods of all three centers missing every original atom. Fix \(0<\eta<1/4\), to tend to zero as the finite approximations are refined. Multiply each original finite probability by \(1-2\eta\). In each of the two pairs incident to room \(i\) give its profile an additional atom of mass \(\eta\). For the pair \(i<j\), the new \(i\)-atom is its center and the \(j\)-atom moves a distance \(r_{ij}>0\) along a fixed short geodesic from that center. All the radii vary independently below a small \(r_0\) within their respective neighborhoods. Write the resulting probabilities as \(\nu_i(r)\). For any finite angular derivative order their \(B\) and \(Q\) images approach those of \(\rho_i\) uniformly over the radii as the finite approximations are refined and \(\eta\to0\). No bound on derivatives of this atomic approximation on \(\Gamma\) is used.

For each pair define
\[
 E_{ij}(r)=-\int_{\Gamma^2}R(x,y)\,d\nu_i(x)d\nu_j(y)\qquad (i\ne j).
\]
At this fixed finite stage \(E_{ij}\) is \(-\eta^2R(y_{ij},y'_{ij}(r_{ij}))\) plus a function bounded uniformly for all three radii down to zero. All other pairings in this entry stay at a positive separation, even if the radii assigned to different pairs tend to zero. In particular \(E_{ij}\) is bounded below on its face \(r_{ij}=r_0\). Choose \(L\) large enough that \(T=T_0-Lnn^\top\) has \(T_{ij}\) below all three such face lower bounds. Then choose \(r_{\min}>0\) small enough so \(E_{ij}<T_{ij}\) on the opposite face \(r_{ij}=r_{\min}\), simultaneously for all pairs. The continuous map \(E_{ij}-T_{ij}\) on this three-dimensional box has a zero by the Poincaré–Miranda theorem (equivalently, homotope componentwise to the centered coordinates using the face signs). Fix these radii for this finite array. Thus its true cross-kernel pairings have exactly the requested off-diagonal signs and magnitudes. Self-interactions of room \(i\) will be included in its separately tuned real form.

**The three actual rooms at the fixed frequency.** Take the three deep balls in the hypothesis, each with simple Dirichlet ground energy \(k^2\) and a fixed next-level gap. They and their small independent scale offsets have disjoint closures in \(K\). The corridor obtained by removing the three closed balls from \(K\) is connected; paths can detour in their disjoint spherical collars. For this finite array connect each ball to its assigned atoms by mutually disjoint embedded arcs, disjoint from all other balls and all other arcs, normal to the walls at the endpoints, by general position in three dimensions. Cut narrow smooth channels around them, with disjoint closures across rooms. Round the junctions and use flat smooth tangent lips with real open mouths, as in the one-ground-room construction. The remaining material stays connected by detours along the fluid tubes' material-side lateral collars. At least one tube joins each room boundary to the punctured outer boundary, so the full wall is connected; additional tubes add handles and the open rooms all join the connected exterior. Before the optional last inward move, all finite bodies have the full original Dirichlet condition and agree with the outer wall off the mouths.

For the fluid \(W_i\) of room \(i\) in \(K\), use \(V_i\subset H^1(K)\) of functions zero a.e. outside \(W_i\) (values on boundary sets of volume zero are immaterial). Its diagonal real form is \(\|\nabla v\|^2-\langle\gamma v,R\gamma v\rangle\), with \(L^2(K)\) mass. By the one-ground-room tuning theorem, for each sufficiently small common width scale we can choose its individual channel widths and its ball scaling so that its real normalized ground state \(\phi_i\) has absolute trace shares exactly the atomic weights of \(\nu_i\), and
\[
        m_i=\|\gamma\phi_i\|_1>0,\qquad
          (\mu_{1i}-k^2)/m_i^2=T_{ii}.
\]
For completeness the tuning varies the relative channel widths on their closed simplex. A vanishing width removes that channel, preserving the appropriate face for the normalized absolute trace shares. The room scale moves the ground eigenvalue across \(k^2\) with the other levels uniformly above it. Trace compactness and convergence of the bounded forms give continuity up to faces: the active room and surviving channels move by a diffeomorphism tending to identity, extra new channels only enlarge the spaces, and collapsing channels leave volume-zero arcs. The trace mass cannot be zero, because the variational boundary condition then gives zero Cauchy data at an open mouth. The homotopy to the identity simplex map times the reversed centered scale coordinate, using the face conditions and the opposite signs of \(\mu_{1i}-k^2-T_{ii}m_i^2\) at the scale ends, gives nonzero product degree. This tuning involves no other room's form. The three disjoint constructions thus work simultaneously. Orient \(\phi_i\) by \(\langle|\phi_i|,\phi_i\rangle\ge0\); the signed normalized traces \(\sigma_i=(\gamma\phi_i)dS/m_i\) have total variation one and converge weakly to \(\nu_i\). The last fact uses the spectral gap and the bounded negative off-diagonal part of \(R\): put \(v=|\phi_i|-\langle|\phi_i|,\phi_i\rangle\phi_i\). Its \(H^1\) norm is \(O(m_i)\) by the spectral gap and the bound \(a(|\phi_i|)-a(\phi_i)\le C m_i^2\). Thus the negative trace mass is \(O(|\Sigma|^{1/2}m_i)\), where \(\Sigma\) is the union of the mouths. These arguments and the detailed single-room geometry are given in the appended single-room proof.

**Actual scattering, including all off-diagonal terms.** The space for the fluid in \(K\) is the direct sum of the three \(V_i\), by positive separation at this fixed array. Let \(w\) be the true interior total zero-extended through the remnant material. Matching it to the exterior outgoing solution of its wall trace plus \(U_K\) gives the weak equation on this sum with bulk form \(\int\nabla\bar v\cdot\nabla w-k^2\bar v w\), wall form \(-\langle\gamma v,R\gamma w\rangle-i b\langle B\gamma v,B\gamma w\rangle\), and right side \(\int\overline{\gamma v}\,q(\cdot,d)\). The exact observed difference from \(F_K\) is \(B\gamma w\).

Split each room into its first real mode and its orthogonal complement. On the combined complement the direct sum of the three diagonal real restrictions minus \(k^2\) is uniformly coercive in \(H^1\), by the second-level gaps and the fixed-container Gårding inequality. Every interaction through \(R\) between different rooms has a smooth bounded kernel on their separated aperture neighborhoods for this finite array. The radiation kernel \(I\) is smooth also on the diagonal. Therefore the remaining complementary interactions have norm \(O(|\Sigma|)\), by \(\|\gamma v\|_1\le C|\Sigma|^{1/2}\|v\|_{H^1(K)}\). The complementary inverse stays bounded. Pairing one normalized mode \(\phi_i/m_i\) with the complement through these interactions costs \(O(|\Sigma|^{1/2})\) in either slot since its wall trace has unit absolute mass. The same-room diagonal real coupling to its own complement is exactly zero by the eigenfunction equation. The complementary incident load is \(O(|\Sigma|^{1/2})\). These constants may depend on the finite array including its smallest positive atom separation. No uniformity across a later diagonal choice is required.

Write \(w=\sum_i \xi_i\phi_i/m_i+v\) with \(v\) in the complement. Eliminating \(v\) gives errors \(O(|\Sigma|)\) in the scaled \(3\)-by-\(3\) system and its right side. Its diagonal real entries are \(T_{ii}\); its off-diagonal real entries are \(-\int R\,d\sigma_i d\sigma_j\to E_{ij}=T_{ij}\) by separated supports. Its imaginary matrix is \(-iG_\sigma\), \((G_\sigma)_{ij}=b\langle B\sigma_i,B\sigma_j\rangle\). The right side before the vanishing error is \(g_{\sigma,i}=Q_{\sigma_i}(d)\). The eliminated part of the observed field is \(O_{C^r}(|\Sigma|(1+|\xi|))\). Smoothness of the physical Poisson kernel and the fixed-array weak convergence give the limit
\[
    F_K+\sum_i [\, (T-iG_\nu)^{-1}g_\nu\,]_i\, B\nu_i .               \tag{3}
\]
For all sufficiently fine arrays \(G_\nu\) stays uniformly positive since \(G_\rho>0\). Once an array is fixed the same is true through its small-width limit. For real symmetric \(T\), \(\|(T-iG_\nu)^{-1}\|\le1/\lambda_{\min}(G_\nu)\), independently of how large the chosen \(L\) or the individual diagonal detunings become. Norms of all remaining error constants at fixed array are finite. Because \(Tz=g+iG_\rho z\) for every chosen \(L\), subtracting this equation shows \((T-iG_\nu)^{-1}g_\nu\to z\) as the arrays are refined. The limiting output (3) thus tends to \(F_K+Bt\) in all angular derivatives. At each array take the widths small enough for its actual output to be within \(1/j\) in the first \(j\) derivatives, its total aperture area below \(1/j\), and the individual room scales within \(1/j\) of their limiting values. This is a sequence of actual hard obstacles.

**Every optically admissible column.** Finite outgoing spherical multipole sums centered at an interior point of \(K\) give smooth exterior wall traces. Their far amplitudes span a translation phase times the spherical polynomials, dense in \(C^\infty(S^2)\). Given \(F\) on the right of (1) with \(V=F-F_K\ne0\), choose smooth wall traces \(\tilde t_j\) with \(B\tilde t_j\to V\) in \(C^\infty\). We may make their real and imaginary parts independent by arbitrarily small smooth perturbations at each step (use two independent real test functions outside the span of the two original parts). These do not affect the convergence. By (2) and the target optical law, \(\operatorname{Im}\int\overline{\tilde t_j}q\to-b\|V\|^2<0\). Scale each trace by the positive real number \(-\operatorname{Im}\int\overline{\tilde t_j}q/(b\|B\tilde t_j\|^2)\to1\). This imposes the exact zero-flux identity and preserves independence. Apply the proved construction and take another diagonal choice. The case \(F=F_K\) follows either from smooth inward approximations of \(K\) or, with the three fixed rooms, by detuning all three real diagonals to infinity for each finite array with fixed disjoint points, further taking the width sufficiently small. The latter follows from the finite-width reduction above with three distinct point probabilities (which are linearly independent under \(B\)), fixed cross terms, and common diagonal tending to \(+\infty\).

Finally smooth ambient inward moves taking \(\bar K\) strictly inside \(K\) can be chosen arbitrarily small at each index, preserving all the limiting columns by individual fixed-body forward continuity. For an exactly matching reference \(A_j\to A\) with \(\bar A\Subset K\), the physical fields of the references would vanish on the surviving outer web, accessible from the unbounded common exterior, also on the images of those points after a small common ambient inward flow. Their uniform convergence on a fixed collar would force \(U_A=0\) on \(\Gamma\) since the removed area tends to zero. Exterior uniqueness would give \(F_A=F_K\). This proves the asserted barrier for nonzero discrepancy and completes the closure calculation.



## Single-room proof and its distributed-aperture estimate

# Prescribing the entire wall measure of a single ground-state resonator

### Single-room statement

Let \(K\) be a bounded connected smooth sound-soft obstacle in three dimensions, with connected embedded complete boundary \(\Gamma\) and connected exterior. Fix \(k>0\). Let \(q(d,x)=\partial_{\nu_K} U_K(x;d)\) for the coefficient-one incident plane \(e^{ikd\cdot x}\), with \(\nu_K\) pointing into the exterior. Write \(Q_\mu(d)=\int_\Gamma q(d,x)\,d\mu(x)\), \(N_\mu=\|Q_\mu\|_{L^2(S^2)}\), \(b=k/(16\pi^2)\) and use \(e^{ikr}F/(4\pi r)\).

Suppose \(\lambda_1^D(K)<k^2\). For every Borel probability \(\mu\) on the entire wall and every \(T\in\mathbb R\) there are smooth sound-soft solids \(C_j\subset K\), with connected material, complete boundary and individual exterior, such that
\[
 F_{C_j}(\theta,d)-F_K(\theta,d)\longrightarrow
       \frac{Q_\mu(-\theta)Q_\mu(d)}{T-i bN_\mu^2}
       \qquad\text{in every } C^r(S^2\times S^2).                 \tag{1}
\]
The open fluid inside \(K\) consists of one connected room and thin channels to \(\Gamma\). The total mouth area tends to zero. The first eigenvalue \(\mu_{1j}\) of the real form below tends to \(k^2\) and \(\liminf\mu_{2j}>k^2\). For its real first normalized mode \(\phi_j\), the absolute wall densities \(|\gamma\phi_j|\,dS/m_j\) converge weakly to \(\mu\), where \(m_j=\int_\Gamma|\gamma\phi_j|>0\). At every finite index the real detuning \((\mu_{1j}-k^2)/m_j^2\) equals \(T\). For a target probability on finitely many distinct points, the absolute masses in their disjoint mouth neighborhoods equal the prescribed shares at each index. The limit of zero kernel discrepancy is also possible.

Fix one direction \(d_*\) and a smooth original body \(\bar A\Subset K\) with \(F_A(\cdot,d_*)\ne F_K(\cdot,d_*)\). There is a sequence of original bodies of the preceding small-area, gapped single-ground-mode type whose physical column converges to \(F_A(\cdot,d_*)\) if and only if the values of \(t=U_A(\cdot;d_*)|_\Gamma\) belong to one closed ray in \(\mathbb C\). In this characterization the inequality \(\lambda_1^D(K)<k^2\) follows from the trace condition. The approximating bodies can be moved strictly inside \(K\) while preserving kernel convergence. Exact matches with a sequence \(A_j\to A\) smoothly are impossible for the constructed bodies at infinitely many indices, including after the specified inward moves.

### Single-room proof

**The room.** A sufficiently small smooth inward parallel domain \(Q_0\Subset K\) has first Dirichlet eigenvalue below \(k^2\). Indeed a compactly supported test in \(K\) already has Rayleigh quotient below \(k^2\), and fits inside \(Q_0\). The inward copy is diffeomorphic to \(K\) and has connected boundary. The collar outside it is connected. There is a smooth ambient isotopy of \(K\), fixed near its boundary, taking \(Q_0\) to a domain of arbitrarily small volume. Choose a smooth positive function \(f\) equal to a small \(\delta>0\) on \(\bar Q_0\), equal to one near \(\Gamma\), with \(\int_K(f-1)=0\), using a compensating bump in the intervening collar. There is \(X\in C^\infty_c(K;\mathbb R^3)\) with \(\operatorname{div}X=1-f\), since a compactly supported top form of integral zero on a connected orientable open manifold is exact with compact support. Set \(\rho_s=1+s(f-1)\). The flow of \(X/\rho_s\) pulls \(\rho_s\,dx\) back to \(dx\), by differentiation. Its inverse at \(s=1\) has Jacobian \(f\) and therefore sends \(Q_0\) to a set of volume \(\delta|Q_0|\). The inverses give a smooth isotopy. Equivalently one can use the support-controlled prescribed Jacobian construction. [Teixeira, Theorem 1](https://doi.org/10.3934/dcds.2017173)

By Faber–Krahn the final first eigenvalue exceeds \(k^2\) for small \(\delta\). Continuity along the isotopy gives a smooth room \(Q\Subset K\) with \(\lambda_1^D(Q)=k^2\), connected wall and connected surrounding corridor \(K\setminus\bar Q\). Let \(Q_s\), \(-s_0\le s\le s_0\), be small normal offsets of this room, increasing strictly in \(s\), implemented by ambient diffeomorphisms supported away from \(\Gamma\). Take \(Q_{0}=Q\) in this new parameter. The first levels at the endpoints lie strictly on opposite sides of \(k^2\) by strict domain monotonicity, and the second level is uniformly above \(k^2\) by simplicity at zero and continuity. This room and its offsets can be fixed for all arrays used to approximate a given measure.

**Independent apertures.** First let \(\mu=\sum_{i=1}^n w_i\delta_{y_i}\), with distinct \(y_i\) and strictly positive \(w_i\) summing to one. In the connected three-dimensional corridor join the \(y_i\) to distinct room-wall points by pairwise disjoint smooth arcs, normal near both endpoints. This follows by transversality of finitely many one-dimensional paths in dimension three with distinct endpoints. For a fixed small \(\epsilon\) and a simplex point \(u_i\ge0,\ \sum u_i=1\), cut out a channel of width \(\epsilon u_i\) around each active arc, joined to the room and to the exterior. A zero-width channel is omitted altogether. Use mutually disjoint chart neighborhoods for the surgeries. For positive widths the smooth geometry varies by ambient diffeomorphisms preserving \(K\) setwise. In straight product collars the tube joins the wall through a scaled smooth surface of revolution. Its meridian follows the vertical pipe and flattens to the original horizontal wall to all orders at its rim. It bounds a cavity containing a relative open neighborhood of the center on either side of \(\Gamma\). At the room end perform a rounded union retaining the open room. Widths can be varied by local rescaling and smooth interpolation in the tubular coordinates. These choices affect no other junction. Use the interior ambient normal flow already chosen to move the whole inner assembly with \(s\). The cuts have aperture disks of diameter \(O(\epsilon)\) near the \(y_i\). A channel that disappears converges outside the room to its center arc.

Removing such tubes from the previously connected open corridor leaves connected material. Indeed one can perturb any joining path off their center arcs and push its pieces in the tube neighborhoods out along a transverse radial coordinate to the material side, using the product normal end collars (equivalently, detour along their connected lateral half-collars). The old two boundary components, the outside and the room surface, each lose one disk per active tube and are connected by its annulus. Puncturing these connected closed surfaces in finitely many disjoint disks leaves them connected. At least one tube is active, so the resultant complete wall is connected. The open room and all channels belong to the connected exterior. These facts persist under the specified smooth junction rounding and the room flow. There is no genus restriction.

**Dependence of the real eigenproblem.** Let \(V=\{v\in H^1(K):v=0\ {\rm a.e.\ on}\ C\}\) with its inherited \(H^1(K)\) norm, and let \(R=(\Lambda_K^++\Lambda_K^-)/2\) be the real part of the outgoing exterior Dirichlet-to-Neumann map in the specified normal. Use the real form \(a(v,v)=\|\nabla v\|_2^2-\langle\gamma v,R\gamma v\rangle\) on \(V\), with the \(L^2(K)\) mass. Its eigenfunctions are supported in the cut-out fluid. The harmonic exterior operator \(-\Lambda_0\) is nonnegative. Its difference from \(-R\) is bounded on \(L^2(\Gamma)\) by cancellation of the principal symbols. Compact trace into \(L^2(\Gamma)\) yields a fixed Gårding estimate \(a+C\|v\|_2^2\ge c\|v\|_{H^1(K)}^2\).

For fixed \(n\), along any sequence \(\epsilon\downarrow0,\ s\to s_*,\ u\to u_*\), the first two levels tend to the Dirichlet levels of \(Q_{s_*}\). For upper bounds use tests compactly inside the limiting room. Normalized bounded-energy sequences are weakly compact in \(H^1(K)\), strongly compact in \(L^2(K)\) and have strongly compact \(L^2(\Gamma)\) traces. The limits vanish outside \(\bar Q_{s_*}\), since the remaining channels shrink to finitely many volume-zero arcs, and belong to \(H^1_0(Q_{s_*})\). The negative part of the boundary energy is bounded by the strong \(L^2\) trace error, which tends to zero since the aperture areas vanish. Apply min–max to the limits of orthonormal low-mode spans. This sequential proof gives uniformity in \((u,s)\), including all simplex faces. In particular the first eigenvalue is simple and isolated uniformly for small \(\epsilon\).

For each such fixed \(\epsilon\), the two levels are continuous even when one or more coordinates \(u_i\) vanish. To see the lower semicontinuity use the same compactness. Limit functions vanish on the interior material away from disappearing arcs and surviving moving surfaces, so they vanish a.e. on all the limiting material. The nonnegative harmonic boundary form is weakly lower semicontinuous, and its order-zero remainder passes to the limit by compact trace. For the reverse inequality retain only the surviving channels. A smooth diffeomorphism tending to the identity carries the limiting assembly to the perturbed room and surviving channels. Its transported functions are admissible also with the extra channels cut out, because every extra cut only removes material. The transported \(H^1(K)\) tests converge strongly. Min–max gives continuity and compactness plus simplicity gives convergence up to sign of the ground states in \(L^2(K)\) and of their traces in \(L^2(\Gamma)\). Thus their absolute traces are continuous in \(L^1(\Gamma)\). This does not use positivity of the kernel between distant mouths.

If the trace of a ground state vanished on the whole wall, the form equation at an active open mouth would give zero trace and zero conormal there. The zero extension solves the same free equation locally across that mouth, and unique continuation into the connected room-channel system contradicts normalization. Thus \(m=\int_\Gamma|\gamma\phi|>0\). Also \(m\to0\) uniformly for the fixed array as \(\epsilon\to0\), by the area bound and uniform trace estimate.

**Simultaneous tuning.** Enclose the outlets in fixed disjoint relative neighborhoods \(D_i\) on \(\Gamma\). At each parameter let
\[
 P_i(u,s)=m^{-1}\int_{D_i}|\gamma\phi|,\qquad
 L(u,s)=\mu_1(u,s)-k^2-Tm(u,s)^2.
\]
The continuous \(P\) takes its values in the simplex and preserves each face \(u_i=0\). The continuous \(L\) is strictly positive at \(s=-s_0\) and strictly negative at \(s=s_0\), uniformly in \(u\) for sufficiently small \(\epsilon\). On the product of the simplex with this interval, the map \((P-w,L)\), using the affine tangent space for the first factor, has nonzero degree at zero. Indeed its straight homotopy to \((u-w,-s)\) has no boundary zero. On a simplex face the fixed missing coordinate has first component \(-w_i<0\) throughout the homotopy. On an interval end the last component has fixed strict sign. The affine comparison map has degree of absolute value one. This also handles \(n=1\), with no simplex coordinate. At a zero the desired absolute shares and finite detuning are both exact. Along such choices \(s\to0\), by strict monotonicity of \(\lambda_1^D(Q_s)\).

**Scattering law.** For clarity the PDE estimate used here is the distributed-aperture ground-state estimate, reproduced in the accompanying dependency. With \(g=\gamma\phi\), choose the sign so that \(\langle|\phi|,\phi\rangle\ge0\). The measures \(\sigma=g\,dS/m\) and \(\rho=|g|\,dS/m\) then satisfy \(\|\rho-\sigma\|_{\rm TV}=O(|\Sigma|^{1/2})\). This follows by testing the ground spectral gap on the orthogonal part of \(|\phi|\), using the lower bound on the off-diagonal kernel of \(R\) between opposite signs. The real gap controls the remaining modes, their outgoing response is \(O(|\Sigma|)\), and the scalar resonant equation has denominator \(T-i bN_\sigma^2+O(|\Sigma|)\). The Poisson map of \(K\) is injective on boundary distributions by Rellich and its trace, so \(N_\rho\) has a positive lower bound on probabilities by compactness. These estimates give (1) on passing to the limit. For finite targets the trace shares and the shrinking support imply \(\rho\rightharpoonup\mu\). For general targets choose finitely supported probabilities tending weakly to \(\mu\). Take an index for each finite problem making the aperture area and diameters, the first two spectral errors, and the kernel errors through the current derivative order all tend to zero. The same fixed limiting room ensures the required gap and resonance uniformly along the diagonal. Smoothness of the fixed kernel \(q\) implies convergence of \(Q_\rho\) in each angular norm. One can realize zero limiting discrepancy by the same diagonal construction with finite detunings tending to infinity and index chosen separately for each finite detuning.

**Criterion for an actual smooth target.** For any sequence in the small-area model with the stated spectral gap, weak compactness of the probabilities and compactification of the real detunings yield subsequential limits of (1), allowing the zero discrepancy. A nonzero limiting \(d_*\)-column has the form \(\alpha Q_\mu(-\cdot)\) with \(\alpha\ne0\). Uniqueness of the radiating solution and of its distributional trace gives \(t\,dS=\alpha\mu\). This proves necessity.

Conversely, write \(t=\alpha f\) for a smooth nonnegative density with \(\int_\Gamma f\,dS=1\), absorbing the phase and mass into \(\alpha\ne0\). Its nontriviality follows by exterior uniqueness and the assumed different column. The real function \(\operatorname{Im}(U_A/\alpha)\) vanishes on both walls of \(K\setminus\bar A\). It cannot vanish identically on any open set by continuation to infinity, where its incident quadrature does not decay. Its zero extension into \(A\) belongs to \(H^1_0(K)\) and has Rayleigh quotient \(k^2\) by Green's identity. It vanishes on a nonempty open set in \(K\), so it cannot minimize the Rayleigh quotient of the connected \(K\). This proves \(\lambda_1^D(K)<k^2\). Take \(\mu=f\,dS\). On \(\Gamma\), the true derivative is \(q(d_*,\cdot)+\Lambda_K^+t\). The imaginary part of its pairing with \(t\) vanishes by Green's formula in \(K\setminus\bar A\). Since \(\operatorname{Im}\Lambda_K^+=b\mathcal B^*\mathcal B\), where \(\mathcal Bf=Q_{f\,dS}(-\cdot)\),
\[
       \operatorname{Im}(Q_\mu(d_*)/\alpha)=-bN_\mu^2.
\]
In particular the incident coupling is nonzero. Set \(T=\operatorname{Re}(Q_\mu(d_*)/\alpha)\) in (1). It gives the desired column because the outgoing Dirichlet Poisson field with trace \(t\) equals \(U_A-U_K\) in the exterior of \(K\). All operations use the fixed real \(k\) and prescribed plane.

Finally one may apply a smooth ambient flow taking \(\bar K\) strictly inside \(K\). Choose its positive time at each finite index so small that the change of angular kernels in the first \(j\) derivatives is below \(1/j\), and its \(C^1\) distance from the identity tends to zero. This uses ordinary continuous dependence for each individual smooth exterior problem. The exact finite real-form tuning was proved before this move. If a sequence \(A_j\to A\) had exact equality at infinitely many indices, its true fields would vanish on the unchanged outer-web points of \(C_j\), or on their images after the move. These points are accessible from the common unbounded exterior along the collar, since \(A_j\) stays a fixed distance inside. Smooth convergence of the reference gives uniform convergence of its fields to \(U_A\) on a fixed neighborhood of \(\Gamma\). Pull back along the small flows. Since the excluded mouth area tends to zero on the fixed wall, this would imply \(t=0\) everywhere, contradicting the nonzero target discrepancy. Thus the singular limiting construction diagnoses a physical approximation mechanism and a barrier to its promotion to a CB counterexample.



## Appended proof of the distributed-aperture estimate

# A positive wall measure for arbitrary arrays of shrinking apertures in a single ground-state resonance

### Dependency statement


Let \(K\) be a fixed original smooth sound-soft obstacle in three dimensions, \(\Gamma=\partial K\), \(k>0\), and \(q(d,x)=\partial_{\nu_K}U_K(k,d,x)\). Put \(b=k/(16\pi^2)\). Let \(C_j\subset K\) be original smooth solids opening a connected fluid system \(W_j=K\setminus\bar C_j\) to the exterior. On the smooth fixed container use
\[
   V_j=\{v\in H^1(K):v=0\text{ a.e. on }C_j\},\qquad
   a_j(v,w)=\int_K\nabla\bar v\cdot\nabla w
                 -\langle\gamma v,R\gamma w\rangle ,
   \quad R=(\Lambda^+_K+\Lambda^-_K)/2 .
\]
Here the two operators are the outgoing and incoming exterior Dirichlet-to-Neumann maps in the material-outward normal, and \(\langle\cdot,\cdot\rangle\) is linear in its second entry. Assume traces of \(V_j\) are supported up to surface-null sets in measurable aperture sets \(\Sigma_j\subset\Gamma\) of area \(a_j^0\to0\). Their number, location, diameter and separation are unrestricted; their union can become dense on the complete wall. Assume some open mouth admits a ball centered on \(\Gamma\) in the true \(C_j\)-fluid. Suppose the first two ordered eigenvalues of the form in \(L^2(W_j)\) satisfy
\[
              \mu_{1j}\to k^2,\qquad \mu_{2j}\ge k^2+\eta,\quad\eta>0.
\]
This spectral condition includes a system of thin channels meeting one fixed limiting chamber in its simple ground mode, assuming the bounded mixed-form limit gives its Dirichlet spectrum. The theorem itself only uses the displayed gap and the stated aperture and connectedness conditions.

Let \(\phi_j\) be a real \(L^2(K)\)-normalized ground eigenfunction, with sign chosen by \(\langle |\phi_j|,\phi_j\rangle\ge0\). Its trace \(g_j\) has \(m_j=\|g_j\|_{L^1(\Gamma)}>0\). Define a signed measure, a probability measure, and a real detuning by
\[
   d\sigma_j=(g_j/m_j)\,dS,\qquad d\rho_j=(|g_j|/m_j)\,dS,\qquad
   T_j=(\mu_{1j}-k^2)/m_j^2 .
\]
For a finite real measure \(\mu\) on \(\Gamma\) set \(Q_\mu(d)=\int_\Gamma q(d,x)\,d\mu(x)\), \(N_\mu=\|Q_\mu\|_{L^2(S^2)}\). Then
\[
 \|\sigma_j-\rho_j\|_{\rm TV}\le C(a_j^0)^{1/2},\qquad
 \inf_{\substack{\mu\ge0\\\mu(\Gamma)=1}}N_\mu>0,                 \tag{1}
\]
and for the genuine full two-angle scattering kernels
\[
 F_{C_j}(\theta,d)-F_K(\theta,d)
     =\frac{Q_{\sigma_j}(-\theta)Q_{\sigma_j}(d)}
                   {T_j-i b N_{\sigma_j}^2}+O_{C^r}(a_j^0)
     =\frac{Q_{\rho_j}(-\theta)Q_{\rho_j}(d)}
                   {T_j-i b N_{\rho_j}^2}+O_{C^r}((a_j^0)^{1/2}) .  \tag{2}
\]
All fixed angular derivative orders are allowed. In particular every subsequential limit is described by a positive probability \(\mu\) on the whole wall and one real \(T\), with the one-point compactification value \(\infty\) giving zero discrepancy. Equation (2) does not assert realizability of every positive wall measure by an aperture array. If the interior of K accommodates a closed ball of radius π/k with positive clearance, the explicit single-port family realizes any point measure and any limiting detuning. [Real single-port phase construction](2026-12-03-a-single-shrinking-hard-port-realizes-every-rank-one-phase-at-the-prescribed-plane.md)

### Dependency proof

## The sign of the radiating trace

The real symmetric kernel of \(R\) is positive off the diagonal at all sufficiently close pairs on the fixed compact smooth wall. Its local order-one symbol is \(-|\xi|_g\), whose off-diagonal kernel has a positive homogeneous leading coefficient of degree \(-3\), while order zero contributes \(O(|x-x'|^{-2})\). Away from that diagonal neighborhood the smooth kernel is bounded below by a fixed \(-C_0\). It follows that for every real \(g\in H^{1/2}(\Gamma)\)
\[
        \langle g_-,R g_+\rangle
                  \ge -C_0\|g_-\|_{L^1}\|g_+\|_{L^1} .              \tag{3}
\]
For smooth \(g\) first truncate the positive and negative parts at a positive value to give separated supports, so that the kernel expression is an ordinary integral. Then take the truncation level to zero and approximate a general \(g\) by smooth traces in \(H^{1/2}\). The positive and negative part maps are continuous in this fractional Sobolev norm by their Lipschitz bound on difference quotients and uniform integrability along norm-convergent sequences. The order and sign facts for the exterior symbol are detailed in the single-port proof. [Boundary factorization](https://doi.org/10.4171/JST/399)

The uniform inequality \(a_j(v,v)+C\|v\|_2^2\ge c\|v\|_{H^1(K)}^2\) follows from the nonnegative form of the negative harmonic exterior map, the order-zero difference, and compact outer trace in \(L^2(\Gamma)\). Since \(\mu_{1j}\to k^2\), the spectral gap implies
\[
       a_j(v,v)-\mu_{1j}\|v\|_2^2\ge c'\|v\|_{H^1(K)}^2
        \quad (v\perp\phi_j)
\]
for large \(j\), by combining the spectral \(L^2\) bound with this form estimate. Set \(s=\langle\phi_j,|\phi_j|\rangle\ge0\) and \(v=|\phi_j|-s\phi_j\). The bulk energy of a real Sobolev function and its modulus is the same. Using the ground eigenvalue identity and (3),
\[
  c'\|v\|_{H^1}^2
  \le a_j(|\phi_j|,|\phi_j|)-a_j(\phi_j,\phi_j)
  = -4\langle(g_j)_-,R(g_j)_+\rangle \le C m_j^2 .
\]
The trace cannot vanish identically: in that event the variational equation near an open mouth would also impose zero normal derivative there and give unique continuation of the zero extension into the connected fluid. On \(g_j<0\), the trace of \(v\) equals \((1+s)|g_j|\). Thus
\[
     \|(g_j)_-\|_{L^1}\le (a_j^0)^{1/2}\|\gamma v\|_2
                            \le C(a_j^0)^{1/2}m_j .
\]
This proves the first part of (1) without requiring the two mouths in a bilinear pairing to be close.

For any finite measure \(\mu\), the outgoing exterior Dirichlet Poisson field with distributional trace \(\mu\) has FF4 amplitude \(Q_\mu(-\theta)\). This follows by differentiating the Dirichlet point Green function at its source-wall point and integrating against \(\mu\). The local Poisson extension recovers its data at the wall in distributions. Thus \(N_\mu=0\) forces \(\mu=0\) by Rellich and unique continuation in \(G_K\). The probabilities on the compact wall are weak-star compact, and their \(Q_\mu\)'s depend continuously in every fixed angular \(C^r\) norm, by the smooth fixed two-variable kernel and compactness. Their norms therefore have strictly positive minimum. In particular \(N_{\sigma_j}\) also has a uniform positive lower bound by the total variation estimate. This proves the other part of (1).

## Radiating equation

For a wall trace write \(\mathcal B g(\theta)=\int_\Gamma q(-\theta,x)g(x)dS_x\); let \(Bv=\mathcal B\gamma v\). The physical normal flux gives \(\Im\Lambda_K^+=b\mathcal B^*\mathcal B\) in boundary duality. For the true inner field \(w\) with unit plane \(d\), extended by zero in \(C_j\), the exact equation on \(K\) is
\[
 a_j(v,w)-k^2\langle v,w\rangle-i b\langle Bv,Bw\rangle=f_d(v),
 \qquad f_d(v)=\int_\Gamma\overline{\gamma v}\,q(d,x)\,dS_x .
\]
Its full far-field difference from \(K\) is \(Bw\) by the exterior Dirichlet representation. This weak equation is valid at the physical lip by gluing on the fixed smooth container. Equip \(V_j\) with its inherited \(H^1(K)\) norm. Both \(\|B|_{V_j}\|_{V_j\to C^r}\) and the corresponding \(C_d^r\) bound on \(f_d\) are at most \(C_r(a_j^0)^{1/2}\). The ground evaluations are exact:
\[
        \alpha=B\phi_j=m_j Q_{\sigma_j}(-\cdot),\qquad
        f_d(\phi_j)=m_j Q_{\sigma_j}(d).
\]
On \(v\perp\phi_j\) the real part of the true form is uniformly coercive by \(\mu_{2j}\ge k^2+\eta\). Let \(G_\perp\) be the uniformly bounded inverse of its complex restriction and \(B_\perp\) the restricted radiation map. Set \(Y=B_\perp G_\perp f_d|_\perp\), \(J=B_\perp G_\perp B_\perp^*\). Thus \(\|Y\|_{C^r_{\theta,d}}+\|J\|_{L^2\to C^r}\le C_r a_j^0\). Splitting \(w=c\phi_j+v\), \(v\perp\phi_j\), gives exactly
\[
 \begin{split}
  Bw&=Y+c(\alpha+i bJ\alpha),\\
  c\,[\mu_{1j}-k^2-i b\|\alpha\|_2^2+b^2\langle\alpha,J\alpha\rangle]
        &=f_d(\phi_j)+i b\langle\alpha,Y\rangle .
 \end{split}
\]
The bracket divided by \(m_j^2\) has its imaginary part uniformly separated from zero by (1). Consequently replacing it by \(T_j-i b N_{\sigma_j}^2\) costs \(O(a_j^0)\) in its inverse, uniformly in real \(T_j\). The remaining normalized errors have this same bound in all fixed angular norms. This proves the first formula of (2). Replacing \(\sigma_j\) by \(\rho_j\) with (1) proves the second, again uniformly in \(T_j\). [Direct scalar elimination for a single aperture](2026-12-03-uniform-single-port-detuning-law-and-recovery-from-one-physical-column.md)

## What one actual limiting column determines

Fix \(d_*\). A nonzero limiting column difference determines both the probability measure \(\mu\) and the finite \(T\) uniquely, even when the aperture centers become dense. In fact (2) represents this column by a nonzero multiple of the far field with Dirichlet boundary source \(\mu\). Equality of two such columns identifies the two scaled boundary distributions by Rellich and their Dirichlet traces. Their total masses, each previously normalized to one, identify the scalar factors, and hence the measures coincide. Since \(Q_\mu(d_*)\ne0\), the coefficient then identifies \(T\). Compactness shows that \(\rho_j\) converges weak-star and \(T_j\) converges in the one-point compactification whenever that single complex column has a nonzero limit. A subsequence with zero limiting discrepancy requires \(T=\infty\) or \(Q_\mu(d_*)=0\).

Suppose a smoothly convergent sequence of genuine reference bodies has limit \(A\) with \(\bar A\Subset K\), and the discrepancy of its \(d_*\)-column from that of \(C_j\) tends to zero. If the common limiting column differs from that of \(K\), then

* \(K\) has a real analytic complete wall.
* The recovered \(\mu\) has a nonnegative real analytic density on \(\Gamma\), with support the whole connected wall.
* \(k^2\) is a Dirichlet eigenvalue of \(K\setminus\bar A\) strictly above its ground eigenvalue.

Indeed on \(G_K\) the true \(U_A-U_K\) equals the outgoing Poisson field for \(\alpha\mu\), \(\alpha=Q_\mu(d_*)/(T-i bN_\mu^2)\ne0\). Taking boundary traces gives \(U_A|_\Gamma=\alpha\mu\) in distributions. Since \(U_A\) is real analytic through the complete wall, \(\mu\) first has a smooth nonnegative density, and the nontrivial real Helmholtz solution \(\Im(U_A/\alpha)\) vanishes on the entire smooth \(\Gamma\). Its nontriviality on every open set follows by continuation and the nondecaying standing incident quadrature at infinity. A smooth hypersurface contained in the zero set of a nontrivial real analytic function is itself real analytic, including at critical points (Malgrange, Ideals of Differentiable Functions, VI, Proposition 3.11 and Example 3.11.2). Applying this to \(\Gamma\) shows that the density \(\Re(U_A/\alpha)|_\Gamma\) is real analytic and nonzero somewhere. It has full support by connectedness. The distribution/area convention here means that the coefficient of \(\mu\) as a density relative to \(dS\) equals the smooth wall value divided by \(\alpha\).

The imaginary part \(v=\Im(U_A/\alpha)\) vanishes on both walls of the connected smooth shell \(K\setminus\bar A\), and there is nontrivial. If \(k^2\) were its ground eigenvalue, after a sign choice the outer normal derivative of \(v\) would be strictly negative on all of \(\Gamma\) by the Hopf lemma. Apply Green's identity with \(u=\Re(U_A/\alpha)\), zero on the inner wall, to obtain \(\int_\Gamma u\,\partial_\nu v=0\). This contradicts \(u\ge0\) on \(\Gamma\) and its positive total integral. This proves the spectral statement.

Thus any singular component of the recovered probability, any proper closed support, any nonanalytic wall germ of \(K\), or a shell with \(\lambda_2(K\setminus\bar A)>k^2\), excludes such a smooth strictly inner reference. If merely \(\bar A\subset\bar K\), the first trace identity still forces a smooth density: the physical \(U_A\) is smooth up to its own wall and has a smooth extension as a function near that wall, while on the filled exterior it is the true field. Smooth dependence of the original direct scattering problem on smoothly convergent walls passes these conclusions to the varying references. These are restrictions on true single-plane data in a singular hard-obstacle limit. The unrestricted CB problem remains open.
