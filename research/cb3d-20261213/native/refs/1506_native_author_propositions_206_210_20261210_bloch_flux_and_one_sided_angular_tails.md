# Native author snapshot of propositions 206–210

Statements and proofs from the ongoing native generation, pending separate independent verification.

# Proposition 206. The spectral cost of reproducing the outgoing field in a lossless periodic cell

## statement

Let flat three-dimensional cells with real Bloch characters have shortest period tending to infinity. In each cell let \(H_n\) be the Dirichlet Laplacian outside hard material contained in one fixed housing ball. Suppose \(u_n\in\operatorname{Dom}H_n\) converges locally in \(H^1\) outside that ball to the actual \(U=p+s\) of an original body in the housing. Put \(M_n=\|u_n\|_2\), \(f_n=(H_n-\lambda_n)u_n\), with arbitrary real \(\lambda_n\), and \(b=k/(16\pi^2)\). Then
\[
 \liminf M_n\|f_n\|_2\ \ge\ 2\Im F(d)=2b\|F\|_2^2>0.
\]
On any bounded-product subsequence, the entire part singular with respect to three-dimensional momentum volume of each vague subsequential limit of the signed measures
\[
 -\sum_\xi \Im\big(\widehat u_n(\xi)\overline{\widehat f_n(\xi)}\big)\delta_\xi
\]
is \(b|F(\theta)|^2d\theta-\Im F(d)\delta_d\), pushed to \(\xi=k\theta\). Fourier coefficients use orthonormal Bloch plane modes and zero extension into the material.

## proof

The source \(\mu_n=(-\Delta-\lambda_n)u_n-f_n\) is confined to the housing. Define \(C_n(t)=\int u_n(x+t)\,d\overline{\mu_n}(x)\) by distributional correlation, with the same convention for a distributional source. The inverse Fourier transform of the displayed measure is \((C_n(t)-\overline{C_n(-t)})/(2i)\). The free multiplier \(|\xi|^2-\lambda_n\) is real. Parseval bounds the total variation by \(M_n\|f_n\|_2\).

On a bounded-product subsequence, \(M_n\to\infty\) by convergence to a plane plus \(O(1/r)\) on arbitrarily large fixed annuli. Thus \(f_n\to0\) in the cell \(L^2\) norm. Testing the equation against one fixed exterior test with nonzero pairing against \(U\) also gives \(\lambda_n\to k^2\). Take a vaguely convergent subsequence of the measures. Their inverse Fourier transforms converge in distributions by the uniform variation bound.

Take real compactly supported \(\chi=1\) near the housing, with derivatives in the observed exterior. For large \(|t|\), using \(\tau_t u(x)=u(x+t)\), Green's formula yields
\[
 C_n(t)=\int\bar u_n[-(\Delta\chi)\tau_tu_n-2\nabla\chi\cdot\tau_t\nabla u_n]
       +\int\chi\bar u_n\tau_tf_n-\int\chi\bar f_n\tau_tu_n .
\]
Every fixed compact range of these translations is inside the expanding local cell for sufficiently large \(n\). The first integral converges distributionally to the corresponding actual source correlation \(C(t)\) by the observed exterior convergence. The last tends to zero. For the middle term take weak \(L^2\) limits \(g,h\) of \(\chi u_n/M_n,M_nf_n\) using zero extensions from expanding fundamental neighborhoods. The first factor has fixed compact support. After testing in \(t\) against a compactly supported smooth function the pairing uses a Hilbert–Schmidt kernel on two bounded sets, and thus converges to the pairing of \(g,h\). The resulting correlation has an absolutely continuous Fourier measure with \(L^1\) density by Plancherel. This allows unbounded energy in the fluid inside the housing.

For the actual zero-extended \(U=p+\Phi^+*\mu\) the full source amplitude is \(\widehat\mu(k\theta)=F(\theta)\). The plane contributes \(e^{ikd\cdot t}\overline{F(d)}\) to \(C\). The kernel difference \((\Phi^+-\Phi^-)/(2i)=b\int e^{ik\theta\cdot x}d\theta\) gives the stated positive sphere density for the Hermitian defect. The optical identity gives its total mass \(\Im F(d)>0\). After subtracting this physical measure and the absolutely continuous correlation correction, the inverse transform of the limiting measure is supported in a fixed ball of \(t\). The Fourier transform of a compact distribution is a smooth density on real momentum. Thus the entire singular part has been identified. Its point and area parts are mutually singular, so their total variation is \(2\Im F(d)\).

