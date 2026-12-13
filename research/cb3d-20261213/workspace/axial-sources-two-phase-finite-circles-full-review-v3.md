# Real compact sources with two complete quadrature walls and exact complex zeros on selected latitudes

## Statement

For any finite prescribed real feedback gain including zero, the entire first quadrature wall pair, second-quadrature testing on complete latitude circles, optical identity, convergence and source-norm implications below all hold under their stated hypotheses. The last section gives the stated true scattering phase restrictions.

## Proof

Fix \(k>0\), the axial unit plane \(p=e^{ikz}\), and any finite real feedback gain \(\lambda\), including zero. Use \(c=k/(8\pi^2)\), \(Hh(x)=\int_{S^2}e^{ik\omega\cdot x}h(\omega)\,d\omega\), and \(\Phi^+(x)=e^{ik|x|}/(4\pi|x|)\). We construct signed real, smooth axisymmetric sources supported in the interior of a single fixed solid torus \(K\). For such a source \(q\), write
\[
 h_q(\omega)=\int e^{-ik\omega\cdot y}q(y)\,dy,\qquad s_q=\Phi^+*q,\qquad
 U_q=p+iM\big(s_q+\lambda Hh_q\big)
\]
with one positive scalar \(M\) fixed throughout the construction. The actual outgoing wave used here is \(iM s_q\), of angular pattern \(F_q=iM h_q\). Its diffuse incident term is exactly \(\lambda H F_q\), and every final source satisfies \(\Im F_q(e_3)=c\|F_q\|_2^2/2\).

There is a base source \(q_0\) for which \(\Re U_{q_0}\) has two regular, strictly nested, complete analytic zero tori \(\Gamma_1,\Gamma_2\) enclosing \(K\), with a third regular quadrature zero torus strictly between them. Thus this quadrature changes sign in the selected comparison shell. At a specified latitude \(L_*\) of one of the two selected walls, \(\Im U_{q_0}=1\). For every finite collection of latitudes on the two fixed tori there is another such real source \(q\) with the following properties.

* The complex total \(U_q\) vanishes exactly on every specified circle.
* \(\Re U_q\) vanishes on two regular, strictly nested, complete analytic tori of positive separation, each passing through all the specified circles of its corresponding base torus.
* \(h_q\) can be made as close to \(h_{q_0}\) as desired in any fixed angular \(C^j\) norm, and the complete quadrature walls converge smoothly to the base tori as the angular patterns tend to the base pattern.

Consequently an increasing sequence of tests containing \(L_*\) and becoming dense on both fixed tori admits source realizations with \(h_{q_n}\to h_{q_0}\) in \(C^\infty(S^2)\). The sources in every such sequence are unbounded, indeed their norms tend to infinity in the dual of every fixed \(C^j\) test norm on a common compact neighborhood of \(K\). The result concerns exact compact-source fields, accurate far patterns, the true scalar optical identity and specified closed zero circles. A sound-soft obstacle realization would require both quadratures to vanish on every point of its complete wall.

## Real source controls

The real vector space \(E\) consists of smooth zonal densities on the sphere satisfying \(h(-\omega)=\overline{h(\omega)}\). These are precisely the real form of the complex zonal smooth space associated with the antilinear involution \(h(\omega)\mapsto\overline{h(-\omega)}\). Its \(L^2\) version is denoted by \(E_2\). Both contain the indicated real-source far fields. Because the source is real,
\[
    \Im s_q=(c/2)Hh_q,\qquad
    \Re U_q=\cos(kz)-(cM/2)Hh_q,\qquad
    \Im U_q=\sin(kz)+M(\Re s_q+\lambda Hh_q).                      \tag{1}
\]
The optical condition is the real scalar equation
\[
                    B(h)=\Re h(e_3)-(cM/2)\|h\|_2^2=0 .            \tag{2}
\]

