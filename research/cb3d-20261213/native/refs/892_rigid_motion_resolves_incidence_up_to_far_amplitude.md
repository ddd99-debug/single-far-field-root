# Recovering the incident angular measure and its normalization from one field on an enclosing collar

## Statement

Use \(k>0\), the area measure \(d\sigma\) on the unit sphere and the far-field convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Let \(Z=H_\alpha+s\) outside a compact source, where \(H_\alpha(x)=\int e^{ik a\cdot x}\,d\alpha(a)\) for a finite complex measure and \(s\) is outgoing with nonzero far amplitude. Take any smooth enclosing closed surface \(S\) in source-free space and use its exterior normal. The germ of the bilinear flux of \(Z(Rx+t)\) and \(Z(x)\) for rotations \(R\) near the identity and \(t\) near zero, and its linear flux against entire planes, determine \(\alpha\) modulo exactly the complex line \(\mathbb C F\,d\sigma\). There is an explicit rotational averaging formula recovering the representative orthogonal to \(F\) in the sense of measure pairing. In particular the rigid-motion flux coincides with the pure incident formula for \(c\,e^{ik e\cdot x}\) if and only if
\[
                 \alpha=c\delta_e+\lambda F\,d\sigma.                    \tag{1}
\]
This ambiguity statement compares general entire-plus-outgoing fields with the same outgoing amplitude. Imposing the usual lossless Dirichlet energy balance and the energy balance for the proposed pure input with the same \(F\) forces \(\lambda\) real. For a given collar field the remaining complex scalar is recovered by one regular interior Green integral. These identities concern individual physical fields and do not make a second scattering experiment.

Suppose that a bounded aperture surrounding all sources, or a separating surface surrounding the inner source of a strictly nested comparison, is supplied with an **unlabelled real two-dimensional space** of solution germs. If it is spanned by the real and imaginary parts of a true total field for a nonempty smooth sound-soft body and a coefficient-one plane, the germ determines the *oriented* propagation direction, the correctly normalized complex total field on the collar, and the full complex far amplitude. They are recovered using a quadratic bilinear test on complex combinations of the two real germs, linear plane tests, and the sign of the forward imaginary part. The sign test is insensitive to any geometric symmetry or antipodal equality of the far intensities. The same conclusion applies to an actual matching pair if its paired bounded real solution space has dimension two. The proof below uses no shape perturbation and also gives a bounded-data test for the residual scalar in (1). The comparison statement is conditional on the existence of such a match.

## Proof

For solutions on a neighborhood of \(S\) define
\[
 B(f,g)=\int_S (f\,\partial_\nu g-g\,\partial_\nu f)\,dS,\quad
 A_Z(\eta)=-B(e^{-ik\eta\cdot x},Z),\quad B_Z(R,t)=B(Z(Rx+t),Z(x)).
\]
Transforms sufficiently close to the identity keep both source supports in the enclosed region. For any entire plane \(p_a=e^{ika\cdot x}\), \(B(p_a,s)=-F(-a)\). This follows either by the outgoing Green representation on \(S\) and its far asymptotic, or by Green's identity against a regular point-source approximation. Two outgoing solutions have zero bilinear flux by the Sommerfeld condition at infinity, and two entire solutions have zero flux by the interior Green identity. Hence \(A_Z=F\). The rotated outgoing field has amplitude \(e^{ik R\theta\cdot t}F(R\theta)\), while the transformed plane from direction \(a\) is \(e^{ika\cdot t}p_{R^Ta}\). Consequently
\[
 B_Z(R,t)=\int_{S^2} e^{ik\eta\cdot t}\,dM_R(\eta),\qquad
 M_R=F\,(\iota_R)_*\alpha-(F\circ\iota_R^{-1})\,\alpha,\qquad
                \iota_R(a)=-Ra .                                     \tag{2}
\]
All signs refer to the displayed definition of \(B\). Both terms in (2), when integrated against \(e^{ik\eta\cdot t}\), are real analytic in \(R\) and \(t\). Indeed one can change variables in the first term to \(\eta=-Ra\); \(F\) extends holomorphically to a neighborhood of the compact sphere by its exterior layer representation. Thus the local data determine the entire real group expression by analytic continuation. For each \(R\), Fourier uniqueness for finite compactly supported measures recovers \(M_R\) from its transform on an open translation ball. This step concerns exact data.

With probability Haar measure \(dR\), multiply (2) by \(\overline{F\circ\iota_R^{-1}}\) and integrate weakly in \(R\). The pushforward of any finite measure under uniformly distributed \(\iota_R\) averages to its total mass times \(d\sigma/(4\pi)\). Therefore
\[
 -{4\pi\over I}\int_{SO(3)}(\overline F\circ\iota_R^{-1})\,dM_R\,dR
 =d\alpha-{F\,d\sigma\over I}\int_{S^2}\overline F\,d\alpha,\qquad
                 I=\int_{S^2}|F|^2d\sigma>0.                         \tag{3}
\]
Conversely replacing \(\alpha\) by \(\alpha+\lambda F\,d\sigma\) changes no \(M_R\), since the two products in (2) coincide. This gives the exact kernel, including singular measures. Substituting \(c\delta_e\) into (2) gives the pure incident formula
\[
 B_Z(R,t)=c\left[e^{-ik Re\cdot t}A_Z(-Re)
              -e^{ik e\cdot t}A_Z(-R^Te)\right].                      \tag{4}
\]
Together with (3) this proves (1).

