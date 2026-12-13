# Which physical walls can radiate a prescribed continuous line source?

## Statement

Fix the original \(k>0,d\in S^2\), a center \(c\in\mathbb R^3\) and \(f>0\). Put \(L=\{c+td:-f\le t\le f\}\). Let \(m\) be any compactly supported complex distribution on the real frequency variable \(\mu\), and let \(g(t)=\langle m(\mu),e^{ik\mu t}\rangle\). Allow arbitrary finite distributional order and arbitrary finite spectral extent, in either longitudinal direction. Consider the outgoing physical-space potential
\[
 v(x)=\int_{-f}^{f} g(t)\frac{e^{ik|x-c-td|}}{4\pi|x-c-td|}\,dt .
\]
If its far field is the full FF4 far field of any original CB sound-soft body for the single coefficient-one plane \(p=e^{ikd\cdot x}\), the body's entire wall must be a prolate spheroid with foci \(c\pm fd\). There can be at most one such body for the given far field among **all** the legal competitors. If \(m\) is a finite complex Borel measure, there is no such body at all. These conclusions include any complex amplitude in \(m\), and impose no geometric prior on the measured body or on a competitor. No existence assertion for distributional \(m\) is needed. The result restricts one class of equivalent sources. It does not settle the unrestricted original conjecture.

## Proof

Write \(z=d\cdot(x-c)\), \(\rho=|x-c-zd|\) and \(q=kf\). Use prolate coordinates \(\xi>1,-1\le\eta\le1\) off \(L\), with \(z=f\xi\eta,\ \rho^2=f^2(\xi^2-1)(1-\eta^2)\). In particular \(2f\xi\) is the sum of the distances from the foci, and \(\xi=1\) on \(L\). Put \(p_0=e^{ikd\cdot c}\). For \(-1\le s\le1\) set \(h=(\xi^2-1+s^2)^{1/2}\), positive for real \(\xi>1\). Then
\[
 t=f[s+(\xi-h)\eta],\qquad
 R=|x-c-td|=f(h-s\eta),\qquad dt/R=ds/h .
\]
The endpoint values of \(t\) are \(\pm f\), and \(dt/ds=f(1-s\eta/h)>0\). The distance identity follows by squaring. Consequently the physical layer has the exact representation
\[
 4\pi v(\xi,\eta)
 =\Big\langle m(\mu),\int_{-1}^1
    e^{iq[h+\mu s+B(s,\mu,\xi)\eta]}\frac{ds}{h}\Big\rangle,\qquad
 B=-s+\mu(\xi-h).                                                   \tag{1}
\]
Use the square-root branch on \(D=\{\operatorname{Re}\xi>1\}\); the zeros of \(\xi^2-1+s^2\) are in \([-1,1]\), so this is a holomorphic branch for each \(s\), locally uniformly smooth in \(s\). Equation (1) makes \(U=p_0e^{iq\xi\eta}+v\) and \(U^\sharp(\xi,\eta)=\overline{U(\bar\xi,\bar\eta)}\) holomorphic on \(D\times\mathbb C\). On each compact base \(K\Subset D\) their magnitudes are bounded by \(C_K(1+|\eta|)^j e^{C_K|\eta|}\), with \(j\) the order of \(m\) on a fixed neighborhood of its compact support. This follows by differentiating the test in \(\mu\), with a compact cutoff equal to one near the support.

**No common complex angular root at large real radius.** Fix a real compact interval containing the support of \(m\) in its interior. For all real \(\xi\) sufficiently large and all \(\mu\) in this interval, \(s\mapsto b=B(s,\mu,\xi)\) maps \([-1,1]\) decreasingly onto \([-1,1]\), with endpoints exchanged and \(\partial_s B=-1-\mu s/h\le-1/2\). Its inverse \(s=s(b,\mu,\xi)\) is smooth up to the endpoints. After changing variables the density in \(b\) is
\[
 K_\xi(b,\mu)=\frac{\exp(iq[h+\mu s])}{h\,|\partial_s B|}.
\]
For every fixed \(j\), its \(\mu\)-derivatives through order \(j\) are bounded by \(C_j/\xi\), uniformly in real \(b,\mu\) on these intervals. Indeed \(h=\xi+O(\xi^{-1})\), with all fixed positive \(s\)-derivatives \(O(\xi^{-1})\). In the implicit equation for \(s\), \(\partial_\mu B=\xi-h=O(\xi^{-1})\), all higher mixed \(s,\mu\) derivatives are bounded and \(|\partial_sB|\ge1/2\); implicit differentiation bounds all fixed \(\mu\)-derivatives of \(s\). Differentiating the exponential at real arguments costs only derivatives of \(h+\mu s\), which are bounded; \(h^{-1}=O(\xi^{-1})\) also after differentiation. Therefore
\[
 |v(\xi,\eta)|+|v^\sharp(\xi,\eta)|
 \le C\xi^{-1}e^{q|\operatorname{Im}\eta|}
 \quad(\eta\in\mathbb C,\ \xi\text{ real sufficiently large}).
\]
Of the two incident factors one has magnitude \(e^{q\xi|\operatorname{Im}\eta|}\). For large \(\xi\), \(U,U^\sharp\) have no common root anywhere in the complex \(\eta\)-plane. Also \(U(\xi,0)\ne0\) then.