Choose distinct meridian points \(x_j=(\rho_j,0,z_j)\), \(\rho_j>0\), whose full circles of rotation lie outside \(K\). For real smooth axisymmetric \(q\) compactly supported in \({\rm int}\,K\), one has the two joint density statements
\[
\begin{split}
 q&\longmapsto (h_q,(\Re s_q(x_j))_j)
                 &&\text{densely in }E\times\mathbb R^N,\\
 q&\longmapsto (h_q,(\Re s_q(x_j))_j,\Re h_q(e_3))
                 &&\text{densely in }E_2\times\mathbb R^{N+1}.
\end{split}                                                       \tag{3}
\]
Here \(K\) is any solid torus of revolution with nonempty interior, disjoint from the receiver circles. To see (3), let a continuous real dual functional \(\ell\) on the indicated angular space and coefficients \(a_j\) annihilate the first map. Applying \(\ell\) to the angular Fourier kernel of a uniformly distributed unit ring at \(y\) gives an entire real Helmholtz wave \(G_\ell(y)\), axisymmetric in \(y\). One may complexify \(\ell\) in the complexified zonal space first. In the \(C^\infty\) case this is the Fourier transform of a finite-order angular distribution supported on the sphere, and in the Hilbert case it comes from an \(L^2\) density. Varying \(q\) gives
\[
           G_\ell(y)+\sum_j a_j\,\mathrm{av}_\phi
                      \Re\Phi^+(y-R_\phi x_j)=0
                \quad\text{in }{\rm int}\,K .
\]
The complement of finitely many real circles is connected, so the identity holds on that complement. Each ring kernel has a nonzero real logarithmic coefficient on its own circle, obtained by integrating the local Newtonian \(1/(4\pi r)\) kernel on a regular arclength arc. The other terms are bounded there. It follows that every \(a_j=0\). Fourier injectivity for compact angular distributions now gives \(\ell=0\). In the second map an additional multiple of \(\cos(ky_3)\) occurs. Its Fourier support includes two antipodal atoms and cannot occur from an \(L^2\) density, so its coefficient and \(\ell\) vanish. Real Hahn–Banach proves both assertions.

The real functionals \(h\mapsto Hh(x_j)\) are independent on \(E\), and also on \(E_2\). A linear dependence tested on every such \(h\) makes the far field of the corresponding signed sum of uniformly charged real receiver circles vanish. Indeed this far field belongs to the same real angular form, and the evaluations are its real Hilbert pairings with \(h\). Rellich and the separate ring logarithms used above give zero for every coefficient. The evaluation \(h\mapsto\Re h(e_3)\) on \(E\) is independent of the span of these smooth-kernel functionals and an additional smooth-kernel real \(L^2\) pairing. Its representing distribution on the sphere has point masses at the poles.

Each finite list of these independent continuous coordinates can be enforced exactly while using (3) to approximate an angular target consistent with the coordinates. In detail, the finite-coordinate projection of the source range onto all prescribed coordinates is surjective, since its linear image is dense in a finite-dimensional space. Fix source preimages of its coordinate basis. Approximation to the desired target followed by a small linear combination of these preimages removes the finite-coordinate error and preserves arbitrary prescribed accuracy in any chosen finite set of angular seminorms. In the Hilbert version of (3) the point-value output is a separate coordinate in this argument.

## Initial source and walls

Use a large real uniform circular source to obtain a real zonal seed pattern \(f\) for which \(Hf\) has three regular analytic meridian zero curves giving strictly nested torus walls. For completeness, the ring potential is \(Hf=4\pi R\int j_0(k|x-y(\psi)|)\,d\psi\) and in fixed meridian transverse coordinates it converges in \(C^1\) to \((4\pi^2/k)J_0(ks)\). The first three simple positive zeros of \(J_0\) furnish the regular graphs in disjoint annuli. Select the first and third graphs. All subsequent perturbations are taken small enough for all three regular radial graphs to persist, hence there are points of both signs between the first and third. The full integral estimate is given in [the toroidal seed proof](./audit-20261202-toroidal-real-feedback-seed-and-angular-obstruction.md). Choose the fixed small solid torus \(K\) around the source ring, strictly inside the innermost wall and disjoint from all three annuli.