For a genuine lossless Dirichlet body, integration on the complete wall gives \(B(\overline Z,Z)=0\) on \(S\). The outgoing-plus-incoming spherical flux is \(2ik I/(16\pi^2)\), and the two plane–spherical terms are \(-2i\operatorname{Im}\int F\,d\overline{\alpha}\). This computation applies to finite measures by linearity in each mixed term, with the entire–entire term zero. Thus \(\operatorname{Im}\int F\,d\overline\alpha=kI/(16\pi^2)\). Subtracting the pure optical identity \(\operatorname{Im}(\overline c F(e))=kI/(16\pi^2)\) under (1) gives \(\operatorname{Im}\lambda=0\).

For the scalar calculation, the interior Green integral
\[
 L_Z(x)=\int_S\{\Phi_k(x-y)\partial_\nu Z(y)-Z(y)\partial_{\nu_y}\Phi_k(x-y)\}\,dS_y,\qquad
 \Phi_k(X)=e^{ik|X|}/(4\pi|X|)
\]
equals \(H_\alpha\) throughout the enclosed open region. The entire field gives this contribution by Green's formula. The outgoing field gives zero by the exterior formula (an interior observation point is not a source in the exterior Green region). If \(\alpha_0\) is the measure on the right of (3), \(L_Z-H_{\alpha_0}=\lambda_0 H_{F\,d\sigma}\) there. The latter Herglotz wave is nonzero on some open subball in any interior ball by Fourier uniqueness and real analytic continuation. Taking the ratio there, or its scalar \(L^2\) projection on any such ball, determines \(\lambda_0\) and hence all of \(\alpha\). In particular if (4) holds, one can use \(c p_e\) as representative and check the residual scalar directly.

For the last assertion denote the actual wave by \(U=p_d+s\) with nonzero \(F\). The physical exterior field cannot have a fixed complex phase: at infinity its plane and conjugate plane in opposite directions are independent, while the spherical remainders decay. Thus the complexification of its real two-plane has basis \(U,\overline U\). A trial \(Z=aU+b\overline U\) has independent real quadratures exactly when \(|a|\ne |b|\); this follows by comparing \(Z,\bar Z\) in this basis. For such a trial
\[
 A_Z(\eta)=aF(\eta)+b\,\overline{F(-\eta)}\not\equiv0 .
\]
Indeed if the combination vanishes then its \(L^2\) norms force equal coefficient moduli or \(a=b=0\).

To apply (2) to this trial one needs its *outgoing* decomposition. The conjugate scattered wave is incoming. The same single-layer or enclosing-surface representation with the outgoing kernel gives an outgoing wave having amplitude \(\overline{F(-\eta)}\): concretely take the conjugates of the surface densities in the outgoing representation of \(s\), without conjugating the outgoing fundamental solution. The difference from \(\bar s\) is entire and is a Herglotz wave with smooth density, since \(\Phi_k-\bar\Phi_k=(ik/(8\pi^2))\int_{S^2}e^{ik\eta\cdot X}\,d\sigma(\eta)\); normal differentiations preserve smoothness of that density. Therefore the incoming measure of the trial in the sense of (2) has **atomic part exactly** \(a\delta_d+b\delta_{-d}\). The adjustment \(\lambda A_Z\,d\sigma\) in (1) is smooth. If (4) holds for this trial for some unit \(e\) and \(c\ne0\), comparison of atomic parts forces either \(b=0,e=d,c=a\) or \(a=0,e=-d,c=b\). Both alternatives do satisfy (4). For \(Z=b\bar U\) the extra smooth incident density is proportional to \(b\,\overline{F(-\eta)}=A_Z\) by the same kernel identity (both the single-layer and double-layer terms come with the far-amplitude density), or simply conjugate the real-flux expression (4) for \(U\). For \(Z=aU\) the relation follows directly from (2).

This also describes a recovery entirely in terms of the given plane of germs. Test each projective complex line with independent quadratures by (3): its atomic part is read without knowing \(a,b,d\), and one seeks just one atom and zero residual in (4). Its location and mass are \(e,c\). Equivalently solve (4) directly. Normalize the corresponding trial by \(c\); the two normalized solutions are exactly \(U,\bar U\). For \(U\), \(\operatorname{Im}A_U(d)=kI/(16\pi^2)>0\). For \(\bar U\), \(A_{\bar U}(-d)=\overline{F(d)}\), whose imaginary part is negative. Hence exactly one survives, giving \(d,U,A_U=F\) with the original absolute phase convention. For a fixed pair use the common germs on an enclosing free annulus. In the strict-shell case one can instead use any separating surface in the shell around the inner solid. A common physical column already gives the stated two-dimensional span when the bounded real space has dimension two, independent of any hidden fluid. The result distinguishes the orientation of a possible match; it does not establish its existence or exclude it for every pair.