For the real quadrature \(v_\phi=\Re(e^{i\phi}U)\) the same reasoning gives the singular measure
\[
 \frac b4\big(|F(\theta)|^2-|F(-\theta)|^2\big)d\theta+
 \frac{\Im(e^{2i\phi}F(-d))-\Im F(d)}4(\delta_d-\delta_{-d}).
\]
Indeed for \(\alpha=e^{i\phi}/2\) its source is \(\alpha\mu+\bar\alpha\bar\mu\), and it has outgoing and incoming kernels with source amplitudes \(\alpha F(\theta)\) and \(\bar\alpha\overline{F(-\theta)}\). The real principal-value term cancels, and the two incident atoms give the displayed point masses. For the two phases \(\phi,\phi+\pi/2\), the sum of the point-mass variations is at least \(\Im F(d)\). Thus the two actual orthogonal quadratures cannot even be obtained separately as limits of exact isolated Bloch-cell eigenfields in unrelated real lossless cells. A true difference-room eigenfunction carries the sources at both of its physical ports when zero-extended. Its existence inside the bounded room alone gives no such exterior convergence. Native records 72-MP1 and 72-MP2.

# Proposition 207. Angular energy and a threshold for positive absorption

## statement

With Proposition 206's assumptions, take a subsequence with \(M_n\|f_n\|_2\to L<\infty\). For any vague limit of \(\sum |\widehat u_n(\xi)|^2\delta_\xi/M_n^2\), let \(a\) be its mass at \(kd\), and let \(\rho(\theta)\) denote its absolutely continuous angular density on \(kS^2\). Write \(m=\Im F(d)\). Then
\[
 L^2\ \ge\ \frac{m^2}{a}+b^2\int_{S^2}\frac{|F|^4}{\rho}\,d\theta
 \ \ge\ m^2\left(\frac1a+\frac1{\int\rho}\right).
\]
If \(L=2m\), the only possible limiting normalized energy measure places half the mass at \(kd\) and the other half on \(kS^2\) with normalized density \(|F|^2/\|F\|_2^2\).

For a cell of volume \(V_n\) with the twisting character of \(p\), suppose the field instead is specified by
\[
 (H_n-k^2-i\epsilon_n)u_n=-i\epsilon_n p,\qquad \epsilon_n>0
\]
in its fluid, and has the same exterior convergence. Then \(\liminf\epsilon_n V_n\ge4m\). If \(\epsilon_n V_n\to c<\infty\), every cluster value \(z\) of \(V_n^{-1}\int u_n\bar p\) satisfies \(c(\Re z-|z|^2)\ge m\).

## proof

The measures of the two-component Fourier vector \((\widehat u_n/M_n,M_n\widehat f_n)\) times its conjugate transpose have positive matrix values and bounded variations. Take weak limits of all entries on compact momentum sets. The diagonal masses are at most one and \(L^2\). On the singleton and the sphere-area part the absolute imaginary off-diagonal density is prescribed by Proposition 206. Positivity of each Radon–Nikodym matrix gives the first inequality. Cauchy–Schwarz gives the second, with \(a+\int\rho\le1\). Equality at \(2m\) forces \(a=\int\rho=1/2\), the asserted proportional density, and no other mass.

For the specified driven cell, imaginary work gives \(\|u_n\|^2=\Re\int u_n\bar p\). Thus \(M_n\|f_n\|=\epsilon_n\sqrt{\|u_n\|^2(|\mathrm{fluid}|-\|u_n\|^2)}\le\epsilon_n V_n/2\), where \(\lambda_n=k^2\). In computing the defect for bounded \(\epsilon_n V_n\) one may replace \(p\mathbf1_{\mathrm{fluid}}\) in \(f_n\) by the full resonant mode \(p\). The resulting total variation error is \(O(\epsilon_n\sqrt{V_n})\) because the hard material lies in a fixed ball. The defect then equals the positive measure \(\epsilon_n\sum|\widehat u_n|^2\delta_\xi\) minus \(\epsilon_n V_n\Re z_n\,\delta_{kd}\). Its positive part before subtraction has at least \(\epsilon_n V_n|z_n|^2\) at \(kd\), so the required limiting atom \(-m\) gives the disk inequality. Native records 72-MP3 and 72-MP4.