Choose \(M\) large enough that the two regular small meridian radial graphs persist for \(Hf-2\cos(kz)/(cM)\). Indeed the endpoint signs and nonzero radial derivative on each fixed thin compact annulus persist. By the same argument both persist for \(h\) in a fixed small \(E_2\)-ball about \(f\), since \(H:E_2\to C^b\) is continuous on these compact annuli for every finite \(b\). Pick a latitude \(x_*\) of one of the two graphs for \(f\). Fix the linear constraints
\[
 Hh(x_*)=Hf(x_*),\qquad
 \Re s_q(x_*)=(1-\sin(kz_*))/M-\lambda Hf(x_*).
\]
In the second line of (3) approximate \(f\) arbitrarily closely in \(E_2\) and impose these two coordinates exactly. Obtain two such sources with the additional exact output \(\Re h(e_3)\) equal respectively to zero and to a value strictly larger than \((cM/2)(\|f\|_2+\epsilon)^2\), where \(\epsilon\) is the chosen small ball radius. These give opposite signs of (2). A convex interpolation keeps the stated two linear constraints and the small ball, and attains (2) exactly. Denote this real smooth source by \(q_0\), and set \(h_0=h_{q_0}\). Equation (1) proves the assertions about both base walls and the unit mismatch on \(L_*\). Its complete quadrature walls are henceforth fixed.

## Prescribing the finite set at fixed optical normalization

