# Sign of the demodulated conormal on a physical obstacle

## Statement

Use the original three-dimensional sound-soft unit plane \(p(x)=e^{ikd\cdot x}\) and complete complex far field at the prescribed \(k>0,d\in S^2\). For an original smooth body \(B\) set \(\Gamma=\partial B\), \(q=\partial_{\nu_B}U_B\), \(\sigma_B=\Im(\bar p q)\). There exist strictly convex analytic original bodies for which \(\sigma_B<0\) on the entire wall. There also exist strictly convex analytic bodies for which it takes both signs. Both conclusions persist in small smooth shape neighborhoods. The constant sign condition makes the true wall a regular zero surface of \(\Im(\bar p s_B)\) on its exterior side.

Here is an explicit direction test for all sufficiently small copies of any fixed triaxial ellipsoid with semiaxes \(a_i>0\). Put \(J=a_1a_2a_3\), \(D(t)=\sqrt{\prod_i(a_i^2+t)}\) and
\[
 I_0=\int_0^\infty \frac{dt}{D(t)},\qquad I_i=\int_0^\infty\frac{dt}{(a_i^2+t)D(t)},\qquad
 C=2/I_0,\quad N_i=J I_i/2,\quad T_i=\frac{J}{C\,a_i^2N_i}.
\]
In the principal axes let \(M(d)^2=\sum_i a_i^2 d_i^2(T_i-1)^2\). If \(M(d)<C\), its sufficiently small copies have strictly negative \(\sigma\) everywhere; if \(M(d)>C\) their \(\sigma\) takes both signs. At equality the first coefficient can vanish. In particular take a prolate ellipsoid of aspect ratio \(L:1:1\), transverse incident direction and \(L\) sufficiently large to obtain the strict negative case. Balls give the other case for all sufficiently small radii.

For any outer solid \(B\), of any size, satisfying \(\sigma_B\le -c<0\), consider any genuine \(\bar A\Subset B\) and suppose the scattered trace has exact negative incident phase on the fixed wall, \(s_A=-ap\) there with \(a:\Gamma\to(0,\infty)\) real. Then either \(a=1\) everywhere and the whole measured columns agree, or \(\sup_\Gamma(1-a)>0\). If \(a\le1\) everywhere, the latter alternative forces
\[
 \int_\Gamma(1-a)\,dS\ \ge\ \frac{c}{b\|T_B\|_{L^1(\Gamma)\to L^2(S^2)}^2},
 \qquad b=k/(16\pi^2),
\]
where \(T_B\) is the outgoing Dirichlet-to-FF4 operator. In particular no sequence of nonexact such phase walls at this same \(B\) can approach unit amplitude from one side in uniform norm. For the small ellipsoids one can choose the scale so that all strictly inner original bodies are excluded at equality by the first Dirichlet eigenvalue bound. In that case an exact phase-locked inner field has a point of strict amplitude deficit, and either its amplitude also exceeds one elsewhere or its integrated deficit meets the stated threshold.

## Proof

First work at variable small wavenumber \(\kappa\) on a fixed smooth body. The outgoing single layer with kernel \(e^{i\kappa |x-y|}/(4\pi|x-y|)\) satisfies \(S_\kappa q_\kappa=p_\kappa\) on the wall. Indeed the interior layer equals the plane in the material, and its exterior restriction is minus the scattered field. This follows by applying the distributional equation to the exterior total extended by zero into the material, using the jump in its normal derivative and outgoing uniqueness. At \(\kappa=0\) the Newton single layer on a smooth closed surface in three dimensions is invertible \(H^{-1/2}\to H^{1/2}\): it is elliptic of order \(-1\) and symmetric, and its nullspace vanishes by interior and decaying exterior harmonic uniqueness and the jump. Elliptic regularity gives its inverse on corresponding smooth Sobolev scales. In each fixed such norm the Taylor expansion is \(S_\kappa=S_0+i\kappa J_0+O(\kappa^2)\), \(J_0 f=(4\pi)^{-1}\int_\Gamma f\); expansion of the kernel gives higher analytic coefficients, with their diagonal singularities weaker than that of \(S_0\). Analytic inversion holds near zero. Let \(q_0=S_0^{-1}1>0\) by the exterior Hopf lemma for \(1-S_0q_0\); let \(q_i=S_0^{-1}y_i\) on \(\Gamma\) and \(C=(4\pi)^{-1}\int_\Gamma q_0\). In a fixed uniform norm (also in every fixed smooth norm),
\[
 \Im(e^{-i\kappa d\cdot y}q_\kappa(y))
 =\kappa\left[\sum_i d_i q_i(y)-(C+d\cdot y)q_0(y)\right]+O(\kappa^3).
\]
Reality at negative conjugate frequency removes the even imaginary powers. The \(-Cq_0\) term comes from the radiating layer. Keeping only the applied static linear field would lose this term.