# Proposition 208. A finite positive medium of revolution cannot have a hard realizer under oblique incidence

## statement

A compact bounded nonnegative scalar potential invariant about an axis nonparallel to \(d\), of any finite strength and in any position, cannot have the same prescribed far field as any original hard obstacle. The same holds for a finite positive compact rotation-invariant measure \(\mu\) if the outgoing comparison is well posed and its free single-layer operator on \(L^2(\mu)\) is compact, including smooth finite positive transmitting sheets.

## proof

Center coordinates on the axis, set \(\lambda=k|d_\perp|>0\), and write \(p_c\) for the known unit phase at the origin of these coordinates. The angular component \(p_j\) of the plane has modulus \(|J_j(\lambda r)|\) in cylindrical radius \(r\). Rotation commutes with the comparison equation \((I+K)u=p\) on the reaction. Compactness gives \(\|K_j\|\to0\) on the orthogonal angular sectors. Consequently \(u_j=p_j+o(\|p_j\|_{L^2(\mu)})\) in that norm. The Bessel series yields \(\|u_j\|\le C L^{|j|}/|j|!\). For bounded volume the restricted outgoing kernel is Hilbert–Schmidt. On smooth sheets the Newton kernel has compact restriction on \(L^2(dS)\), also obtained by truncating the integrable near-diagonal singularity in operator norm.

In the spherical harmonic expansion of the measured \(-u\,d\mu\) pattern, angular orthogonality selects \(u_j\). The regular radial Bessel factor on the compact support gives \(C A^\ell/(2\ell+1)!!\), absorbing the polynomial angular addition bound. Every hard realizer would therefore be rotational about this axis by Proposition 203's certificate. Put \(\gamma_j\) equal to minus the \(j\)-th Fourier coefficient of the centered measurement along the incidence latitude \(\theta=R_\alpha d\), times \(\bar p_c\). For the reaction, \(\gamma_j=\int u_j\bar p_j\,d\mu\). Thus \(\Re\gamma_j=(1+o(1))\int |p_j|^2d\mu\). If \(a_\mu=\max_{\mathrm{supp}\mu} r>0\), the uniform series \(J_j(\lambda r)=(\lambda r/2)^j(1+O(1/j))/j!\) for positive \(j\) gives
\[
 \lim_{j\to\infty}[(j!)^2\Re\gamma_j]^{1/(2j)}=\lambda a_\mu/2,\qquad
 (j!)^2(2/(\lambda a_\mu))^{2j}\Re\gamma_j=O(1).
\]
Positivity on each outer annulus gives the lower root bound. Support on the axis would make all sufficiently large components zero.