Fix any finite list of distinct latitudes \(x_j\) on the two base walls. Prescribe
\[
 Hh(x_j)=Hh_0(x_j),\qquad
 \Re s_q(x_j)=-{\sin(kz_j)\over M}-\lambda Hh_0(x_j).
                                                                    \tag{4}
\]
The first conditions preserve the real zero and the second conditions impose its imaginary zero. To restore (2) while keeping all conditions in (4), take \(v\in E\) with \(Hv(x_j)=0\) and \(B'(h_0)[v]\ne0\). Such a \(v\) exists by the independence of the pole evaluation from the smooth kernels, because
\[
       B'(h_0)[v]=\Re v(e_3)-cM\Re\int_{S^2}\bar h_0v .
\]
For sufficiently small \(\epsilon>0\), \(h_0+\epsilon v\) and \(h_0-\epsilon v\) satisfy the first half of (4) and give strictly opposite signs in (2). Use the first line of (3) and the exact finite-coordinate correction to approximate each in any specified finite set of \(C^\infty\) seminorms while imposing all of (4). The signs persist if the angular approximation also controls \(C^0\). A real convex interpolation of the actual sources attains (2) and keeps (4). Taking \(\epsilon\) and the approximation errors sufficiently small gives the desired angular closeness. Uniqueness of the regular radial zero in each annulus identifies every test circle with the appropriate new closed wall. Standard differentiation of the simple implicit roots gives convergence of those radial graphs in every finite smooth norm whenever \(h_q\to h_0\) in \(E_2\).

For finite sets increasing to a dense set and containing \(L_*\), choose the angular approximation errors in \(C^n\) below \(1/n\) at stage \(n\). If a subsequence of the resulting sources had bounded dual \(C^j\) norm on a common compact neighborhood, their distributions supported in \(K\) would admit a weakly convergent subsequence of order at most \(j\). Compactness of the smooth Green kernels and their derivatives away from \(K\) gives local smooth convergence of the outgoing waves there. The limiting outgoing field has pattern \(h_0\), by the fixed-support far-field representation. Since the complement of the solid \(K\) is connected, Rellich identifies it with \(s_{q_0}\) there. At \(L_*\) the limiting imaginary total would be both zero and one. This contradiction proves divergence in each such fixed-order norm. It describes an explicit failure of compactness in an attempted passage from exact finite-latitude constraints to full Dirichlet walls.

## Real source phases in genuine scattering

Two additional consequences apply when there is a complete physical zero wall. For any nonzero reversible physical pattern \(F\), choose a unit complex factor \(A\) so that \(h=F/A\) obeys \(h(-\omega)=\overline{h(\omega)}\). It has a compactly supported real distribution as a source, for instance the real part of the actual compact wall source divided by \(A\). Their patterns agree by the reversal condition. By Rellich the outgoing field of this real source agrees with the actual scattered field divided by \(A\) on its connected fluid. At every real feedback gain its total has the entire real quadrature
\[
                 W=\Im(p/A)+(c/2)Hh .
\]
This field must vanish on the complete wall.

For a fixed physical obstacle and fixed \(k\), at most one oriented direction and real gain can have this property. By [the standing-input line theorem](./standing-wave-line-and-diffuse-nullspace.md), all such waves on one complete wall span one complex line, all nonzero ones here being real. Their antipodal atomic supports fix the unoriented axis. For the same orientation, comparison of the unit-modulus atomic coefficients gives equal factors up to sign and hence the same physical full \(F\). The normalized columns \(f_X(z,d)=(I-zT_X)^{-1}T_X\delta_d\) are even projectively injective in \(z\) on their resolvent region: an equality of two such columns up to a nonzero scalar on infinitely many distinct active eigenvalues \(\eta\) gives \(1-z_2\eta=\gamma(1-z_1\eta)\), hence \(\gamma=1\) and \(z_2=z_1\). The infinite active spectrum and the time reversal \(f_X(\lambda-ic,-d)=\mathcal R F\), with \(\mathcal RF(\omega)=\overline{F(-\omega)}\), are proved in [the fixed-pair feedback note](./audit-20261202-real-selfconsistent-feedback-fixed-pair-and-fixed-pattern.md). For an opposite-orientation candidate, comparison of the two atomic coefficients in \(W\) and then of the diffuse terms gives \(F_2=-\mathcal RF\). For example choose its factor \(A_2=\bar A\), allowed up to sign by the atomic comparisons; then \(W_2=-W\) and \(h_2=-h\). This contradicts projective injectivity for the reverse-direction column.

Finally, at \(\tau=1/\lambda=0\) a reversible seed with nonzero \(F_0=A h_0\) and \(Hh_0=0\) on a complete limiting wall cannot leave that endpoint through reversible finite-gain sources with convergent nonzero scalar factors, uniform convergence of their \(Hh\) near the wall, and convergence of the actual zero walls. Passing to the limit in \(W=0\) would make \(\Im(p/A)\) vanish on the whole limiting wall, impossible for a bounded open solid, since its zeros are parallel planes. For the following differentiable-departure assertion suppose explicitly that the seed \(F_0=A h_0\) is the pattern of an actual outgoing field from a common compact source set of positive clearance to the wall, so \(h_0\not\equiv0\) is real analytic on the whole sphere; assume its reversibility \(\overline{h_0(-\omega)}=h_0(\omega)\). Parametrize the moving zero walls by real maps \(x_\tau(y)=y+\tau b(y)+o(\tau)\) uniformly on the complete seed wall. Assume \(F_\tau=F_0+\tau\dot F+o(\tau)\) in \(L^2(S^2)\), \(\dot F\) smooth, and the physical outgoing traces on the moving walls converge uniformly, \(s_\tau(x_\tau(y))\to s_{F_0}(y)\); for instance local uniform convergence of the actual outgoing waves on a fixed collar suffices. This is a near-field trace condition, imposed only in this final first-variation claim; differentiability of the angular amplitudes alone is insufficient. On a fixed compact set the corresponding expansion of \(HF_\tau\) is uniform with its first spatial derivatives, because the spherical kernel and its derivatives are bounded. After subtracting the seed value, the displacement term divided by \(A\) is \(b(y)\cdot\nabla Hh_0(y)\), real by the prescribed symmetry. For the seed outgoing wave the globally real-source phase implies \(\Im(s_{F_0}/A)=(c/2)Hh_0\) on its exterior and the seed wall on the connected branch reached from infinity (assume the common source compact lies strictly inside the limiting wall). Indeed the outgoing wave minus its incoming conjugate has precisely the spherical incoming and outgoing amplitudes of \(icHh_0\), so their difference vanishes on that branch by the outgoing uniqueness theorem after cancellation of the incoming part, equivalently by the convergent Hankel expansion in a far annulus. In the imaginary first variation on the seed wall the real normal change of \(HF_0/A\) drops out, and \(\Im(s_{F_0}/A)=(c/2)Hh_0=0\) there. One obtains an entire standing two-atom field \(\Im((p+H\dot F)/A)\) vanishing there together with the purely diffuse \(Hh_0\). The same standing-input theorem forces the nonzero real-analytic \(h_0\) to be flat on a great circle, a contradiction.