For the ellipsoid let \(\lambda\ge0\) solve \(\sum x_i^2/(a_i^2+\lambda)=1\) in its exterior. Write \(I_0(\lambda), I_i(\lambda)\) for the same integrals starting at \(\lambda\). The decaying harmonic extensions of \(1,x_i\) on the wall are \(I_0(\lambda)/I_0\) and \(x_i I_i(\lambda)/I_i\). One can verify harmonicity directly: with \(b_i=(a_i^2+\lambda)^{-1}\), \(E=\sum x_i^2 b_i^2\), the defining equation gives \(\partial_j\lambda=2x_j b_j/E\), \(|\nabla\lambda|^2=4/E\), and \(\Delta\lambda=2\sum b_i/E\) by differentiation. Then \(\Delta F(\lambda)=4(F''+F'\sum b_i/2)/E\), and \(\Delta(x_iF(\lambda))=4x_i(F''+(b_i+\sum b_j/2)F')/E\). Each integral solves its indicated ordinary equation, has the desired boundary value after normalization and decays (after multiplication by \(x_i\) in the second case). In particular \(I_0(\lambda)/I_0\sim 2/(I_0|x|)\), recovering \(C=2/I_0\). The jump derivatives are those of \(1-I_0(\lambda)/I_0\) and \(x_i(1-I_i(\lambda)/I_i)\). On \(\Gamma\), writing \(h=(\sum y_i^2/a_i^4)^{1/2}\), one obtains \(q_0=C/(Jh)\), \(q_i/q_0=T_i y_i\). The coefficient of \(\kappa q_0\) is now \(\sum d_i(T_i-1)y_i-C\), with range \([-M(d)-C,M(d)-C]\). This proves the test. At any prescribed \(k\), rescaling \(x=\ell y\) is precisely the above calculation with \(\kappa=k\ell\). More precisely, for \(B_\ell=\ell B\) one has
\[
 U_{B_\ell,k,d}(\ell y)=U_{B,k\ell,d}(y),\qquad
 q_{B_\ell,k,d}(\ell y)=\ell^{-1}q_{B,k\ell,d}(y),\qquad
 \sigma_{B_\ell,k,d}(\ell y)=\ell^{-1}\sigma_{B,k\ell,d}(y).
\]
The first identity follows by the equation, the unit incident field under the change of variables, and outgoing uniqueness. Differentiation in the corresponding unit normal gives the second. The incident phase is identical at these two points, giving the third. On any actual wall put \(w=\Im(\bar p s_B)=\Im(\bar p U_B)\), since \(\bar p p=1\). There \(w=0\) and from the exterior
\[
  \partial_{\nu_B}w=\Im\{(\partial_{\nu_B}\bar p)U_B+\bar p\,\partial_{\nu_B}U_B\}
                    =\sigma_B .
\]
A strict sign makes the complete wall one-sided regular by the implicit function theorem in a smooth collar chart (smoothly extend the chart function across its boundary for this local statement). Translation contributes a phase exactly canceled in \(\bar p q\). Strict inequalities persist under a small smooth deformation by continuous dependence of the exterior Dirichlet solution and conormal after pullback to a fixed collar (or the invertible layer equation at a noninterior eigenvalue).

For \(a_1=L,\ a_2=a_3=1\), direct integration after \(u=\sqrt{L^2+t}\) gives \(C=\sqrt{L^2-1}/\operatorname{arcosh}L\). We have \(\sum N_i=1\) by integrating \(-(1/D)'=\sum b_i/(2D)\); symmetry gives \(N_2=N_3=(1-N_1)/2\). Here
\[
 N_1=\frac L2\int_0^\infty\frac{dt}{(1+t)(L^2+t)^{3/2}}
       =O\big((1+\log L)/L^2\big),
\]
by splitting at \(L^2\). Hence for transverse \(d\), \(M(d)=|L/(C N_2)-1|=O(\log L)\), whereas \(C\sim L/\log(2L)\). In the spherical case \(a_i=r,\ C=r,\ N_i=1/3,\ T_i=3\), giving \(M=2r>C\).

Finally denote by \(v=U_A-U_B\) on the exterior of \(B\) the outgoing solution of trace \(p(1-a)\), and by \(F_v=T_B[p(1-a)]\) its FF4, with scattered expansion \(e^{ikr}F/(4\pi r)\). For a large sphere the cross current \(\Im(\bar U_A\nabla U_B+\bar U_B\nabla U_A)\) has integrated flux \(-b\|F_v\|_2^2\), since it is the sum of the two total currents (each has zero net flux by its complete hard wall) minus the outgoing current of \(v\). Its divergence vanishes and its flux on \(\Gamma\) is \((1-a)\sigma_B\). If \(1-a\le0\), both signs force \(F_v=0\), then exterior uniqueness from Rellich gives \(1-a=0\). If \(1-a\ge0\), set \(m=\int_\Gamma(1-a)\). We have \(c m\le b\|F_v\|_2^2\le b\|T_B\|_{1\to2}^2m^2\). The operator has a smooth boundary-to-angle kernel on a fixed smooth wall, for example by Green's representation with the reciprocal exterior total and its smooth conormal, hence the norm is finite. If \(m=0\) continuity gives equality. For sufficiently small scaled bodies \(k^2<\lambda_1^D(B)\). At a strict original match \(U_A|_{B\setminus\bar A}\) would be a nonzero Dirichlet eigenfield at \(k^2\); restriction is nonzero by unique continuation in the connected fluid of \(A\). Zero extension embeds its form space in \(H^1_0(B)\), giving the claimed exclusion.

The phase-slope calculation tests actual exterior fields. It does not produce a large resonant outer body admitting a distinct inner realization. Classical ellipsoidal potentials can also be checked against G. Di Fratta, *The Newtonian potential and the demagnetizing factors of the general ellipsoid*, Proc. R. Soc. A 472 (2016), and the confocal formulas in [DLMF §19.33](https://dlmf.nist.gov/19.33).
