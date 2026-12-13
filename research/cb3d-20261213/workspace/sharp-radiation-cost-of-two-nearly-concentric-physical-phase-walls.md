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