For a hard rotational realizer \(C\) of maximal radius \(a\), the same measured quantity equals \(\int_{\partial C}\bar p_j q_j\). On an enclosing coaxial ball of radius \(R\), extend the true scattered component by \(-p_j\) inside \(C\). Its energy minus \(k^2\) times its mass, less the real outgoing boundary term on the enclosing sphere, equals \(\Re\gamma_j\), by Green's identity at the true surface source. The sphere term before subtraction is nonpositive at large \(j\), since its outgoing logarithmic derivatives have real part \(-(\ell+1)/R+O(1/\ell)\) for \(\ell\ge j\). Angular energy then gives
\[
 \Re\gamma_j\ \ge\ (j^2/R^2-k^2)\int_C |p_j|^2 .
\]
At a maximal-radius point the smooth meridian contains a tangent interior disk. Rotating its cap of depth \(c/j\) gives volume at least \(c'j^{-3/2}\) where \(r\ge a-c/j\). The normalized hard coefficient at \(a\) is therefore at least \(c''\sqrt j\). Its root is \(\lambda a/2\). For the upper root bound the fixed hard Dirichlet solver bounds \(q_j\) by finitely many derivatives of \(p_j\) on the wall. These cost only a polynomial times \((\lambda a/2)^j/j!\), as follows from the Cartesian monomial \((x+iy)^j\) in the Bessel series. Equal columns would force \(a=a_\mu\) and contradict the bounded and growing normalized coefficients. This proves the assertion even for overlapping material supports. Native record 72-MP5.

# Proposition 209. Scalar coefficients of angular bandwidth two

## statement

Let \(V\) be a compact bounded scalar volume coefficient with a well-posed direct problem. Suppose its azimuthal Fourier indices about some affine axis nonparallel to \(d\) all satisfy \(|j|\le2\). If its prescribed column is attainable by an original hard body, that body is rotational about this axis and is unique against all original hard competitors. No symmetry of \(V\) or relation between its support and the candidate walls is assumed. If its spherical harmonic degree on almost every sphere about one center is at most two, the only possible original realizer is a ball centered there.

## proof

On an enclosing coaxial ball of radius \(R\), write \(G_j\) for the free outgoing volume resolvent in character \(j\), restricted back to the ball. For large \(|j|\) it satisfies \(\|G_j\|_{L^2\to L^2}\le (j^2/R^2-k^2)^{-1}\), by the same real outgoing energy inequality as in Proposition 208. The actual total satisfies
\[
 U_m=p_m-G_m\sum_{|j|\le2}V_jU_{m-j}
\]
with the angular phases included in each component. Choose \(L\) large and \(w_m=L^{|m|}/|m|!\). On \(|m|\ge M\), with \(M\) sufficiently large compared to \(L\), the high-to-high map is a contraction in \(\sup_m\|U_m\|/w_m\). Indeed the limiting upper bound of the row sums is \(C\|V\|_\infty/L^2\): only the shift by two toward lower absolute index survives multiplication by \(m^{-2}\). Take \(L\) also above the plane's fixed factorial constant. Low components supply only finitely many further forcing terms. The weighted solution is in unweighted \(\ell^2\), where the same high block is a contraction by \(\sup_{|m|\ge M}\|G_m\|\|V\|_\infty<1\). Hence it is the actual solution. The source \(VU\) has the same factorial estimate after a fixed exponential enlargement to absorb the two shifts. Expanding this compact source as in Proposition 208 supplies the full double-factorial measurement criterion of Proposition 203, giving both conclusions. For total degree two the criterion holds about every nonparallel axis through the center, and the corresponding rotations generate \(SO(3)\).

In particular an actual fixed collision has positive angular \(L^2\) distance from all such real-coefficient columns with uniformly bounded strengths and one fixed housing and with \(|d\times e|\ge\eta>0\). If a sequence approached that collision, weak-star compactness would give a bounded real limit coefficient. Its exterior column is the limit column. Indeed compactness of the restricted free Green operator gives strongly convergent fields when bounded, and normalizing an unbounded sequence would give a nonzero homogeneous outgoing solution for the real bounded limit, contrary to flux, Rellich and unique continuation. Products of the coefficients and fields converge weakly. The supports of a nonzero finite-band azimuthal polynomial contain a complete orbit in their closed convex hull, so the axes meet the fixed housing ball. Subsequence convergence of the frames and testing the Fourier projections against smooth functions preserve the bandwidth condition. Proposition 209's first assertion then excludes the limiting collision. Native records 72-MP6 and 72-MP7.

# Proposition 210. One factorial azimuthal tail suffices when the opposite angular continuation is entire

## statement

Use the original physical class and any affine axis nonparallel to the preassigned direction. Suppose the centered measured coefficients obey
\[
 |f_{\ell m}|\le C A^\ell u_m/(2\ell+1)!!,\qquad
 u_m\le C L^m/m!\quad(m\ge0),\qquad
 \lim_{j\to\infty}u_{-j}^{1/j}=0.
\]
The two signs may be exchanged. Every original hard realizer is invariant about this axis and is unique among all original hard bodies.

## proof

We use the angular continuation and meridian path argument of reference 193, with its independently checked complete statement in Proposition 203. Here the two amplitudes can have unrestricted growth at opposite angular ends. The proof below gives the requisite modification.

Put \(\xi=e^{i\phi}\) and \(\mu=c\xi+\bar c/\xi\), with \(c\ne0\) expressing the transverse component of \(d\). At large complex cylindrical radius \(r\) and bounded complex height \(z\), the coefficients of the normalized outgoing amplitude \(r e^{-ikr}s\) obey a uniform bound \(C u_m\) after a geometric factor in \(|m|\). Indeed the spherical harmonic at observation azimuth zero is bounded by \(C_1^\ell\) there, by the complex polynomial addition formula on bounded directions. At modulus at least \(S\) the normalized outgoing Hankel polynomial is bounded by \(C_S(2\ell-1)!!/(kS)^\ell\). Taking \(S\) sufficiently large makes the degree sum geometric. The angular Laurent series therefore converges normally on every compact \(\xi\)-annulus and is bounded by \(C\exp(C|\xi|)\) for \(|\xi|\ge1\). Its true sharp conjugate has the corresponding bound \(C\exp(C/|\xi|)\) at the other end.

If the angular rotation vector field is transverse somewhere on the true wall, its smooth graph gives a real interval of common zeros of the two phases in the following meridian parameter. The angular propagation in reference 193 applies because it requires only entire angular dependence on compact annuli at infinity. More explicitly, bounds with zero limiting \(j\)-th root for the Taylor coefficients \(X^j U/j!\) propagate on overlapping complex balls along a compact path of the true connected fluid by the three-ball inequality, using a fixed exponential bound on each larger ball. Periodicity follows by continuation of the identity for each complex angular shift. A nearby fluid azimuth in the wall chart then gives both holomorphic branches across its angular graph. Follow a path avoiding the axis out to a real radial ray and approximate its meridian by rational \(r(t)=t+P((1+t)^{-1})\), \(z(t)=H((1+t)^{-1})\) as in reference 193, retaining the starting point. Joining its local angular charts to the complex radial infinity disk gives the two holomorphic phases on \((\mathbb C\setminus K)\times\mathbb C^*\), where \(K\) is a conjugation-invariant compact cut with connected complement. At radial infinity the outgoing phase is
\[
 W=p_c e^{ik(r(t)\mu+d_z z(t))}+t^{-1}e^{ikt}A_+ .
\]
The other is its true sharp conjugate, with \(A_-\) at the incoming end. The stated opposite one-sided bounds hold for \(A_+,A_-\), respectively.

On common zeros the product relation \(|t|^2=|A_+A_-|\) at infinity bounds \(t\) uniformly over every compact annulus of \(\xi\). On \(|\xi|\ge2\) one also has \(-\Im[k(\mu-1)t]\le C(1+|\xi|)\), by the outgoing phase alone. On \(|\xi|\le1/2\) one has \(+\Im[k(\mu-1)t]\le C(1+1/|\xi|)\) from its sharp conjugate. The bounded \(r(t)-t,z(t)\) at infinity cost only a linear term. At bounded \(t\) both inequalities are immediate.

On an irreducible common curve take first \(\eta=\xi,\ Z=-k(\mu-1)t\) and \(2\le|\eta|\le n\). Put \(L_n=L_0(n+1)\), with \(L_0\) sufficiently large. Since \(\Im Z\le L_n\), the function
\[
 \frac{Z}{\eta(2iL_n-Z)}
\]
has modulus at most \(1/n\) on the outer circle. It has modulus at most \(C/n\) on the inner circle by the compact-annulus bound. At all ends on the compact path cut, \(|Z|\le C_K|\eta|\), again giving \(C/n\) by the choice of \(L_0\). The restricted curve closure is compact for each finite \(n\). The maximum principle on its local analytic branches gives the same estimate throughout, including at ramification. Let \(n\to\infty\) at a fixed point to obtain \(|Z|\le C'|\eta|\). Thus \(t\) stays bounded at this entire end because \(\mu/\eta\to c\ne0\). Apply the same argument to \(\eta=1/\xi,\ Z=+k(\mu-1)t\) at the other end. The intermediate annulus is already bounded.

For completeness this bound forces each such irreducible curve to have constant \(t\). For a selected curve point choose a polynomial \(Q\) with \(\sup_K|Q|\le1<|Q(t)|\) by polynomial separation in the connected complement. Consider the supremum of \(\log^+|Q(t)|\) on each fiber over \(\mu\), with value zero on an empty fiber. It is bounded and upper semicontinuous by compactness over bounded \(\mu\)-disks and the cut-end bound. It is subharmonic by comparison on disks with harmonic majorants: apply the maximum principle on the curve to \(Q(t)e^{-H(\mu)}\), where the real part of \(H\) is the majorant, nonnegative throughout the disk. The cut ends contribute at most one. Thus the supremum is a constant by Liouville, positive and attained on the curve, so \(Q(t)\), and hence \(t\), is constant there. Locally finitely many constant-\(t\) components and isolated points cannot contain the real transverse wall interval. The angular rotation field is tangent everywhere and preserves the material. Rotating the asserted single equality on two realizers about this nonparallel axis would produce infinitely many independent entire matching planes, contrary to the bounded difference-room injection. Native record 72-MP8.