**A finite-growth divisor argument.** We give details because roots need not stay in a bounded angular disk for intermediate radii. On \(D'=D\setminus\{\xi:U(\xi,0)=0\}\) the removed set is discrete, and \(D'\) is connected. Let \(X\) be the reduced one-dimensional part of the common analytic zero set of \(U,U^\sharp\) in \(D'\times\mathbb C\). Analytic sets are locally finite unions of irreducible germs, so these one-dimensional components give a closed analytic curve, possibly empty. It has no vertical fiber since \(U(\xi,0)\ne0\). The integration current \([X]\) is closed and dominated as a positive current by the divisor current \([\operatorname{div}U]\). At a fiber, count the roots of \(X\) with their local projection multiplicities. These multiplicities are bounded by the respective orders of \(U(\xi,\cdot)\), by local Weierstrass factorization, including at ramifications.

Here are the two estimates we use on each compact \(K\Subset D'\). Jensen's formula centered at zero and the uniform lower bound there give \(n_X(\xi,2R)\le C_K R\) for \(R\ge1\), by applying the formula for \(U\) at radius \(4R\). Second,
\[
 \int_{X\cap(K\times B_{2R})} i\,d\xi\wedge d\bar\xi
       +R^{-2} i\,d\eta\wedge d\bar\eta \ \le C_K R.               \tag{2}
\]
Both forms are integrated on the curve. To verify (2), rescale \(\eta=Rw\) and take a smooth nonnegative cutoff in a fixed relatively compact base neighborhood times \(|w|<4\), equal to one on \(K\times\{|w|\le2\}\). The \(L^1\) norm of \(\log|U(\xi,Rw)|\) on that fixed product is \(O_K(R)\). Its positive part has that pointwise bound. At each \(\xi\) the circular mean at every radius is at least \(\log|U(\xi,0)|\ge-C_K\), so the integrated negative part has the same bound. The Poincaré–Lelong formula identifies the zero divisor with a fixed positive constant times \(i\partial\bar\partial\log|U(\xi,Rw)|\). Pair with the cutoff times the Euclidean Kähler form, integrate by parts, and use the \(L^1\) bound. Domination by the whole divisor proves (2).

For each integer \(\ell\ge2\) let
\[
 P_\ell(\xi)=\sum_{\eta:\,(\xi,\eta)\in X}\eta^{-\ell}.
\]
The sums converge absolutely and have tails \(O_K(R^{1-\ell})\) outside \(|\eta|\le R\) by the dyadic shell version of Jensen's count. They are continuous: at any base point choose arbitrarily large circles avoiding its fiber roots. The finite sum inside each circle varies holomorphically in a neighborhood by local finite projection and multiplicity, and the tails are uniformly small. They are also holomorphic on \(D'\). To see this when roots can escape, multiply \(\eta^{-\ell}\) by a smooth cutoff \(\chi_R\) equal to one on \(|\eta|\le R\), supported in \(|\eta|<2R\), of derivative \(O(1/R)\), and push the fiber sum to the base. For a compactly supported smooth scalar test \(\psi(\xi)\), integrate against \(\bar\partial\psi\wedge d\xi\). Change variables onto the curve off its discrete branch/singular values locally (equivalently use integration pushforward with local multiplicities). Stokes on the closed current gives just the term containing \(\bar\partial\chi_R\) times \(\psi\,\eta^{-\ell}d\xi\); \(\eta=0\) is disjoint from \(X\) above this compact base. By Cauchy–Schwarz on the curve and (2) the absolute value is bounded by
\[
 C R^{-\ell-1}(CR)^{1/2}(CR^3)^{1/2}=O(R^{1-\ell}).
\]
Letting \(R\to\infty\) proves \(\bar\partial P_\ell=0\) distributionally, hence holomorphy. This argument needs local finite branching only on compact portions of the total space.

The large real fibers are empty. Thus every \(P_\ell\) vanishes identically by the one-variable identity theorem. On any fixed fiber, the meromorphic function of \(\tau\)
\[
 \sum_{\eta}\frac{\eta^{-2}}{1-\tau/\eta}
\]
has Taylor coefficients \(P_{2+n}\) at zero. It converges normally away from the discrete roots, and any root gives a simple pole with nonzero residue equal to its positive multiplicity times \(-1/\eta\). The zero Taylor series precludes such a pole. Thus \(X\) is empty. On \(D'\times\mathbb C\), all common zeros are isolated, hence countable. The base values removed from \(D\) are countable as well. In particular all real values of \(\xi>1\) supporting even one common angular root belong to a countable set. Vertical fibers at removed base values have been allowed.

**The physical wall and the full fiber.** If a legal body \(A\) gives the specified far field, Rellich and continuation give \(s_A=v\) throughout \(G_A\setminus L\). Removing a line segment from a connected open subset of three-space preserves path connectivity: join exterior points by a polygonal path in the open set and perturb its interior vertices within small balls to miss the segment. The excluded choices have zero volume, also for the first and last edges with fixed endpoints off the segment. Every point of \(\partial A\setminus L\) therefore gives \(U=U^\sharp=0\) at its real coordinates by the physical trace. The continuous function \(\xi\) on the connected full wall takes values in the countable set just obtained together with 1. It is constant, with value \(a>1\), since a two-dimensional surface cannot lie in a segment. The wall is a closed embedded surface contained in the connected spheroid \(\xi=a\). It is also open in that spheroid by invariance of domain. The complete wall is that spheroid and the bounded one-sided material is its interior.

Two distinct such leaves \(1<a<b\) cannot both carry this physical wave. For completeness, in the axisymmetric prolate variables the Helmholtz equation is
\[
 \partial_\xi((\xi^2-1)U_\xi)+\partial_\eta((1-\eta^2)U_\eta)
       +q^2(\xi^2-\eta^2)U=0 .
\]
This follows from the scale factors \(f\sqrt{(\xi^2-\eta^2)/(\xi^2-1)}\), \(f\sqrt{(\xi^2-\eta^2)/(1-\eta^2)}\) and \(f\sqrt{(\xi^2-1)(1-\eta^2)}\). The regular angular operator \(-\partial_\eta((1-\eta^2)\partial_\eta)+q^2\eta^2\) is the axisymmetric unit-sphere Laplacian with a bounded real potential (with the nonnegative Laplacian convention); it has an orthonormal eigenbasis and eigenvalues \(\lambda_n\to\infty\) in \(L^2[-1,1]\). Its projected radial coefficient \(u_n\) solves \(((\xi^2-1)u_n')'+(q^2\xi^2-\lambda_n)u_n=0\). Regularity through the poles follows also directly from (1). If \(\lambda_n>q^2b^2\), integration against \(\bar u_n\) on \([a,b]\) with the two zero traces forces \(u_n=0\) there and hence everywhere for \(\xi>1\). Thus \(U(\xi,\cdot)\) lies in one fixed finite-dimensional space. As real \(\xi\to\infty\), \(v\to0\) uniformly on \([-1,1]\), whereas \(p_0e^{iq\xi\eta}\) converges weakly to zero there with constant nonzero norm (Riemann–Lebesgue and finite interval). Weak and norm convergence coincide in the asserted finite-dimensional space, a contradiction.

**Measure-valued spectra.** At any fixed real \(\xi>1\) and any real \(\mu\), the function \(B(s,\mu,\xi)\) is real analytic and nonconstant on \([-1,1]\). Its two endpoint values differ. Its derivative has only finitely many zeros there, since it is analytic on a neighborhood of this compact interval. The pushforward under \(B\) of the integrable density \(e^{iq(h+\mu s)}ds/h\) is absolutely continuous and finite: split at critical points and use ordinary changes of variables on the monotonic interiors. Therefore its Fourier transform tends to zero as real \(|\eta|\to\infty\). The transforms are bounded by \(\int ds/h\) uniformly in \(\mu\); for a finite measure \(m\) dominated convergence in (1) gives \(v(\xi,\eta)\to0\) along the whole real angular axis. Consequently \(U(\xi,\cdot)\) cannot vanish identically at any real \(\xi>1\). A true confocal wall would give zero for all \(-1<\eta<1\) and hence identically by holomorphy. This excludes every physical wall in the measure case.
